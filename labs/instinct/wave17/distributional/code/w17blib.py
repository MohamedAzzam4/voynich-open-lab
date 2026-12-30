#!/usr/bin/env python3
"""Wave 17 lane B: what the 1.68 bits of form-independent collocation is made of.

Wave 12 lane B measured the last non-form signal in the branch:

    assoc = sum over pairs with O >= 5 of  O * log2(O / E) / sum(O)

in bits per attested token, on adjacent in-line token pairs, with E the
expectation under a frequency-matched shuffle and the shuffle's own value
subtracted.  For form-unrelated pairs on ZL3b it reads **1.68**.

This module takes that number apart.  Nothing here is a decipherment.

WHAT IS ADDED, AND WHY

1.  An exact E.  Wave 12 estimated E from five shuffles, so E is a five-draw
    Monte Carlo estimate of a small expectation and it is **zero** for every
    pair whose expected count is below about 0.2.  A pair with O = 5 and
    E = 0 contributes 5 * log2(5 / 1e-12) = 213 bits to a sum whose denominator
    is 3,010, which is 7 per cent of the whole statistic from one pair.  E is
    computed here analytically from the marginals and the line lengths, and the
    analytic form is checked against a 200-shuffle estimate.

2.  The nested null chain.  Waves 15 and 16 both found their headline was a
    pooling or mixture artefact with a non-zero null, and both fixed it by
    permuting inside the grouping the statistic mixes over.  The grouping here
    is which words share a line, which page, which section.  Four rungs:

      iid      tokens permuted globally, line lengths kept
      section  permuted inside the section
      page     permuted inside the page
      line     permuted inside the line (each line's bag kept)

    Each rung has its own exact E and its own null, so the drop from one rung
    to the next is the share of the statistic that grouping explains.

3.  The pair table.  Which pairs carry the number, in which frequency band, at
    which position in the line, and whether they are the phrase stock wave 13
    measured.

Everything wave 12 measured is imported, not re-implemented: the corpora and the
parse through `w12lib`, the manuscript's pages and sections through `w10lib`,
the form split through `w12lib.form_related`, and the statistic itself is
wave 12's `dist_profile` arithmetic with a different E.

    import w17blib as B
    S = B.prep('voynich')
    B.chain(S)                    # the four rungs
    B.pair_table(S)               # what the number is made of
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LANE = os.path.abspath(os.path.join(HERE, '..'))
LAB = os.path.abspath(os.path.join(LANE, '..', '..'))
_W12 = os.path.join(LAB, 'wave12', 'semantics', 'code')
if _W12 not in sys.path:
    sys.path.insert(0, _W12)
import w12lib as W                     # noqa: E402  corpora, parse, form split
import w10lib as L                     # noqa: E402  the manuscript as pages

DATA = os.path.join(LANE, 'data')
TAB = os.path.join(LANE, 'tables')
MANU = ('voynich', 'it2a')
BANDS = [(1, 1), (2, 2), (3, 5), (6, 10), (11, 20), (21, 50), (51, 10 ** 9)]
BAND_NAMES = ['1', '2', '3-5', '6-10', '11-20', '21-50', '51+']


def band(c):
    for i, (lo, hi) in enumerate(BANDS):
        if lo <= c <= hi:
            return i
    return len(BANDS) - 1


# ---------------------------------------------------------------------------
# corpora, labels, line geometry
# ---------------------------------------------------------------------------

def lines_of(tag):
    return W.corpora([tag])[tag]


def labels(tag, lines):
    """(section, page) for every line, on the branch's own construction.

    The manuscript uses its real sections and its real 82 pages, through
    wave 10 lane B.  A real corpus uses 82 arithmetic page blocks and 5
    contiguous section blocks, which is wave 9's and wave 10's construction and
    the same one `w12lib.rulegen_for` puts a real corpus on.
    """
    if tag in MANU:
        pages = L.manu('ZL' if tag == 'voynich' else 'IT')
        sec, pg = [], []
        for i, p in enumerate(pages):
            for Ln in p['lines']:
                sec.append(p['section'])
                pg.append(i)
        assert len(sec) == len(lines), (tag, len(sec), len(lines))
        return sec, pg
    n_pages, n_sec = 82, 5
    tok = [len(Ln) for Ln in lines]
    tot = sum(tok)
    page_of = [i * n_pages // tot for i in range(tot)]
    pg, prev = [], 0
    for Ln in lines:
        pg.append(page_of[prev] if prev < tot else n_pages - 1)
        prev += len(Ln)
    keys = sorted(set(pg))
    idx = {k: j for j, k in enumerate(keys)}
    sec = [idx[p] * n_sec // len(keys) for p in pg]
    return sec, pg


def reline(tokens, lengths):
    """Rebuild lines with a given length profile, token order untouched."""
    out, k = [], 0
    for m in lengths:
        if k >= len(tokens):
            break
        out.append(tokens[k:k + m])
        k += m
    if k < len(tokens):
        out[-1] = out[-1] + tokens[k:]
    return out


def manu_lengths(tag='voynich'):
    return [len(Ln) for Ln in lines_of(tag)]


def prep(tag, reline_manu=False, cmin=5, base=None):
    """Everything the statistic needs for one corpus, once."""
    lines = lines_of(tag)
    if reline_manu and tag not in MANU:
        lines = reline([w for Ln in lines for w in Ln], manu_lengths())
    types, cnt = W.vocab(lines, cmin)
    ix = {w: i for i, w in enumerate(types)}
    n = len(types)
    if base is not None:
        rel = base['rel']
    else:
        rel = form_mask(types)
    off = ~np.eye(n, dtype=bool)
    sec, pg = labels(tag, lines)
    return dict(tag=tag, lines=lines, types=types, cnt=cnt, ix=ix, n=n,
                rel=rel, unrel=(~rel) & off, off=off, sec=sec, pg=pg,
                relined=bool(reline_manu and tag not in MANU))


def form_mask(types):
    """w12lib.form_related over every type pair, with the bigram sets built once."""
    n = len(types)
    first = [w[0] for w in types]
    last = [w[-1] for w in types]
    big = [W.bigrams(w) for w in types]
    rel = np.zeros((n, n), dtype=bool)
    for i in range(n):
        fi, li, bi = first[i], last[i], big[i]
        for j in range(i + 1, n):
            if fi == first[j] or li == last[j] or (bi & big[j]):
                rel[i, j] = rel[j, i] = True
    return rel


def seqs(lines, ix):
    return [[ix.get(w, -1) for w in Ln] for Ln in lines]


def counts(S, d=1, keep=None):
    """Wave 12's pair table at exact distance d, both directions counted.

    keep='tail'  only the pair that closes a line
    keep='head'  only the first pair of a line
    keep='body'  every pair that is neither
    """
    n, ix = S['n'], S['ix']
    O = np.zeros((n, n))
    for Ln in S['lines']:
        seq = [ix.get(w, -1) for w in Ln]
        last = len(seq) - d
        for i, a in enumerate(seq):
            if a < 0 or i >= last:
                continue
            b = seq[i + d]
            if b < 0:
                continue
            if keep == 'tail' and i != last - 1:
                continue
            if keep == 'head' and i != 0:
                continue
            if keep == 'body' and (i == 0 or i == last - 1):
                continue
            O[a, b] += 1.0
            O[b, a] += 1.0
    return O


# ---------------------------------------------------------------------------
# exact expectations
# ---------------------------------------------------------------------------

def E_iid(S, d=1):
    """Exact expected pair counts under the global frequency-matched shuffle.

    Each line keeps its length; tokens are a random permutation of the corpus's
    own multiset, so a position holds word a with probability cnt_a / N.  A pair
    is counted only when both of its members are in the vocabulary, which at
    this corpus size is a q^2 factor with q the in-vocabulary token share:

        E[a,b] = 2 * p_a * p_b * q^2 * sum_lines (L - d)
    """
    lines, n, cnt, ix = S['lines'], S['n'], S['cnt'], S['ix']
    N = sum(len(Ln) for Ln in lines)
    Nv = sum(cnt.values())
    q = Nv / N
    P = sum(max(0, len(Ln) - d) for Ln in lines) * q * q
    p = np.zeros(n)
    for w, i in ix.items():
        p[i] = cnt[w] / Nv
    return np.outer(p, p) * (2.0 * P)


def _group_E(S, gid, d=1):
    lines, n, ix = S['lines'], S['n'], S['ix']
    E = np.zeros((n, n))
    groups = defaultdict(list)
    for li, g in enumerate(gid):
        groups[g].append(li)
    for g, lis in groups.items():
        N = sum(len(lines[li]) for li in lis)
        c = Counter()
        for li in lis:
            c.update(w for w in lines[li] if w in ix)
        Nv = sum(c.values())
        if Nv == 0 or N == 0:
            continue
        q = Nv / N
        P = sum(max(0, len(lines[li]) - d) for li in lis) * q * q
        v = np.zeros(n)
        for w, k in c.items():
            v[ix[w]] = k / Nv
        E += np.outer(v, v) * (2.0 * P)
    return E


def E_section(S, d=1):
    return _group_E(S, S['sec'], d)


def E_page(S, d=1):
    return _group_E(S, S['pg'], d)


def E_line(S, d=1):
    """Exact expectation under the within-line shuffle: each line's bag kept.

    For a line of length L holding n_a of a and n_b of b, the chance that one
    named adjacent position pair is (a,b) in that order is n_a n_b / (L(L-1)),
    there are L-1 such position pairs, and both directions are counted, so the
    line contributes 2 n_a n_b / L.  Out-of-vocabulary tokens need no correction
    here: they occupy positions without changing that probability.
    """
    lines, n, ix = S['lines'], S['n'], S['ix']
    E = np.zeros((n, n))
    for Ln in lines:
        L = len(Ln)
        if L <= d:
            continue
        c = Counter(w for w in Ln if w in ix)
        if not c:
            continue
        idx = np.array([ix[w] for w in c], dtype=int)
        val = np.array([c[w] for w in c], dtype=float)
        cell = 2.0 * np.outer(val, val) / L
        np.fill_diagonal(cell, 2.0 * val * (val - 1.0) / L)
        E[np.ix_(idx, idx)] += cell
    return E


def E_edge(S, d=1, floor=0.0):
    """Exact expectation when each line's first and last token are held fixed.

    The branch knows the two ends of a line are grammatical: wave 8 measured the
    line-final endings and the -m law, wave 10 the line-initial class.  A null
    that only keeps each line's bag still lets the ends move, so it leaves the
    edge grammar inside the statistic.  Here the first and last token of every
    line stay where they are and the interior is permuted.  With m = L-2
    interior slots every term is 2 n_a n_b / m: the head pair draws its second
    member from the interior, the tail pair its first, and the interior pairs
    are two draws from it.
    """
    lines, n, ix = S['lines'], S['n'], S['ix']
    E = np.zeros((n, n))
    for Ln in lines:
        L = len(Ln)
        if L < 2:
            continue
        f, z = Ln[0], Ln[-1]
        if L == 2:
            if f in ix and z in ix:
                E[ix[f], ix[z]] += 2.0
            continue
        c = Counter(w for w in Ln[1:-1] if w in ix)
        if not c:
            continue
        m = L - 2
        idx = np.array([ix[w] for w in c], dtype=int)
        val = np.array([c[w] for w in c], dtype=float)
        if f in ix:
            E[ix[f], idx] += val / m
            E[idx, ix[f]] += val / m
        if z in ix:
            E[idx, ix[z]] += val / m
            E[ix[z], idx] += val / m
        cell = 2.0 * np.outer(val, val) / m
        np.fill_diagonal(cell, 2.0 * val * (val - 1.0) / m)
        E[np.ix_(idx, idx)] += cell
    if floor:
        E += floor
    return E


def E_line_bagfree(S, d=1):
    """Expected counts when only the line's *length* and the global unigram are
    kept: the iid rung with the same vocabulary handling as E_line."""
    return E_iid(S, d)


# ---------------------------------------------------------------------------
# the statistic
# ---------------------------------------------------------------------------

def wpm(o, e, thr=5):
    """Wave 12's bits per attested token.  o and e are flattened over a mask."""
    m = o >= thr
    if not m.any():
        return 0.0
    return float((o[m] * np.log2(o[m] / np.maximum(e[m], 1e-12))).sum() / o[m].sum())


# ---------------------------------------------------------------------------
# surrogates
# ---------------------------------------------------------------------------

def shuffle_iid(S, seed=5):
    lines = S['lines']
    rng = random.Random(seed)
    pool = [w for Ln in lines for w in Ln]
    rng.shuffle(pool)
    out, k = [], 0
    for Ln in lines:
        out.append(pool[k:k + len(Ln)])
        k += len(Ln)
    return out


def shuffle_group(S, gid, seed=5):
    lines = S['lines']
    rng = random.Random(seed)
    groups = defaultdict(list)
    for li, g in enumerate(gid):
        groups[g].append(li)
    out = [None] * len(lines)
    for g, lis in groups.items():
        pool = [w for li in lis for w in lines[li]]
        rng.shuffle(pool)
        k = 0
        for li in lis:
            out[li] = pool[k:k + len(lines[li])]
            k += len(lines[li])
    return out


def shuffle_edge(S, seed=5):
    """Each line's first and last token held in place, the interior permuted."""
    rng = random.Random(seed)
    out = []
    for Ln in S['lines']:
        if len(Ln) <= 2:
            out.append(Ln[:])
            continue
        mid = Ln[1:-1]
        rng.shuffle(mid)
        out.append([Ln[0]] + mid + [Ln[-1]])
    return out


def shuffle_line(S, seed=5):
    rng = random.Random(seed)
    out = []
    for Ln in S['lines']:
        Lc = Ln[:]
        rng.shuffle(Lc)
        out.append(Lc)
    return out


def _counts_of(lines, S, d=1):
    T = dict(S)
    T['lines'] = lines
    return counts(T, d)


# ---------------------------------------------------------------------------
# the chain
# ---------------------------------------------------------------------------

RUNGS = (('iid', None), ('section', 'sec'), ('page', 'pg'), ('line', 'line'),
         ('edge05', 'edge'))


def wordset_mask(S, ws):
    """True where both members of a pair are in ws (the head, the stock)."""
    n, types = S['n'], S['types']
    v = np.array([w in ws for w in types])
    return np.outer(v, v)


def rung(S, kind, d=1, reps=40, thr=5, cls='unrel', seed=5, extra=None):
    """One rung: exact E, the corpus's value, and the null the rung implies."""
    if kind == 'iid':
        E = E_iid(S, d)
        sh = [shuffle_iid(S, seed + r) for r in range(reps)]
    elif kind == 'section':
        E = E_section(S, d)
        sh = [shuffle_group(S, S['sec'], seed + r) for r in range(reps)]
    elif kind == 'page':
        E = E_page(S, d)
        sh = [shuffle_group(S, S['pg'], seed + r) for r in range(reps)]
    elif kind == 'line':
        E = E_line(S, d)
        sh = [shuffle_line(S, seed + r) for r in range(reps)]
    elif kind in ('edge', 'edge05'):
        E = E_edge(S, d, floor=0.5 if kind == 'edge05' else 0.0)
        sh = [shuffle_edge(S, seed + r) for r in range(reps)]
    else:
        raise ValueError(kind)
    mask = S['unrel'] if cls == 'unrel' else (S['rel'] if cls == 'rel' else S['off'])
    if extra is not None:
        mask = mask & extra
    O = counts(S, d)
    e = E[mask]
    raw = wpm(O[mask], e, thr)
    vals = [wpm(_counts_of(x, S, d)[mask], e, thr) for x in sh]
    nul = statistics.mean(vals)
    return dict(rung=kind, d=d, cls=cls, reps=reps, thr=thr,
                raw=raw, null=nul, null_sd=statistics.pstdev(vals),
                excess=raw - nul,
                attested=int(((O >= thr) & mask).sum()),
                mass=float(O[(O >= thr) & mask].sum()),
                mass_share=float(O[(O >= thr) & mask].sum() / O[mask].sum()),
                oe_ratio=float(O[mask].sum() / E[mask].sum()))


def chain(S, d=1, reps=40, thr=5, cls='unrel', seed=5, rungs=RUNGS):
    return [rung(S, k, d, reps, thr, cls, seed) for k, _ in rungs]


# ---------------------------------------------------------------------------
# what the number is made of
# ---------------------------------------------------------------------------

def pair_table(S, E=None, d=1, thr=5, cls='unrel', stock_words=None,
               O=None, Ot=None, Oh=None, head_words=None):
    """Every attested pair, its contribution, its band and its position class."""
    if E is None:
        E = E_iid(S, d)
    if O is None:
        O = counts(S, d)
    if Ot is None:
        Ot = counts(S, d, keep='tail')
    if Oh is None:
        Oh = counts(S, d, keep='head')
    mask = S['unrel'] if cls == 'unrel' else (S['rel'] if cls == 'rel' else S['off'])
    types, cnt, n = S['types'], S['cnt'], S['n']
    ii, jj = np.nonzero((O >= thr) & mask)
    rows = []
    for i, j in zip(ii, jj):
        a, b = types[i], types[j]
        o, e = float(O[i, j]), float(E[i, j])
        rows.append(dict(a=a, b=b, o=o, e=e,
                         bits=o * math.log2(o / max(e, 1e-12)),
                         fa=int(cnt[a]), fb=int(cnt[b]),
                         band=BAND_NAMES[band(min(cnt[a], cnt[b]))],
                         tail=float(Ot[i, j]), head=float(Oh[i, j]),
                         stock=(stock_words is not None and a in stock_words
                                and b in stock_words),
                         head70=(head_words is not None and a in head_words
                                 and b in head_words)))
    rows.sort(key=lambda r: -r['bits'])
    tot = sum(r['bits'] for r in rows)
    for r in rows:
        r['share'] = r['bits'] / tot if tot else 0.0
    return dict(rows=rows, total=tot, mass=float(O[(O >= thr) & mask].sum()))


def stock_words():
    """Wave 13 lane B's phrase stock: the 70 words of its 110 trigram types."""
    path = os.path.join(LAB, 'wave13', 'wordterm', 'data', 'e01_anatomy.json')
    if not os.path.exists(path):
        return None
    d = json.load(open(path))
    ws = set()
    for r in d['per_type']:
        ws.update(r['t'])
    return ws


def summarise_pairs(pt, keyfn, label):
    agg = defaultdict(float)
    cnts = Counter()
    for r in pt['rows']:
        k = keyfn(r)
        agg[k] += r['bits']
        cnts[k] += 1
    return {k: dict(share=v / pt['total'], pairs=cnts[k], bits=v)
            for k, v in sorted(agg.items(), key=lambda kv: str(kv[0]))}


# ---------------------------------------------------------------------------
# io
# ---------------------------------------------------------------------------

def jnum(x):
    if isinstance(x, float):
        if math.isnan(x) or math.isinf(x):
            return None
        return round(x, 6)
    if isinstance(x, dict):
        return {k: jnum(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jnum(v) for v in x]
    return x


def save(name, obj):
    os.makedirs(DATA, exist_ok=True)
    path = os.path.join(DATA, name + '.json')
    json.dump(jnum(obj), open(path, 'w'), indent=1, sort_keys=True)
    print('wrote', path)


def table(name, rows, header):
    os.makedirs(TAB, exist_ok=True)
    path = os.path.join(TAB, name + '.csv')
    with open(path, 'w') as f:
        f.write(','.join(header) + '\n')
        for r in rows:
            f.write(','.join(str(r.get(h, '')) for h in header) + '\n')
    print('wrote', path)


def order():
    return ['voynich', 'it2a'] + sorted(W.real_tags())
