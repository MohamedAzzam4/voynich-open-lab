#!/usr/bin/env python3
"""Wave 11 lane B: what is the -m word?

A word ending in the glyph m is line-final 80.8 per cent of the time in the
Currier B prose corpus (446 of 552 tokens) against a 10.7 per cent baseline.
Wave 10 showed that the line organises around it: of the 481 lines that contain
exactly one -m word, 418 end at it (86.9 per cent; wave 10 printed 446, which is
the count of -m tokens at the last position and includes lines that hold two or
more of them -- corrected here in the open).

This library characterises that class and tests whether it is grammatical.

Nothing here is a decipherment.  No number here says what a word means.
"""
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
W10 = os.path.abspath(os.path.join(HERE, '..', '..', '..', 'wave10', 'linebreak', 'code'))
if W10 not in sys.path:
    sys.path.insert(0, W10)
import w10lib as L                                                   # noqa: E402

M = 'm'
ENDS = ('y', 'r', 'l', 'n', 's', 'd', 'dy', 'in', 'ir', 'ol', 'ar', 'al', 'or',
        'am', 'om', 'ey', 'ain')
BANDS = [(1, 1), (2, 2), (3, 3), (4, 5), (6, 9), (10, 19), (20, 49), (50, 10 ** 9)]


def band(v):
    for i, (lo, hi) in enumerate(BANDS):
        if lo <= v <= hi:
            return i
    return len(BANDS) - 1


# ---------------------------------------------------------------------------
# the -m class
# ---------------------------------------------------------------------------

def is_m(w):
    return w.endswith(M)


def mclass(lines):
    """Types, tokens and line-final counts for the -m class."""
    n, k = L.type_tables(lines)
    toks = sum(n.values())
    nfin = sum(k.values())
    mt = {t: n[t] for t in n if is_m(t)}
    fin = sum(k[t] for t in mt)
    return dict(types=len(mt), tokens=sum(mt.values()), line_final=fin,
                rate=fin / sum(mt.values()), baseline=nfin / toks,
                share_of_tokens=sum(mt.values()) / toks,
                share_of_line_ends=fin / nfin, n=n, k=k)


def family(n, t):
    """The endings that the stem of t also takes, in this corpus's own terms."""
    st = t[:-1]
    return [e for e in ENDS if st + e in n and st + e != t]


def ending_table(lines, width=1):
    """P(line-final | word ends with the given string) over the corpus."""
    tot, fin = Counter(), Counter()
    for Ln in lines:
        m = len(Ln)
        for i, w in enumerate(Ln):
            key = w[-width:] if len(w) >= width else w
            tot[key] += 1
            if i == m - 1:
                fin[key] += 1
    return {e: dict(n=tot[e], lf=fin[e], rate=fin[e] / tot[e]) for e in tot}


def one_per_line(lines):
    """Lines holding exactly one -m word, and how many of them end at it."""
    one = end = 0
    hist = Counter()
    for Ln in lines:
        idx = [i for i, w in enumerate(Ln) if is_m(w)]
        hist[len(idx)] += 1
        if len(idx) == 1:
            one += 1
            if idx[0] == len(Ln) - 1:
                end += 1
    return dict(lines_with_one=one, ending_at_it=end,
                rate=end / one if one else None,
                lines_with_any=len(lines) - hist[0], hist=dict(sorted(hist.items())))


def class_profile(lines, m_words=None):
    """Frequency bands of the -m class, and the closed/open question."""
    n, k = L.type_tables(lines)
    mt = m_words if m_words is not None else [t for t in n if is_m(t)]
    out = []
    for lo, hi in BANDS:
        ts = [t for t in mt if lo <= n[t] <= hi]
        tk = sum(n[t] for t in ts)
        fin = sum(k[t] for t in ts)
        out.append(dict(band='%d-%s' % (lo, '+' if hi > 10 ** 6 else hi),
                        types=len(ts), tokens=tk, line_final=fin,
                        rate=(fin / tk) if tk else None))
    return out


def vocab_growth(lines, which='m', step=10):
    """Cumulative distinct -m types (or non-m types, scaled) as the corpus is
    read line by line: a closed class saturates, an open one does not."""
    seen = set()
    out = []
    allseen = set()
    for i, Ln in enumerate(lines):
        for w in Ln:
            if (is_m(w) if which == 'm' else not is_m(w)):
                seen.add(w)
            allseen.add(w)
        if (i + 1) % step == 0:
            out.append(dict(line=i + 1, m_types=len(seen), all_types=len(allseen)))
    return out


# ---------------------------------------------------------------------------
# controls: frequency-matched words and tokens
# ---------------------------------------------------------------------------

def freq_pool(n, exclude_m=True, ending=None):
    """Type -> frequency, split into bands, for control sampling."""
    pool = defaultdict(list)
    for t, v in n.items():
        if exclude_m and is_m(t):
            continue
        if ending is not None and not t.endswith(ending):
            continue
        pool[band(v)].append(t)
    for b in pool:
        pool[b].sort()
    return pool


def matched_types(targets, n, pool, rng, reps=200):
    """For each target type, a control type of the same frequency band."""
    out = []
    for _ in range(reps):
        pick = {}
        for t in targets:
            b = band(n[t])
            cand = pool.get(b)
            if not cand:
                continue
            pick[t] = cand[rng.randrange(len(cand))]
        out.append(pick)
    return out


def line_final_tokens(lines):
    """(line index, word) for every line-final token."""
    return [(i, Ln[-1]) for i, Ln in enumerate(lines) if Ln]


def interior_tokens(lines):
    return [(i, w) for i, Ln in enumerate(lines) for w in Ln[:-1]]


def matched_line_final_tokens(lines, rng, ending=None, exclude_m=True):
    """For each line-final -m token, a line-final token of another word whose
    type frequency is in the same band.  This is the control the brief asks for,
    built from real occurrences rather than from substitutes: a substituted word
    is not drawn from the conditional distribution and so scores worse for any
    word, -m or not."""
    n, _ = L.type_tables(lines)
    fin = line_final_tokens(lines)
    pools = defaultdict(list)
    for i, w in fin:
        if exclude_m and is_m(w):
            continue
        if ending is not None and not w.endswith(ending):
            continue
        pools[band(n[w])].append((i, w))
    for b in pools:
        pools[b].sort()
    targets = [(i, w) for i, w in fin if is_m(w)]
    picks = []
    for i, w in targets:
        cand = pools.get(band(n[w]), [])
        if cand:
            picks.append(cand[rng.randrange(len(cand))])
    return targets, picks


# ---------------------------------------------------------------------------
# a held-out word model, for "is the identity predictable from what precedes it"
# ---------------------------------------------------------------------------

class Model:
    """Interpolated trigram over the token stream, page-held-out.

    Counts are taken over every adjacent triple inside a line plus the triple
    that spans a break, so the model is not blind to the position it is asked
    about; what it does not carry is the position itself.
    """

    def __init__(self, uni, bi, tri, N):
        self.uni, self.bi, self.tri, self.N = uni, bi, tri, N
        self.V = len(uni) + 1

    def logp(self, w, u2, u1):
        p1 = (self.uni.get(w, 0) + 0.5) / (self.N + 0.5 * self.V)
        c1 = self.uni.get(u1, 0)
        p2 = ((self.bi.get((u1, w), 0) + 4.0 * p1) / (c1 + 4.0)) if c1 else p1
        c2 = self.bi.get((u2, u1), 0)
        p3 = ((self.tri.get((u2, u1, w), 0) + 6.0 * p2) / (c2 + 6.0)) if c2 else p2
        return math.log2(max(p3, 1e-12))


def stream_triples(lines):
    """Every (u2, u1, w) inside a line, and the one that spans each break."""
    out = []
    for i, Ln in enumerate(lines):
        for j in range(2, len(Ln)):
            out.append((Ln[j - 2], Ln[j - 1], Ln[j]))
    return out


def build_models(lines, page_of, folds=5):
    plist = []
    seen = set()
    for p in page_of:
        if p not in seen:
            seen.add(p)
            plist.append(p)
    assign = {p: i % folds for i, p in enumerate(plist)}
    models = {}
    for f in range(folds):
        uni, bi, tri = Counter(), Counter(), Counter()
        N = 0
        for li, Ln in enumerate(lines):
            if assign[page_of[li]] == f:
                continue
            for w in Ln:
                uni[w] += 1
                N += 1
            for j in range(1, len(Ln)):
                bi[(Ln[j - 1], Ln[j])] += 1
            for j in range(2, len(Ln)):
                tri[(Ln[j - 2], Ln[j - 1], Ln[j])] += 1
        models[f] = Model(uni, bi, tri, N)
    return models, assign


def token_fit(models, assign, lines, page_of, li):
    """-log2 P(last word | the two words before it) for one line."""
    Ln = lines[li]
    u1 = Ln[-2] if len(Ln) >= 2 else '<s>'
    u2 = Ln[-3] if len(Ln) >= 3 else '<s>'
    m = models[assign[page_of[li]]]
    return -m.logp(Ln[-1], u2, u1)


# ---------------------------------------------------------------------------
# entropy helpers
# ---------------------------------------------------------------------------

def entropy(counts):
    tot = sum(counts.values())
    if tot <= 0:
        return 0.0
    return -sum((c / tot) * math.log2(c / tot) for c in counts.values() if c > 0)


def cond_entropy(pairs):
    """H(Y|X) with Miller-Madow correction, over (x, y) pairs."""
    joint = Counter(pairs)
    cx = Counter(x for x, y in pairs)
    cy = Counter(y for x, y in pairs)
    N = len(pairs)
    h = entropy(joint) - entropy(cx)
    kx = len(cx)
    ky = len(cy)
    kxy = len(joint)
    bias = (kxy - kx - ky + 1) / (2 * N * math.log(2))
    return h + bias


def jsd(p, q):
    """Jensen-Shannon divergence in bits between two count dicts."""
    keys = set(p) | set(q)
    tp, tq = sum(p.values()), sum(q.values())
    if tp == 0 or tq == 0:
        return None
    out = 0.0
    for k in keys:
        a = p.get(k, 0) / tp
        b = q.get(k, 0) / tq
        m = (a + b) / 2
        if a:
            out += 0.5 * a * math.log2(a / m)
        if b:
            out += 0.5 * b * math.log2(b / m)
    return out


# ---------------------------------------------------------------------------
# the swap test
# ---------------------------------------------------------------------------

def context_sets(lines, page_of):
    """For each line, the words before its final word, and the first word of the
    next line on the same page."""
    prev = [Ln[:-1] for Ln in lines]
    nxt = []
    for i in range(len(lines)):
        if i + 1 < len(lines) and page_of[i + 1] == page_of[i]:
            nxt.append(lines[i + 1][0])
        else:
            nxt.append(None)
    return prev, nxt


def pmi_tables(lines, page_of):
    """Directional PMI tables over adjacent pairs inside a line and across a
    break, with the pair's own occurrence left out of the counts."""
    uni = Counter()
    bi = Counter()
    for Ln in lines:
        for w in Ln:
            uni[w] += 1
        for j in range(1, len(Ln)):
            bi[(Ln[j - 1], Ln[j])] += 1
    for i in range(len(lines) - 1):
        if page_of[i] == page_of[i + 1]:
            bi[(lines[i][-1], lines[i + 1][0])] += 1
    N = sum(uni.values())
    return uni, bi, N


def pmi(uni, bi, N, u, w, loo=False):
    """log2 P(w|u) / P(w), optionally with the pair's own count removed."""
    cuw = max(0, bi.get((u, w), 0) - (1 if loo else 0))
    cu = max(0, uni.get(u, 0) - (1 if loo else 0))
    cw = max(0, uni.get(w, 0) - (1 if loo else 0))
    n = max(1, N - (1 if loo else 0))
    if cu <= 0 or cw <= 0 or n <= 0:
        return 0.0
    p_cond = (cuw + 0.5) / (cu + 0.5 * (len(uni) + 1))
    p_marg = (cw + 0.5) / (n + 0.5 * (len(uni) + 1))
    return math.log2(p_cond / p_marg)


def line_fit(uni, bi, N, lines, prev, nxt, li, w):
    """How well word w fits line li: its association with the words before it
    in the line, and with the first word of the next line."""
    left = [pmi(uni, bi, N, u, w, loo=True) for u in prev[li]]
    right = pmi(uni, bi, N, w, nxt[li], loo=True) if nxt[li] else 0.0
    back = pmi(uni, bi, N, lines[li - 1][-1], w, loo=True) if li > 0 else 0.0
    return dict(left=statistics.mean(left) if left else 0.0,
                right=right, back=back,
                total=(statistics.mean(left) if left else 0.0) + right + back)


# ---------------------------------------------------------------------------
# real corpora: the ending-class analogue
# ---------------------------------------------------------------------------

def corpus_ending_law(lines, min_tokens=300, min_share=0.015):
    """The strongest final-letter and final-bigram class in a corpus, and the
    'lines holding exactly one of them end at it' statistic for that class."""
    tot = sum(len(x) for x in lines)
    nfin = len(lines)
    baseline = nfin / tot
    letters = ending_table(lines, 1)
    bigrams = ending_table(lines, 2)
    def best(tab, width):
        rows = [(e, v) for e, v in tab.items()
                if v['n'] >= min_tokens and v['n'] / tot >= min_share]
        if not rows:
            return None
        e, v = max(rows, key=lambda kv: kv[1]['rate'])
        one = end = 0
        for Ln in lines:
            idx = [i for i, w in enumerate(Ln)
                   if (w[-width:] if len(w) >= width else w) == e]
            if len(idx) == 1:
                one += 1
                if idx[0] == len(Ln) - 1:
                    end += 1
        return dict(ending=e, n=v['n'], lf=v['lf'], rate=v['rate'],
                    lift=v['rate'] / baseline, one_per_line=one,
                    one_rate=(end / one) if one else None,
                    share_of_line_ends=v['lf'] / nfin)
    return dict(tokens=tot, lines=nfin, baseline=baseline,
                letter=best(letters, 1), bigram=best(bigrams, 2))


def lexical_law(lines, min_tokens=200):
    """The single word most concentrated at line ends, above a frequency floor."""
    n, k = L.type_tables(lines)
    rows = [(t, n[t], k[t]) for t in n if n[t] >= min_tokens]
    if not rows:
        return None
    t, nn, kk = max(rows, key=lambda r: r[2] / r[1])
    return dict(word=t, n=nn, lf=kk, rate=kk / nn,
                lift=(kk / nn) / (len(lines) / sum(n.values())))
