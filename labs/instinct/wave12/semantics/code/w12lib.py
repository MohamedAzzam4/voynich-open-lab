#!/usr/bin/env python3
"""Wave 12 lane B: is there meaning in this text?

Everything the branch has established about the manuscript is about form:
frequency, boundaries, line structure, endings, positional classes.  This module
is the instrument for the one question those measurements circle and none asks
directly - do the words behave semantically?

WHAT IS MEASURED
  A distributional representation built from the text's own co-occurrence, the
  way one would build one for an unknown language: PPMI vectors over a token
  window, cosine similarity, neighbourhood structure.  Then the three things
  that separate a language from well-formed nonsense:

  1. structure at all - is a word's neighbourhood tighter than a frequency
     matched shuffle of the same words produces (e01), and does co-occurrence
     survive at distances a first-order chain cannot explain (e02);
  2. structure that is not form - a real language associates words that look
     nothing alike (king/crown), a word table driven by glyph form does not.
     The form/unrelated split of the co-occurrence excess (e02) and the
     form-residualised similarity (e03) are the decisive measurements;
  3. a function-word class - high frequency, weak distributional content,
     strong positional constraint, interchangeable in its slot (e04).

WHAT THE NULLS ARE
  Four surrogates, each removing a different amount of the real text's order:
    uni     the same words shuffled globally, line lengths kept.  No order at
            all: the floor, and the frequency-matched shuffle the brief asks for.
    within  words shuffled inside each line.  Keeps each line's bag, destroys
            adjacency.
    markov  a first-order word chain fitted to the corpus.  Keeps every adjacent
            pair distribution, so it keeps all lag-1 association by construction
            and any excess over it is structure at distance two and beyond.
    rulegen wave 4's rule-built generator: whole-word table, positional codebook,
            boundary phonotactics, width budget, measured endings.  Keeps the
            branch's confirmed form laws and has no semantic channel at all.
  The last is the one the brief asks for: if form laws alone produce the
  distributional structure, the structure is not evidence of meaning.

Nothing here is a decipherment.  No number here says what a word means, and no
number here identifies the manuscript's language.

    import w12lib as W
    C = W.corpora()                      # 24 real corpora + ZL3b + IT2a
    V = W.space(C['voynich'], win=4, cmin=5)
    W.neigh(V)                           # neighbourhood concentration
    W.dist_profile(C['voynich'], dists=(1,2,3,4,6,8))
"""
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
for sub in (('wave9', 'doubleton', 'code'), ('wave10', 'pageclustering', 'code'),
            ('wave4', 'generator', 'code')):
    p = os.path.join(LAB, *sub)
    if p not in sys.path:
        sys.path.insert(0, p)
import w9lib as W9                     # noqa: E402  corpora, the 24 real texts
import w10lib as L                     # noqa: E402  the manuscript as pages
import vparse                          # noqa: E402
import wave4 as W4                     # noqa: E402  the rule-built generator

DATA = os.path.join(LANE, 'data')
TAB = os.path.join(LANE, 'tables')

GAL = set('ptkf')                      # the four gallows glyphs of EVA
MANU = ('voynich', 'it2a')
BANDS = [(1, 1), (2, 2), (3, 5), (6, 10), (11, 20), (21, 50), (51, 10 ** 9)]
BAND_NAMES = ['1', '2', '3-5', '6-10', '11-20', '21-50', '51+']


# ---------------------------------------------------------------------------
# corpora
# ---------------------------------------------------------------------------

def corpora(which=None):
    """{tag: [[word, ...], ...]}.  Every real corpus at 23,143 tokens; the
    manuscript's Currier B prose on both transcriptions."""
    C = W9.corpora()
    if which:
        return {t: C[t] for t in which}
    return dict(C)


def real_tags():
    return [t for t in W9.corpora() if t not in MANU]


def flat(lines):
    return [w for L in lines for w in L]


def manu_pages(tag='ZL'):
    return L.manu(tag)


# ---------------------------------------------------------------------------
# the distributional space
# ---------------------------------------------------------------------------

def vocab(lines, cmin=5):
    cnt = Counter(flat(lines))
    types = sorted(w for w, c in cnt.items() if c >= cmin)
    return types, cnt


def cooc(lines, win=4, cmin=5, scope='flat'):
    """Co-occurrence counts over a symmetric token window.

    scope='flat'  the window crosses line boundaries, so the manuscript and a
                  real corpus are read the same way (the primary setting).
    scope='line'  the window stops at the line boundary.
    Out-of-vocabulary tokens hold their position: distance is counted in tokens.
    """
    types, cnt = vocab(lines, cmin)
    ix = {w: i for i, w in enumerate(types)}
    n = len(types)
    C = np.zeros((n, n), dtype=np.float64)
    if scope == 'flat':
        seq = [ix.get(w, -1) for w in flat(lines)]
        for i, a in enumerate(seq):
            if a < 0:
                continue
            for d in range(1, win + 1):
                j = i + d
                if j < len(seq) and seq[j] >= 0:
                    C[a, seq[j]] += 1.0
                    C[seq[j], a] += 1.0
    else:
        for Ln in lines:
            seq = [ix.get(w, -1) for w in Ln]
            for i, a in enumerate(seq):
                if a < 0:
                    continue
                for d in range(1, win + 1):
                    j = i + d
                    if j < len(seq) and seq[j] >= 0:
                        C[a, seq[j]] += 1.0
                        C[seq[j], a] += 1.0
    return dict(types=types, cnt=cnt, C=C, n=n, win=win, cmin=cmin, scope=scope)


def ppmi(C, alpha=0.75):
    """Positive PMI with context distribution smoothing, on a count matrix."""
    tot = C.sum()
    if tot <= 0:
        return np.zeros_like(C)
    rs = C.sum(1)
    cs = C.sum(0)
    cs_a = cs ** alpha
    cs_a = cs_a / cs_a.sum()
    denom = np.outer(np.maximum(rs, 1e-12), np.maximum(cs_a, 1e-12)) * tot
    with np.errstate(divide='ignore', invalid='ignore'):
        M = np.log(np.where(C > 0, C * tot / denom, 1.0))
    M[C <= 0] = 0.0
    return np.maximum(M, 0.0)


def cosmat(V):
    norm = np.linalg.norm(V, axis=1)
    norm[norm == 0] = 1.0
    U = V / norm[:, None]
    return U @ U.T


def space(lines, win=4, cmin=5, scope='flat', alpha=0.75):
    S = cooc(lines, win=win, cmin=cmin, scope=scope)
    S['V'] = ppmi(S['C'], alpha=alpha)
    return S


# ---------------------------------------------------------------------------
# 1. is there structure at all
# ---------------------------------------------------------------------------

def neigh(S, k=10, band_matched=True):
    """Neighbourhood concentration.

    topk    mean cosine to the k nearest other types
    rest    mean cosine to all other types
    gap     topk - rest   (the ratio is unstable when rest is near zero)
    Each type contributes once, so a 50-token word does not outvote a 5-token one.
    With band_matched the average is taken over frequency bands with equal weight,
    so two corpora with different frequency spectra are compared like for like.
    """
    V = S['V']
    types, cnt = S['types'], S['cnt']
    n = len(types)
    if n < k + 2:
        return None
    Sim = cosmat(V)
    np.fill_diagonal(Sim, -1.0)
    kk = min(k, n - 1)
    part = np.partition(Sim, -kk, axis=1)[:, -kk:]
    topk = part.mean(1)
    rest = Sim.sum(1) / (n - 1)
    gap = topk - rest
    out = dict(n=n, k=kk, topk=float(topk.mean()), rest=float(rest.mean()),
               gap=float(gap.mean()))
    if band_matched:
        by = defaultdict(list)
        for i, w in enumerate(types):
            by[band(cnt[w])].append(i)
        rows = {}
        for b, idx in sorted(by.items()):
            if len(idx) < k + 2:
                continue
            rows[BAND_NAMES[b]] = dict(
                types=len(idx),
                topk=float(topk[idx].mean()), rest=float(rest[idx].mean()),
                gap=float(gap[idx].mean()))
        out['bands'] = rows
        if rows:
            out['gap_bandmean'] = statistics.mean(v['gap'] for v in rows.values())
            out['topk_bandmean'] = statistics.mean(v['topk'] for v in rows.values())
    return out


def band(c):
    for i, (lo, hi) in enumerate(BANDS):
        if lo <= c <= hi:
            return i
    return len(BANDS) - 1


# ---------------------------------------------------------------------------
# 2. form similarity, and the excess that is not form
# ---------------------------------------------------------------------------

def bigrams(w):
    return {w[i:i + 2] for i in range(len(w) - 1)} if len(w) > 1 else {w}


def fsim(a, b):
    """Form similarity: Jaccard over character bigrams.  0 when nothing is
    shared.  This is the branch's own currency - glyph form, nothing else."""
    A, B = bigrams(a), bigrams(b)
    if not A or not B:
        return 0.0
    return len(A & B) / len(A | B)


def form_related(a, b):
    """The binary split used for the co-occurrence excess.

    'related' means the pair shares a glyph bigram, or opens on the same glyph,
    or closes on the same glyph.  Those are exactly the channels wave 4 and
    wave 10 measured the boundary laws on, so a pair that shares none of them
    cannot be associated by the manuscript's known form machinery.
    """
    if a[0] == b[0] or a[-1] == b[-1]:
        return True
    return bool(bigrams(a) & bigrams(b))


def pair_class(a, b):
    return 'rel' if form_related(a, b) else 'unrel'


def dist_profile(lines, dists=(1, 2, 3, 4, 6, 8, 12), cmin=5, reps=6, thr=5,
                 seed=11):
    """Collocation by exact token distance, split by form, with the tail removed.

    The plug-in mutual information of a finite sample is positive on its own and
    it is dominated by pairs that occur once: a singleton pair with an expected
    count of 0.2 contributes 2.3 bits by arithmetic alone, and there are hundreds
    of thousands of them.  Restricting to well-attested pairs removes that tail
    and leaves the question the brief asks - do the words that repeat together
    repeat together more than their frequencies say, and are those words alike in
    form or not:

        assoc = sum over pairs with O >= thr of  O * log2(O / E) / sum(O)

    in bits per attested token, with E the frequency-matched shuffle the brief
    names (same words, same line structure, order destroyed).  The reported
    `excess` subtracts the same statistic recomputed on the shuffles, so an
    instrument with no signal reads about zero.  It is computed separately for
    form-related and form-unrelated pairs; `unrel` is the one that matters,
    because a pair that shares no glyph bigram and no first or last glyph cannot
    be collocated by any of the form laws the branch has measured.
    """
    types, cnt = vocab(lines, cmin)
    ix = {w: i for i, w in enumerate(types)}
    n = len(types)
    rel = np.zeros((n, n), dtype=bool)
    for i in range(n):
        for j in range(i + 1, n):
            r = form_related(types[i], types[j])
            rel[i, j] = rel[j, i] = r
    off = ~np.eye(n, dtype=bool)
    masks = {'rel': rel & off, 'unrel': (~rel) & off, 'all': off}

    def counts(seq_lines):
        O = {d: np.zeros((n, n)) for d in dists}
        for Ln in seq_lines:
            seq = [ix.get(w, -1) for w in Ln]
            for i, a in enumerate(seq):
                if a < 0:
                    continue
                for d in dists:
                    j = i + d
                    if j < len(seq) and seq[j] >= 0:
                        O[d][a, seq[j]] += 1.0
                        O[d][seq[j], a] += 1.0
        return O

    def wpm(o, e):
        m = o >= thr
        if not m.any():
            return 0.0
        return float((o[m] * np.log2(o[m] / np.maximum(e[m], 1e-12))).sum() / o[m].sum())

    O = counts(lines)
    lens = [len(Ln) for Ln in lines]
    pool = flat(lines)
    rng = random.Random(seed)
    Sh = []
    for _ in range(reps):
        sh = pool[:]
        rng.shuffle(sh)
        shl, k = [], 0
        for m in lens:
            shl.append(sh[k:k + m])
            k += m
        Sh.append(counts(shl))
    E = {d: sum(S[d] for S in Sh) / reps for d in dists}

    out = dict(n=n, cmin=cmin, dists=list(dists), reps=reps, thr=thr, rows=[])
    for d in dists:
        row = dict(d=d)
        for cls, m in masks.items():
            o, e = O[d][m], E[d][m]
            raw = wpm(o, e)
            nul = statistics.mean(wpm(S[d][m], e) for S in Sh)
            att = o >= thr
            row[cls] = dict(assoc=raw, null=nul, excess=raw - nul,
                            pairs=int(m.sum()), attested=int(att.sum()),
                            attested_mass=float(o[att].sum()) if att.any() else 0.0,
                            mass_share=float(o[att].sum() / o.sum()) if o.sum() > 0 else None,
                            oe_ratio=float(o.sum() / e.sum()) if e.sum() > 0 else None)
        out['rows'].append(row)
    return out


def dsim_fsim(S, max_pairs=400000, seed=7):
    """How much of the distributional similarity is form similarity?

    Spearman correlation over type pairs, and the mean distributional similarity
    of form-related against form-unrelated pairs at matched frequency distance.
    A language keeps a large unrelated component (king/crown share nothing); a
    glyph-form word table keeps almost none.
    """
    V = S['V']
    types, cnt = S['types'], S['cnt']
    n = len(types)
    Sim = cosmat(V)
    rng = random.Random(seed)
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    if len(pairs) > max_pairs:
        pairs = rng.sample(pairs, max_pairs)
    xs, ys, cls = [], [], []
    for i, j in pairs:
        xs.append(Sim[i, j])
        ys.append(fsim(types[i], types[j]))
        cls.append(form_related(types[i], types[j]))
    rho = spearman(xs, ys)
    rel = [x for x, c in zip(xs, cls) if c]
    un = [x for x, c in zip(xs, cls) if not c]
    # the same comparison at matched frequency distance: for every unrelated
    # pair, the mean similarity of related pairs one frequency band apart
    fb = [band(cnt[w]) for w in types]
    by_gap = defaultdict(lambda: {'rel': [], 'unrel': []})
    for (i, j), x, c in zip(pairs, xs, cls):
        by_gap[abs(fb[i] - fb[j])]['rel' if c else 'unrel'].append(x)
    gaps = {}
    for g, d in sorted(by_gap.items()):
        if len(d['rel']) >= 50 and len(d['unrel']) >= 50:
            gaps[g] = dict(rel=statistics.mean(d['rel']),
                           unrel=statistics.mean(d['unrel']),
                           n_rel=len(d['rel']), n_unrel=len(d['unrel']))
    for g in gaps:
        gaps[g]['diff'] = gaps[g]['rel'] - gaps[g]['unrel']
    return dict(n=n, pairs=len(pairs), spearman=rho,
                mean_rel=statistics.mean(rel) if rel else None,
                mean_unrel=statistics.mean(un) if un else None,
                n_rel=len(rel), n_unrel=len(un),
                by_freqgap=gaps,
                diff_bandmean=(statistics.mean(v['diff'] for v in gaps.values())
                               if gaps else None))


def spearman(x, y):
    def rank(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1
            for t in range(i, j + 1):
                r[order[t]] = avg
            i = j + 1
        return r
    rx, ry = rank(x), rank(y)
    mx, my = statistics.mean(rx), statistics.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = math.sqrt(sum((a - mx) ** 2 for a in rx))
    dy = math.sqrt(sum((b - my) ** 2 for b in ry))
    return num / (dx * dy) if dx > 0 and dy > 0 else 0.0


def residual_structure(S, k=10):
    """Neighbourhood concentration after the form channel is removed.

    For each type, the distributional similarity to every other type is
    regressed on form similarity (a single slope, pooled), and the residual is
    kept.  The residual's neighbourhood concentration says how much structure
    survives when words that look alike are not allowed to count as similar.
    """
    V = S['V']
    types, cnt = S['types'], S['cnt']
    n = len(types)
    Sim = cosmat(V)
    F = np.zeros((n, n))
    for i in range(n):
        for j in range(i + 1, n):
            f = fsim(types[i], types[j])
            F[i, j] = F[j, i] = f
    mask = ~np.eye(n, dtype=bool)
    x = F[mask]
    y = Sim[mask]
    mx, my = x.mean(), y.mean()
    b = ((x - mx) * (y - my)).sum() / max(((x - mx) ** 2).sum(), 1e-12)
    a = my - b * mx
    R = Sim - (a + b * F)
    np.fill_diagonal(R, -1.0)
    kk = min(k, n - 1)
    part = np.partition(R, -kk, axis=1)[:, -kk:]
    topk = part.mean(1)
    rest = R.sum(1) / (n - 1)
    gap = topk - rest
    by = defaultdict(list)
    for i, w in enumerate(types):
        by[band(cnt[w])].append(i)
    rows = {}
    for bb, idx in sorted(by.items()):
        if len(idx) < kk + 2:
            continue
        rows[BAND_NAMES[bb]] = dict(types=len(idx), topk=float(topk[idx].mean()),
                                    rest=float(rest[idx].mean()),
                                    gap=float(gap[idx].mean()))
    return dict(n=n, slope=float(b), intercept=float(a),
                r2=float(1 - ((y - (a + b * x)) ** 2).sum() / max(((y - my) ** 2).sum(), 1e-12)),
                topk=float(topk.mean()), rest=float(rest.mean()),
                gap=float(gap.mean()), bands=rows,
                gap_bandmean=(statistics.mean(v['gap'] for v in rows.values())
                              if rows else None))


# ---------------------------------------------------------------------------
# 3. the function-word instruments
# ---------------------------------------------------------------------------

def positional_profile(lines):
    """Per type: share of its tokens at the line's first and last position, the
    normalised entropy of its position-within-line distribution, and its
    contextual diversity (distinct neighbours per token)."""
    tot = Counter()
    first = Counter()
    last = Counter()
    pos = defaultdict(Counter)
    nbr = defaultdict(set)
    nbrc = defaultdict(Counter)
    for Ln in lines:
        m = len(Ln)
        for i, w in enumerate(Ln):
            tot[w] += 1
            if i == 0:
                first[w] += 1
            if i == m - 1:
                last[w] += 1
            pos[w][min(i, 8)] += 1
            if i > 0:
                nbr[w].add(Ln[i - 1])
                nbrc[w][Ln[i - 1]] += 1
            if i + 1 < m:
                nbr[w].add(Ln[i + 1])
                nbrc[w][Ln[i + 1]] += 1
    out = {}
    for w, c in tot.items():
        p = pos[w]
        N = sum(p.values())
        H = -sum((v / N) * math.log2(v / N) for v in p.values())
        Hmax = math.log2(len(p)) if len(p) > 1 else 1.0
        nc = nbrc[w]
        M = sum(nc.values())
        Hn = -sum((v / M) * math.log2(v / M) for v in nc.values()) if M else 0.0
        out[w] = dict(n=c, first=first[w] / c, last=last[w] / c,
                      pos_entropy=H, pos_entropy_norm=H / Hmax if Hmax > 0 else 0.0,
                      cdiv=len(nbr[w]) / c, nbr_entropy=Hn,
                      nbr_entropy_norm=Hn / math.log2(len(nc)) if len(nc) > 1 else 0.0)
    return out


def swap_test(lines, words, reps=400, seed=23):
    """Wave 11's swap test, generalised to any set of words.

    Every slot where one of `words` occurs is a slot.  The fit of a word in a
    slot is its association (leave-one-out PMI) with the word before and the
    word after.  Two slots are swapped; the cost is the association lost.  A
    class whose members can change places at no cost is interchangeable in its
    slot, which is what a slot filler looks like - and also what a table lookup
    looks like.
    """
    W = set(words)
    uni = Counter()
    bi = Counter()
    for Ln in lines:
        uni.update(Ln)
        for a, b in zip(Ln, Ln[1:]):
            bi[(a, b)] += 1
    N = sum(uni.values())
    V = len(uni)

    def pmi(u, w, loo):
        cuw = max(0, bi.get((u, w), 0) - (1 if loo else 0))
        cu = max(0, uni.get(u, 0) - (1 if loo else 0))
        cw = max(0, uni.get(w, 0) - (1 if loo else 0))
        n = max(1, N - (1 if loo else 0))
        if cu <= 0 or cw <= 0:
            return 0.0
        pc = (cuw + 0.5) / (cu + 0.5 * (V + 1))
        pm = (cw + 0.5) / (n + 0.5 * (V + 1))
        return math.log2(pc / pm)

    slots = [(i, j) for i, Ln in enumerate(lines) for j, w in enumerate(Ln) if w in W]
    if len(slots) < 20:
        return None

    def fit(w, i, j):
        Ln = lines[i]
        left = pmi(Ln[j - 1], w, True) if j > 0 else 0.0
        right = pmi(w, Ln[j + 1], True) if j + 1 < len(Ln) else 0.0
        return left + right

    base = statistics.mean(fit(lines[i][j], i, j) for i, j in slots)
    rng = random.Random(seed)
    losses, deltas = [], []
    for _ in range(reps):
        x, y = rng.randrange(len(slots)), rng.randrange(len(slots))
        if x == y:
            continue
        (i, j), (k, l) = slots[x], slots[y]
        a, b = lines[i][j], lines[k][l]
        before = fit(a, i, j) + fit(b, k, l)
        after = fit(b, i, j) + fit(a, k, l)
        losses.append(before - after)
        deltas.append((after - before) / 2.0)
    sd = statistics.pstdev(losses) if len(losses) > 1 else 0.0
    return dict(n_slots=len(slots), base=base,
                loss=statistics.mean(losses),
                loss_sd=sd,
                z=(statistics.mean(losses) / (sd / math.sqrt(len(losses))))
                if sd > 0 else None,
                share_positive=sum(1 for v in losses if v > 1e-9) / len(losses))


# ---------------------------------------------------------------------------
# 4. clustering, and whether the clusters mean anything
# ---------------------------------------------------------------------------

def svd_space(S, dims=50):
    V = S['V']
    n = V.shape[0]
    d = min(dims, n - 1)
    if d < 2:
        return V
    U, s, Vt = np.linalg.svd(V, full_matrices=False)
    return U[:, :d] * s[:d]


def kmeans(X, k=20, iters=100, restarts=8, seed=3):
    rng = np.random.default_rng(seed)
    best = None
    for _ in range(restarts):
        idx = rng.choice(len(X), k, replace=False)
        C = X[idx].copy()
        for _ in range(iters):
            D = ((X[:, None, :] - C[None, :, :]) ** 2).sum(2)
            lab = D.argmin(1)
            newC = np.array([X[lab == j].mean(0) if (lab == j).any() else C[j]
                             for j in range(k)])
            if np.allclose(newC, C):
                break
            C = newC
        D = ((X[:, None, :] - C[None, :, :]) ** 2).sum(2)
        inert = D.min(1).sum()
        if best is None or inert < best[0]:
            best = (inert, D.argmin(1))
    return best[1]


def mi(a, b):
    """Mutual information in bits between two label vectors."""
    n = len(a)
    ca, cb, cab = Counter(a), Counter(b), Counter(zip(a, b))
    out = 0.0
    for (x, y), c in cab.items():
        pxy = c / n
        px = ca[x] / n
        py = cb[y] / n
        out += pxy * math.log2(pxy / (px * py))
    return out


def mi_excess(labels, blocks, reps=20, seed=5):
    """MI between a label vector and a block vector, minus its own shuffle
    expectation (the plug-in bias at this size)."""
    obs = mi(labels, blocks)
    rng = random.Random(seed)
    lb = list(labels)
    null = []
    for _ in range(reps):
        rng.shuffle(lb)
        null.append(mi(lb, blocks))
    m = statistics.mean(null)
    sd = statistics.pstdev(null)
    return dict(mi=obs, null=m, excess=obs - m, z=(obs - m) / sd if sd > 0 else None)


# ---------------------------------------------------------------------------
# 5. the surrogates
# ---------------------------------------------------------------------------

def shuffle_uni(lines, seed=1):
    rng = random.Random(seed)
    pool = flat(lines)
    rng.shuffle(pool)
    out, k = [], 0
    for Ln in lines:
        out.append(pool[k:k + len(Ln)])
        k += len(Ln)
    return out


def shuffle_within(lines, seed=1):
    rng = random.Random(seed)
    out = []
    for Ln in lines:
        Lc = Ln[:]
        rng.shuffle(Lc)
        out.append(Lc)
    return out


def markov(lines, seed=1, alpha=20.0, order=1):
    """A word chain fitted to the corpus, in the corpus's own line structure.

    order=1 keeps every adjacent-pair distribution: all lag-1 association is in
    the surrogate by construction, so any excess over it is structure at
    distance two and beyond.
    """
    rng = random.Random(seed)
    cnt = Counter(flat(lines))
    N = sum(cnt.values())
    V = len(cnt)
    words = sorted(cnt)
    pg = {w: cnt[w] / N for w in words}
    tab = defaultdict(Counter)
    if order == 1:
        for Ln in lines:
            for a, b in zip(Ln, Ln[1:]):
                tab[a][b] += 1
    else:
        for Ln in lines:
            for a, b, c in zip(Ln, Ln[1:], Ln[2:]):
                tab[(a, b)][c] += 1
    pack = {}
    for k, c in tab.items():
        tot = sum(c.values())
        ws = sorted(c)
        pr = np.array([(c[w] + alpha * pg[w]) / (tot + alpha) for w in ws])
        pack[k] = (ws, pr.cumsum())
    first = sorted(c for c in cnt)
    fpr = np.array([pg[w] for w in first]).cumsum()
    out = []
    for Ln in lines:
        seq = []
        for i in range(len(Ln)):
            if i == 0:
                w = first[min(len(first) - 1, int(np.searchsorted(fpr, rng.random())))]
            else:
                key = seq[-1] if order == 1 else (seq[-2], seq[-1])
                pk = pack.get(key)
                if pk is None:
                    w = first[min(len(first) - 1, int(np.searchsorted(fpr, rng.random())))]
                else:
                    ws, cum = pk
                    w = ws[min(len(ws) - 1, int(np.searchsorted(cum, rng.random())))]
            seq.append(w)
        out.append(seq)
    return out


def rulegen(seed=1, tag='ZL'):
    """Wave 4's rule-built generator, run on the manuscript's own page layout.

    Whole-word table, position-conditioned codebook, boundary phonotactics, width
    budget, measured endings, rare-type inventory.  Wave 6 scored it at 2 of 13
    corpus features failing.  It has no semantic channel: every word is a draw
    from a table conditioned on glyph form and position.
    """
    pages = {}
    for p in manu_pages(tag):
        ls = [Ln for Ln in p['lines'] if Ln]
        if not ls:
            continue
        pages[p['page']] = dict(lines=ls, section=p['section'],
                                tokens=sum(len(Ln) for Ln in ls))
    layout = [(k, v['section'], v['tokens']) for k, v in pages.items()]
    g = W4.RuleGen(pages, seed=seed, inventory=True)
    gen = g.gen_corpus(layout)
    return [Ln for k in sorted(gen) for Ln in gen[k] if Ln]


def manu_lines(tag='ZL'):
    return L.flat(manu_pages(tag)) and [Ln for p in manu_pages(tag) for Ln in p['lines']]


def rulegen_for(lines, n_pages=82, n_sections=5, seed=1):
    """Wave 4's rule-built generator fitted to an arbitrary corpus.

    Pages are arithmetic blocks and sections are contiguous blocks, which is the
    construction wave 9 and wave 10 used to put a real corpus on the manuscript's
    page and section geometry.  The generator then copies, from that corpus, its
    word table, its section word frequencies, its boundary phonotactics, its line
    width budget, its measured line-final endings, its register ending share and
    its per-page letter mix - every form and register parameter the branch has
    measured, and nothing else.  It has no channel for meaning.
    """
    tok = [len(Ln) for Ln in lines]
    tot = sum(tok)
    page_of = [i * n_pages // tot for i in range(tot)]
    pages = defaultdict(list)
    prev = 0
    for Ln in lines:
        pid = page_of[prev] if prev < tot else n_pages - 1
        pages[pid].append(Ln)
        prev += len(Ln)
    keys = sorted(pages)
    nsec = max(1, n_sections)
    train = {}
    for j, k in enumerate(keys):
        sec = j * nsec // len(keys)
        train[k] = dict(lines=pages[k], section=sec,
                        tokens=sum(len(Ln) for Ln in pages[k]))
    layout = [(k, train[k]['section'], train[k]['tokens']) for k in keys]
    g = W4.RuleGen(train, seed=seed, inventory=True)
    gen = g.gen_corpus(layout)
    return [Ln for k in sorted(gen) for Ln in gen[k] if Ln]


# ---------------------------------------------------------------------------
# 6. does the space generalise to company it has not seen
# ---------------------------------------------------------------------------

def half_split(lines, seed=5):
    """Two halves of the token stream, split by line parity so both halves carry
    every section and the slow vocabulary drift of the corpus (wave 10 measured
    that drift, and a contiguous split would turn it into a difference between
    the halves)."""
    A = [Ln for i, Ln in enumerate(lines) if i % 2 == 0]
    B = [Ln for i, Ln in enumerate(lines) if i % 2 == 1]
    return A, B


def half_split_predict(lines, win=4, cmin=5, min_count=20, k=10, seed=5,
                       pool='unrel', reps=50):
    """The distributional hypothesis, tested out of sample.

    Words that mean similar things appear in similar company.  So a word's
    neighbours in one half of the corpus should predict its company in the other
    half, and they should do it better than frequency-matched words do.  The
    prediction is made only from neighbours that share no glyph bigram, no first
    glyph and no last glyph with the target: a pair of that kind cannot be
    related by any form law the branch has measured, so anything they predict is
    not form.

    Returns the mean cosine between the predicted and the actual held-out
    context vector, the same for a frequency-matched random pool, and the gap.
    """
    A, B = half_split(lines, seed)
    typesA, cntA = vocab(A, cmin)
    cntB = Counter(flat(B))
    ix = {w: i for i, w in enumerate(typesA)}
    n = len(typesA)

    def ctx(src_lines):
        C = np.zeros((n, n))
        for Ln in src_lines:
            seq = [ix.get(w, -1) for w in Ln]
            for i, a in enumerate(seq):
                if a < 0:
                    continue
                for d in range(1, win + 1):
                    j = i + d
                    if j < len(seq) and seq[j] >= 0:
                        C[a, seq[j]] += 1.0
                        C[seq[j], a] += 1.0
        return ppmi(C)

    VA = ctx(A)
    VB = ctx(B)
    SimA = cosmat(VA)
    np.fill_diagonal(SimA, -1.0)
    rel = np.zeros((n, n), dtype=bool)
    for i in range(n):
        for j in range(i + 1, n):
            r = form_related(typesA[i], typesA[j])
            rel[i, j] = rel[j, i] = r

    norm = np.linalg.norm(VB, axis=1)
    norm[norm == 0] = 1.0
    VBu = VB / norm[:, None]

    rng = random.Random(seed)
    scores, bases, ntar = [], [], 0
    for i, w in enumerate(typesA):
        if cntA[w] < min_count or cntB.get(w, 0) < min_count:
            continue
        cand = np.arange(n)
        if pool == 'unrel':
            cand = cand[~rel[i]]
        elif pool == 'rel':
            cand = cand[rel[i]]
        cand = cand[cand != i]
        if len(cand) < k + 2:
            continue
        s = SimA[i][cand]
        nb = cand[np.argsort(-s)[:k]]
        # The direct collocation channel is removed from both sides: the target's
        # own coordinate and every neighbour's coordinate are zeroed in the
        # prediction and in the held-out vector.  What is left is the claim that
        # matters - that the neighbours' *other* company resembles the target's
        # *other* company - and it cannot be satisfied by a pair that merely
        # recurs together.
        mask = np.ones(n)
        mask[i] = 0.0
        mask[nb] = 0.0
        pred = (VBu[nb] * mask[None, :]).mean(0)
        npn = np.linalg.norm(pred)
        if npn == 0:
            continue
        act = VBu[i] * mask
        nan = np.linalg.norm(act)
        if nan == 0:
            continue
        sc = float(pred @ act / (npn * nan))
        # frequency-matched control: same band, unrelated, random
        bnd = band(cntA[w])
        ctrl = [j for j in cand if band(cntA[typesA[j]]) == bnd]
        if len(ctrl) < k:
            ctrl = list(cand)
        vals = []
        for _ in range(reps):
            pick = rng.sample(ctrl, min(k, len(ctrl)))
            pv = (VBu[pick] * mask[None, :]).mean(0)
            pn = np.linalg.norm(pv)
            if pn > 0:
                vals.append(float(pv @ act / (pn * nan)))
        if not vals:
            continue
        scores.append(sc)
        bases.append(statistics.mean(vals))
        ntar += 1
    if not ntar:
        return None
    d = [a - b for a, b in zip(scores, bases)]
    sd = statistics.pstdev(d)
    return dict(pool=pool, targets=ntar, k=k, min_count=min_count,
                score=statistics.mean(scores), base=statistics.mean(bases),
                gap=statistics.mean(d),
                z=(statistics.mean(d) / (sd / math.sqrt(len(d)))) if sd > 0 else None,
                share_positive=sum(1 for v in d if v > 0) / len(d))
