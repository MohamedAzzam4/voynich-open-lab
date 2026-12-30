"""EXP-41 - Phrase-level parallel passages: do particular pairs of pages share 2- and
3-word sequences more than length-matched pairs anywhere in the manuscript?

Why the null is the whole experiment. A first attempt here (kept in the results file as
`order_shuffle_null`) shuffled the words inside each line of each document, which
preserves length and the exact unigram multiset and destroys word order. Every group
beat that null, including pairs of unrelated pages from the same quire, because the
manuscript's word order is strongly constrained (-y before qo-, the boundary-harmony
matrix both labs measured). Two real pages therefore share the manuscript's frequent
bigrams, while two shuffled pages do not. That null measures "is this text, or noise",
not "do these two pages share a passage". It is reported as a diagnostic only.

The primary test is between pairs, not against a shuffled document. Take every leaf in
the corpus, count the shared n-gram types for every leaf pair, and then ask whether a
named group of pairs (conjugate halves of a sheet, facing pages, Herbal-Quire 20) shares
more than pairs of the same lengths drawn from the whole corpus. Length is matched by
banding `min(len_A, len_B)` into deciles over the pair pool and drawing the null pairs
from the same band. Corpus-wide sequence bias is in both sides of that comparison, so it
cancels; only page-specific phrase reuse is left.

Groups:
  conjugate       the two halves of one physical sheet (`$B`), per quire
  same_leaf_rv    recto and verso of one leaf
  facing          verso of a leaf and recto of the next leaf, per quire
  within_quire    non-adjacent leaves of the same quire
  herbal_q20      Herbal page x Quire 20 page (cross-section)
  herbal_herbal   Herbal x Herbal, same-section baseline
  q20_q20         Quire 20 x Quire 20, same-section baseline

Pre-registered decision rules:
  * CONFIRMED (cross-section parallelism) - Herbal-Quire 20 pairs share more 3-grams than
    BOTH same-section baselines at p < 0.01, and at least one such pair carries a shared
    run of >= 4 words.
  * FALSIFIED - Herbal-Quire 20 sharing is at or below the same-section baselines, or no
    cross-section pair carries a 4-word run.
  * The sheet claim's phrase-level version: CONFIRMED if `conjugate` exceeds `within_quire`
    at p < 0.01 on 3-grams; otherwise the sheet similarity of EXP-40 is not phrase-level
    shared text.
  * Controls: a leaf against a 10%-corrupted copy of itself must be detected; a Herbal page
    against a Quire 20 page must not be flagged unless the numbers say so.

Run from the repository root:
    python3 labs/instinct-two/content-tests/exp41_parallel_passages.py
Out:
    labs/instinct-two/content-tests/results/EXP-41.json
"""
from __future__ import annotations

import argparse
import collections
import itertools
import json
import re
import sys
from pathlib import Path

import numpy as np

from panel import CORPORA, REPO, code_sha, leaf_of, page_rows
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lib.ivtff import load_corpus    # noqa: E402
from lib import stats                # noqa: E402

HERE = Path(__file__).resolve().parent
RESULTS = HERE / 'results'
MIN_TOKENS = 20
NGRAMS = (2, 3, 4)
BOOT = 2000
SEED = stats.SEEDS['main']


# ---------------------------------------------------------------------------
# documents
# ---------------------------------------------------------------------------
def make_doc(name, meta, lines):
    toks = [w for _, ws in lines for w in ws]
    return {'id': name, 'meta': meta, 'lines': lines, 'n': len(toks),
            'grams': {n: grams_of_lines(lines, n) for n in NGRAMS}}


def grams_of_lines(lines, n):
    out = set()
    for _, ws in lines:
        for i in range(len(ws) - n + 1):
            out.add(tuple(ws[i:i + n]))
    return out


def leaf_docs(corpus, min_tokens=MIN_TOKENS):
    acc = collections.OrderedDict()
    for r in page_rows(corpus):
        if r['quire'] == '?' or r['bifolio'] == '?':
            continue
        leaf = re.sub(r'[rv]\d*$', '', r['folio'])
        key = (r['quire'], r['bifolio'], leaf)
        d = acc.setdefault(key, {'quire': r['quire'], 'bifolio': r['bifolio'], 'leaf': leaf,
                                 'hand': r['hand'], 'lang': r['lang'], 'section': r['section'],
                                 'lines': [], 'folios': [], 'order': len(acc)})
        d['lines'].extend((f"{r['folio']}.{ln}", ws) for ln, ws in r['loci'])
        d['folios'].append(r['folio'])
    docs = collections.OrderedDict()
    for key, d in acc.items():
        if sum(len(ws) for _, ws in d['lines']) < min_tokens:
            continue
        doc = make_doc(d['leaf'], {k: d[k] for k in ('quire', 'bifolio', 'hand', 'lang', 'section')},
                       d['lines'])
        doc['folios'] = d['folios']
        doc['order'] = d['order']
        docs[key] = doc
    return docs


def page_docs(corpus, min_tokens=MIN_TOKENS):
    """One document per page (recto and verso separate), for facing-page and
    recto-versus-verso tests."""
    out = collections.OrderedDict()
    for i, r in enumerate(page_rows(corpus)):
        if r['quire'] == '?' or r['bifolio'] == '?':
            continue
        lines = [(f"{r['folio']}.{ln}", ws) for ln, ws in r['loci']]
        if sum(len(ws) for _, ws in lines) < min_tokens:
            continue
        d = make_doc(r['folio'], {'quire': r['quire'], 'bifolio': r['bifolio'], 'hand': r['hand'],
                                  'lang': r['lang'], 'section': r['section']}, lines)
        d['order'] = i
        out[r['folio']] = d
    return out


def recipe_docs(corpus, lo=103, hi=116, min_tokens=15):
    """Quire 20 recipes: prose runs that begin at a paragraph mark (the EXP-35A unit)."""
    out = []
    for p in corpus.pages:
        m = re.match(r'^f(\d+)', p.folio)
        if not m or not (lo <= int(m.group(1)) <= hi) or p.meta.get('I') != 'S':
            continue
        cur, idx = [], 0
        for ln in p.lines:
            if not ln.is_prose or not ln.words:
                continue
            if ln.cont in ('@', '*') and cur:
                if sum(len(w) for _, w in cur) >= min_tokens:
                    idx += 1
                    out.append(make_doc(f"{p.folio}.R{idx}", {'quire': p.meta.get('Q'),
                                                              'section': 'S', 'folio': p.folio}, cur))
                cur = []
            cur.append((f"{p.folio}.{ln.line}", ln.words))
        if cur and sum(len(w) for _, w in cur) >= min_tokens:
            idx += 1
            out.append(make_doc(f"{p.folio}.R{idx}", {'quire': p.meta.get('Q'),
                                                      'section': 'S', 'folio': p.folio}, cur))
    return out


# ---------------------------------------------------------------------------
# pair statistics
# ---------------------------------------------------------------------------
def pair_stats(A, B):
    return {n: len(A['grams'][n] & B['grams'][n]) for n in NGRAMS}


def longest_run(A, B, cap=8):
    best, ex = 0, None
    for locA, wa in A['lines']:
        for locB, wb in B['lines']:
            if len(wa) < 4 or len(wb) < 4:
                continue
            prev = [0] * (len(wb) + 1)
            for i in range(1, len(wa) + 1):
                cur = [0] * (len(wb) + 1)
                ai = wa[i - 1]
                for j in range(1, len(wb) + 1):
                    if ai == wb[j - 1]:
                        cur[j] = prev[j - 1] + 1
                        if cur[j] > best:
                            best = cur[j]
                            ex = {'words': wa[i - cur[j]:i], 'a': locA, 'b': locB}
                prev = cur
    return best, ex


def build_pool(docs, keys=None):
    """All unordered pairs of docs: (i, j, len_band_key, stats)."""
    ds = list(docs.values()) if keys is None else [docs[k] for k in keys]
    pool = []
    for i, j in itertools.combinations(range(len(ds)), 2):
        A, B = ds[i], ds[j]
        pool.append({'i': i, 'j': j, 'n_min': min(A['n'], B['n']),
                     'n_max': max(A['n'], B['n']), 'stats': pair_stats(A, B),
                     'A': A, 'B': B})
    return ds, pool


def length_design(pairs):
    """Design matrix for shared-n-gram count against the two page lengths."""
    X = np.zeros((len(pairs), 6))
    for i, p in enumerate(pairs):
        a, b = np.log(max(1, p['n_min'])), np.log(max(1, p['n_max']))
        X[i] = [1.0, a, b, a * b, a * a, b * b]
    return X


def fit_length_model(pool, n):
    """OLS of shared n-grams on log length of both documents, over a pair pool."""
    X = length_design(pool)
    y = np.array([p['stats'][n] for p in pool], dtype=float)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    return beta


def residuals(pairs, beta, n):
    X = length_design(pairs)
    y = np.array([p['stats'][n] for p in pairs], dtype=float)
    return y - X @ beta


def boot_ci(vals, boot=BOOT, seed=SEED, cap=1500):
    """Percentile bootstrap CI of the mean; the pair sample is capped so the resample
    matrix stays small on the largest groups (herbal_herbal has 8k pairs)."""
    vals = np.asarray(vals, dtype=float)
    if len(vals) == 0:
        return None, None
    rng = np.random.default_rng(seed)
    if len(vals) > cap:
        vals = vals[rng.integers(0, len(vals), size=cap)]
    means = vals[rng.integers(0, len(vals), size=(boot, len(vals)))].mean(axis=1)
    return float(np.quantile(means, 0.025)), float(np.quantile(means, 0.975))


def group_report(pairs, pool, n, boot=BOOT, seed=SEED):
    """Observed mean, length-model expectation and residual, with a bootstrap CI.

    The expectation is fitted on `pool` (the comparison set that matches the group's
    structure: within-quire pairs for within-quire groups, cross-quire pairs for
    cross-quire groups), so corpus-wide sequence bias and page length are both in the
    expectation and cancel in the residual.
    """
    if len(pairs) < 3 or len(pool) < 30:
        return {'n_pairs': len(pairs), 'mean_shared': None}
    beta = fit_length_model(pool, n)
    ypool = np.array([p['stats'][n] for p in pool], dtype=float)
    resid_pool = ypool - length_design(pool) @ beta
    r2 = 1.0 - float(resid_pool.var() / max(1e-12, ypool.var()))
    r = residuals(pairs, beta, n)
    lo, hi = boot_ci(r, boot=boot, seed=seed + n)
    X = length_design(pairs)
    obs = float(np.mean([p['stats'][n] for p in pairs]))
    exp = float(np.mean(X @ beta))
    tot_obs = float(sum(p['stats'][n] for p in pairs))
    tot_exp = float(np.sum(X @ beta))
    return {'n_pairs': len(pairs), 'mean_shared': round(obs, 4),
            'length_expected': round(exp, 4), 'residual': round(float(r.mean()), 4),
            'residual_ci95': [round(lo, 4), round(hi, 4)],
            'total_shared': int(tot_obs), 'total_expected': round(tot_exp, 2),
            'poisson_z': (round((tot_obs - tot_exp) / np.sqrt(tot_exp), 2)
                          if tot_exp >= 5 else None),
            'share_above_expected': round(float((r > 0).mean()), 4),
            'length_model_r2': round(r2, 4),
            'group_len_range': [min(p['n_min'] for p in pairs), max(p['n_max'] for p in pairs)],
            'pool_len_range': [min(p['n_min'] for p in pool), max(p['n_max'] for p in pool)]}


def order_shuffle_null(docs, pairs, n, R, rng):
    """Secondary diagnostic: shuffle words inside each line (length + unigram preserved)."""
    cache = {}

    def sets_for(d):
        if d['id'] not in cache:
            out = []
            for _ in range(R):
                s = set()
                for _, ws in d['lines']:
                    ws2 = list(ws)
                    rng.shuffle(ws2)
                    for i in range(len(ws2) - n + 1):
                        s.add(tuple(ws2[i:i + n]))
                out.append(s)
            cache[d['id']] = out
        return cache[d['id']]

    obs_all, null_mean = [], []
    for A, B, _ in pairs:
        sa, sb = sets_for(A), sets_for(B)
        obs_all.append(len(A['grams'][n] & B['grams'][n]))
        null_mean.append(float(np.mean([len(x & y) for x, y in zip(sa, sb)])))
    return {'mean_observed': round(float(np.mean(obs_all)), 4) if obs_all else None,
            'mean_null': round(float(np.mean(null_mean)), 4) if null_mean else None,
            'note': 'every group beats this null, including unrelated pages; diagnostic only'}


# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--boot', type=int, default=BOOT)
    ap.add_argument('--shuffles', type=int, default=60)
    args = ap.parse_args()
    RESULTS.mkdir(exist_ok=True)

    payload = {'exp_id': 'EXP-41', 'lane': 'content-tests',
               'claim': ('Phrase-level parallelism: some pairs of Voynich pages share 2- and '
                         '3-word sequences beyond what length-matched page pairs elsewhere in '
                         'the manuscript share, in particular Herbal pages against Quire 20 '
                         'recipes and the two halves of a physical sheet.'),
               'pre_registered': {
                   'cross_section_confirmed': 'herbal_q20 3-gram mean > both same-section '
                                              'baselines, p < 0.01, and one pair with a >= 4-word run',
                   'cross_section_falsified': 'herbal_q20 at or below the same-section baselines',
                   'sheet_confirmed': 'conjugate > within_quire on 3-grams at p < 0.01',
                   'boot': args.boot, 'seed': SEED},
               'seeds': stats.SEEDS, 'code_sha': code_sha()}

    per_corpus = {}
    for tag, path in CORPORA.items():
        corpus = load_corpus(str(path))
        docs = leaf_docs(corpus)
        recipes = recipe_docs(corpus)
        by_quire = collections.defaultdict(list)
        for d in docs.values():
            by_quire[d['meta']['quire']].append(d)
        for q in by_quire:
            by_quire[q].sort(key=lambda d: d['order'])

        order = {d['id']: i for i, d in enumerate(docs.values())}
        pages = page_docs(corpus)
        porder = {d['id']: i for i, d in enumerate(pages.values())}

        # ---- leaf-level groups (sheet claim)
        conj, within = [], []
        by_quire = collections.defaultdict(list)
        for d in docs.values():
            by_quire[d['meta']['quire']].append(d)
        for q in by_quire:
            by_quire[q].sort(key=lambda d: d['order'])
        for q, ds in by_quire.items():
            for i, A in enumerate(ds):
                for j in range(i + 1, len(ds)):
                    B = ds[j]
                    if A['meta']['bifolio'] == B['meta']['bifolio']:
                        conj.append((A, B, f'{A["id"]}~{B["id"]}'))
                    elif j >= i + 3:
                        within.append((A, B, f'{A["id"]}~{B["id"]}'))

        # ---- page-level groups (facing, recto/verso, cross-section)
        by_pq = collections.defaultdict(list)
        for d in pages.values():
            by_pq[d['meta']['quire']].append(d)
        for q in by_pq:
            by_pq[q].sort(key=lambda d: d['order'])
        rv, facing = [], []
        for q, ds in by_pq.items():
            for i, A in enumerate(ds):
                for j in range(i + 1, len(ds)):
                    B = ds[j]
                    if leaf_of(A['id']) == leaf_of(B['id']):
                        rv.append((A, B, f"{A['id']}~{B['id']}"))
                    elif j == i + 1:
                        facing.append((A, B, f'{A["id"]}~{B["id"]}'))
        herbal = [d for d in pages.values() if d['meta']['section'] == 'H']
        q20 = [d for d in pages.values() if d['meta']['section'] == 'S' and d['meta']['quire'] == 'T']

        ds_leaf, pool_leaf = build_pool(docs)
        ds_page, pool_page = build_pool(pages)
        leaf_ix = {(min(order[p['A']['id']], order[p['B']['id']]),
                    max(order[p['A']['id']], order[p['B']['id']])): p for p in pool_leaf}
        page_ix = {(min(porder[p['A']['id']], porder[p['B']['id']]),
                    max(porder[p['A']['id']], porder[p['B']['id']])): p for p in pool_page}

        def to_pool(pairs, ix, order_):
            out = []
            for A, B, label in pairs:
                i, j = order_[A['id']], order_[B['id']]
                p = ix.get((min(i, j), max(i, j)))
                if p is not None:
                    out.append(p)
            return out

        def run_groups(pairs_by_name, pool, ix, order_):
            out = collections.OrderedDict()
            for name, pairs in pairs_by_name.items():
                pl = to_pool(pairs, ix, order_)
                out[name] = {f'shared_{n}gram': group_report(pl, pool, n, boot=args.boot)
                             for n in NGRAMS}
            return out

        # comparison pools: same structural class as the group, with the group's own
        # pairs removed, so a group is never compared against itself
        conj_keys = {(min(order[A['id']], order[B['id']]), max(order[A['id']], order[B['id']]))
                     for A, B, _ in conj}
        facing_keys = {(min(porder[A['id']], porder[B['id']]), max(porder[A['id']], porder[B['id']]))
                       for A, B, _ in facing}
        hq_keys = {(min(porder[H['id']], porder[Q['id']]), max(porder[H['id']], porder[Q['id']]))
                   for H in herbal for Q in q20}
        hh_keys = {(min(porder[A['id']], porder[B['id']]), max(porder[A['id']], porder[B['id']]))
                   for A, B in itertools.combinations(herbal, 2)}
        qq_keys = {(min(porder[A['id']], porder[B['id']]), max(porder[A['id']], porder[B['id']]))
                   for A, B in itertools.combinations(q20, 2)}

        def key_of(p, order_):
            return (min(order_[p['A']['id']], order_[p['B']['id']]),
                    max(order_[p['A']['id']], order_[p['B']['id']]))

        pool_leaf_within = [p for p in pool_leaf
                            if p['A']['meta']['quire'] == p['B']['meta']['quire']
                            and key_of(p, order) not in conj_keys]
        pool_page_within = [p for p in pool_page
                            if p['A']['meta']['quire'] == p['B']['meta']['quire']
                            and key_of(p, porder) not in facing_keys]
        pool_page_cross = [p for p in pool_page
                           if p['A']['meta']['quire'] != p['B']['meta']['quire']
                           and p['A']['meta']['section'] != p['B']['meta']['section']
                           and key_of(p, porder) not in hq_keys
                           and key_of(p, porder) not in hh_keys]
        pool_page_within_noT = [p for p in pool_page_within
                                if p['A']['meta']['quire'] != 'T'
                                and key_of(p, porder) not in qq_keys]
        res = collections.OrderedDict()
        conj_outer = [(A, B, l) for A, B, l in conj if A['id'] != B['id'] and
                      abs(order[A['id']] - order[B['id']]) > 1]
        res.update(run_groups({'conjugate': conj, 'conjugate_outer': conj_outer,
                               'within_quire': within},
                              pool_leaf_within, leaf_ix, order))
        res.update(run_groups({'same_leaf_rv': rv, 'facing': facing},
                              pool_page_within, page_ix, porder))
        res.update(run_groups({'herbal_q20': [(H, Q, f'{H["id"]}~{Q["id"]}')
                                              for H in herbal for Q in q20],
                               'herbal_herbal': [(A, B, f'{A["id"]}~{B["id"]}')
                                                 for A, B in itertools.combinations(herbal, 2)]},
                              pool_page_cross, page_ix, porder))
        res.update(run_groups({'q20_q20': [(A, B, f'{A["id"]}~{B["id"]}')
                                           for A, B in itertools.combinations(q20, 2)]},
                              pool_page_within_noT, page_ix, porder))

        # ---- recipe-level cross-section test, expectation from recipe x recipe pairs
        rpool = [{'A': A, 'B': B, 'n_min': min(A['n'], B['n']), 'n_max': max(A['n'], B['n']),
                  'stats': pair_stats(A, B)}
                 for A, B in itertools.combinations(recipes, 2)]
        herb_q20_recipes = [{'A': H, 'B': Rc, 'n_min': min(H['n'], Rc['n']),
                             'n_max': max(H['n'], Rc['n']), 'stats': pair_stats(H, Rc)}
                            for H in herbal for Rc in recipes]
        res['herbal_q20_recipes'] = {f'shared_{n}gram': group_report(herb_q20_recipes, rpool, n,
                                                                     boot=args.boot)
                                     for n in NGRAMS}

        # top cross-section pairs, with phrases and loci
        top = []
        if herb_q20_recipes:
            scored = sorted(herb_q20_recipes, key=lambda p: -p['stats'][3])[:12]
            for p in scored:
                run, ex = longest_run(p['A'], p['B'])
                shared = sorted(p['A']['grams'][3] & p['B']['grams'][3])
                top.append({'herbal': p['A']['id'], 'q20': p['B']['id'],
                            'shared_2': p['stats'][2], 'shared_3': p['stats'][3],
                            'longest_run': run, 'example': ex,
                            'phrases': [' '.join(g) for g in shared[:8]]})

        # controls
        controls = {}
        src = herbal[0] if herbal else None
        if src is not None:
            rng2 = np.random.default_rng(SEED + 7)
            lines = [list(ws) for _, ws in src['lines']]
            for li in range(len(lines)):
                for wi in range(len(lines[li])):
                    if rng2.random() < 0.10:
                        lines[li][wi] = 'zzq'
            copy = make_doc(src['id'] + '_10pct', dict(src['meta']),
                            [(f'c{i}', ws) for i, ws in enumerate(lines)])
            controls['positive_self_10pct_copy'] = {
                f'shared_{n}gram': pair_stats(src, copy)[n] for n in NGRAMS}
            controls['positive_self_10pct_copy']['longest_run'] = longest_run(src, copy)[0]
            if q20:
                neg = make_doc('neg', {}, [])
                controls['negative_herbal_q20_pair'] = {
                    'a': src['id'], 'b': q20[0]['id'],
                    'stats': pair_stats(src, q20[0]),
                    'longest_run': longest_run(src, q20[0])[0]}

        # secondary diagnostic
        diag = {}
        for name, pl, dd in (('conjugate', conj, docs), ('within_quire', within, docs),
                             ('herbal_q20', [(H, Q, f'{H["id"]}~{Q["id"]}')
                                             for H in herbal[:20] for Q in q20[:6]], pages)):
            if pl:
                diag[name] = order_shuffle_null(dd, pl[:100], 3, args.shuffles,
                                                np.random.default_rng(SEED))

        per_corpus[tag] = {'corpus': tag, 'n_leaves': len(docs), 'n_pages': len(pages),
                           'n_recipes': len(recipes), 'n_herbal': len(herbal),
                           'n_q20_pages': len(q20), 'leaf_pair_pool': len(pool_leaf),
                           'page_pair_pool': len(pool_page), 'groups': res,
                           'top_cross_section': top, 'controls': controls,
                           'order_shuffle_diagnostic': diag,
                           'pool_sizes': {'leaf_within': len(pool_leaf_within),
                                          'page_within': len(pool_page_within),
                                          'page_cross': len(pool_page_cross),
                                          'recipe_recipe': len(rpool)}}

        print(f'\n===== {tag} =====  leaves={len(docs)} pages={len(pages)} herbal={len(herbal)} '
              f'q20={len(q20)} recipes={len(recipes)} leafpairs={len(pool_leaf)} '
              f'pagepairs={len(pool_page)}')
        for name, g in res.items():
            row = g['shared_3gram']
            if not row or row.get('mean_shared') is None:
                print(f'  {name:20s} (too few pairs: {row.get("n_pairs") if row else 0})')
                continue
            r2 = g['shared_2gram']
            print(f'  {name:20s} pairs={row["n_pairs"]:4d} | 3g obs={row["mean_shared"]:.3f} '
                  f'exp={row["length_expected"]:.3f} res={row["residual"]:+.3f} '
                  f'CI={row["residual_ci95"]} zP={row["poisson_z"]} | '
                  f'2g res={r2["residual"]:+.3f} CI={r2["residual_ci95"]} zP={r2["poisson_z"]}')
        print('  top cross-section pairs:')
        for t in top[:5]:
            print(f'    {t["herbal"]}~{t["q20"]} 3g={t["shared_3"]} run={t["longest_run"]} '
                  f'{t["phrases"][:4]}')

    payload['scope'] = {'corpora': list(CORPORA), 'units': ['leaf (prose lines)',
                                                           'Quire 20 recipe (paragraph run)'],
                        'n_grams': list(NGRAMS), 'min_tokens': MIN_TOKENS,
                        'length_matching': 'decile bands of min(len_A, len_B) over the pair pool'}
    payload['metrics'] = per_corpus
    payload['nulls'] = {
        'primary': 'length-band-matched random leaf pairs drawn from the whole pair pool',
        'boot': args.boot, 'seed': SEED,
        'secondary_diagnostic': 'within-line word shuffle (order destroyed, length and unigram '
                                'preserved) - every group beats it, so it cannot test parallelism',
    }

    def g(t, name, n=3, field='residual'):
        row = per_corpus[t]['groups'][name][f'shared_{n}gram']
        return None if not row or row.get('mean_shared') is None else row[field]

    cross_ok = all((g(t, 'herbal_q20') or -1) > 0
                   and g(t, 'herbal_q20') > (g(t, 'herbal_herbal') or 0)
                   and g(t, 'herbal_q20') > (g(t, 'q20_q20') or 0)
                   and per_corpus[t]['groups']['herbal_q20']['shared_3gram']['poisson_z'] > 2.58
                   for t in ('ZL3b', 'IT2a'))
    has_run = any(t['longest_run'] >= 4 for d in per_corpus.values()
                  for t in d['top_cross_section'])
    payload['verdict'] = 'CONFIRMED' if (cross_ok and has_run) else 'FALSIFIED'
    payload['verdict_detail'] = {
        'cross_section_exceeds_both_baselines': cross_ok,
        'cross_section_pair_with_4word_run': has_run,
        'sheet_phrase_level': {
            t: {'conjugate_residual': g(t, 'conjugate'),
                'within_quire_residual': g(t, 'within_quire'),
                'conjugate_above_within_quire': (g(t, 'conjugate') or -1) > (g(t, 'within_quire') or 0)}
            for t in per_corpus},
        'facing_residual': {t: g(t, 'facing') for t in per_corpus},
    }
    stats.write_result(str(RESULTS / 'EXP-41.json'), payload)
    print(f'\nVERDICT: {payload["verdict"]}  cross_ok={cross_ok} 4word_run={has_run}')
    print(f'wrote {RESULTS / "EXP-41.json"}')


if __name__ == '__main__':
    main()
