#!/usr/bin/env python3
"""Wave 22 lane B: what the headroom residual is, and whether section B's head
concentration is the same thing.

Wave 21 fitted the novel-form share on a headroom -- the fitted grammar's reach
(breadth times mean word length, in bits) minus log2 of the text's inventory --
across 33 objects at R-squared 0.876, and left the manuscript's four sections
**0.07 to 0.10 of token share below the line**, in the direction of more
saturation than their grammar's reach predicts.  It called that the lane's honest
limit and said a form-space mechanism would have to supply it.

This library carries the two tests that limit needs before it can be called a
fact about the text.

1. **The functional form.**  The relation is a straight line through 33 objects,
   four of which are sections of one text sitting at the extreme low end of the
   predictor, 1.5 headroom units beyond the lowest real corpus.  A straight line
   is one choice among several: the response is a share bounded in [0, 1], the
   predictor is a product of two measured quantities, and the reach term is a
   mean-length power while the quantity that matters is a token-weighted one.
   ``forms`` fits the alternatives and scores them out of sample, and
   ``extrapolate`` fits on the 28 real corpora alone and asks what each form
   predicts where the manuscript sits.

2. **Section B's head concentration.**  Wave 16 measured it as 1.42 times the
   corpus's token mass in ranks 1 to 10 and 0.68 beyond rank 400 while the other
   four sections sat between 0.81 and 1.24 in every band, and wave 20 left it as
   a fact about the five sections.  ``tilt`` measures the same quantity on every
   object with one instrument, ``tilt_tests`` asks whether it moves with the
   headroom residual, and ``arm_tilt`` asks whether any process the branch
   already carries generates it.

Imported, not re-implemented: the parse and the corpus from
`wave10/linebreak/code/w10lib.py`; the character model from
`wave12/joint/code/w12lib.py`; the instrument from
`wave15/inventory/code/w15lib.py`; the rank bands and the breadth measure from
`wave16/repetition/code/w16lib.py`; the 28 real corpora, the window and the
paginator from `wave17/register/code/w17lib.py`; and wave 21's battery, its
generators and its per-object measurements from
`wave21/saturation/code/w21lib.py`.  Nothing in those files is edited.

Nothing here is a decipherment.  No number here says what a word means.
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter

import numpy as np
from scipy import stats as ST

HERE = os.path.dirname(os.path.abspath(__file__))
LANE = os.path.abspath(os.path.join(HERE, '..'))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))       # labs/instinct
W10 = os.path.join(LAB, 'wave10', 'linebreak', 'code')
W12 = os.path.join(LAB, 'wave12', 'joint', 'code')
W15 = os.path.join(LAB, 'wave15', 'inventory', 'code')
W16 = os.path.join(LAB, 'wave16', 'repetition', 'code')
W17 = os.path.join(LAB, 'wave17', 'register', 'code')
W21 = os.path.join(LAB, 'wave21', 'saturation', 'code')
for _p in (W10, W12, W15, W16, W17, W21):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w10lib as L                                                   # noqa: E402
import w16lib as R                                                   # noqa: E402
import w17lib as V                                                   # noqa: E402
import w21lib as W21                                                 # noqa: E402

DATA = os.path.join(LANE, 'data')
TAB = os.path.join(LANE, 'tables')
W21D = os.path.join(LAB, 'wave21', 'saturation', 'data')
N_B = V.N_B                  # 6,259 tokens, section B's size
PAGE = V.PAGE

# the 33 objects wave 21 scored, in its own order
MANUSCRIPT = ('ZL:B', 'ZL:S', 'ZL:H', 'ZL:T', 'IT:B')


# ---------------------------------------------------------------------------
# the 33 objects, and the one table every stage reads
# ---------------------------------------------------------------------------

def part(tag):
    name = tag.replace('real:', 'real_').replace(':', '_')
    return json.load(open(os.path.join(W21D, 'parts', 'e01_%s.json' % name),
                          encoding='utf-8'))


def objects():
    """Every object with the numbers wave 21 measured on it, one row each.

    The breadth and the novel share are wave 21's, measured by its protocol
    (even pages train, odd pages generate, three replications at seeds 15, 116
    and 217).  Re-measuring them here would be a second instrument, and the
    point of this lane is to test the relation those two columns make, so they
    are read from wave 21's parts and the reproduction check is separate.
    """
    ref = json.load(open(os.path.join(W21D, 'e01_reference.json'), encoding='utf-8'))
    out = []
    for d in ref['objects']:
        tag = d['tag']
        b = d['breadth4']['heldout']['breadth']
        Lm = d['support']['mean_len']
        l2t = d['support']['log2_types']
        out.append(dict(
            tag=tag, breadth=b, mean_len=Lm, types=d['support']['types'],
            log2_types=l2t, novel=d['held']['novel'], ratio=d['held']['ratio'],
            headroom=b * Lm - l2t,
            top10=d['support']['top10'], top100=d['support']['top100'],
            hapax=d['support']['hapax'], doubleton=d['support']['doubleton'],
            page_ttr100=d['word']['page_ttr100'], xent4=d['xent4'],
            long_share=d['novel_len']['long_share'], beta=float(d['heaps']['beta']),
            tokens=d['support']['tokens'],
            manuscript=not tag.startswith('real')))
    return out


def lines_of(tag):
    """The object's lines, at B's size on wave 17's window.

    The real corpora are named with wave 21's ``real:`` prefix, which wave 17's
    ``window`` would read as a section tag, so they go through wave 19's
    paginator instead, exactly as wave 21 scored them.
    """
    if tag.startswith('real:'):
        return W21.real_object(tag.split(':', 1)[1])[0]
    return V.section_lines(tag)


def lines_and_pages(tag):
    """The object's lines and its page index, exactly as wave 21 scored it."""
    if tag.startswith('real:'):
        return W21.real_object(tag.split(':', 1)[1])
    which, sec = tag.split(':')
    return W21.manuscript(sec, which)


def tokens_of(tag):
    return [w for Ln in lines_of(tag) for w in Ln]


def length_dist(tokens):
    c = Counter(len(w) for w in tokens)
    n = sum(c.values())
    return {k: c[k] / n for k in sorted(c)}


def reach_token_weighted(breadth, dist):
    """log2 of the token-weighted mean form count a grammar of this breadth
    reaches, over the text's own word lengths.

    Wave 21's reach is ``breadth * mean length``, which is
    log2 of ``branching ** mean length``: the reach of a word of average length.
    The quantity the novel share depends on is a mean over tokens of the reach at
    each token's own length, and ``branching ** length`` is convex, so the two
    differ by Jensen's gap and the gap grows with the spread of the length
    distribution.  This is the same predictor with the mean moved inside the
    power, and it costs nothing: the length distribution is measured, not fitted.
    """
    b = 2.0 ** breadth
    return math.log2(sum(p * b ** l for l, p in dist.items()))


def enrich(rows):
    """Add the token-weighted reach to each row, from the corpus itself."""
    for r in rows:
        t = tokens_of(r['tag'])
        d = length_dist(t)
        r['reach_mean'] = r['breadth'] * r['mean_len']
        r['reach_tok'] = reach_token_weighted(r['breadth'], d)
        r['headroom_tok'] = r['reach_tok'] - r['log2_types']
        r['len_sd'] = math.sqrt(sum(p * (l - r['mean_len']) ** 2 for l, p in d.items()))
        r['tokens_check'] = len(t)
        r['types_check'] = len(set(t))
    return rows


# ---------------------------------------------------------------------------
# the tilt: observed against expected token mass by reference-unigram rank
# ---------------------------------------------------------------------------

_ZL = {}


def zl_counter():
    if 'c' not in _ZL:
        _ZL['c'] = Counter(w for Ln in V.full_lines('voynich') for w in Ln)
    return _ZL['c']


def reference(tag):
    """The reference unigram wave 17 used: the ZL corpus for the manuscript's
    sections, the language's own pool for a real corpus."""
    if tag.startswith('real:'):
        lang = V.META[tag.split(':', 1)[1]]['language']
        c, _ = V.language_pool(lang)
        return c
    if tag.startswith('IT:'):
        return Counter(w for Ln in L.corpus('IT')['lines'] for w in Ln)
    return zl_counter()


BANDS = ((1, 10), (11, 25), (26, 50), (51, 100), (101, 200), (201, 400),
         (401, 800), (801, 1600), (1601, 10 ** 9))


def band_table(rows, ref, n):
    """Wave 16's band table, with one change: a form the reference does not have
    is counted in the last band rather than raising.  A generated stream is
    allowed to invent forms and wave 16's table was written for texts that share
    the reference's vocabulary; a novel form is beyond the reference's tail by
    definition, so that is where it goes."""
    order = [w for w, _ in ref.most_common()]
    rank = {w: i + 1 for i, w in enumerate(order)}
    tot = sum(ref.values())
    out = []
    for lo, hi in BANDS:
        exp = sum(c * n / tot for w, c in ref.items() if lo <= rank[w] <= hi)
        out.append(dict(lo=lo, hi=hi, expected=exp))
    cnt = Counter(w for Ln in rows for w in Ln)
    for b in out:
        b['observed'] = sum(c for w, c in cnt.items()
                            if b['lo'] <= rank.get(w, 10 ** 9) <= b['hi'])
        b['ratio'] = b['observed'] / b['expected'] if b['expected'] else None
    return out


def band_ratios(rows, ref):
    """Observed over expected token mass by reference-rank band (wave 16's
    instrument), plus the two summary numbers the record quotes."""
    n = sum(len(Ln) for Ln in rows)
    bands = band_table(rows, ref, n)
    head = next((b['ratio'] for b in bands if b['lo'] == 1), None)
    b401 = next((b['ratio'] for b in bands if b['lo'] == 401), None)
    tail = [b for b in bands if b['lo'] >= 401]
    tail_agg = (sum(b['observed'] for b in tail) / sum(b['expected'] for b in tail)
                if sum(b['expected'] for b in tail) else None)
    return dict(head=head, tail_401=b401, tail=tail_agg,
                bands=[dict(lo=b['lo'], hi=min(b['hi'], 99999), observed=b['observed'],
                            expected=b['expected'], ratio=b['ratio']) for b in bands])


def tilt_null(ref, n, reps=200, seed=23):
    """What the head and tail ratios read when a text of n tokens is drawn from
    the reference unigram itself.  The tilt is a ratio of observed to expected
    mass, so its null is not 1.00 at a finite n and its spread is the sampling
    noise any section of this size carries."""
    keys = list(ref)
    p = np.array([ref[w] for w in keys], float)
    p /= p.sum()
    order = [w for w, _ in ref.most_common()]
    rank = {w: i + 1 for i, w in enumerate(order)}
    head = np.array([rank[w] <= 10 for w in keys])
    beyond = np.array([rank[w] >= 401 for w in keys])
    tot = p.sum()
    exp_head = p[head].sum() * n
    exp_beyond = p[beyond].sum() * n
    rng = np.random.default_rng(seed)
    hs, ts = [], []
    for _ in range(reps):
        draw = rng.choice(len(keys), size=n, p=p)
        cnt = np.bincount(draw, minlength=len(keys))
        hs.append(cnt[head].sum() / exp_head if exp_head else None)
        ts.append(cnt[beyond].sum() / exp_beyond if exp_beyond else None)
    hs = [x for x in hs if x is not None]
    ts = [x for x in ts if x is not None]
    return dict(head_mean=float(np.mean(hs)), head_sd=float(np.std(hs, ddof=1)),
                head_lo=float(np.min(hs)), head_hi=float(np.max(hs)),
                tail_mean=float(np.mean(ts)), tail_sd=float(np.std(ts, ddof=1)),
                tail_lo=float(np.min(ts)), tail_hi=float(np.max(ts)), reps=reps,
                n=n)


# ---------------------------------------------------------------------------
# regression, and the forms the relation could take
# ---------------------------------------------------------------------------

def ols(x, y):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    X = np.column_stack([np.ones_like(x), x])
    c, *_ = np.linalg.lstsq(X, y, rcond=None)
    pred = X @ c
    res = y - pred
    n = len(x)
    s2 = float((res ** 2).sum() / (n - 2))
    cov = s2 * np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(cov))
    ss = float(((y - y.mean()) ** 2).sum())
    return dict(intercept=float(c[0]), slope=float(c[1]),
                intercept_se=float(se[0]), slope_se=float(se[1]),
                slope_t=float(c[1] / se[1]),
                r2=1.0 - float((res ** 2).sum()) / ss if ss else None,
                resid_sd=math.sqrt(s2), resid=[float(v) for v in res],
                pred=[float(v) for v in pred])


def ols_multi(X, y, names):
    X = np.asarray(X, float)
    y = np.asarray(y, float)
    c, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ c
    n, k = X.shape
    s2 = float((res ** 2).sum() / (n - k))
    cov = s2 * np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(cov))
    ss = float(((y - y.mean()) ** 2).sum())
    return dict(coef={nm: float(v) for nm, v in zip(names, c)},
                t={nm: float(v / s) for nm, v, s in zip(names, c, se)},
                r2=1.0 - float((res ** 2).sum()) / ss if ss else None,
                resid_sd=math.sqrt(s2), resid=[float(v) for v in res],
                pred=[float(v) for v in X @ c])


def poly(x, y, deg):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    X = np.column_stack([x ** k for k in range(deg + 1)])
    c, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ c
    n = len(x)
    s2 = float((res ** 2).sum() / (n - deg - 1))
    cov = s2 * np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(cov))
    ss = float(((y - y.mean()) ** 2).sum())
    return dict(coef=[float(v) for v in c], se=[float(v) for v in se],
                t=[float(v / s) for v, s in zip(c, se)],
                r2=1.0 - float((res ** 2).sum()) / ss if ss else None,
                resid_sd=math.sqrt(s2), resid=[float(v) for v in res],
                pred=[float(v) for v in X @ c])


def logistic(x, y, free_asymptote=True):
    """novel = L / (1 + exp(-(a + b x))): the form a share bounded in [0, 1]
    takes if the relation saturates at both ends."""
    from scipy.optimize import curve_fit
    x = np.asarray(x, float)
    y = np.asarray(y, float)

    def f(xx, a, b, L0):
        return L0 / (1.0 + np.exp(-(a + b * xx)))
    p0 = [0.0, 0.3, float(y.max())] if free_asymptote else [0.0, 0.3, 1.0]
    bounds = ([-10.0, -10.0, 0.05], [10.0, 10.0, 1.5]) if free_asymptote else \
             ([-10.0, -10.0, 0.999], [10.0, 10.0, 1.001])
    po, _ = curve_fit(f, x, y, p0=p0, bounds=bounds, maxfev=40000)
    pred = f(x, *po)
    res = y - pred
    ss = float(((y - y.mean()) ** 2).sum())
    n = len(x)
    k = 3 if free_asymptote else 2
    s2 = float((res ** 2).sum() / (n - k))
    return dict(params=[float(v) for v in po], r2=1.0 - float((res ** 2).sum()) / ss,
                resid_sd=math.sqrt(s2), resid=[float(v) for v in res],
                pred=[float(v) for v in pred], n_params=k)


def loo(x, y, kind, **kw):
    """Leave-one-out prediction error, which is the only score here that does not
    reward a form for having more parameters."""
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    err = []
    for i in range(len(x)):
        m = np.ones(len(x), bool)
        m[i] = False
        if kind == 'poly':
            p = poly(x[m], y[m], kw.get('deg', 1))
            pred = float(np.polyval(list(reversed(p['coef'])), x[i]))
        elif kind == 'logistic':
            p = logistic(x[m], y[m], free_asymptote=kw.get('free', True))
            a, b, L0 = p['params']
            pred = L0 / (1.0 + math.exp(-(a + b * x[i])))
        else:
            p = ols(x[m], y[m])
            pred = p['intercept'] + p['slope'] * x[i]
        err.append(float(y[i] - pred))
    e = np.array(err)
    return dict(rmse=float(np.sqrt((e ** 2).mean())), err=[float(v) for v in e])


def r4(x):
    if isinstance(x, dict):
        return {str(k): r4(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [r4(v) for v in x]
    if isinstance(x, (np.floating, np.integer)):
        x = float(x)
    if isinstance(x, float):
        return None if (math.isnan(x) or math.isinf(x)) else round(x, 5)
    return x


def dump(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as fh:
        json.dump(r4(obj), fh, indent=1, sort_keys=True)
        fh.write('\n')


def csv(path, rows, cols):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(','.join(cols) + '\n')
        for r in rows:
            out = []
            for c in cols:
                v = r.get(c)
                out.append('' if v is None else (('%.6g' % v) if isinstance(v, float) else str(v)))
            fh.write(','.join(out) + '\n')
