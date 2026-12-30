#!/usr/bin/env python3
"""Wave 13 lane A: the page-level process in the vocabulary.

The corpus concentrates rare words within a page at 2.66 times chance.  Models
that draw every word independently give 1.26; a page pool gives 15.2; nothing in
the branch lands between them.  This library builds the mechanisms that could
land there, scores them on the page layer together (clustering, types, hapax,
doubleton, the count distribution), and measures how each one scales with page
size, which is the test that separates them.

The instrument is imported, not re-implemented: the parse and the Currier B
corpus, the class cut, the width statistics and the MI come from wave 10's
`w10lib`, the `-m` law from wave 11's `w11lib`, the joint line generator, the
clustering statistic and the count statistics from wave 12's `w12lib`, and the
13 corpus-level features from wave 5's `corpus_disc`.

Nothing here is a decipherment.  No number here says what a word means.
"""
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))          # labs/instinct
W10 = os.path.join(LAB, 'wave10', 'linebreak', 'code')
W11 = os.path.join(LAB, 'wave11', 'lookahead', 'code')
W12 = os.path.join(LAB, 'wave12', 'joint', 'code')
W5D = os.path.join(LAB, 'wave5', 'discriminator')
for _p in (W10, W11, W12, W5D):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w10lib as L                                                   # noqa: E402
import w11lib as W11                                                 # noqa: E402
import w12lib as W12                                                 # noqa: E402

LAM = [0.0, 0.2, 0.2, 0.4, 0.2]        # wave 12's held-out Jelinek-Mercer weights
NPAGES = 82


# ---------------------------------------------------------------------------
# the base: wave 12's joint line generator, unchanged
# ---------------------------------------------------------------------------

def fit_base(c):
    """The three position vocabularies and the width hazard, exactly as wave 12
    fits them.  Nothing here is new."""
    lines = c['lines']
    m = dict(
        w_fin=W12.WordModel(4, LAM).train(W12.word_stream(lines, 'fin')),
        w_int=W12.WordModel(4, LAM).train(W12.word_stream(lines, 'int')),
        w_ini=W12.WordModel(4, LAM).train(W12.word_stream(lines, 'ini')),
        hz=W12.hazard_fn(W12.fit_width_hazard(lines, 2)['theta']),
    )
    return m


def gen_base(c, m, seed=7, which='S2'):
    """The base stream: S2 (three position vocabularies plus the width hazard),
    or C0 (one unigram table plus the hazard) as the no-vocabulary control."""
    rng = random.Random(seed)
    if which == 'S2':
        lines, page_of = W12.gen_states(c, m['hz'], rng, m['w_fin'], m['w_int'],
                                        m['w_ini'])
    elif which == 'C0':
        lines, page_of = W12.gen_copy(c, m['hz'], rng)
    else:
        raise ValueError(which)
    return dict(lines=lines, page_of=page_of)


def roles_of(lines):
    out = []
    for Ln in lines:
        n = len(Ln)
        for i in range(n):
            if n == 1 or i == n - 1:
                out.append('fin')
            elif i == 0:
                out.append('ini')
            else:
                out.append('int')
    return out


def flatten(stream):
    flat, tpo = [], []
    for Ln, p in zip(stream['lines'], stream['page_of']):
        flat += list(Ln)
        tpo += [p] * len(Ln)
    return flat, tpo, roles_of(stream['lines'])


def reline(flat, stream):
    lines, page_of, i = [], [], 0
    for Ln, p in zip(stream['lines'], stream['page_of']):
        lines.append(list(flat[i:i + len(Ln)]))
        page_of.append(p)
        i += len(Ln)
    return dict(lines=lines, page_of=page_of)


# ---------------------------------------------------------------------------
# role tables: what a mechanism may draw, so that the line layer is untouched
# ---------------------------------------------------------------------------

def role_tables(flat, roles):
    """Type -> probability inside each position role, from the base stream.

    Every mechanism below draws a replacement word from the role's own table, so
    a line-closing word is only ever replaced by another line-closing word and
    the `-m` law, the width and the line-initial gallows are preserved by
    construction rather than re-fitted.  The role-blind variant is reported as
    an ablation in the run script.
    """
    out = {}
    for r in ('fin', 'int', 'ini'):
        cnt = Counter(w for w, rr in zip(flat, roles) if rr == r)
        keys = list(cnt)
        p = np.array([cnt[k] for k in keys], float)
        p /= p.sum()
        out[r] = dict(keys=keys, p=p, cdf=np.cumsum(p), n=len(keys))
    return out


def draw(tab, rng):
    return tab['keys'][int(np.searchsorted(tab['cdf'], rng.random()))]


def draw_n(tab, rng, size):
    return [tab['keys'][i] for i in
            np.searchsorted(tab['cdf'], rng.random(size))]


# ---------------------------------------------------------------------------
# the mechanisms
# ---------------------------------------------------------------------------

def m1_memory(flat, tpo, roles, pi, rng, mode='count'):
    """M1, the writer returns to a word he used earlier on this page.

    One parameter, `pi`: the per-token probability that the word is a return to
    a word already on the page instead of a fresh draw.  The return is drawn
    from the page's own memory with probability proportional to how often the
    word has already been used there (`count`), which is a Yule / Chinese-
    restaurant reinforcement, or uniformly over the distinct words (`distinct`),
    which is copying without reinforcement.
    """
    mem = defaultdict(Counter)
    out = []
    for w, p, r in zip(flat, tpo, roles):
        c = mem[(p, r)]
        if c and rng.random() < pi:
            ks = list(c)
            if mode == 'count':
                ws = np.array([c[k] for k in ks], float)
                ws /= ws.sum()
                w = ks[int(np.searchsorted(np.cumsum(ws), rng.random()))]
            else:
                w = ks[int(rng.integers(len(ks)))]
        out.append(w)
        mem[(p, r)][w] += 1
    return out


def m2_window(flat, tpo, roles, pi, window, rng):
    """M2, the same, but the return only reaches the last `window` words of the
    page.  Two parameters.  This is the local form: it should show up in the
    repeat-distance curve below the window and nowhere above it."""
    hist = []
    out = []
    for w, p, r in zip(flat, tpo, roles):
        seg = [x for x in hist[-window:] if x[0] == p and x[1] == r]
        if seg and rng.random() < pi:
            w = seg[int(rng.integers(len(seg)))][2]
        out.append(w)
        hist.append((p, r, w))
    return out


def m3_concept(flat, tpo, roles, pi, K, C, rng, tabs):
    """M3, a page composed around a small number of concepts each with its own
    vocabulary.

    The page is cut into K consecutive segments; each segment draws a vocabulary
    of C word forms from the role's own table (frequency-weighted, without
    replacement) and, with probability `pi`, the words in that segment come from
    its vocabulary instead of from the base.  The vocabularies are contiguous in
    the token stream, which is what distinguishes this from M4 in the
    repeat-distance curve.
    """
    n = len(flat)
    pages = list(dict.fromkeys(tpo))
    seg_of = [None] * n
    concept = {}
    for p in pages:
        idx = [i for i in range(n) if tpo[i] == p]
        for k in range(K):
            lo = idx[len(idx) * k // K]
            hi = idx[len(idx) * (k + 1) // K - 1] if k < K - 1 else idx[-1]
            for i in idx[len(idx) * k // K:len(idx) * (k + 1) // K]:
                seg_of[i] = (p, k)
    for (p, k) in set(x for x in seg_of if x):
        for r in ('fin', 'int', 'ini'):
            t = tabs[r]
            pickn = min(C, t['n'])
            sel = list(rng.choice(t['n'], size=pickn, replace=False, p=t['p']))
            pv = np.array([t['p'][j] for j in sel], float)
            pv /= pv.sum()
            concept[(p, k, r)] = dict(keys=[t['keys'][j] for j in sel],
                                      cdf=np.cumsum(pv))
    out = []
    for i, (w, r) in enumerate(zip(flat, roles)):
        tab = concept.get((seg_of[i][0], seg_of[i][1], r)) if seg_of[i] else None
        if tab is not None and rng.random() < pi:
            w = tab['keys'][int(np.searchsorted(tab['cdf'], rng.random()))]
        out.append(w)
    return out


def m4_tilt(flat, tpo, roles, alpha, rng, tabs):
    """M4, a page drawn from a vocabulary with a per-page tilt.

    For every page and role the page's word distribution is
    Dirichlet(alpha * p) with p the role's own table, so E[w] = p and the
    variance of the page's weights is p(1-p)/(alpha+1).  alpha -> infinity is the
    base with no page structure; alpha small is a page that uses a handful of
    forms.  One parameter, and every token of the page is drawn from the tilted
    distribution (no mixing weight).
    """
    n = len(flat)
    page_tab = {}
    pages = list(dict.fromkeys(tpo))
    for p in pages:
        for r in ('fin', 'int', 'ini'):
            t = tabs[r]
            g = rng.gamma(np.maximum(alpha * t['p'], 1e-12))
            s = g.sum()
            if s <= 0:
                page_tab[(p, r)] = dict(keys=t['keys'], cdf=t['cdf'])
            else:
                wv = g / s
                page_tab[(p, r)] = dict(keys=t['keys'], cdf=np.cumsum(wv))
    out = []
    for w, p, r in zip(flat, tpo, roles):
        t = page_tab[(p, r)]
        out.append(t['keys'][int(np.searchsorted(t['cdf'], rng.random()))])
    return out


def m5_section(flat, tpo, roles, pi, sec_of_tok, rng, tabs_sec):
    """M5, a section vocabulary: with probability `pi` the word is drawn from
    its section's own table instead of the global one.  No page structure at
    all, which is the point: it separates section from page."""
    out = []
    for w, p, r, s in zip(flat, tpo, roles, sec_of_tok):
        t = tabs_sec.get((s, r))
        if t is not None and rng.random() < pi:
            w = t['keys'][int(np.searchsorted(t['cdf'], rng.random()))]
        out.append(w)
    return out


def section_tables(flat, roles, sec_of_tok):
    out = {}
    acc = defaultdict(Counter)
    for w, r, s in zip(flat, roles, sec_of_tok):
        acc[(s, r)][w] += 1
    for k, cnt in acc.items():
        keys = list(cnt)
        p = np.array([cnt[x] for x in keys], float)
        p /= p.sum()
        out[k] = dict(keys=keys, p=p, cdf=np.cumsum(p), n=len(keys))
    return out


def section_of_tokens(c):
    out = []
    for Ln, s in zip(c['lines'], c['sec_of']):
        out += [s] * len(Ln)
    return out


# ---------------------------------------------------------------------------
# the page-layer measurement battery
# ---------------------------------------------------------------------------

DIST_T = (10, 30, 100, 300, 1000, 3000)


def doubleton_distances(flat):
    """Distance in tokens between the two occurrences of every doubleton, and
    the same-page flag.  A page-scale process puts mass near the page size
    (~282 tokens); a window process puts it below the window; a section process
    puts it near the section size (~2,900)."""
    pos = defaultdict(list)
    for i, w in enumerate(flat):
        pos[w].append(i)
    out = [v[1] - v[0] for v in pos.values() if len(v) == 2]
    return out


def dist_profile(flat):
    d = doubleton_distances(flat)
    n = len(flat)
    out = dict(n_doubleton=len(d))
    for t in DIST_T:
        obs = sum(1 for x in d if x <= t) / max(1, len(d))
        null = 1.0 - (n - t - 1) * (n - t) / (n * (n - 1))
        out['cdf_%d' % t] = obs
        out['ratio_%d' % t] = (obs / null) if null else None
    out['median'] = statistics.median(d) if d else None
    return out


def page_curve(flat, tpo, bins=((0, 100), (100, 150), (150, 210), (210, 280),
                                (280, 350), (350, 430), (430, 700))):
    """The clustering ratio computed separately for pages of each size, which is
    the scaling the brief asks for.  `obs` counts doubletons whose two
    occurrences share a page in the bin; `exp` is the chance level from the
    sizes of the pages in the bin."""
    n = len(flat)
    cnt = Counter(flat)
    where = defaultdict(list)
    for i, w in enumerate(flat):
        where[w].append(tpo[i])
    dbl = [w for w, c in cnt.items() if c == 2]
    sizes = Counter(tpo)
    out = []
    for lo, hi in bins:
        pages = {p for p, s in sizes.items() if lo <= s < hi}
        obs = sum(1 for w in dbl if len(set(where[w])) == 1 and where[w][0] in pages)
        exp = sum(s * (s - 1) / 2 for p, s in sizes.items() if p in pages)
        exp = exp / (n * (n - 1) / 2)
        out.append(dict(lo=lo, hi=hi, npages=len(pages),
                        tokens=sum(s for p, s in sizes.items() if p in pages),
                        obs=obs, exp=exp,
                        ratio=(obs / (len(dbl) * exp)) if exp else None))
    return out



def two_level(flat, tpo, sec_of_page):
    """The clustering ratio decomposed by scale.

    `ratio_page` is wave 9's statistic on the corpus's own pages.  `ratio_sec`
    is the same statistic on sections, and it is the high-power one: with five
    sections about half the doubletons fall in one section by chance, so it is
    measured on 247 events instead of 17.  `ratio_pw` is page-within-section,
    the part a page-level process has to supply once the section is accounted
    for, and it is their quotient.
    """
    n = len(flat)
    cnt = Counter(flat)
    pos = defaultdict(list)
    for i, w in enumerate(flat):
        pos[w].append(i)
    dbl = [w for w, c in cnt.items() if c == 2]
    ps_ = Counter(tpo)
    ss = Counter()
    for p, s in ps_.items():
        ss[sec_of_page[p]] += s
    ep = sum(s * (s - 1) / 2 for s in ps_.values()) / (n * (n - 1) / 2)
    es = sum(s * (s - 1) / 2 for s in ss.values()) / (n * (n - 1) / 2)
    sp = sum(1 for w in dbl if tpo[pos[w][0]] == tpo[pos[w][1]])
    sc = sum(1 for w in dbl if sec_of_page[tpo[pos[w][0]]] ==
             sec_of_page[tpo[pos[w][1]]])
    rp = sp / (len(dbl) * ep) if ep else None
    rs = sc / (len(dbl) * es) if es else None
    return dict(dbl=len(dbl), same_page=sp, same_sec=sc, exp_page=ep, exp_sec=es,
                ratio_page=rp, ratio_sec=rs,
                ratio_pw=(rp / rs) if (rp and rs) else None)


def within_page(flat, tpo):
    cnt = Counter(flat)
    where = defaultdict(list)
    for i, w in enumerate(flat):
        where[w].append(tpo[i])
    dbl = [w for w, c in cnt.items() if c == 2]
    same = sum(1 for w in dbl if len(set(where[w])) == 1)
    return dict(doubletons=len(dbl), same=same,
                share=same / len(dbl) if dbl else None)


def score_page(lines, page_of, nbs=(11, 41, 82, 164, 328), sec_of_page_=None):
    """Everything the page layer is scored on, on one corpus."""
    flat, tpo = [], []
    for Ln, p in zip(lines, page_of):
        flat += list(Ln)
        tpo += [p] * len(Ln)
    out = dict(W12.count_stats(lines))
    out['cluster'] = {str(nb): W12.block_clustering(flat, nb)['ratio'] for nb in nbs}
    out['cluster_obs'] = {str(nb): W12.block_clustering(flat, nb)['same'] for nb in nbs}
    out['dist'] = dist_profile(flat)
    out['within_page'] = within_page(flat, tpo)
    if sec_of_page_ is not None:
        out['two_level'] = two_level(flat, tpo, sec_of_page_)
    out['page_curve'] = page_curve(flat, tpo)
    cnt = Counter(flat)
    nk = {k: sum(1 for v in cnt.values() if v == k) for k in range(1, 14)}
    out['bins'] = nk
    out['top10_share'] = sum(c for _, c in cnt.most_common(10)) / len(flat)
    return out


def line_layer(lines):
    """The line measurements wave 12 reproduced, so that a page mechanism can be
    checked for collateral damage."""
    cs = L.class_stat(lines)
    lp = L.length_position(lines)
    er = L.ending_rates(lines)
    lasts = [Ln[-1] for Ln in lines]
    firsts = [Ln[0] for Ln in lines]
    ml = W11.m_law(lines)
    return dict(lf_m=sum(1 for w in lasts if w.endswith('m')) / len(lasts),
                end_am=er.get('am', {}).get('rate'),
                li_gallows=sum(1 for w in firsts if L.onset(w) == 'G') / len(firsts),
                cls=cs['cls'], coverage=cs['coverage'],
                len_pos_ratio=lp['ratio'], p_final_given_m=ml['p_final_given_m'],
                single_m=ml['single_m_rate'],
                tok_sd=statistics.pstdev([len(x) for x in lines]))


# ---------------------------------------------------------------------------
# nulls
# ---------------------------------------------------------------------------

def null_within_page(lines, page_of, rng):
    """Shuffle the token order inside every page.  Every word stays on its own
    page, so the page composition is unchanged and the clustering ratio should
    be unchanged: this is the null wave 12 used to show that the ratio measures
    composition, not order."""
    flat, tpo = [], []
    for Ln, p in zip(lines, page_of):
        flat += list(Ln)
        tpo += [p] * len(Ln)
    idx = defaultdict(list)
    for i, p in enumerate(tpo):
        idx[p].append(i)
    for p, ii in idx.items():
        vals = [flat[i] for i in ii]
        vals = [vals[j] for j in rng.permutation(len(vals))]
        for i, v in zip(ii, vals):
            flat[i] = v
    out, i = [], 0
    for Ln in lines:
        out.append(flat[i:i + len(Ln)])
        i += len(Ln)
    return dict(lines=out, page_of=page_of)


def null_global(lines, rng):
    """Shuffle every token.  Destroys page and section composition: the floor of
    the statistic."""
    flat = [w for Ln in lines for w in Ln]
    flat = [flat[j] for j in rng.permutation(len(flat))]
    out, i = [], 0
    for Ln in lines:
        out.append(flat[i:i + len(Ln)])
        i += len(Ln)
    return out


def null_page_tokens(lines, page_of, rng):
    """Reassign whole pages' tokens to the wrong pages at the same sizes: keeps
    every page's length and the word frequencies, destroys which page holds
    which words."""
    flat, tpo = [], []
    for Ln, p in zip(lines, page_of):
        flat += list(Ln)
        tpo += [p] * len(Ln)
    order = list(dict.fromkeys(tpo))
    sizes = Counter(tpo)
    pool = [flat[j] for j in rng.permutation(len(flat))]
    out, i = [], 0
    newpo = []
    for Ln, p in zip(lines, page_of):
        out.append(pool[i:i + len(Ln)])
        i += len(Ln)
        newpo.append(p)
    return dict(lines=out, page_of=newpo)


# ---------------------------------------------------------------------------
# fitting: which parameter lands the clustering ratio on the corpus
# ---------------------------------------------------------------------------

def fit_param(fn, target, lo, hi, iters=12, tol=0.02):
    """Bisection on a monotone mechanism: find the parameter whose clustering
    ratio at 82 blocks lands on `target`.  Returns the parameter and the curve
    that was walked to reach it, so the shape of the response is on the record
    rather than only its root."""
    curve = []

    def f(x):
        v = fn(x)
        curve.append((x, v))
        return v

    a, b = lo, hi
    fa, fb = f(a), f(b)
    for _ in range(iters):
        if abs(fb - target) < tol:
            break
        mid = math.sqrt(a * b) if (a > 0 and b > 0) else 0.5 * (a + b)
        fm = f(mid)
        if (fm - target) * (fa - target) < 0:
            b, fb = mid, fm
        else:
            a, fa = mid, fm
    best = min(curve, key=lambda kv: abs(kv[1] - target))
    return best[0], curve
