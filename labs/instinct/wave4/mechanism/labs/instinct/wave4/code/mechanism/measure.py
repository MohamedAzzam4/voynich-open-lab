import os
"""Baseline measurements: the sandhi profile, boundary MI, final-char conditioning."""
import math, random, sys
from collections import Counter, defaultdict
from ivtff import parse

HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,'..','..','..','..','..'))
ZL=os.path.join(ROOT,'data','ZL3b-n.txt')
IT=os.path.join(ROOT,'data','IT2a-n.txt')

PROSE = ('P', 'C', 'R')     # running text loci; L=label, excluded


def load(path, lang=None, prose_only=True):
    pages, recs = parse(path)
    if prose_only:
        recs = [r for r in recs if r['ltype'] in PROSE]
    if lang:
        recs = [r for r in recs if pages.get(r['page'], {}).get('L') == lang]
    return pages, recs


def pairs(recs):
    """(within-line pairs, cross-line pairs)."""
    within, cross = [], []
    prev = None
    for r in recs:
        w = r['words']
        for a, b in zip(w, w[1:]):
            within.append((a, b))
        if prev is not None and prev['page'] == r['page']:
            cross.append((prev['words'][-1], w[0]))
        prev = r
    return within, cross


def cond(pairs_, pred_on_prev, nextcls):
    """P(prev in pred_on_prev | next in nextcls)."""
    n = d = 0
    for a, b in pairs_:
        if nextcls(b):
            d += 1
            if pred_on_prev(a):
                n += 1
    return (n / d if d else float('nan')), n, d


def fwd(pairs_, pred_on_prev, nextcls):
    """P(next in nextcls | prev in pred_on_prev)."""
    n = d = 0
    for a, b in pairs_:
        if pred_on_prev(a):
            d += 1
            if nextcls(b):
                n += 1
    return (n / d if d else float('nan')), n, d


ends_y = lambda w: w.endswith('y')
is_qo = lambda w: w.startswith('qo')
is_o = lambda w: w.startswith('o') and not w.startswith('qo')


def mi(pairs_):
    """I(last char ; first char) in bits, plus a permutation null."""
    joint = Counter((a[-1], b[0]) for a, b in pairs_)
    pa = Counter(a[-1] for a, _ in pairs_)
    pb = Counter(b[0] for _, b in pairs_)
    n = sum(joint.values())
    m = 0.0
    for (x, y), c in joint.items():
        m += (c / n) * math.log2((c / n) / ((pa[x] / n) * (pb[y] / n)))
    return m, n


def mi_null(recs, reps=200, seed=7):
    rng = random.Random(seed)
    vals = []
    for _ in range(reps):
        sh = [dict(r, words=rng.sample(r['words'], len(r['words']))) for r in recs]
        w, c = pairs(sh)
        vals.append(mi(w)[0])
    vals.sort()
    return sum(vals) / len(vals), vals[int(.025 * len(vals))], vals[int(.975 * len(vals))]


def profile(name, recs):
    within, cross = pairs(recs)
    out = {'n_within': len(within), 'n_cross': len(cross)}
    for tag, P in (('within', within), ('cross', cross)):
        q, nq, dq = cond(P, ends_y, is_qo)
        o, no, do = cond(P, ends_y, is_o)
        fq, fnq, fdq = fwd(P, ends_y, is_qo)
        out[tag] = dict(py_given_qo=q, n_qo=nq, p_y_given_o=o, n_o=no,
                        p_qo_given_y=fq, n_y=fdq, gap=(q - o) * 100)
    out['bMI'] = mi(within)[0]
    return out


if __name__ == '__main__':
    for label, path in (('ZL3b', ZL), ('IT2a', IT)):
        for lang in ('A', 'B', None):
            pages, recs = load(path, lang)
            pr = profile(label, recs)
            w = pr['within']; c = pr['cross']
            print('%s lang=%s  within n=%d  P(y|qo)=%.2f%% (n=%d)  P(y|o)=%.2f%% (n=%d) gap=%.1f'
                  % (label, lang, pr['n_within'], 100 * w['py_given_qo'], w['n_qo'],
                     100 * w['p_y_given_o'], w['n_o'], w['gap']))
            print('             cross  n=%d  P(y|qo)=%.2f%% (n=%d)  P(y|o)=%.2f%% (n=%d) gap=%.1f'
                  % (pr['n_cross'], 100 * c['py_given_qo'], c['n_qo'],
                     100 * c['p_y_given_o'], c['n_o'], c['gap']))
            print('             forward P(qo|y)=%.3f (n=%d)   bMI=%.4f bits'
                  % (w['p_qo_given_y'], w['n_y'], pr['bMI']))
    pages, recs = load(ZL, 'B')
    mu, lo, hi = mi_null(recs)
    print('shuffle null bMI (Currier B prose): mean %.4f  95%% [%.4f, %.4f]' % (mu, lo, hi))
