#!/usr/bin/env python3
"""Wave 13 lane A: the page-level process in the vocabulary.

    python3 w13run.py instrument    # e01: the corpus, the base streams, the nulls
    python3 w13run.py mechanisms    # e02: every mechanism, swept
    python3 w13run.py discrim       # e03: the test that separates them
    python3 w13run.py joint         # e04: the two-scale fit and what it predicts
    python3 w13run.py arith         # e05: the doubleton arithmetic
    python3 w13run.py it            # e06: the second transcription
    python3 w13run.py nulls         # e07: exchangeable nulls
    python3 w13run.py params        # e08: the parameter accounting
    python3 w13run.py all
"""
import json
import math
import os
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w13lib as X                                                     # noqa: E402
import w10lib as L                                                     # noqa: E402
import w11lib as W11                                                   # noqa: E402
import w12lib as W12                                                   # noqa: E402

DATA = os.path.join(os.path.dirname(HERE), 'data')
TAB = os.path.join(os.path.dirname(HERE), 'tables')
os.makedirs(DATA, exist_ok=True)
os.makedirs(TAB, exist_ok=True)

BASE_SEEDS = (7, 21)
REPS = 3
TARGET = dict(cl82=2.66, cl11=1.67, dbl=0.1091, hapax=0.6817, types=4823,
              r21=0.160, wp=0.042, d10=4.40, d30=2.94, d100=2.87, d300=2.66,
              d1000=1.84, d3000=1.36)
TARGET_IT = dict(cl82=3.22, cl11=1.60, dbl=0.1168, hapax=0.6718, types=4820,
                 r21=0.174, wp=0.048, d10=None, d30=None, d100=None, d300=None,
                 d1000=None, d3000=None)


# ---------------------------------------------------------------------------
# io
# ---------------------------------------------------------------------------

def r4(x):
    if isinstance(x, dict):
        return {str(k): r4(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [r4(v) for v in x]
    if isinstance(x, float):
        return None if (math.isnan(x) or math.isinf(x)) else round(x, 4)
    if isinstance(x, (np.floating,)):
        return r4(float(x))
    if isinstance(x, (np.integer,)):
        return int(x)
    return x


def save(name, obj):
    with open(os.path.join(DATA, name + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(r4(obj), fh, indent=1, sort_keys=True)
    return obj


def csv(name, header, rows):
    with open(os.path.join(TAB, name + '.csv'), 'w', encoding='utf-8') as fh:
        fh.write(','.join(header) + '\n')
        for r in rows:
            fh.write(','.join('' if v is None else str(v) for v in r) + '\n')


def mean_of(vals):
    vals = [v for v in vals if v is not None]
    return statistics.mean(vals) if vals else None


# ---------------------------------------------------------------------------
# corpus, base streams, preparation
# ---------------------------------------------------------------------------

def corpus(which='ZL'):
    return L.corpus(which)


def prep(c, base):
    flat, tpo, roles = X.flatten(base)
    return dict(flat=flat, tpo=tpo, roles=roles,
                sect=X.section_of_tokens(c),
                sec_of_page=dict(zip(c['page_of'], c['sec_of'])),
                tabs=X.role_tables(flat, roles))


def base_streams(c, which='S2', seeds=BASE_SEEDS):
    m = X.fit_base(c)
    return [(s, X.gen_base(c, m, seed=s, which=which)) for s in seeds]


def real_scores(c, tag='ZL'):
    s = X.score_page(c['lines'], c['page_of'],
                     sec_of_page_=dict(zip(c['page_of'], c['sec_of'])))
    s['line'] = X.line_layer(c['lines'])
    return s


# ---------------------------------------------------------------------------
# e01: the instrument
# ---------------------------------------------------------------------------

def e01():
    out = {}
    for tag, which in (('ZL', 'ZL'), ('IT2a', 'IT')):
        c = corpus(which)
        s = real_scores(c, tag)
        s['tokens'] = sum(len(x) for x in c['lines'])
        s['pages'] = len(set(c['page_of']))
        s['page_sizes'] = dict(min=min(Counter(
            p for Ln, p in zip(c['lines'], c['page_of']) for _ in Ln).values()),
            max=max(Counter(
                p for Ln, p in zip(c['lines'], c['page_of']) for _ in Ln).values()))
        out[tag] = s
    bases = {}
    for seed, b in base_streams(corpus('ZL')):
        s = X.score_page(b['lines'], b['page_of'])
        bases['S2_seed%d' % seed] = dict(types=s['types'], hapax=s['hapax'],
                                         doubleton=s['doubleton'],
                                         cluster=s['cluster'],
                                         wp=s['within_page'],
                                         dist=s['dist'])
    # the two nulls the clustering statistic needs
    c = corpus('ZL')
    rng = np.random.default_rng(3)
    w = X.null_within_page(c['lines'], c['page_of'], rng)
    sop = dict(zip(c['page_of'], c['sec_of']))
    sw = X.score_page(w['lines'], w['page_of'], sec_of_page_=sop)
    g = X.null_global(c['lines'], np.random.default_rng(4))
    sg = X.score_page(g, c['page_of'], sec_of_page_=sop)
    p = X.null_page_tokens(c['lines'], c['page_of'], np.random.default_rng(5))
    sp = X.score_page(p['lines'], p['page_of'], sec_of_page_=sop)
    out['nulls'] = dict(
        within_page=dict(cluster=sw['cluster'], doubleton=sw['doubleton'],
                         types=sw['types'], wp=sw['within_page'],
                         dist=sw['dist']),
        global_shuffle=dict(cluster=sg['cluster'], doubleton=sg['doubleton'],
                            types=sg['types'], dist=sg['dist']),
        page_reassign=dict(cluster=sp['cluster'], doubleton=sp['doubleton'],
                           types=sp['types'], dist=sp['dist']))
    save('e01_instrument', out)
    print('e01 real ZL   cl82 %.2f cl11 %.2f dbl %.4f hapax %.3f types %d' % (
        out['ZL']['cluster']['82'], out['ZL']['cluster']['11'],
        out['ZL']['doubleton'], out['ZL']['hapax'], out['ZL']['types']))
    print('e01 real IT2a cl82 %.2f cl11 %.2f dbl %.4f hapax %.3f types %d' % (
        out['IT2a']['cluster']['82'], out['IT2a']['cluster']['11'],
        out['IT2a']['doubleton'], out['IT2a']['hapax'], out['IT2a']['types']))
    print('e01 nulls', json.dumps(r4(out['nulls']), indent=1)[:900])
    return out


# ---------------------------------------------------------------------------
# mechanism runners
# ---------------------------------------------------------------------------

def run_mech(name, param, c, base, prepd, seed):
    """One mechanism, one parameter point, one replication.  Returns the score
    of the corpus it generates."""
    rng = np.random.default_rng(seed)
    flat, tpo, roles = prepd['flat'], prepd['tpo'], prepd['roles']
    if name == 'm1c':
        f2 = X.m1_memory(flat, tpo, roles, param, rng, mode='count')
    elif name == 'm1d':
        f2 = X.m1_memory(flat, tpo, roles, param, rng, mode='distinct')
    elif name == 'm2':
        pi, W = param
        f2 = X.m2_window(flat, tpo, roles, pi, W, rng)
    elif name == 'm3':
        pi, K, Cc = param
        f2 = X.m3_concept(flat, tpo, roles, pi, K, Cc, rng, prepd['tabs'])
    elif name == 'm4':
        f2 = X.m4_tilt(flat, tpo, roles, param, rng, prepd['tabs'])
    elif name == 'm6c':
        f2 = m6_memory(flat, tpo, roles, prepd['sect'], param, rng, 'count')
    elif name == 'm6d':
        f2 = m6_memory(flat, tpo, roles, prepd['sect'], param, rng, 'distinct')
    else:
        raise ValueError(name)
    st = X.reline(f2, base)
    return X.score_page(st['lines'], st['page_of'],
                        sec_of_page_=prepd['sec_of_page'])


def m6_memory(flat, tpo, roles, sect, pi, rng, mode='count'):
    """M6, the writer returns to a word he used earlier in this section.

    One parameter.  This is the section-scale version of M1 and it needs no
    estimated distribution at all: it returns to words the stream has already
    used inside the section, so it cannot manufacture structure out of the noise
    in a fitted table.
    """
    mem = defaultdict(Counter)
    out = []
    for w, p, r, s in zip(flat, tpo, roles, sect):
        cc = mem[(s, r)]
        if cc and rng.random() < pi:
            ks = list(cc)
            if mode == 'count':
                ws = np.array([cc[k] for k in ks], float)
                ws /= ws.sum()
                w = ks[int(np.searchsorted(np.cumsum(ws), rng.random()))]
            else:
                w = ks[int(rng.integers(len(ks)))]
        out.append(w)
        mem[(s, r)][w] += 1
    return out


GRID = {
    'm1c': [0.001, 0.002, 0.003, 0.005, 0.008, 0.012, 0.02, 0.035],
    'm1d': [0.002, 0.005, 0.01, 0.02, 0.04, 0.08],
    'm2': [(0.002, 30), (0.005, 30), (0.01, 30), (0.02, 30),
           (0.005, 100), (0.01, 100), (0.02, 100),
           (0.01, 300), (0.02, 300)],
    'm3': [(0.3, 4, 40), (0.6, 4, 40), (0.6, 8, 40), (0.6, 4, 120),
           (0.9, 8, 120)],
    'm4': [1e2, 3e2, 1e3, 3e3, 1e4, 3e4, 1e5],
    'm6c': [0.005, 0.01, 0.015, 0.02, 0.03, 0.04, 0.06],
    'm6d': [0.01, 0.02, 0.04, 0.08, 0.15],
}


def e02(names=None):
    c = corpus('ZL')
    bs = base_streams(c)
    out = {}
    for name in (names or list(GRID)):
        rows = []
        for param in GRID[name]:
            reps = []
            for bi, (seed, base) in enumerate(bs):
                prepd = prep(c, base)
                for k in range(REPS):
                    reps.append(run_mech(name, param, c, base, prepd,
                                         1000 + 17 * k + bi))
            rows.append(dict(param=r4(param), mean=agg(reps), reps=len(reps)))
            print('  %-4s %-14s cl82 %.2f cl11 %.2f dbl %.4f r21 %.3f wp %.3f'
                  % (name, str(r4(param)), rows[-1]['mean']['cl82'],
                     rows[-1]['mean']['cl11'], rows[-1]['mean']['doubleton'],
                     rows[-1]['mean']['r21'], rows[-1]['mean']['wp']))
        out[name] = rows
    save('e02_mechanisms', out)
    return out


def norm(s):
    """One nested score_page result, flattened."""
    return dict(cl82=s['cluster']['82'], cl11=s['cluster']['11'],
                cl41=s['cluster']['41'], cl164=s['cluster']['164'],
                types=s['types'], hapax=s['hapax'], doubleton=s['doubleton'],
                r21=s['bins'][2] / s['bins'][1], top10=s['top10_share'],
                kink=math.log(s['bins'][2]) - 0.5 * (math.log(s['bins'][1]) +
                                                     math.log(s['bins'][3])),
                wp=s['within_page']['share'],
                obs82=s['cluster_obs']['82'],
                rpage=s['two_level']['ratio_page'],
                rsec=s['two_level']['ratio_sec'],
                rpw=s['two_level']['ratio_pw'],
                same_sec=s['two_level']['same_sec'],
                bins={k: s['bins'][k] for k in s['bins']},
                page_curve=s['page_curve'],
                dist={k: s['dist'][k] for k in s['dist']},
                **{'d%d' % t: s['dist']['ratio_%d' % t] for t in X.DIST_T})


def agg(reps):
    reps = [norm(r) if 'cluster' in r else r for r in reps]
    keys = ('cl82', 'cl11', 'cl41', 'cl164', 'types', 'hapax', 'doubleton',
            'r21', 'kink', 'wp', 'top10', 'rpage', 'rsec', 'rpw', 'same_sec')
    d = {k: mean_of([r[k] for r in reps]) for k in keys}
    d['obs82'] = mean_of([r['obs82'] for r in reps])
    for t in X.DIST_T:
        d['d%d' % t] = mean_of([r['d%d' % t] for r in reps])
    d['bins'] = {k: mean_of([r['bins'][k] for r in reps]) for k in range(1, 14)}
    d['page_curve'] = [
        dict(lo=b['lo'], hi=b['hi'],
             obs=mean_of([r['page_curve'][i]['obs'] for r in reps]),
             ratio=mean_of([r['page_curve'][i]['ratio'] for r in reps]))
        for i, b in enumerate(reps[0]['page_curve'])]
    return d


def flat_score(s, tag=None):
    return dict(cl82=s['cluster']['82'], cl11=s['cluster']['11'],
                cl41=s['cluster']['41'], types=s['types'], hapax=s['hapax'],
                doubleton=s['doubleton'],
                r21=s['bins'][2] / s['bins'][1],
                kink=math.log(s['bins'][2]) - 0.5 * (math.log(s['bins'][1]) +
                                                     math.log(s['bins'][3])),
                wp=s['within_page']['share'],
                **{'d%d' % t: s['dist']['ratio_%d' % t] for t in X.DIST_T})


def patch_score(fn):
    """score_page returns nested dicts; flat_score wants the flat view."""
    def wrap(*a, **k):
        return flat_score(fn(*a, **k))
    return wrap


# ---------------------------------------------------------------------------
# e03: the test that separates them
# ---------------------------------------------------------------------------

SLICES = {
    'm1c': [0.001, 0.002, 0.003, 0.004, 0.005, 0.008, 0.012, 0.02],
    'm1d': [0.002, 0.003, 0.005, 0.008, 0.01, 0.02],
    'm2': [(0.002, 30), (0.003, 30), (0.004, 30), (0.005, 30), (0.008, 30)],
    'm3': [(0.3, 8, 120), (0.6, 8, 120), (0.9, 8, 120), (1.0, 8, 120)],
    'm4': [1e3, 3e3, 5e3, 7e3, 1e4],
    'm6c': [0.01, 0.02, 0.03, 0.04, 0.05, 0.06],
    'm6d': [0.01, 0.02, 0.03, 0.04],
}


def e03():
    """The test that separates the mechanisms: fit each one to the corpus's own
    page clustering ratio, then read the rest.  A page-scale process raises the
    short and middle distances (100, 300) and leaves the section distances
    (1000, 3000) alone; a section-scale process does the opposite; a window
    process puts its whole excess below the window; a per-page tilt distorts the
    count distribution and is excluded on that."""
    c = corpus('ZL')
    bs = base_streams(c)
    out = {}
    for name in ('m1c', 'm1d', 'm2', 'm3', 'm4', 'm6c', 'm6d'):
        rows = []
        for param in SLICES[name]:
            reps = []
            for bi, (seed, base) in enumerate(bs):
                prepd = prep(c, base)
                for k in range(REPS):
                    reps.append(run_mech(name, param, c, base, prepd,
                                         2000 + 17 * k + bi))
            rows.append(dict(param=r4(param), mean=agg(reps)))
        fit = interpolate(rows, 'cl82', TARGET['cl82'])
        out[name] = dict(rows=rows, fit82=fit,
                         max_cl82=max(r['mean']['cl82'] for r in rows))
        if fit:
            print('%-4s param %-18s d10 %.2f d30 %.2f d100 %.2f d300 %.2f '
                  'd1000 %.2f d3000 %.2f | dbl %.4f r21 %.3f cl11 %.2f types %d'
                  % (name, str(fit['param']), fit['d10'], fit['d30'],
                     fit['d100'], fit['d300'], fit['d1000'], fit['d3000'],
                     fit['doubleton'], fit['r21'], fit['cl11'], fit['types']))
        else:
            print('%-4s cannot reach cl82 %.2f (max %.2f)'
                  % (name, TARGET['cl82'], out[name]['max_cl82']))
    save('e03_discrim', out)
    return out


def interpolate(rows, key, target):
    """Interpolate a score between the two grid points that bracket `target` on
    `key`.  The parameter is carried through as a label, so tuple grids work."""
    rows = sorted(rows, key=lambda r: r['mean'][key])
    for i in range(len(rows) - 1):
        a, b = rows[i], rows[i + 1]
        ma, mb = a['mean'], b['mean']
        if ma[key] <= target <= mb[key] and mb[key] > ma[key]:
            f = (target - ma[key]) / (mb[key] - ma[key])
            out = {}
            for k, v in ma.items():
                w = mb.get(k)
                if isinstance(v, (int, float)) and isinstance(w, (int, float)):
                    out[k] = v + f * (w - v)
            out['param'] = ('between %s and %s' % (a['param'], b['param']))
            out['bracket'] = [a['param'], b['param']]
            out['f'] = f
            return out
    return None


# ---------------------------------------------------------------------------
# e04: the two-scale fit
# ---------------------------------------------------------------------------

def two_scale(prepd, base, ps, pp, seed):
    rng = np.random.default_rng(seed)
    f2 = m6_memory(prepd['flat'], prepd['tpo'], prepd['roles'], prepd['sect'],
                   ps, rng, 'count')
    f2 = X.m1_memory(f2, prepd['tpo'], prepd['roles'], pp, rng, mode='count')
    st = X.reline(f2, base)
    return X.score_page(st['lines'], st['page_of'],
                        sec_of_page_=prepd['sec_of_page'])


PS_GRID = (0.0, 0.010, 0.015, 0.020, 0.025, 0.030, 0.040)
PP_GRID = (0.0, 0.001, 0.002, 0.004, 0.008)
REPS_JOINT = 4
SE_SEC = 0.09          # the section ratio's standard error, from 247 events
SE_PW = 0.54           # page-within-section, from 22 same-page events

TL_POINTS = dict(m1c=0.0045, m1d=0.004, m2=(0.0025, 30), m3=(0.95, 8, 120),
                 m4=5000.0, m6c=0.050, m6d=0.025)


def two_scale_full(prepd, base, ps, pp, seed):
    """The two-scale mechanism, keeping the line structure so that the line
    layer can be scored as well as the page layer."""
    rng = np.random.default_rng(seed)
    f2 = m6_memory(prepd['flat'], prepd['tpo'], prepd['roles'], prepd['sect'],
                   ps, rng, 'count')
    f2 = X.m1_memory(f2, prepd['tpo'], prepd['roles'], pp, rng, mode='count')
    return X.reline(f2, base)


def cell(c, bs, ps, pp, reps, seed0):
    sc, ll = [], []
    for bi, (s_, base) in enumerate(bs):
        prepd = prep(c, base)
        for k in range(reps):
            st = two_scale_full(prepd, base, ps, pp, seed0 + 17 * k + bi)
            sc.append(X.score_page(st['lines'], st['page_of'],
                                   sec_of_page_=prepd['sec_of_page']))
            ll.append(X.line_layer(st['lines']))
    g = agg(sc)
    g['line'] = {k: mean_of([x[k] for x in ll]) for k in ll[0]}
    g['sd'] = {k: statistics.pstdev([norm(x)[k] for x in sc]) for k in
               ('rpage', 'rsec', 'rpw', 'cl82', 'doubleton', 'r21')}
    g['reps'] = len(sc)
    return g


def e04(c=None, tag='ZL', name='e04_joint', reps=REPS_JOINT):
    c = c or corpus('ZL')
    bs = base_streams(c)
    real = real_scores(c)
    tl = real['two_level']
    tsec = tl['ratio_sec']
    tpw = tl['ratio_pw']
    grid = {}
    for ps in PS_GRID:
        for pp in PP_GRID:
            g = cell(c, bs, ps, pp, reps, 3000)
            grid['%.4f|%.4f' % (ps, pp)] = g
            print('  ps %.4f pp %.4f | sec %.2f pw %.2f PAGE %.2f | cl82 %.2f '
                  'dbl %.4f r21 %.3f types %d hapax %.3f d100 %.2f d300 %.2f '
                  'd1000 %.2f' % (ps, pp, g['rsec'], g['rpw'], g['rpage'],
                                  g['cl82'], g['doubleton'], g['r21'],
                                  g['types'], g['hapax'], g['d100'], g['d300'],
                                  g['d1000']))
    best = min(grid.items(), key=lambda kv: (
        (kv[1]['rsec'] - tsec) / SE_SEC) ** 2 + ((kv[1]['rpw'] - tpw) / SE_PW) ** 2)
    out = dict(tag=tag, grid=grid, real=dict(two_level=tl,
                                             cluster=real['cluster'],
                                             doubleton=real['doubleton'],
                                             hapax=real['hapax'],
                                             types=real['types'],
                                             r21=real['bins'][2] / real['bins'][1],
                                             wp=real['within_page']['share'],
                                             dist=real['dist'],
                                             line=real['line'],
                                             bins=real['bins']),
               best=dict(key=best[0], score=best[1]),
               target=dict(rsec=tsec, rpw=tpw))
    save(name, out)
    g = best[1]
    print('%s FIT %s' % (tag, best[0]))
    print('  ratio_sec %.2f (real %.2f)  ratio_pw %.2f (real %.2f)  '
          'PAGE %.2f (real %.2f, arithmetic blocks %.2f vs %.2f)'
          % (g['rsec'], tsec, g['rpw'], tpw, g['rpage'], tl['ratio_page'],
             g['cl82'], real['cluster']['82']))
    print('  doubleton %.4f (%.4f)  r21 %.3f (%.3f)  wp %.3f (%.3f)  '
          'types %d (%d)  hapax %.3f (%.3f)'
          % (g['doubleton'], real['doubleton'], g['r21'],
             real['bins'][2] / real['bins'][1], g['wp'],
             real['within_page']['share'], g['types'], real['types'],
             g['hapax'], real['hapax']))
    print('  profile model ' + ' '.join('d%d %.2f/%.2f' % (
        t, g['d%d' % t], real['dist']['ratio_%d' % t]) for t in X.DIST_T))
    print('  line model %s' % {k: round(v, 3) for k, v in g['line'].items()})
    print('  line real  %s' % {k: round(v, 3) for k, v in real['line'].items()})
    print('  sd %s' % {k: round(v, 2) for k, v in g['sd'].items()})
    return out


def e09():
    """Every mechanism at the parameter that matches the corpus's page
    clustering, scored on the two-level decomposition.  This is the table the
    brief's second question asks for: which scale does each mechanism work at."""
    c = corpus('ZL')
    bs = base_streams(c)
    real = real_scores(c)
    out = dict(real=dict(two_level=real['two_level'],
                         cluster=real['cluster'],
                         doubleton=real['doubleton'],
                         hapax=real['hapax'], types=real['types'],
                         r21=real['bins'][2] / real['bins'][1],
                         wp=real['within_page']['share'],
                         **{'d%d' % t: real['dist']['ratio_%d' % t]
                            for t in X.DIST_T}))
    for name, param in TL_POINTS.items():
        reps = []
        for bi, (seed, base) in enumerate(bs):
            prepd = prep(c, base)
            for k in range(4):
                reps.append(run_mech(name, param, c, base, prepd, 9000 + 17 * k + bi))
        g = agg(reps)
        out[name] = dict(param=r4(param), score=g)
        print('%-4s %-14s sec %.2f pw %.2f page %.2f | cl82 %.2f dbl %.4f '
              'r21 %.3f types %d hapax %.3f d10 %.1f d30 %.1f d100 %.2f '
              'd300 %.2f d1000 %.2f d3000 %.2f'
              % (name, str(r4(param)), g['rsec'], g['rpw'], g['rpage'],
                 g['cl82'], g['doubleton'], g['r21'], g['types'], g['hapax'],
                 g['d10'], g['d30'], g['d100'], g['d300'], g['d1000'],
                 g['d3000']))
    save('e09_twolevel', out)
    return out


# ---------------------------------------------------------------------------
# e05: the doubleton arithmetic
# ---------------------------------------------------------------------------

def e05():
    """How many within-page doubletons would it take to lift r21 to the corpus's
    0.160, and what does that do to the clustering ratio?  This is wave 9's
    paradox, computed on a generative base instead of a deformation."""
    c = corpus('ZL')
    bs = base_streams(c)
    base = bs[0][1]
    prepd = prep(c, base)
    s = X.score_page(base['lines'], base['page_of'])
    n1, n2 = s['bins'][1], s['bins'][2]
    need = (TARGET['r21'] * n1 - n2) / (1 + TARGET['r21'])
    exp = W12.block_clustering(prepd['flat'], 82)['expected']
    out = dict(base=dict(n1=n1, n2=n2, r21=n2 / n1,
                         cl82=s['cluster']['82'],
                         obs=s['cluster_obs']['82'], exp=exp),
               corpus=dict(n1=3288, n2=526,
                           r21=TARGET['r21'], obs=17, exp=0.01215),
               conversions_to_r21=need,
               cl82_if_converted=(s['cluster_obs']['82'] + need) /
               ((n2 + need) * exp),
               corpus_same_page_per_doubleton=17 / 526)
    # and the two single-statistic fits on the one-parameter page mechanism
    rows = []
    for pi in GRID['m1c']:
        reps = []
        for bi, (seed, b) in enumerate(bs):
            p2 = prep(c, b)
            for k in range(REPS):
                reps.append(run_mech('m1c', pi, c, b, p2, 4000 + 17 * k + bi))
        rows.append(dict(param=pi, mean=agg(reps)))
    out['m1c_rows'] = rows
    out['fit_cl82'] = interpolate(rows, 'cl82', TARGET['cl82'])
    out['fit_dbl'] = interpolate(rows, 'doubleton', TARGET['dbl'])
    save('e05_arith', out)
    print('e05 base n1 %d n2 %d r21 %.3f obs82 %d exp %.5f' % (
        n1, n2, n2 / n1, s['cluster_obs']['82'], exp))
    print('e05 conversions to r21 0.160: %.1f  -> cl82 %.1f' % (
        need, out['cl82_if_converted']))
    if out['fit_cl82']:
        print('e05 m1c fitted to cl82: pi %s dbl %.4f r21 %.3f cl11 %.2f' % (
            out['fit_cl82']['param'], out['fit_cl82']['doubleton'],
            out['fit_cl82']['r21'], out['fit_cl82']['cl11']))
    if out['fit_dbl']:
        print('e05 m1c fitted to dbl:  pi %s cl82 %.2f r21 %.3f' % (
            out['fit_dbl']['param'], out['fit_dbl']['cl82'],
            out['fit_dbl']['r21']))
    return out


# ---------------------------------------------------------------------------
# e06: the second transcription
# ---------------------------------------------------------------------------

PS_GRID_IT = (0.015, 0.025, 0.035, 0.045)
PP_GRID_IT = (0.0, 0.002)


def e06():
    global PS_GRID, PP_GRID
    PS_GRID, PP_GRID = PS_GRID_IT, PP_GRID_IT
    c = corpus('IT')
    return e04(c=c, tag='IT2a', name='e06_it2a')


# ---------------------------------------------------------------------------
# e07: exchangeable nulls
# ---------------------------------------------------------------------------

def e07():
    """What each statistic looks like when the mechanism is applied to a
    stream whose page labels are permuted, and when the corpus's own pages are
    shuffled.  Every positive claim in this lane needs one."""
    c = corpus('ZL')
    bs = base_streams(c)
    base = bs[0][1]
    prepd = prep(c, base)
    out = {}
    # (a) permute the section labels over pages: the section mechanism then has
    #     nothing real to return to and its section effect is the noise floor
    pages = list(dict.fromkeys(c['page_of']))
    rng = np.random.default_rng(9)
    sec_of_page = {}
    for p, s in zip(c['page_of'], c['sec_of']):
        sec_of_page[p] = s
    perm = [pages[i] for i in rng.permutation(len(pages))]
    shuffled = {p: sec_of_page[q] for p, q in zip(pages, perm)}
    sect_perm = [shuffled[p] for p in prepd['tpo']]
    for ps in (0.02,):
        reps = []
        for k in range(REPS):
            rng2 = np.random.default_rng(5000 + k)
            f2 = m6_memory(prepd['flat'], prepd['tpo'], prepd['roles'],
                           sect_perm, ps, rng2, 'count')
            st = X.reline(f2, base)
            reps.append(flat_score(X.score_page(
                st['lines'], st['page_of'], sec_of_page_=prepd['sec_of_page'])))
        out['section_permuted_ps%.3f' % ps] = {
            k: mean_of([r[k] for r in reps]) for k in reps[0]}
    # (b) the same for the page mechanism with the page labels permuted over
    #     tokens at the same block sizes: it can only return to its own page
    for pp in (0.002,):
        reps = []
        for k in range(REPS):
            rng2 = np.random.default_rng(6000 + k)
            f2 = X.m1_memory(prepd['flat'], prepd['tpo'], prepd['roles'], pp,
                             rng2)
            st = X.reline(f2, base)
            reps.append(flat_score(X.score_page(
                st['lines'], st['page_of'], sec_of_page_=prepd['sec_of_page'])))
        out['page_memory_pp%.3f' % pp] = {k: mean_of([r[k] for r in reps])
                                          for k in reps[0]}
    # (c) exchangeable null for the corpus's own clustering: 30 shuffles within
    #     page, which keeps page composition and destroys order
    r = []
    for k in range(30):
        w = X.null_within_page(c['lines'], c['page_of'],
                               np.random.default_rng(7000 + k))
        s = X.score_page(w['lines'], w['page_of'],
                         sec_of_page_=dict(zip(c['page_of'], c['sec_of'])))
        r.append(flat_score(s))
    out['corpus_within_page_shuffle'] = {
        k: mean_of([x[k] for x in r]) for k in r[0]}
    save('e07_nulls', out)
    print('e07', json.dumps(r4(out), indent=1)[:1400])
    return out


# ---------------------------------------------------------------------------
# e08: the parameter accounting
# ---------------------------------------------------------------------------

def e08():
    e4 = json.load(open(os.path.join(DATA, 'e04_joint.json'), encoding='utf-8'))
    b = e4['best']
    out = dict(
        best_key=b['key'],
        score=b['score'],
        rows=[
            dict(model='S2 (wave 12 base)', fitted=2, estimated='3 character models',
                 cl82=1.26, cl11=0.97, dbl=0.101, types=5791, hapax=0.735),
            dict(model='M1 page memory', fitted=1, estimated='none',
                 note='returns to the page\'s own earlier words'),
            dict(model='M2 window memory', fitted=2, estimated='none',
                 note='returns to the last W words of the page'),
            dict(model='M3 concept segments', fitted=3, estimated='sampled vocabularies',
                 note='K segments, C forms each'),
            dict(model='M4 page tilt', fitted=1, estimated='Dirichlet per page',
                 note='alpha'),
            dict(model='M6 section memory', fitted=1, estimated='none',
                 note='returns to the section\'s own earlier words'),
            dict(model='M6+M1 (the fit)', fitted=2, estimated='none',
                 note='two rates, two scales'),
        ])
    save('e08_params', out)
    return out


# ---------------------------------------------------------------------------

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd in ('instrument', 'all'):
        e01()
    if cmd in ('mechanisms', 'all'):
        e02()
    if cmd in ('discrim', 'all'):
        e03()
    if cmd in ('joint', 'all'):
        e04()
    if cmd in ('arith', 'all'):
        e05()
    if cmd in ('it', 'all'):
        e06()
    if cmd in ('nulls', 'all'):
        e07()
    if cmd in ('params', 'all'):
        e08()
    if cmd in ('twolevel', 'all'):
        e09()


if __name__ == '__main__':
    main()
