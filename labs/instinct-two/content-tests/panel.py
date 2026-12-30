"""Leaf / sheet panel over `lib.ivtff`, plus the similarity and regression primitives
the three content experiments share.

Everything here is built on the shared parser (rule 1 of the skeleton README: parse
once, through `lib.ivtff`). Nothing in this module re-reads the IVTFF files.

Conventions this lane pins on top of the shared ParseSpec:
  * representation `raw`  = the shared parse as-is, 1-letter tokens dropped
                            (the antigravity lab's `Raw_EVA`).
  * representation `core` = `q e y i` removed, keep words of >= 2 glyphs
                            (the antigravity lab's `Stripped_qeyi_Core`).
    Both are reported because the published EXP-38 headline uses `core`.
  * leaf = the page name without its recto/verso suffix (f88v1 -> f88), the
    antigravity lab's convention, so a foldout leaf counts once.
  * a leaf enters a quire panel only if it belongs to a `$B` bifolio that has both
    halves with >= `min_tokens` prose tokens. Panels keep reading order (file order),
    and the script asserts the nesting invariant: with 2k leaves, sheet i is
    (i, 2k-1-i). A quire that breaks it is reported, never silently tested.
"""
from __future__ import annotations

import collections
import itertools
import math
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))          # labs/instinct-two

from lib.ivtff import load_corpus            # noqa: E402

DATA = REPO / 'data'
CORPORA = {'ZL3b': DATA / 'ZL3b-n.txt', 'IT2a': DATA / 'IT2a-n.txt'}


# ---------------------------------------------------------------------------
# representations
# ---------------------------------------------------------------------------
def rep_raw(w: str) -> str:
    return w if len(w) >= 2 else ''


def rep_core(w: str) -> str:
    s = re.sub(r'[qeyi]', '', w)
    return s if len(s) >= 2 else ''


REPS = {'raw': rep_raw, 'core': rep_core}


# ---------------------------------------------------------------------------
# pages -> leaves -> panels
# ---------------------------------------------------------------------------
def page_rows(corpus):
    """One row per page: folio, physical metadata, prose words."""
    rows = []
    for p in corpus.pages:
        m = p.meta
        rows.append({
            'folio': p.folio,
            'quire': m.get('Q', '?'),
            'qpage': m.get('P', '?'),
            'bifolio': m.get('B', '?'),
            'hand': m.get('H', '?'),
            'lang': m.get('L', '?'),
            'section': m.get('I', '?'),
            'words': [w for ln in p.lines if ln.is_prose for w in ln.words],
            'loci': [(ln.line, ln.words) for ln in p.lines if ln.is_prose and ln.words],
        })
    return rows


def leaf_of(folio: str) -> str:
    return re.sub(r'[rv]\d*$', '', folio)


def side_of(folio: str) -> str:
    m = re.search(r'([rv])\d*$', folio)
    return m.group(1) if m else '?'


def build_leaves(rows, rep='raw', min_tokens=20):
    """Group prose tokens by physical leaf (quire, bifolio, folio), keeping file order."""
    fn = REPS[rep]
    leaves = collections.OrderedDict()
    for r in rows:
        if r['quire'] == '?' or r['bifolio'] == '?':
            continue
        toks = [t for w in r['words'] if (t := fn(w))]
        if not toks:
            continue
        key = (r['quire'], r['bifolio'], leaf_of(r['folio']))
        if key not in leaves:
            leaves[key] = {'quire': r['quire'], 'bifolio': r['bifolio'], 'leaf': leaf_of(r['folio']),
                           'hand': r['hand'], 'lang': r['lang'], 'section': r['section'],
                           'tokens': [], 'pages': [], 'side': side_of(r['folio'])}
        leaves[key]['tokens'].extend(toks)
        leaves[key]['pages'].append(r['folio'])
    for d in leaves.values():
        d['n'] = len(d['tokens'])
    by_quire = collections.OrderedDict()
    for d in leaves.values():
        by_quire.setdefault(d['quire'], []).append(d)
    return leaves, by_quire


def complete_sheets(by_quire, min_tokens=20):
    out = collections.OrderedDict()
    for q, ls in by_quire.items():
        groups = collections.defaultdict(list)
        for d in ls:
            if d['n'] >= min_tokens:
                groups[d['bifolio']].append(d)
        pairs = [tuple(v) for _, v in sorted(groups.items()) if len(v) == 2]
        if pairs:
            out[q] = pairs
    return out


def quire_panels(corpus, rep='raw', min_tokens=20, min_sheets=3):
    """Per quire: leaves in reading order (complete sheets only) and sheet index pairs."""
    rows = page_rows(corpus)
    _, by_quire = build_leaves(rows, rep, min_tokens)
    sheets = complete_sheets(by_quire, min_tokens)
    panels, problems = collections.OrderedDict(), []
    for q, pairs in sheets.items():
        if len(pairs) < min_sheets:
            continue
        in_sheet = {id(d) for p in pairs for d in p}
        order = [d for d in by_quire[q] if d['n'] >= min_tokens and id(d) in in_sheet]
        k = len(pairs)
        if len(order) != 2 * k:
            problems.append({'quire': q, 'n_leaves': len(order), 'k_sheets': k,
                             'why': 'leaf count does not match 2k'})
            continue
        pos = {id(d): i for i, d in enumerate(order)}
        ok = all({pos[id(a)], pos[id(b)]} == {i, 2 * k - 1 - i} for i, (a, b) in enumerate(pairs))
        if not ok:
            problems.append({'quire': q, 'why': 'nesting invariant broken'})
        panels[q] = {
            'quire': q, 'k': k, 'leaves': order,
            'pairs': [(i, 2 * k - 1 - i) for i in range(k)],
            'mirror_ok': ok,
            'hands': sorted({d['hand'] for d in order}),
            'langs': sorted({d['lang'] for d in order}),
            'sections': sorted({d['section'] for d in order}),
            'pure': len({d['hand'] for d in order}) == 1 and len({d['lang'] for d in order}) == 1,
        }
    return panels, problems


def docs(leaves, rep='raw'):
    fn = REPS[rep]
    return [[t for w in d['tokens'] if (t := fn(w))] for d in leaves]


def within_pairs(panel):
    n = 2 * panel['k']
    return [(i, j, j - i) for i in range(n) for j in range(i + 1, n)]


# ---------------------------------------------------------------------------
# similarity primitives
# ---------------------------------------------------------------------------
def tfidf(docs_, min_df=2, max_df_frac=0.90):
    N = len(docs_)
    df = collections.Counter()
    for d in docs_:
        for w in set(d):
            df[w] += 1
    vocab = sorted(w for w, c in df.items() if c >= min_df and c <= max_df_frac * N)
    idx = {w: i for i, w in enumerate(vocab)}
    idf = np.array([math.log((N + 1.0) / (df[w] + 1.0)) + 1.0 for w in vocab])
    M = np.zeros((N, len(vocab)))
    for r, d in enumerate(docs_):
        for w, c in collections.Counter(d).items():
            j = idx.get(w)
            if j is not None:
                M[r, j] = (1.0 + math.log(c)) * idf[j]
    return M / (np.linalg.norm(M, axis=1, keepdims=True) + 1e-12), vocab


def binary(docs_, min_df=2, max_df_frac=0.90, vocab=None):
    N = len(docs_)
    if vocab is None:
        df = collections.Counter()
        for d in docs_:
            for w in set(d):
                df[w] += 1
        vocab = sorted(w for w, c in df.items() if min_df <= c <= max_df_frac * N)
    idx = {w: i for i, w in enumerate(vocab)}
    M = np.zeros((N, len(vocab)))
    for r, d in enumerate(docs_):
        for w in set(d):
            j = idx.get(w)
            if j is not None:
                M[r, j] = 1.0
    return M, vocab


def cos_sim(M):
    N = M / (np.linalg.norm(M, axis=1, keepdims=True) + 1e-12)
    return N @ N.T


# ---------------------------------------------------------------------------
# nulls
# ---------------------------------------------------------------------------
def bijection_means(S, k, n_shuf=None, seed=11):
    """Mean cosine over every bijection between the two halves of a 2k leaf set.

    Leaves are laid out in reading order; sheet i pairs position i with 2k-1-i.
    Exact when k! <= 5040, sampled otherwise.
    """
    def val(perm):
        return float(np.mean([S[i, 2 * k - 1 - perm[i]] for i in range(k)]))

    if n_shuf is None and math.factorial(k) <= 5040:
        return np.array([val(p) for p in itertools.permutations(range(k))]), 'exact'
    rng = np.random.default_rng(seed)
    n = n_shuf or 5000
    return np.array([val(rng.permutation(k)) for _ in range(n)]), f'monte-carlo n={n} seed={seed}'


def z_p(obs, null, alternative='greater'):
    mu, sd = float(np.mean(null)), float(np.std(null, ddof=1)) if len(null) > 1 else 0.0
    if alternative == 'greater':
        p = (1 + int(np.sum(null >= obs - 1e-12))) / (len(null) + 1)
    elif alternative == 'less':
        p = (1 + int(np.sum(null <= obs + 1e-12))) / (len(null) + 1)
    else:
        p = (1 + int(np.sum(np.abs(null - mu) >= abs(obs - mu) - 1e-12))) / (len(null) + 1)
    return {'obs': round(obs, 5), 'null_mean': round(mu, 5), 'null_sd': round(sd, 5),
            'Z': round((obs - mu) / max(1e-12, sd), 2), 'p': round(p, 5), 'n_null': len(null)}


def auc(scores_pos, scores_neg):
    from lib.stats import auc as _auc
    return _auc(scores_pos, scores_neg)


# ---------------------------------------------------------------------------
# covariate-adjusted conjugate effect
# ---------------------------------------------------------------------------
def pair_table(panels, sim_by_quire):
    rows = []
    for q, p in panels.items():
        S = sim_by_quire[q]
        conj = {tuple(sorted(pr)) for pr in p['pairs']}
        L = p['leaves']
        for i, j, d in within_pairs(p):
            a, b = L[i], L[j]
            rows.append({
                'quire': q, 'i': i, 'j': j, 'distance': d,
                'conj': 1 if (i, j) in conj else 0,
                'same_hand': int(a['hand'] == b['hand']),
                'same_lang': int(a['lang'] == b['lang']),
                'same_section': int(a['section'] == b['section']),
                'len_diff': abs(math.log(max(1, a['n']) / max(1, b['n']))),
                'cos': float(S[i, j]),
            })
    return rows


def _design(rows, covs, quire_fe=True):
    qs = sorted({r['quire'] for r in rows})
    cols = ['const', 'conj'] + list(covs) + (['q:' + q for q in qs[1:]] if quire_fe else [])
    X = np.zeros((len(rows), len(cols)))
    y = np.array([r['cos'] for r in rows])
    X[:, 0] = 1.0
    X[:, 1] = [r['conj'] for r in rows]
    for c, name in enumerate(covs, start=2):
        X[:, c] = [r[name] for r in rows]
    if quire_fe:
        for c, q in enumerate(qs[1:], start=2 + len(covs)):
            X[:, c] = [1.0 if r['quire'] == q else 0.0 for r in rows]
    return X, y, cols


def adjusted_effect(panels, sim_by_quire, covs=('distance',), n_perm=5000, seed=11):
    """OLS coefficient on `conj` (quire fixed effects), null over random bijections.

    The permutation redraws which pairs are conjugate inside each quire while the
    leaf layout stays fixed, so the distance and side structure of the covariates is
    held constant and only the pairing moves. That is the null the published test
    lacked.
    """
    rows = pair_table(panels, sim_by_quire)
    if not rows:
        return {}
    X, y, cols = _design(rows, covs)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    ci = cols.index('conj')
    obs = float(beta[ci])
    by_quire = collections.defaultdict(list)
    for n, r in enumerate(rows):
        by_quire[r['quire']].append(n)
    rng = np.random.default_rng(seed)
    nulls = np.empty(n_perm)
    for s in range(n_perm):
        lab = np.zeros(len(rows))
        for q, ns in by_quire.items():
            k = panels[q]['k']
            perm = rng.permutation(k)
            want = {(min(i, 2 * k - 1 - perm[i]), max(i, 2 * k - 1 - perm[i])) for i in range(k)}
            for n in ns:
                r = rows[n]
                if (r['i'], r['j']) in want:
                    lab[n] = 1.0
        Xn = X.copy()
        Xn[:, ci] = lab
        nulls[s] = float(np.linalg.lstsq(Xn, y, rcond=None)[0][ci])
    mu, sd = float(np.mean(nulls)), float(np.std(nulls, ddof=1))
    return {'conj_coef': round(obs, 5), 'null_mean': round(mu, 5), 'null_sd': round(sd, 5),
            'Z': round((obs - mu) / max(1e-12, sd), 2),
            'p': round((1 + int(np.sum(nulls >= obs - 1e-12))) / (n_perm + 1), 5),
            'n_pairs': len(rows), 'n_conj': int(sum(r['conj'] for r in rows)),
            'covariates': list(covs) + ['quire FE'], 'n_perm': n_perm, 'seed': seed,
            'coef_table': {c: round(float(b), 5) for c, b in zip(cols, beta)}}


def code_sha():
    import hashlib
    h = hashlib.sha256()
    for f in sorted(HERE.glob('*.py')):
        h.update(f.read_bytes())
    return h.hexdigest()[:16]
