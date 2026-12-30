#!/usr/bin/env python3
"""Wave 19 lane A: is the 1.06 to 1.20 residual the same thing as the
character-level disagreement about section B?

Wave 16 left one number open: fitted on its own held-out pages, the character
machine lands B 1.11, S 1.14, H 1.06 and T 1.20 of the real type count, and
nothing in the branch says why a section-fitted model is 6 to 20 per cent over.
Wave 17 left a disagreement open: on the word measure B is ordinary at its own
size (11 of 28 real corpora at or below it), and on the character measure B's
next-glyph breadth is 1.63 bits at order four and 0.83 at order one against 2.33
to 2.88 and 1.09 to 1.19 in every real corpus.

This lane puts both numbers through one null each, on the same corpora, on the
same footing, and then asks whether one mechanism produces both.

Everything is imported, not re-implemented: the parse and the manuscript corpus
from `wave10/linebreak/code/w10lib.py`; the character model and the width hazard
from `wave12/joint/code/w12lib.py`; the instrument, the page budgets and the
length control from `wave15/inventory/code/w15lib.py`; the section slicing, the
three fits and the breadth measure from `wave16/repetition/code/w16lib.py`; and
the 28 real corpora at B's size, the paginator and the page measure from
`wave17/register/code/w17lib.py`.

Nothing here is a decipherment.  No number here says what a word means.
"""
import math
import os
import random
import statistics
import sys
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))          # labs/instinct
W10 = os.path.join(LAB, 'wave10', 'linebreak', 'code')
W11 = os.path.join(LAB, 'wave11', 'lookahead', 'code')
W12 = os.path.join(LAB, 'wave12', 'joint', 'code')
W15 = os.path.join(LAB, 'wave15', 'inventory', 'code')
W16 = os.path.join(LAB, 'wave16', 'repetition', 'code')
W17 = os.path.join(LAB, 'wave17', 'register', 'code')
for _p in (W10, W11, W12, W15, W16, W17):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w17lib as V                                                   # noqa: E402
import w10lib as L                                                   # noqa: E402
import w12lib as W12                                                 # noqa: E402
import w15lib as X                                                   # noqa: E402
import w16lib as R                                                   # noqa: E402

N_B = V.N_B                 # 6,259 tokens, section B's size
PAGE = V.PAGE               # 329 tokens a page
NPAGES = 19                 # 6,259 / 329, the manuscript's B pagination
LAM = V.LAM                 # wave 12's held-out Jelinek-Mercer weights
SECTIONS = V.SECTIONS       # B S H T C
REAL = V.REAL               # the 28 real corpora, wave 17's set
META = V.META


# ---------------------------------------------------------------------------
# one paginator for everything
# ---------------------------------------------------------------------------

def pag(tag, n=N_B, page=PAGE):
    """A corpus at n tokens, paginated at `page`.  Returns (lines, page_of)."""
    pages = V.pages_at(tag, n=n, page=page)
    lines, page_of = [], []
    for i, pg in enumerate(pages):
        for Ln in pg:
            lines.append(list(Ln))
            page_of.append(i)
    return lines, page_of


def pag_of_lines(lines, page=PAGE):
    tot = sum(len(x) for x in lines)
    npages = max(1, int(round(tot / page)))
    pages = V.F6.paginate(lines, npages)
    out, page_of = [], []
    for i, pg in enumerate(pages):
        for Ln in pg:
            out.append(list(Ln))
            page_of.append(i)
    return out, page_of


def even_odd(lines, page_of):
    """Even pages train, odd pages test, as in wave 16."""
    ps = sorted(set(page_of))
    even = set(ps[0::2])
    tr = [Ln for Ln, p in zip(lines, page_of) if p in even]
    te = [Ln for Ln, p in zip(lines, page_of) if p not in even]
    tp = [p for p in page_of if p not in even]
    return tr, te, tp


def tokens(rows):
    return [w for Ln in rows for w in Ln]


# ---------------------------------------------------------------------------
# the residual: the character machine fitted where, applied where
# ---------------------------------------------------------------------------

def fit_gen(train, test, test_pages, reps=3, seed=15, lam=None, length=None,
            vocab=False):
    """Wave 16's fit_and_generate, with the weights and the length control passed
    through to wave 15's instrument.

    The loop is wave 16's: fit S2 on `train`, generate the test pages' own token
    and page budgets `reps` times, count the types.  `lam` is wave 12's
    Jelinek-Mercer weight vector; left as None it is the branch's held-out one,
    which was tuned on the manuscript.  `length` is wave 15's length control.
    """
    M = X.fit_instrument(train) if lam is None else X.fit_instrument(train, lam)
    budgets = X.budgets_from(test, test_pages)
    real_rows = tokens(test)
    out = []
    for r in range(reps):
        rng = random.Random(seed + 101 * r)
        if length is None:
            g, gp = X.gen_s2(M, budgets, rng)
        else:
            g, gp = X.gen_len_controlled(M, budgets, rng, length)
        t = tokens(g)
        cnt = Counter(t)
        rec = dict(types=len(cnt), tokens=len(t),
                   mean_len=sum(len(w) for w in t) / len(t) if t else None)
        if vocab:
            va, vb = vocab
            rec['novel'] = sum(1 for w in t if w not in va and w not in vb) / len(t)
        out.append(rec)
    real_types = len(set(real_rows))
    return dict(real_types=real_types, real_tokens=len(real_rows),
                real_mean_len=sum(len(w) for w in real_rows) / len(real_rows) if real_rows else None,
                gen_types=statistics.mean(x['types'] for x in out),
                gen_sd=statistics.pstdev([x['types'] for x in out]) if len(out) > 1 else 0.0,
                gen_mean_len=statistics.mean(x['mean_len'] for x in out),
                novel=(statistics.mean(x['novel'] for x in out) if vocab else None),
                reps=out)


def ratio(d):
    return d['gen_types'] / d['real_types'] if d['real_types'] else None


def residual_arms(lines, page_of, pooled_lines=None, reps=3, seed=15, tune=False):
    """The arms wave 16 ran on a section, for any corpus.

    `own_in` fits on everything and generates everything.  `own_held` fits on the
    even pages and generates the odd ones, with the branch's weights.
    `own_held_len` is the same with the corpus's own word-length distribution
    imposed by rejection.  `own_held_tuned` is the same with the Jelinek-Mercer
    weights re-tuned on the training pages, so the instrument is calibrated for
    this text rather than for the manuscript.  `pooled` fits on another corpus,
    or on a mixture, and generates this one's odd pages.
    """
    tr, te, tp = even_odd(lines, page_of)
    out = dict(train_tokens=sum(len(x) for x in tr),
               test_tokens=sum(len(x) for x in te),
               test_pages=len(set(tp)),
               real_test_types=len(set(tokens(te))),
               real_all_types=len(set(tokens(lines))))
    if len(te) < 20 or len(set(tp)) < 2:
        return None
    vocab = (set(tokens(tr)), set(tokens(te)))
    a = fit_gen(lines, lines, page_of, reps=reps, seed=seed)
    b = fit_gen(tr, te, tp, reps=reps, seed=seed, vocab=vocab)
    out['own_in'] = dict(real=a['real_types'], gen=a['gen_types'], sd=a['gen_sd'],
                         ratio=ratio(a))
    out['own_held'] = dict(real=b['real_types'], gen=b['gen_types'], sd=b['gen_sd'],
                           ratio=ratio(b), novel=b['novel'],
                           real_mean_len=b['real_mean_len'],
                           gen_mean_len=b['gen_mean_len'])
    c = fit_gen(tr, te, tp, reps=reps, seed=seed,
                length=X.length_dist(te), vocab=vocab)
    out['own_held_len'] = dict(real=c['real_types'], gen=c['gen_types'], sd=c['gen_sd'],
                               ratio=ratio(c), novel=c['novel'],
                               gen_mean_len=c['gen_mean_len'])
    if tune:
        lam, ll = W12.tune_lambdas(tr, 4)
        d = fit_gen(tr, te, tp, reps=reps, seed=seed, lam=lam, vocab=vocab)
        out['own_held_tuned'] = dict(real=d['real_types'], gen=d['gen_types'],
                                     sd=d['gen_sd'], ratio=ratio(d), lam=lam,
                                     loglik=ll)
    if pooled_lines is not None:
        e = fit_gen(pooled_lines, te, tp, reps=reps, seed=seed)
        out['pooled'] = dict(real=e['real_types'], gen=e['gen_types'], sd=e['gen_sd'],
                             ratio=ratio(e))
    return out


# ---------------------------------------------------------------------------
# the character level: next-glyph breadth
# ---------------------------------------------------------------------------

def breadth(lines, order=4, train=None, test=None):
    """Mean predictive entropy of the next glyph, in bits, over the glyph
    positions of `test` (default: the same lines), under a model trained on
    `train` (default: the same lines).  Wave 16's held-out form passes the even
    pages as `train` and the odd ones as `test`; wave 17's in-sample form passes
    neither.  Both are here because the two are not the same estimator."""
    tr = lines if train is None else train
    te = lines if test is None else test
    wm = W12.WordModel(order, LAM).train(W12.word_stream(tr))
    glyphs = Counter()
    for w, c in Counter(tokens(te)).items():
        for ch in w:
            glyphs[ch] += c
    n = sum(glyphs.values())
    h1 = -sum((v / n) * math.log2(v / n) for v in glyphs.values()) if n else None
    alpha = set()
    for o in range(wm.order + 1):
        for tab in wm.tab[o].values():
            alpha.update(tab)
    alpha.discard('^')
    alpha.discard('$')
    return dict(order=order, alphabet=len(alpha), h1=h1,
                breadth=R.grammar_breadth({'w_all': wm}, te))


def breadth_pair(lines, page_of, order=4):
    """In sample and held out on the same corpus, so the estimator's bias shows."""
    tr, te, _ = even_odd(lines, page_of)
    a = breadth(lines, order)
    b = breadth(None, order, train=tr, test=te)
    return dict(insample=a, heldout=b,
                gap=(b['breadth'] - a['breadth']) if a['breadth'] and b['breadth'] else None)


# ---------------------------------------------------------------------------
# the alphabet control
# ---------------------------------------------------------------------------

_RARE = ('#', '@', '~', '*', '+', '=', '%', '&', '?', '!', '|', '§', '¶')


def reduce_alphabet(lines, k):
    """Merge a corpus into an alphabet of k symbols: the k-1 commonest glyphs
    keep their identity and every other glyph becomes one rare symbol.  Word
    boundaries and word lengths are untouched, so the only thing that changes is
    how many symbols the character model has to work with.  Section B's alphabet
    is 21, which is what k = 21 is for."""
    cnt = Counter(ch for w in tokens(lines) for ch in w)
    keep = [c for c, _ in cnt.most_common(k - 1)]
    sym = next(s for s in _RARE if s not in cnt)
    m = {c: c for c in keep}
    out = []
    for Ln in lines:
        out.append([''.join(m.get(ch, sym) for ch in w) for w in Ln])
    return out, dict(k=k, alphabet=len(set(ch for w in tokens(out) for ch in w)),
                     merged_share=sum(c for ch, c in cnt.items() if ch not in m) / sum(cnt.values()),
                     symbol=sym)


# ---------------------------------------------------------------------------
# the word level, so the two levels can be read side by side
# ---------------------------------------------------------------------------

def word_level(lines, page_of):
    """Wave 17's page measure and wave 16's profile on the same corpus."""
    pages = V.F6.paginate(lines, max(1, int(round(sum(len(x) for x in lines) / PAGE))))
    pm = V.page_measure(pages, n=100, reps=200, seed=11)
    prof = V.profile(pages)
    return dict(page_ttr100=statistics.mean(x['ttr'] for x in pm) if pm else None,
                page_ttr100_range=(min(x['ttr'] for x in pm), max(x['ttr'] for x in pm)) if pm else None,
                page_top10=statistics.mean(x['top10'] for x in pm) if pm else None,
                profile=prof,
                analytic_ttr100=V.analytic_ttr(pages, n=100))


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def mean(v):
    v = [x for x in v if x is not None]
    return statistics.mean(v) if v else None


def sd(v):
    v = [x for x in v if x is not None]
    return statistics.pstdev(v) if len(v) > 1 else None


def rng(v):
    v = [x for x in v if x is not None]
    return (min(v), max(v)) if v else (None, None)


def quant(v, q):
    v = sorted(x for x in v if x is not None)
    if not v:
        return None
    i = (len(v) - 1) * q
    lo, hi = int(math.floor(i)), int(math.ceil(i))
    return v[lo] + (v[hi] - v[lo]) * (i - lo)


def ols(x, y):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    b, a = np.polyfit(x, y, 1)
    pred = a + b * x
    ss_res = float(((y - pred) ** 2).sum())
    ss_tot = float(((y - y.mean()) ** 2).sum())
    return dict(slope=float(b), intercept=float(a),
                r2=(1.0 - ss_res / ss_tot) if ss_tot else None, n=int(len(x)))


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
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    rx, ry = rank(list(x)), rank(list(y))
    return ols(rx, ry)['r2'] ** 0.5 if ols(rx, ry)['r2'] else None


def r4(x):
    if isinstance(x, dict):
        return {str(k): r4(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [r4(v) for v in x]
    if isinstance(x, float):
        return None if (math.isnan(x) or math.isinf(x)) else round(x, 5)
    if isinstance(x, np.floating):
        return round(float(x), 5)
    if isinstance(x, np.integer):
        return int(x)
    return x
