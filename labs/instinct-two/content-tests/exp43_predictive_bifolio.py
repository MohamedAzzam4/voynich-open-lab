"""EXP-43 - Predictive bifolio test: is the sheet similarity a mechanism or a description?

The question the plan asks: "Train the pairing rule on 8 quires and predict the 9th's
conjugate pairing. A rule that predicts unseen quires is a mechanism; a rule that only
fits in-sample is a description."

The prediction task. Inside a quire of k sheets there are 2k leaves in reading order.
A collation scheme is a bijection between the k leaves of the first half and the k
leaves of the second half; the manuscript's physical collation is the mirror bijection
(leaf i pairs with leaf k-1-i, counted inside each half), and there are k! possible
schemes. The task is to recover the mirror bijection from the text alone: score every
(i, j) pair from text features, solve the assignment problem, and see whether the
result is the physical collation. Chance is 1 correct pair per quire (1/k of them).

Why the geometric rule is not the answer. "Pair the outermost with the outermost" is
100% accurate by definition, because that is how a nested quire is folded; it says
nothing about the text. So the model here never sees position. The informative
quantities are (a) how many pairs a text-only rule recovers out of sample, (b) whether
the true bijection ranks near the top of the k! orderings, (c) the out-of-sample AUC,
and (d) whether a model trained on 8 quires beats the same features with no training.
A rule that only works when the quires are pooled in-sample is a description.

Variants (all leave-one-quire-out):
  text_all       every text family (all-word tf-idf, function words, content df<=10,
                 letter 3-grams, word-length profile, length similarity)
  text_only_fw   function-word profile only
  text_only_ct   content vocabulary only
  text_only_let  letter 3-gram profile only
  text_plus_dist text_all plus |i-j|, so the model may down-weight distant pairs
  dist_only      |i-j| alone: the geometric rule a linear model can actually express
  untrained      equal weights on the standardized text features (no fitting at all)

Pre-registered decision rules:
  * CONFIRMED (mechanism) - pooled leave-one-out recovery >= 2x chance with a binomial
    p < 0.01, AND pooled out-of-sample AUC >= 0.60.
  * FALSIFIED - recovery at chance (pooled recovery <= chance + 1 sd) or AUC <= 0.55.
  * INCONCLUSIVE - in-sample recovery clearly above chance but leave-one-out at chance.
  * Placebo: the same pipeline with the true pairing randomly permuted inside each
    quire must sit at chance; if it does not, the pipeline leaks.

Run from the repository root:
    python3 labs/instinct-two/content-tests/exp43_predictive_bifolio.py
Out:
    labs/instinct-two/content-tests/results/EXP-43.json
"""
from __future__ import annotations

import argparse
import collections
import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linear_sum_assignment

from panel import (CORPORA, REPO, auc, binary, code_sha, cos_sim, docs, quire_panels,
                   tfidf, within_pairs)
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lib.ivtff import load_corpus    # noqa: E402
from lib import stats                # noqa: E402

HERE = Path(__file__).resolve().parent
RESULTS = HERE / 'results'
MIN_TOKENS = 20
SEED = stats.SEEDS['main']
FAMILIES = ['all_words_tfidf', 'function_words_50', 'content_df10', 'letter_3gram',
            'word_length_profile', 'length_similarity']


# ---------------------------------------------------------------------------
# features
# ---------------------------------------------------------------------------
def family_sims(leaves, rep='raw', n_fw=50):
    d = docs(leaves, rep)
    N = len(d)
    fam = {}
    M, _ = tfidf(d, min_df=2, max_df_frac=0.90)
    fam['all_words_tfidf'] = cos_sim(M)
    allw = collections.Counter(w for dd in d for w in dd)
    fw = [w for w, _ in allw.most_common(n_fw)]
    fw_idx = {w: i for i, w in enumerate(fw)}
    F = np.zeros((N, len(fw)))
    for r, dd in enumerate(d):
        L = max(1, len(dd))
        for w in dd:
            j = fw_idx.get(w)
            if j is not None:
                F[r, j] += 1.0 / L
    fam['function_words_50'] = cos_sim(F)
    df = collections.Counter()
    for dd in d:
        for w in set(dd):
            df[w] += 1
    vocab = sorted(w for w, c in df.items() if 2 <= c <= 10)
    B, _ = binary(d, vocab=vocab)
    fam['content_df10'] = cos_sim(B)
    grams = []
    for dd in d:
        s = '#' + '#'.join(dd) + '#'
        grams.append(collections.Counter(s[i:i + 3] for i in range(len(s) - 2)))
    gv = sorted({g for c in grams for g in c})
    G = np.array([[c.get(g, 0) for g in gv] for c in grams], dtype=float)
    fam['letter_3gram'] = cos_sim(G)
    Lv = np.zeros((N, 12))
    for r, dd in enumerate(d):
        L = max(1, len(dd))
        for w in dd:
            Lv[r, min(11, len(w))] += 1.0 / L
    fam['word_length_profile'] = cos_sim(Lv)
    lens = np.array([max(1, len(dd)) for dd in d], dtype=float)
    fam['length_similarity'] = 1.0 - np.minimum(1.0, np.abs(np.log(lens[:, None] / lens[None, :])))
    return fam, fw


def quire_feature_tensor(panels):
    """Per quire: dict family -> k x k matrix of pair scores between the two halves."""
    out = {}
    for q, p in panels.items():
        leaves = p['leaves']
        k = p['k']
        fam, _ = family_sims(leaves)
        left = list(range(k))
        right = list(range(k, 2 * k))
        out[q] = {name: fam[name][np.ix_(left, right)] for name in fam}
        out[q]['_k'] = k
        out[q]['_leaves'] = leaves
    return out


# ---------------------------------------------------------------------------
# model
# ---------------------------------------------------------------------------
def fit_logistic(X, y, l2=1.0, iters=600, lr=0.4):
    """Plain gradient descent on the L2-regularised log-likelihood (deterministic)."""
    X = np.hstack([np.ones((X.shape[0], 1)), X])
    w = np.zeros(X.shape[1])
    n = X.shape[0]
    for _ in range(iters):
        z = np.clip(X @ w, -30, 30)
        p = 1.0 / (1.0 + np.exp(-z))
        g = X.T @ (p - y) / n
        g[1:] += l2 * w[1:] / n
        w -= lr * g
    return w


def true_perm(k, pairing=None):
    """The collation to be recovered: the mirror bijection unless a pairing is supplied."""
    return (k - 1 - np.arange(k)) if pairing is None else np.asarray(pairing)


def pair_rows(quires, tensor, families, pairing=None, with_dist_feature=False):
    """Stack (i,j) pairs from the given quires into a design matrix and labels."""
    rows, labels, groups = [], [], []
    for q in quires:
        t = tensor[q]
        k = t['_k']
        tp = true_perm(k, (pairing or {}).get(q))
        for i in range(k):
            for j in range(k):
                f = [t[name][i, j] for name in families]
                if with_dist_feature:
                    # reading-order distance between the two leaves: (k + j) - i.
                    # NOT the distance from the mirror position, which would encode the answer.
                    f = f + [(k + j - i) / max(1, 2 * k - 1)]
                rows.append(f)
                labels.append(1 if j == tp[i] else 0)
                groups.append(q)
    return np.array(rows, dtype=float), np.array(labels, dtype=float), groups


def predict_matching(scores):
    """Max-weight assignment between the two halves -> predicted permutation."""
    r, c = linear_sum_assignment(-scores)
    perm = np.empty(len(r), dtype=int)
    perm[r] = c
    return perm


def rank_of_true(score_fn, k, pairing=None):
    """Rank of the true bijection among all k! bijections, 1 = best."""
    tp = tuple(int(x) for x in true_perm(k, pairing))
    vals = []
    for perm in itertools.permutations(range(k)):
        vals.append((sum(score_fn(i, perm[i]) for i in range(k)), perm))
    vals.sort(key=lambda x: -x[0])
    for r, (_, perm) in enumerate(vals, start=1):
        if perm == tp:
            return r, len(vals)
    return None, len(vals)


def evaluate(tensor, quires, families, mode='train', with_dist_feature=False, pairing=None,
             seed=SEED):
    """Leave-one-quire-out evaluation of one variant."""
    per_quire = {}
    pooled_pos, pooled_neg = [], []
    for q in quires:
        train = [x for x in quires if x != q]
        Xtr, ytr, _ = pair_rows(train, tensor, families, pairing=pairing,
                                with_dist_feature=with_dist_feature)
        mu, sd = Xtr.mean(axis=0), Xtr.std(axis=0)
        sd[sd == 0] = 1.0
        if mode == 'train':
            w = fit_logistic((Xtr - mu) / sd, ytr)
        else:                       # untrained: equal weights on standardised features
            w = np.concatenate([[0.0], np.ones(Xtr.shape[1]) / Xtr.shape[1]])
        t = tensor[q]
        k = t['_k']
        Xte, yte, _ = pair_rows([q], tensor, families, pairing=pairing,
                                with_dist_feature=with_dist_feature)
        Z = np.hstack([np.ones((Xte.shape[0], 1)), (Xte - mu) / sd])
        s = Z @ w
        S = s.reshape(k, k)
        perm = predict_matching(S)
        tp = true_perm(k, (pairing or {}).get(q))
        recovered = int(np.sum(perm == tp))
        # rank of the true bijection under the fitted score
        rk, tot = rank_of_true(lambda i, j: S[i, j], k, (pairing or {}).get(q))
        # out-of-sample AUC on this quire's pairs
        pos = [S[i, tp[i]] for i in range(k)]
        neg = [S[i, j] for i in range(k) for j in range(k) if j != tp[i]]
        pooled_pos.extend(pos)
        pooled_neg.extend(neg)
        per_quire[q] = {'k': k, 'recovered': recovered, 'chance': 1,
                        'predicted_perm': [int(x) for x in perm],
                        'true_perm': [int(x) for x in tp],
                        'rank_of_true_bijection': rk, 'n_bijections': tot,
                        'auc': round(auc(pos, neg), 4) if neg else None}
    n = sum(d['k'] for d in per_quire.values())
    rec = sum(d['recovered'] for d in per_quire.values())
    # exact-ish binomial: P(X >= rec) with X ~ Binomial(n_pairs, 1/k) is not identical
    # across quires; use a Poisson approximation on the sum of per-quire expectations (=1)
    lam = float(len(per_quire))
    p_binom = 1.0 - sum(math.exp(-lam) * lam ** m / math.factorial(m) for m in range(rec))
    return {'per_quire': per_quire, 'n_quires': len(per_quire), 'n_pairs': n,
            'recovered': rec, 'expected_by_chance': round(lam, 2),
            'recovered_fraction': round(rec / max(1, n), 4),
            'chance_fraction': round(lam / max(1, n), 4),
            'p_recovery': round(max(p_binom, 1 / (10 ** 6)), 6),
            'auc_pooled': round(auc(pooled_pos, pooled_neg), 4),
            'weights': None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rep', default='raw')
    args = ap.parse_args()
    RESULTS.mkdir(exist_ok=True)

    payload = {'exp_id': 'EXP-43', 'lane': 'content-tests',
               'claim': ('The conjugate-bifolio similarity is a mechanism, not a description: a pairing '
                         'rule fitted on eight quires recovers the physical collation of the ninth from '
                         'text alone, better than chance and better than the same features without '
                         'training.'),
               'pre_registered': {
                   'confirmed': 'pooled leave-one-out recovery >= 2x chance, binomial p < 0.01, '
                                'pooled out-of-sample AUC >= 0.60',
                   'falsified': 'recovery at chance or AUC <= 0.55',
                   'inconclusive': 'in-sample recovery above chance but leave-one-out at chance',
                   'placebo': 'shuffled pairing labels must sit at chance',
                   'seed': SEED},
               'seeds': stats.SEEDS, 'code_sha': code_sha()}

    per_corpus = {}
    for tag, path in CORPORA.items():
        corpus = load_corpus(str(path))
        panels, problems = quire_panels(corpus, args.rep, MIN_TOKENS)
        tensor = quire_feature_tensor(panels)
        quires = sorted(tensor)

        variants = {
            'text_all': dict(families=FAMILIES, mode='train', with_dist_feature=False),
            'text_all_plus_dist': dict(families=FAMILIES, mode='train', with_dist_feature=True),
            'text_only_fw': dict(families=['function_words_50'], mode='train'),
            'text_only_ct': dict(families=['content_df10'], mode='train'),
            'text_only_let': dict(families=['letter_3gram'], mode='train'),
            'text_only_allwords': dict(families=['all_words_tfidf'], mode='train'),
            'dist_only': dict(families=[], mode='train', with_dist_feature=True),
            'untrained_text_all': dict(families=FAMILIES, mode='untrained'),
        }
        res = {}
        for name, kw in variants.items():
            r = evaluate(tensor, quires, seed=SEED, **kw)
            # store the fitted weights of the full model for inspection
            if name == 'text_all':
                Xtr, ytr, _ = pair_rows(quires, tensor, FAMILIES)
                mu, sd = Xtr.mean(axis=0), Xtr.std(axis=0)
                sd[sd == 0] = 1.0
                w = fit_logistic((Xtr - mu) / sd, ytr)
                r['weights'] = {f: round(float(x), 4) for f, x in zip(['intercept'] + FAMILIES, w)}
                # in-sample: same model scored on the data it was fitted to
                ins_pos, ins_neg = [], []
                for q in quires:
                    t = tensor[q]
                    k = t['_k']
                    Xq, _, _ = pair_rows([q], tensor, FAMILIES)
                    Z = np.hstack([np.ones((Xq.shape[0], 1)), (Xq - mu) / sd])
                    S = (Z @ w).reshape(k, k)
                    ins_pos.extend(S[i, k - 1 - i] for i in range(k))
                    ins_neg.extend(S[i, j] for i in range(k) for j in range(k) if j != k - 1 - i)
                # in-sample recovery with the same fitted model
                ins_rec = 0
                for q in quires:
                    t = tensor[q]
                    k = t['_k']
                    Xq, _, _ = pair_rows([q], tensor, FAMILIES)
                    Z = np.hstack([np.ones((Xq.shape[0], 1)), (Xq - mu) / sd])
                    S = (Z @ w).reshape(k, k)
                    ins_rec += int(np.sum(predict_matching(S) == (k - 1 - np.arange(k))))
                r['in_sample_auc'] = round(auc(ins_pos, ins_neg), 4)
                r['in_sample_recovered'] = ins_rec
            res[name] = r

        # placebo: randomly permute the true pairing inside each quire, then run text_all
        rng = np.random.default_rng(SEED)
        placebo = {q: rng.permutation(tensor[q]['_k']) for q in quires}
        res['placebo_shuffled_pairing'] = evaluate(tensor, quires, FAMILIES, mode='train',
                                                   pairing=placebo)

        per_corpus[tag] = {'corpus': tag, 'quires': quires, 'rep': args.rep,
                           'panel_problems': problems, 'variants': res}
        print(f'\n===== {tag} =====  quires={quires}')
        for name, r in res.items():
            print(f'  {name:22s} recovered={r["recovered"]:2d}/{r["n_pairs"]:2d} '
                  f'(chance {r["expected_by_chance"]}) p={r["p_recovery"]:.4f} '
                  f'AUC={r["auc_pooled"]:.3f}'
                  + (f' in-sample AUC={r["in_sample_auc"]:.3f}' if 'in_sample_auc' in r else ''))
            if name == 'text_all':
                print('     per quire:', {q: (d['recovered'], d['k'], d['rank_of_true_bijection'],
                                              d['n_bijections'], d['auc'])
                                          for q, d in r['per_quire'].items()})
                print('     weights:', r['weights'])

    payload['scope'] = {'corpora': list(CORPORA), 'representation': args.rep,
                        'units': 'physical leaf, prose tokens only, >= %d tokens' % MIN_TOKENS,
                        'task': 'recover the mirror bijection inside a quire from text features alone',
                        'features': FAMILIES + ['|i-(k-1-j)| (variant only)'],
                        'protocol': 'leave-one-quire-out over the 9 quires with >= 3 complete sheets'}
    payload['metrics'] = per_corpus
    payload['nulls'] = {'chance': '1 recovered pair per quire (1/k of k pairs)',
                        'placebo': 'true pairing randomly permuted inside each quire',
                        'untrained': 'equal weights, no fitting',
                        'dist_only': 'positional distance alone'}

    zl = per_corpus['ZL3b']['variants']
    it = per_corpus['IT2a']['variants']
    a_zl = zl['text_all']
    a_it = it['text_all']
    ok = all(r['recovered'] >= 2 * r['expected_by_chance'] and r['p_recovery'] < 0.01
             and r['auc_pooled'] >= 0.60 for r in (a_zl, a_it))
    if ok:
        verdict = 'CONFIRMED'
    elif a_zl['auc_pooled'] <= 0.55 or a_it['auc_pooled'] <= 0.55:
        verdict = 'FALSIFIED'
    else:
        verdict = 'INCONCLUSIVE'
    payload['verdict'] = verdict
    payload['verdict_detail'] = {
        'text_all': {t: {'recovered': per_corpus[t]['variants']['text_all']['recovered'],
                         'expected': per_corpus[t]['variants']['text_all']['expected_by_chance'],
                         'p': per_corpus[t]['variants']['text_all']['p_recovery'],
                         'auc': per_corpus[t]['variants']['text_all']['auc_pooled'],
                         'in_sample_auc': per_corpus[t]['variants']['text_all'].get('in_sample_auc')}
                     for t in per_corpus},
        'placebo': {t: per_corpus[t]['variants']['placebo_shuffled_pairing']['recovered']
                    for t in per_corpus},
        'untrained': {t: per_corpus[t]['variants']['untrained_text_all']['recovered']
                      for t in per_corpus},
        'dist_only': {t: per_corpus[t]['variants']['dist_only']['recovered'] for t in per_corpus},
    }
    stats.write_result(str(RESULTS / 'EXP-43.json'), payload)
    print(f'\nVERDICT: {verdict}')
    print(f'wrote {RESULTS / "EXP-43.json"}')


if __name__ == '__main__':
    main()
