#!/usr/bin/env python3
"""Wave 10 lane B: page clustering, section structure, and the page boundary.

Wave 9 left two results pulling against each other.  The manuscript's rare
words cluster far less than any real text's at page and section scale, yet its
sections do differ from one another in word distribution.  This module is the
instrument for putting both on one parse, one page construction and one null,
and for asking what the page boundary is.

Nothing is re-implemented where the branch already has code.  The parse is
wave 4's vparse, the Currier B prose corpus and the twenty-four real corpora
are wave 8's / wave 9's, and the block construction is wave 9 lane B's.

    import w10lib as W
    P = W.manu('ZL')                 # pages with lines, sections, hands
    W.mi_excess(W.flat(P), W.bid_arith(len(W.flat(P)), 82))
"""
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
W10 = os.path.abspath(os.path.join(HERE, '..'))
LAB = os.path.abspath(os.path.join(W10, '..', '..'))
W9LIB = os.path.join(LAB, 'wave9', 'doubleton', 'code')
if W9LIB not in sys.path:
    sys.path.insert(0, W9LIB)
import w9lib as W9                     # noqa: E402
import w8lib as L                      # noqa: E402
import corpus_disc as CD               # noqa: E402
import vparse                          # noqa: E402

DATA = os.path.join(W10, 'data')
TAB = os.path.join(W10, 'tables')

N_TOK = 23143
NPAGES = 82
GAL = set('ptkf')                      # the four gallows glyphs of EVA
BANDS = [(1, 1), (2, 2), (3, 5), (6, 20), (21, 10 ** 9)]
BAND_NAMES = ['1', '2', '3-5', '6-20', '21+']


# ---------------------------------------------------------------------------
# the manuscript, as pages of lines, with its own sections and hands
# ---------------------------------------------------------------------------

_META = {}


def _meta():
    if not _META:
        P, O = vparse.parse(CD.ZL)
        for k in O:
            _META[k] = dict(lang=P[k]['lang'], section=P[k]['illus'],
                            hand=P[k]['hand'], quire=P[k]['quire'])
    return _META


def manu(tag='ZL'):
    """Prose pages: [{page, section, hand, lines, prefix}].

    'ZL' and 'IT' are Currier B on the two transcriptions; 'A' is Currier A on
    ZL3b, the manuscript's other half.
    """
    path = CD.IT if tag == 'IT' else CD.ZL
    lang_want = 'A' if tag == 'A' else 'B'
    P, O = vparse.parse(path)
    meta = _meta()
    out = []
    for k in O:
        m = meta.get(k, {})
        lang = P[k]['lang'] or m.get('lang')
        if lang != lang_want:
            continue
        ls = [l for l in P[k]['lines'] if l['typ'] == 'P' and l['words']]
        if not ls:
            continue
        out.append(dict(page=k, section=P[k]['illus'] or m.get('section'),
                        hand=P[k]['hand'] or m.get('hand'),
                        quire=P[k]['quire'] or m.get('quire'),
                        lines=[l['words'] for l in ls],
                        prefix=[l['cont'] for l in ls]))
    return out


def flat(pages):
    return [w for p in pages for L in p['lines'] for w in L]


def lines(pages):
    return [L for p in pages for L in p['lines']]


def page_ids(pages):
    out = []
    for i, p in enumerate(pages):
        out += [i] * sum(len(L) for L in p['lines'])
    return out


def bid_arith(n, nb):
    """Wave 9 lane B's block construction: nb blocks of equal token count."""
    return [i * nb // n for i in range(n)]


def bid_section(pages):
    sec = [p['section'] for p in pages]
    return [i for i, p in enumerate(pages) for _ in range(sum(len(L) for L in p['lines']))]


def bid_section_real(pages):
    """Block id = section label (so blocks are the real, unequal sections)."""
    secs = sorted({p['section'] for p in pages})
    idx = {s: i for i, s in enumerate(secs)}
    out = []
    for p in pages:
        out += [idx[p['section']]] * sum(len(L) for L in p['lines'])
    return out, secs


# ---------------------------------------------------------------------------
# word-by-block association: excess mutual information
# ---------------------------------------------------------------------------

def mi_parts(flat_, bid_):
    """MI(word; block) in bits, and each type's own contribution to it.

    A type's contribution is p(w,b) log2(p(w,b) / p(w)p(b)) summed over blocks,
    so the parts add to the whole.  Contributions are signed: a type that is
    spread evenly over blocks contributes a little less than nothing.
    """
    n = len(flat_)
    cnt = Counter(flat_)
    bcnt = Counter(bid_)
    joint = Counter(zip(flat_, bid_))
    total = 0.0
    part = defaultdict(float)
    for (w, b), c in joint.items():
        p = c / n
        v = p * math.log2(p / ((cnt[w] / n) * (bcnt[b] / n)))
        total += v
        part[w] += v
    return total, part


def mi(flat_, bid_):
    return mi_parts(flat_, bid_)[0]


def mi_excess(flat_, bid_, reps=5, seed=1):
    """MI and its excess over the same statistic with the token order shuffled.

    Shuffling keeps the word frequencies and the block sizes and destroys every
    association between them, so the shuffled mean is the finite-sample bias of
    the plug-in estimator at this size, not a substantive null.
    """
    obs = mi(flat_, bid_)
    rng = random.Random(seed)
    sh = []
    for _ in range(reps):
        f = flat_[:]
        rng.shuffle(f)
        sh.append(mi(f, bid_))
    m = statistics.mean(sh)
    sd = statistics.stdev(sh) if len(sh) > 1 else 0.0
    return dict(mi=obs, null=m, excess=obs - m, null_sd=sd,
                z=(obs - m) / sd if sd else float('nan'))


def mi_bands(flat_, bid_, reps=5, seed=1):
    """The same excess MI, split by the frequency band of the type."""
    n = len(flat_)
    cnt = Counter(flat_)
    tot, part = mi_parts(flat_, bid_)
    rng = random.Random(seed)
    null_tot, null_part = [], []
    for _ in range(reps):
        f = flat_[:]
        rng.shuffle(f)
        t, p = mi_parts(f, bid_)
        null_tot.append(t)
        null_part.append(p)
    out = dict(mi=tot, null=statistics.mean(null_tot),
               excess=tot - statistics.mean(null_tot))
    bands = {}
    for name, (lo, hi) in zip(BAND_NAMES, BANDS):
        ws = [w for w, c in cnt.items() if lo <= c <= hi]
        obs = sum(part[w] for w in ws)
        nul = statistics.mean(sum(p[w] for w in ws) for p in null_part)
        bands[name] = dict(types=len(ws), tokens=sum(cnt[w] for w in ws),
                           mi=obs, null=nul, excess=obs - nul)
    out['bands'] = bands
    return out


def mi_concentration(flat_, bid_):
    """How much of the block association a few types carry."""
    tot, part = mi_parts(flat_, bid_)
    vals = sorted(part.values(), reverse=True)
    pos = [v for v in vals if v > 0]
    out = dict(total=tot, positive_types=len(pos),
               positive_sum=sum(pos))
    for k in (10, 25, 50, 100):
        out['top%d_share' % k] = sum(vals[:k]) / sum(pos) if pos else 0.0
    return out


# ---------------------------------------------------------------------------
# the page boundary
# ---------------------------------------------------------------------------

def pairs_by_position(pages):
    """Adjacent word pairs, split by the boundary they cross."""
    within, linebrk, pagebrk = [], [], []
    for pi, p in enumerate(pages):
        ls = p['lines']
        for li, Lw in enumerate(ls):
            for j in range(len(Lw) - 1):
                within.append((Lw[j], Lw[j + 1]))
            if li < len(ls) - 1:
                linebrk.append((Lw[-1], ls[li + 1][0]))
        if pi < len(pages) - 1 and pages[pi + 1]['lines']:
            pagebrk.append((ls[-1][-1], pages[pi + 1]['lines'][0][0]))
    return dict(within=within, linebrk=linebrk, pagebrk=pagebrk)


def boundary_mi(pairs, reps=200, seed=3):
    """Wave 4's boundary statistic: last glyph of one word to first of the next."""
    n = len(pairs)
    if n < 10:
        return dict(n=n, mi=float('nan'), null=float('nan'), excess=float('nan'))
    def _mi(ps):
        c = Counter((a[-1], b[0]) for a, b in ps)
        A = Counter(a[-1] for a, b in ps)
        B = Counter(b[0] for a, b in ps)
        t = 0.0
        for (x, y), k in c.items():
            p = k / len(ps)
            t += p * math.log2(p / ((A[x] / len(ps)) * (B[y] / len(ps))))
        return t
    obs = _mi(pairs)
    rng = random.Random(seed)
    A = [a for a, b in pairs]
    B = [b for a, b in pairs]
    sh = []
    for _ in range(reps):
        rng.shuffle(B)
        sh.append(_mi(list(zip(A, B))))
    m, sd = statistics.mean(sh), statistics.stdev(sh)
    return dict(n=n, mi=obs, null=m, excess=obs - m, z=(obs - m) / sd if sd else float('nan'))


def sandhi(pairs):
    """P(next starts qo- | prev ends -y) and its independence ratio."""
    n = len(pairs)
    y = sum(1 for a, b in pairs if a.endswith('y'))
    q = sum(1 for a, b in pairs if b.startswith('qo'))
    both = sum(1 for a, b in pairs if a.endswith('y') and b.startswith('qo'))
    py, pq, pj = y / n, q / n, both / n
    return dict(n=n, p_prev_y=py, p_next_qo=pq, p_both=pj,
                p_qo_given_y=both / y if y else float('nan'),
                indep=py * pq, ratio=pj / (py * pq) if py * pq else float('nan'))


def position_profile(words):
    n = len(words)
    if not n:
        return dict(n=0)
    return dict(n=n,
                gallows=sum(1 for w in words if w[0] in GAL) / n,
                qo=sum(1 for w in words if w.startswith('qo')) / n,
                ch=sum(1 for w in words if w.startswith('ch')) / n,
                o=sum(1 for w in words if w.startswith('o')) / n,
                y_end=sum(1 for w in words if w.endswith('y')) / n,
                m_end=sum(1 for w in words if w.endswith('m')) / n,
                mean_len=statistics.mean(len(w) for w in words))


def strip_gallows(w):
    return w[1:] if w and w[0] in GAL and len(w) > 1 else w


# ---------------------------------------------------------------------------
# windows, for the continuity test
# ---------------------------------------------------------------------------

def flat_pid(pages):
    f, pid = [], []
    for pi, p in enumerate(pages):
        for L in p['lines']:
            for w in L:
                f.append(w)
                pid.append(pi)
    return f, pid


def window_pairs(pages, size=25):
    """Every pair of adjacent non-overlapping windows, at fixed token distance."""
    f, pid = flat_pid(pages)
    out = []
    for p in range(0, len(f) - 2 * size + 1, size):
        a, b = f[p:p + size], f[p + size:p + 2 * size]
        cross = pid[p + size - 1] != pid[p + size]
        out.append((cross, a, b, p))
    return out


def boundary_similarity(pages, size=25, nrand=81, seed=5):
    """Similarity across a page break against the matched within-page baseline.

    For every page break the pair is (last `size` tokens of page i, first `size`
    tokens of page i+1).  The two baselines are the same two windows each
    compared with the window of the same size immediately beside it on the same
    page, so distance and window size are held fixed and only the boundary
    differs.
    """
    f, pid = flat_pid(pages)
    cross, within = [], []
    bounds = [i for i in range(1, len(f)) if pid[i] != pid[i - 1]]
    for b in bounds:
        if b - 2 * size < 0 or b + 2 * size > len(f):
            continue
        A = f[b - size:b]          # last window of the page
        B = f[b:b + size]          # first window of the next page
        A2 = f[b - 2 * size:b - size]
        B2 = f[b + size:b + 2 * size]
        cross.append(cosine(A, B))
        within.append((cosine(A2, A) + cosine(B, B2)) / 2)
    rng = random.Random(seed)
    f2, pid2 = f, pid
    rc, rw = [], []
    for _ in range(nrand):
        b = rng.randrange(2 * size, len(f2) - 2 * size)
        A, B = f2[b - size:b], f2[b:b + size]
        A2, B2 = f2[b - 2 * size:b - size], f2[b + size:b + 2 * size]
        rc.append(cosine(A, B))
        rw.append((cosine(A2, A) + cosine(B, B2)) / 2)
    d = [c - w for c, w in zip(cross, within)]
    dr = [c - w for c, w in zip(rc, rw)]
    return dict(n=len(cross), cross=statistics.mean(cross), within=statistics.mean(within),
                delta=statistics.mean(d), delta_sd=statistics.stdev(d),
                delta_z=statistics.mean(d) / (statistics.stdev(d) / math.sqrt(len(d))) if len(d) > 1 else float('nan'),
                random_delta=statistics.mean(dr), random_delta_sd=statistics.stdev(dr),
                random_n=len(rc))


def bigram_clustering(pages):
    """Do repeated two-word phrases cluster on a page, against chance?

    The block-chance level is the probability that two independent positions
    fall on the same page, from the corpus's own page sizes.  A ratio near 1
    means a repeated phrase is placed as if its occurrences were independent.
    """
    f, pid = flat_pid(pages)
    n = len(f)
    sizes = Counter(pid)
    exp = sum(s * (s - 1) for s in sizes.values()) / (n * (n - 1))
    where = defaultdict(Counter)
    for i in range(n - 1):
        where[(f[i], f[i + 1])][pid[i]] += 1
    same = tot = 0
    for k, c in where.items():
        m = sum(c.values())
        if m < 2:
            continue
        tot += m * (m - 1) / 2
        same += sum(v * (v - 1) / 2 for v in c.values())
    return dict(pairs=int(tot), same=int(same), expected=tot * exp,
                ratio=same / (tot * exp) if tot and exp else float('nan'),
                chance=exp)


def cosine(a, b):
    ca, cb = Counter(a), Counter(b)
    num = sum(ca[w] * cb[w] for w in ca)
    if not num:
        return 0.0
    return num / math.sqrt(sum(v * v for v in ca.values()) * sum(v * v for v in cb.values()))


def similarity_by_gap(pages, size=25, maxgap=3):
    """Window-to-window cosine similarity, split by same-page vs cross-page.

    The gap is counted in windows, so distance is held fixed and only the page
    boundary differs.
    """
    ws = page_windows(pages, size)
    acc = defaultdict(list)
    for i in range(len(ws)):
        for j in range(i + 1, min(i + 1 + maxgap, len(ws))):
            gap = j - i
            same = ws[i][0] == ws[j][0]
            acc[(gap, 'same' if same else 'cross')].append(cosine(ws[i][2], ws[j][2]))
    out = {}
    for gap in range(1, maxgap + 1):
        a = acc.get((gap, 'same'), [])
        b = acc.get((gap, 'cross'), [])
        out[gap] = dict(same_n=len(a), same=statistics.mean(a) if a else float('nan'),
                        cross_n=len(b), cross=statistics.mean(b) if b else float('nan'))
    return out


def repeat_crossings(pages):
    """Lag-1 word repeats and repeated bigrams, and how many cross a page break."""
    flat_, pid = [], []
    for pi, p in enumerate(pages):
        for L in p['lines']:
            for w in L:
                flat_.append(w)
                pid.append(pi)
    n = len(flat_)
    cnt = Counter(flat_)
    lag1 = [i for i in range(1, n) if flat_[i] == flat_[i - 1]]
    lag1_cross = sum(1 for i in lag1 if pid[i] != pid[i - 1])
    # chance: a page break falls at 82-1 of n-1 positions
    breaks = sum(1 for i in range(1, n) if pid[i] != pid[i - 1])
    big = defaultdict(list)
    for i in range(n - 1):
        big[(flat_[i], flat_[i + 1])].append(i)
    rep = {k: v for k, v in big.items() if len(v) > 1}
    pairs = 0
    cross = 0
    for k, v in rep.items():
        for a in range(len(v)):
            for b in range(a + 1, len(v)):
                pairs += 1
                if v[a] != v[b] and pid[v[a]] != pid[v[b]]:
                    cross += 1
    return dict(tokens=n, page_breaks=breaks, lag1=len(lag1), lag1_cross=lag1_cross,
                lag1_cross_share=lag1_cross / len(lag1) if lag1 else 0.0,
                break_share=breaks / (n - 1),
                rep_bigram_types=len(rep), rep_bigram_pairs=pairs,
                rep_pairs_cross=cross,
                rep_pairs_cross_share=cross / pairs if pairs else 0.0)


# ---------------------------------------------------------------------------
# io
# ---------------------------------------------------------------------------

def save(name, obj):
    import json
    os.makedirs(DATA, exist_ok=True)
    with open(os.path.join(DATA, name), 'w') as fh:
        json.dump(obj, fh, indent=1, default=str)


def table(name, rows, header):
    import csv
    os.makedirs(TAB, exist_ok=True)
    with open(os.path.join(TAB, name), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow([r.get(h, '') for h in header])


# ---------------------------------------------------------------------------
# rare-word clustering on real page boundaries (wave 9's statistic, real pages)
# ---------------------------------------------------------------------------

def clustering_ids(flat_, bid_, nb):
    """Wave 9 lane B's clustering ratio, with the block ids supplied."""
    n = len(flat_)
    sizes = Counter(bid_)
    exp = sum(s * (s - 1) / 2 for s in sizes.values()) / (n * (n - 1) / 2)
    cnt = Counter(flat_)
    where = defaultdict(set)
    for i, w in enumerate(flat_):
        where[w].add(bid_[i])
    dbl = [w for w, c in cnt.items() if c == 2]
    obs = sum(1 for w in dbl if len(where[w]) == 1)
    return dict(blocks=nb, expected=exp, doubletons=len(dbl), same=obs,
                same_share=obs / len(dbl) if dbl else 0.0,
                ratio=obs / (len(dbl) * exp) if dbl else 0.0)


def page_similarity_decay(flat_, bid_, maxd=10):
    """Cosine similarity of block vocabularies against block distance."""
    blocks = defaultdict(list)
    for w, b in zip(flat_, bid_):
        blocks[b].append(w)
    ids = sorted(blocks)
    out = {}
    for d in range(1, maxd + 1):
        vals = [cosine(blocks[ids[i]], blocks[ids[i + d]])
                for i in range(len(ids) - d)]
        far = [cosine(blocks[ids[i]], blocks[ids[j]])
               for i in range(0, len(ids), 3) for j in range(i + maxd, len(ids), 3)]
        out[d] = dict(near=statistics.mean(vals) if vals else float('nan'),
                      far=statistics.mean(far) if far else float('nan'),
                      n=len(vals))
    return out
