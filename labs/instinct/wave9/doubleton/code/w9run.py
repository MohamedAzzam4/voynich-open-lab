#!/usr/bin/env python3
"""Wave 9 lane B: the doubleton deficit.  Eight experiments, one JSON each.

    python3 w9run.py e01   # the count distribution, 24 real corpora + both readings
    python3 w9run.py e02   # localisation: one bin or a shift, and the regressions
    python3 w9run.py e03   # size and window: 441 real windows at the same size
    python3 w9run.py e04   # the clustering spectrum at page, section and half scale
    python3 w9run.py e05   # the decisive split: within-page vs cross-page types
    python3 w9run.py e06   # the four candidate processes, one parameter each
    python3 w9run.py e07   # cross-transcription and the Currier A replication
    python3 w9run.py e08   # sections and hands
    python3 w9run.py all
"""
import os
import sys
from collections import Counter

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w9lib as W9                      # noqa: E402
import w8lib as L                       # noqa: E402
import corpus_disc as CD                # noqa: E402
import vparse                           # noqa: E402


# ---------------------------------------------------------------------------
def e01():
    """The count distribution of every corpus, bin by bin."""
    C = W9.corpora()
    rows = {t: W9.count_stats(ln) for t, ln in C.items()}
    keys = ['hapax', 'doubleton', 'tripleton'] + ['s%d' % k for k in range(4, 13)] + ['s13']
    env = [W9.envelope(rows, k) for k in keys]
    tab = []
    for t in sorted(rows, key=lambda x: rows[x]['doubleton']):
        r = rows[t]
        tab.append([t, r['tokens'], r['types'], r['n1'], r['n2'], r['n3']] +
                   [round(r[k], 4) for k in keys])
    W9.csv('e01_distribution.csv',
           ['corpus', 'tokens', 'types', 'n1', 'n2', 'n3'] + keys, tab)
    W9.save('e01_distribution.json', dict(rows=rows, envelope=env))
    print('e01  doubleton share: ZL %.4f  IT %.4f  real %.4f-%.4f (median %.4f)'
          % (rows['voynich']['doubleton'], rows['it2a']['doubleton'],
             env[1]['real_min'], env[1]['real_max'], env[1]['real_median']))
    for e in env:
        print('     %-10s ZL %.4f  rank %2d/%d  %s'
              % (e['key'], e['zl'], e['rank'], e['of'],
                 'inside' if e['inside'] else 'OUTSIDE'))
    return rows


# ---------------------------------------------------------------------------
def e02(rows):
    """Is it one bin out of place or a shift across several?"""
    keys = ['r21', 'r32', 'r43', 'kink']
    env = [W9.envelope(rows, k) for k in keys]
    real = [t for t in rows if t not in W9.MANU]

    # does anything else predict the doubleton share?  least squares on the 24
    def reg(y, xs):
        X = np.array([[rows[t][k] for k in xs] + [1.0] for t in real])
        Y = np.array([rows[t][y] for t in real])
        b = np.linalg.lstsq(X, Y, rcond=None)[0]
        resid = Y - X @ b
        r2 = 1 - resid @ resid / ((Y - Y.mean()) @ (Y - Y.mean()))
        sd = float(np.std(resid, ddof=len(xs) + 1))
        out = dict(predictors=xs, coefs=[float(v) for v in b], r2=float(r2),
                   resid_sd=sd)
        for tag in ('voynich', 'it2a'):
            x = np.array([rows[tag][k] for k in xs] + [1.0])
            p = float(x @ b)
            out[tag] = dict(predicted=p, observed=rows[tag]['doubleton'],
                            residual=rows[tag]['doubleton'] - p,
                            z=(rows[tag]['doubleton'] - p) / sd)
        return out
    regs = [reg('doubleton', ['hapax']), reg('doubleton', ['hapax', 'types']),
            reg('doubleton', ['types']), reg('doubleton', ['hapax', 'top10'])]

    corr = {}
    for a in ('doubleton', 'hapax', 'tripleton', 'kink', 'r21'):
        corr[a] = {b: float(np.corrcoef([rows[t][a] for t in real],
                                        [rows[t][b] for t in real])[0, 1])
                   for b in ('doubleton', 'hapax', 'tripleton', 'kink', 'r21', 'types')}
    tab = [[t, rows[t]['n1'], rows[t]['n2'], rows[t]['n3'], rows[t]['n4'],
            round(rows[t]['r21'], 4), round(rows[t]['r32'], 4), round(rows[t]['r43'], 4),
            round(rows[t]['kink'], 4)] for t in sorted(rows, key=lambda x: rows[x]['kink'])]
    W9.csv('e02_localise.csv', ['corpus', 'n1', 'n2', 'n3', 'n4', 'r21', 'r32', 'r43', 'kink'], tab)
    W9.save('e02_localise.json', dict(envelope=env, regressions=regs, corr=corr))
    print('e02  localisation')
    for e in env:
        print('     %-5s ZL %+.4f rank %2d/%d | IT %+.4f' % (e['key'], e['zl'], e['rank'], e['of'], e['it']))
    for r in regs:
        print('     dbl ~ %-18s R2 %.3f  ZL %+.2f SD  IT %+.2f SD'
              % (','.join(r['predictors']), r['r2'], r['voynich']['z'], r['it2a']['z']))
    return dict(envelope=env, regressions=regs, corr=corr)


# ---------------------------------------------------------------------------
def e03():
    """Size and window: how much of the deficit is a sampling effect."""
    C = W9.corpora()
    real = [t for t in C if t not in W9.MANU]
    full = W9.full_texts()
    flat = {t: W9.tokens(ln) for t, ln in C.items()}

    per = {}
    for t in real:
        ws = W9.windows(full[t], W9.N, 20)
        ss = [W9.count_stats(W9.reline(w, [])) if False else _cs(w) for w in ws]
        per[t] = dict(nwin=len(ws),
                      doubleton=[s['doubleton'] for s in ss],
                      kink=[s['kink'] for s in ss],
                      hapax=[s['hapax'] for s in ss])
    alld = [x for t in real for x in per[t]['doubleton']]
    allk = [x for t in real for x in per[t]['kink']]
    zl = _cs(flat['voynich'])
    it = _cs(flat['it2a'])
    med_spread_d = float(np.median([max(per[t]['doubleton']) - min(per[t]['doubleton']) for t in real]))
    med_spread_k = float(np.median([max(per[t]['kink']) - min(per[t]['kink']) for t in real]))
    med_sd_d = float(np.median([np.std(per[t]['doubleton']) for t in real]))
    med_sd_k = float(np.median([np.std(per[t]['kink']) for t in real]))

    # the size curve: the same statistic at a quarter, half and full size
    sizes = [5786, 11571, W9.N]
    curve = {}
    for sz in sizes:
        curve[sz] = {}
        for t in real:
            ws = W9.windows(full[t], sz, 20)
            ss = [_cs(w) for w in ws]
            curve[sz][t] = dict(doubleton=float(np.median([s['doubleton'] for s in ss])),
                                kink=float(np.median([s['kink'] for s in ss])),
                                lo=float(min(s['doubleton'] for s in ss)),
                                hi=float(max(s['doubleton'] for s in ss)))
        for tag in ('voynich', 'it2a'):
            ws = W9.windows(flat[tag], sz, 20)
            ss = [_cs(w) for w in ws]
            curve[sz][tag] = dict(doubleton=float(np.median([s['doubleton'] for s in ss])),
                                  kink=float(np.median([s['kink'] for s in ss])),
                                  lo=float(min(s['doubleton'] for s in ss)),
                                  hi=float(max(s['doubleton'] for s in ss)))

    tab = [[t, per[t]['nwin'],
            round(float(np.median(per[t]['doubleton'])), 4),
            round(min(per[t]['doubleton']), 4), round(max(per[t]['doubleton']), 4),
            round(med_spread_d if t == real[0] else max(per[t]['doubleton']) - min(per[t]['doubleton']), 4),
            round(float(np.median(per[t]['kink'])), 3),
            round(min(per[t]['kink']), 3), round(max(per[t]['kink']), 3)] for t in sorted(real)]
    W9.csv('e03_windows.csv', ['corpus', 'windows', 'doubleton_med', 'doubleton_min',
                               'doubleton_max', 'spread', 'kink_med', 'kink_min', 'kink_max'], tab)
    W9.save('e03_windows.json', dict(per_corpus=per, zl=zl, it=it,
                                     all_doubleton=alld, all_kink=allk,
                                     median_spread_doubleton=med_spread_d,
                                     median_spread_kink=med_spread_k,
                                     median_sd_doubleton=med_sd_d,
                                     median_sd_kink=med_sd_k,
                                     size_curve={str(k): v for k, v in curve.items()}))
    print('e03  %d real windows at %d tokens: doubleton %.4f-%.4f, kink %+.3f to %+.3f'
          % (len(alld), W9.N, min(alld), max(alld), min(allk), max(allk)))
    print('     ZL %.4f / %+.3f   IT %.4f / %+.3f' % (zl['doubleton'], zl['kink'], it['doubleton'], it['kink']))
    print('     median within-corpus window spread: doubleton %.4f, kink %.3f'
          % (med_spread_d, med_spread_k))
    print('     median within-corpus window SD:     doubleton %.4f, kink %.3f' % (med_sd_d, med_sd_k))
    for sz in sizes:
        rv = [curve[sz][t]['doubleton'] for t in real]
        print('     size %6d: real doubleton %.4f-%.4f (med %.4f)  ZL %.4f  IT %.4f'
              % (sz, min(rv), max(rv), float(np.median(rv)),
                 curve[sz]['voynich']['doubleton'], curve[sz]['it2a']['doubleton']))
    return dict(med_spread_d=med_spread_d, med_spread_k=med_spread_k,
                min_d=min(alld), max_d=max(alld), zl=zl, it=it)


def _cs(flat):
    """count_stats on a flat token list."""
    return W9.quick_stats(flat)


# ---------------------------------------------------------------------------
def e04():
    """Where rare types recur: the clustering spectrum."""
    C = W9.corpora()
    flat = {t: W9.tokens(ln) for t, ln in C.items()}
    real = [t for t in C if t not in W9.MANU]
    scales = [(82, 'page'), (8, 'section'), (2, 'half')]
    rows = {}
    for t in flat:
        rows[t] = {lab: W9.clustering(flat[t], nb) for nb, lab in scales}
    tab = []
    for t in sorted(rows, key=lambda x: rows[x]['page']['ratio']):
        tab.append([t] + [round(rows[t][lab]['ratio'], 3) for _, lab in scales] +
                   [round(100 * rows[t][lab]['same_share'], 2) for _, lab in scales])
    W9.csv('e04_clustering.csv',
           ['corpus', 'page_ratio', 'section_ratio', 'half_ratio',
            'page_same_pct', 'section_same_pct', 'half_same_pct'], tab)
    env = {}
    for _, lab in scales:
        rr = {t: dict(**rows[t][lab], doubleton=1.0) for t in rows}
        env[lab] = W9.envelope({t: {'x': rows[t][lab]['ratio']} for t in rows}, 'x')
    # does the clustering ratio predict the doubleton share?
    st = {t: W9.count_stats(C[t]) for t in C}
    reg = {}
    for _, lab in scales:
        x = np.array([rows[t][lab]['ratio'] for t in real])
        y = np.array([st[t]['doubleton'] for t in real])
        b = np.polyfit(x, y, 1)
        resid = y - np.polyval(b, x)
        sd = float(np.std(resid, ddof=2))
        r2 = 1 - resid @ resid / ((y - y.mean()) @ (y - y.mean()))
        reg[lab] = dict(slope=float(b[0]), r2=float(r2), resid_sd=sd,
                        zl_z=float((st['voynich']['doubleton'] - np.polyval(b, rows['voynich'][lab]['ratio'])) / sd),
                        it_z=float((st['it2a']['doubleton'] - np.polyval(b, rows['it2a'][lab]['ratio'])) / sd))
    W9.save('e04_clustering.json', dict(rows=rows, envelope=env, regressions=reg))
    print('e04  clustering of doubletons, observed over chance')
    for _, lab in scales:
        e = env[lab]
        print('     %-8s ZL %.2f rank %2d/%d | IT %.2f | real %.2f-%.2f (median %.2f)'
              % (lab, e['zl'], e['rank'], e['of'], e['it'], e['real_min'],
                 e['real_max'], e['real_median']))
    for lab, r in reg.items():
        print('     dbl ~ %-8s ratio: R2 %.3f  ZL %+.2f SD' % (lab, r['r2'], r['zl_z']))
    return rows


# ---------------------------------------------------------------------------
def e05():
    """The decisive split, and the arithmetic of the deficit."""
    C = W9.corpora()
    flat = {t: W9.tokens(ln) for t, ln in C.items()}
    real = [t for t in C if t not in W9.MANU]
    rows = {t: W9.page_split(flat[t], 82) for t in flat}
    # robustness: other page sizes, and the manuscript's own page boundaries
    robust = {}
    for nb in (41, 82, 164, 328):
        robust[nb] = {t: W9.page_split(flat[t], nb)['dbl_same_share'] for t in flat}
    own = _own_pages()
    for tag, (pages, nbg) in own.items():
        flat_own = [w for page in pages for ln in page for w in ln]
        per = {}
        for i, page in enumerate(pages):
            for ln in page:
                for w in ln:
                    per.setdefault(w, set()).add(i)
        cnt = Counter(flat_own)
        dbl = [w for w, c in cnt.items() if c == 2]
        robust['own_%s' % tag] = dict(dbl_same_share=sum(1 for w in dbl if len(per[w]) == 1) / len(dbl),
                                      doubletons=len(dbl))

    # the arithmetic: what the doubleton share would be at a real corpus's
    # within-page share, holding the type count fixed
    zl = rows['voynich']
    med = float(np.median([rows[t]['dbl_same_share'] for t in real]))
    lo = min(rows[t]['dbl_same_share'] for t in real)
    deficit = 0.1208 * zl['types'] - zl['doubletons']
    decomp = dict(observed=zl['doubletons'], types=zl['types'],
                  share=zl['doubletons'] / zl['types'],
                  need_for_0_1208=0.1208 * zl['types'], deficit=deficit,
                  real_median_same_share=med, real_min_same_share=lo,
                  zl_same_share=zl['dbl_same_share'],
                  at_median=dict(same=med * zl['doubletons'],
                                 doubletons=zl['doubletons'] + med * zl['doubletons'] - zl['dbl_same'],
                                 share=(zl['doubletons'] + med * zl['doubletons'] - zl['dbl_same']) / zl['types']),
                  at_min=dict(share=(zl['doubletons'] + lo * zl['doubletons'] - zl['dbl_same']) / zl['types']))
    decomp['at_median']['closed'] = (decomp['at_median']['share'] - decomp['share']) / (0.1208 - decomp['share'])

    # cross-page doubleton share, which is the same statistic with the
    # within-page pairs taken out
    for t in rows:
        rows[t]['cross_share'] = (rows[t]['doubletons'] - rows[t]['dbl_same']) / rows[t]['types']
    env_cross = W9.envelope(rows, 'cross_share')
    env_same = W9.envelope(rows, 'dbl_same_share')

    tab = [[t, rows[t]['types'], rows[t]['A'], rows[t]['B'],
            round(rows[t]['A_share'], 4), round(rows[t]['B_share'], 4),
            rows[t]['doubletons'], rows[t]['dbl_same'],
            round(rows[t]['dbl_same_share'], 4), round(rows[t]['cross_share'], 4),
            round(rows[t]['A_mean'], 2), round(rows[t]['B_mean'], 2)]
           for t in sorted(rows, key=lambda x: rows[x]['dbl_same_share'])]
    W9.csv('e05_split.csv', ['corpus', 'types', 'A_within_page', 'B_cross_page',
                             'A_share', 'B_share', 'doubletons', 'dbl_same_page',
                             'dbl_same_share', 'cross_page_share', 'A_mean', 'B_mean'], tab)
    rob = {}
    for k, v in robust.items():
        if isinstance(v, dict) and 'voynich' in v:
            rv = [v[t] for t in real]
            rob[k] = dict(zl=v['voynich'], it=v['it2a'],
                          rank=int(sum(1 for x in rv if x < v['voynich'])) + 1,
                          of=len(rv) + 1, real_min=min(rv), real_max=max(rv))
        else:
            rob[k] = dict(zl=v['dbl_same_share'], it=None, rank=None, of=None,
                          real_min=None, real_max=None)
    decomp['own_page_share'] = robust['own_voynich']['dbl_same_share']
    decomp['own_page_share_it'] = robust['own_it2a']['dbl_same_share']

    W9.save('e05_split.json', dict(rows=rows, robustness={str(k): v for k, v in rob.items()},
                                   decomposition=decomp, env_same=env_same, env_cross=env_cross))
    print('e05  within-page share of doubletons')
    print('     ZL %.4f (rank %d/%d)  IT %.4f  real %.4f-%.4f median %.4f'
          % (env_same['zl'], env_same['rank'], env_same['of'], env_same['it'],
             env_same['real_min'], env_same['real_max'], env_same['real_median']))
    print('     cross-page doubleton share: ZL %.4f rank %d/%d, real min %.4f'
          % (env_cross['zl'], env_cross['rank'], env_cross['of'], env_cross['real_min']))
    print('     at the real median within-page share ZL would be %.4f, closing %.0f%% of the deficit'
          % (decomp['at_median']['share'], 100 * decomp['at_median']['closed']))
    for k, v in rob.items():
        print('     page size %-11s ZL %.4f  IT %s  real %s-%s  rank %s/%s'
              % (k, v['zl'], ('%.4f' % v['it']) if v['it'] is not None else '-',
                 ('%.4f' % v['real_min']) if v['real_min'] is not None else '-',
                 ('%.4f' % v['real_max']) if v['real_max'] is not None else '-',
                 v['rank'], v['of']))
    return rows


def _own_pages():
    """The manuscript's own page boundaries (ZL3b), and the same for IT2a."""
    out = {}
    p, order = vparse.parse(os.path.join(CD.ROOT, 'data', 'ZL3b-n.txt'))
    meta = {k: dict(lang=p[k]['lang']) for k in order}
    for tag, fn in (('voynich', 'ZL3b-n.txt'), ('it2a', 'IT2a-n.txt')):
        pg = CD.b_pages(os.path.join(CD.ROOT, 'data', fn), meta)
        order2 = [k for k in order if k in pg]
        out[tag] = ([[ln for ln in pg[k]] for k in order2], len(order2))
    return out


# ---------------------------------------------------------------------------
def e06():
    """The four candidate processes, one free parameter each, fitted to 0.1091.

    Each process is a deformation of a real corpus, fitted so the deformed
    corpus has the manuscript's doubleton share, then scored on everything else
    the count distribution and the clustering spectrum say.  A process that
    cannot reach 0.1091 at all, or that reaches it only by leaving the real
    envelope somewhere else, is excluded.
    """
    C = W9.corpora()
    bases = ['german_effi', 'italian', 'spanish', 'latin_conf']
    target = W9.count_stats(C['voynich'])
    manu = {k: target[k] for k in ('hapax', 'doubleton', 'tripleton', 'r21', 'r32',
                                   'kink', 'zipf', 'top10')}
    for k in (4, 5, 6):
        manu['k%d' % k] = target['s%d' % k]
    real = [t for t in C if t not in W9.MANU]
    stat = {t: W9.count_stats(C[t]) for t in C}
    manu['pg_ratio'] = W9.clustering(W9.tokens(C['voynich']), 82)['ratio']
    manu['sec_ratio'] = W9.clustering(W9.tokens(C['voynich']), 8)['ratio']
    env = {}
    for k in ('hapax', 'tripleton', 'k4', 'k5', 'k6', 'r21', 'r32', 'kink', 'zipf', 'top10'):
        def _v(t):
            x = stat[t]
            return x['s' + k[1:]] if k.startswith('k') and k[1:].isdigit() else x[k]
        env[k] = [min(_v(t) for t in real), max(_v(t) for t in real)]
    pg = [W9.clustering(W9.tokens(C[t]), 82)['ratio'] for t in real]
    sec = [W9.clustering(W9.tokens(C[t]), 8)['ratio'] for t in real]
    env['pg_ratio'] = [min(pg), max(pg)]
    env['sec_ratio'] = [min(sec), max(sec)]
    keys = ['hapax', 'tripleton', 'k4', 'k5', 'k6', 'r21', 'r32', 'kink', 'zipf', 'top10',
            'pg_ratio', 'sec_ratio']
    # kink is collinear with the fitted target (r = 0.85 with the doubleton
    # share), so it is reported but not counted as an independent failure
    scored = [k for k in keys if k != 'kink']

    procs = [
        ('page_local_pool', 'break within-page repeats of rare types', 82,
         [0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.55, 0.75, 1.0]),
        ('section_vocabulary', 'break within-section repeats of rare types', 8,
         [0.02, 0.04, 0.06, 0.08, 0.1, 0.15, 0.2, 0.3, 0.5]),
        ('one_off_class', 'a fraction of tokens unique by nature', None,
         [0.005, 0.01, 0.02, 0.03, 0.05, 0.08, 0.12, 0.18]),
        ('larger_vocabulary', 'free form variation on rare types', None,
         [0.005, 0.01, 0.02, 0.03, 0.05, 0.08, 0.12, 0.2, 0.3]),
    ]
    out = {}
    for name, desc, nb, grid in procs:
        out[name] = dict(description=desc, bases={})
        for bs in bases:
            flat = W9.tokens(C[bs])
            pts = []
            for v in grid:
                if name == 'page_local_pool':
                    f2 = W9.suppress(flat, 82, v)
                elif name == 'section_vocabulary':
                    f2 = W9.suppress(flat, 8, v)
                elif name == 'one_off_class':
                    f2 = W9.one_off(flat, v)
                else:
                    f2 = W9.respell(flat, v)
                st = W9.quick_stats(f2)
                st['param'] = v
                pts.append(st)
            out[name]['bases'][bs] = pts

    fits = {}
    for name, desc, nb, grid in procs:
        fits[name] = {}
        for bs, pts in out[name]['bases'].items():
            d = [p['doubleton'] for p in pts]
            hit = None
            for i in range(len(pts) - 1):
                if (d[i] - manu['doubleton']) * (d[i + 1] - manu['doubleton']) <= 0 and d[i] != d[i + 1]:
                    w = (manu['doubleton'] - d[i]) / (d[i + 1] - d[i])
                    prof = {k: pts[i][k] + w * (pts[i + 1][k] - pts[i][k])
                            for k in keys + ['types', 'tokens']}
                    prof['doubleton'] = manu['doubleton']
                    hit = dict(reachable=True,
                               param=pts[i]['param'] + w * (pts[i + 1]['param'] - pts[i]['param']),
                               profile=prof,
                               outside=[k for k in scored if not (env[k][0] <= prof[k] <= env[k][1])])
                    break
            if hit is None:
                ext = pts[-1] if d[-1] < d[0] else pts[0]
                hit = dict(reachable=False, floor=min(d), ceiling=max(d),
                           extreme={k: ext[k] for k in keys + ['types', 'tokens']})
            # the same process, fitted instead to the manuscript's page-scale
            # clustering: what doubleton share does that parameter give?
            g = [p['pg_ratio'] for p in pts]
            hit['cluster_fit'] = None
            for i in range(len(pts) - 1):
                if (g[i] - manu['pg_ratio']) * (g[i + 1] - manu['pg_ratio']) <= 0 and g[i] != g[i + 1]:
                    w = (manu['pg_ratio'] - g[i]) / (g[i + 1] - g[i])
                    hit['cluster_fit'] = dict(
                        param=pts[i]['param'] + w * (pts[i + 1]['param'] - pts[i]['param']),
                        doubleton=pts[i]['doubleton'] + w * (pts[i + 1]['doubleton'] - pts[i]['doubleton']),
                        hapax=pts[i]['hapax'] + w * (pts[i + 1]['hapax'] - pts[i]['hapax']),
                        types=pts[i]['types'] + w * (pts[i + 1]['types'] - pts[i]['types']))
                    break
            fits[name][bs] = hit
        ok = [bs for bs in bases if fits[name][bs]['reachable']]
        fits[name]['summary'] = dict(
            reachable=bool(ok),
            best=min(ok, key=lambda bs: len(fits[name][bs]['outside'])) if ok else None,
            cluster_fits={bs: fits[name][bs].get('cluster_fit') for bs in bases})

    W9.save('e06_processes.json', dict(manuscript=manu, envelope=env,
                                       processes=out, fits=fits))
    print('e06  fitted to a doubleton share of %.4f' % manu['doubleton'])
    print('     manuscript   hapax %.4f trip %.4f k4 %.4f k5 %.4f r21 %.3f kink %+.3f pg %.2f sec %.2f types %d'
          % (manu['hapax'], manu['tripleton'], manu['k4'], manu['k5'], manu['r21'],
             manu['kink'], manu['pg_ratio'], manu['sec_ratio'], target['types']))
    print('     real envelope hapax %.4f-%.4f trip %.4f-%.4f k4 %.4f-%.4f r21 %.3f-%.3f kink %+.3f to %+.3f'
          % (env['hapax'][0], env['hapax'][1], env['tripleton'][0], env['tripleton'][1],
             env['k4'][0], env['k4'][1], env['r21'][0], env['r21'][1],
             env['kink'][0], env['kink'][1]))
    for name in fits:
        sm = fits[name]['summary']
        if not sm['reachable']:
            f0 = fits[name][bases[0]]
            print('     %-19s CANNOT REACH 0.1091 (floor %.4f at the grid edge, types %d)'
                  % (name, f0['floor'], f0['extreme']['types']))
            continue
        bs = sm['best']
        p = fits[name][bs]
        pr = p['profile']
        print('     %-19s base %-12s param %.3f | hapax %.4f trip %.4f k4 %.4f r21 %.3f kink %+.3f pg %.2f sec %.2f types %d | outside %s'
              % (name, bs, p['param'], pr['hapax'], pr['tripleton'], pr['k4'], pr['r21'],
                 pr['kink'], pr['pg_ratio'], pr['sec_ratio'], pr['types'],
                 ','.join(p['outside']) or 'none'))
        cf = p.get('cluster_fit')
        if cf:
            print('     %-19s   fitted to pg %.2f instead: param %.3f -> doubleton %.4f hapax %.4f types %d'
                  % ('', manu['pg_ratio'], cf['param'], cf['doubleton'], cf['hapax'], cf['types']))
    return fits


# ---------------------------------------------------------------------------
def e07():
    """Cross-transcription, and Currier A as a second internal sample."""
    C = W9.corpora()
    zl = W9.count_stats(C['voynich'])
    it = W9.count_stats(C['it2a'])
    flat = {t: W9.tokens(ln) for t, ln in C.items()}
    real = [t for t in C if t not in W9.MANU]

    # Currier A prose: 11,330 tokens, so the null is real corpora at that size
    a_lines = _lang_lines('A')
    a = W9.count_stats(a_lines)
    a_flat = W9.tokens(a_lines)
    a_pg = W9.clustering(a_flat, 82)['ratio']
    a_sec = W9.clustering(a_flat, 8)['ratio']
    a_same = W9.page_split(a_flat, 82)['dbl_same_share']
    size = len(a_flat)
    null = {}
    for t in real:
        if len(flat[t]) < size:
            continue
        ws = W9.windows(flat[t], size, 20)
        ss = [W9.quick_stats(w) for w in ws]
        null[t] = dict(doubleton=[s['doubleton'] for s in ss],
                       hapax=[s['hapax'] for s in ss],
                       kink=[s['kink'] for s in ss],
                       r21=[s['r21'] for s in ss],
                       pg=[W9.clustering(w, 82)['ratio'] for w in ws],
                       same=[W9.page_split(w, 82)['dbl_same_share'] for w in ws])
    env = {}
    for k in ('doubleton', 'hapax', 'kink', 'r21', 'pg', 'same'):
        vals = [x for t in null for x in null[t][k]]
        env[k] = dict(min=float(min(vals)), max=float(max(vals)),
                      median=float(np.median(vals)), of=len(vals))
    arow = dict(doubleton=a['doubleton'], hapax=a['hapax'], kink=a['kink'],
                r21=a['r21'], pg=a_pg, same=a_same, types=a['types'], tokens=a['tokens'])
    arank = {k: dict(value=arow[k], rank=int(sum(1 for t in null for x in null[t][k] if x < arow[k])) + 1,
                     of=env[k]['of'] + 1, inside=env[k]['min'] <= arow[k] <= env[k]['max'])
             for k in ('doubleton', 'hapax', 'kink', 'r21', 'pg', 'same')}

    # the re-reading: every headline statistic on both transcriptions
    pairs = {}
    for k in ('hapax', 'doubleton', 'tripleton', 's4', 's5', 'kink', 'r21', 'r32'):
        pairs[k] = dict(zl=zl[k], it=it[k], gap=abs(zl[k] - it[k]))
    pairs['pg_ratio'] = dict(zl=W9.clustering(flat['voynich'], 82)['ratio'],
                             it=W9.clustering(flat['it2a'], 82)['ratio'])
    pairs['sec_ratio'] = dict(zl=W9.clustering(flat['voynich'], 8)['ratio'],
                              it=W9.clustering(flat['it2a'], 8)['ratio'])
    pairs['same_page'] = dict(zl=W9.page_split(flat['voynich'], 82)['dbl_same_share'],
                              it=W9.page_split(flat['it2a'], 82)['dbl_same_share'])
    for k in pairs:
        if 'gap' not in pairs[k]:
            pairs[k]['gap'] = abs(pairs[k]['zl'] - pairs[k]['it'])

    tab = [[t, round(env['doubleton']['min'], 4), round(env['doubleton']['max'], 4)] for t in []]
    W9.csv('e07_cross.csv', ['statistic', 'zl3b', 'it2a', 'gap'],
           [[k, round(v['zl'], 4), round(v['it'], 4), round(v['gap'], 4)] for k, v in pairs.items()])
    W9.save('e07_cross.json', dict(zl=zl, it=it, pairs=pairs, currier_a=arow,
                                   currier_a_rank=arank, a_null_env=env, a_size=size))
    print('e07  cross-transcription gaps: ' +
          ', '.join('%s %.4f' % (k, v['gap']) for k, v in pairs.items()))
    print('     Currier A at %d tokens: doubleton %.4f rank %d/%d (real %.4f-%.4f)'
          % (size, arow['doubleton'], arank['doubleton']['rank'], arank['doubleton']['of'],
             env['doubleton']['min'], env['doubleton']['max']))
    print('     Currier A same-page share %.4f rank %d/%d (real %.4f-%.4f)'
          % (arow['same'], arank['same']['rank'], arank['same']['of'],
             env['same']['min'], env['same']['max']))
    return pairs


def _lang_lines(lang):
    p, order = vparse.parse(os.path.join(CD.ROOT, 'data', 'ZL3b-n.txt'))
    out = []
    for k in order:
        if p[k]['lang'] != lang:
            continue
        for ln in p[k]['lines']:
            if ln['typ'] == 'P' and ln['words']:
                out.append(ln['words'])
    return out


# ---------------------------------------------------------------------------
def e08():
    """Sections and hands: is the deficit one register's vocabulary?"""
    p, order = vparse.parse(os.path.join(CD.ROOT, 'data', 'ZL3b-n.txt'))
    groups = {
        'B_all': lambda q: q['lang'] == 'B',
        'B_balneological': lambda q: q['lang'] == 'B' and q['illus'] == 'B',
        'B_herbal': lambda q: q['lang'] == 'B' and q['illus'] == 'H',
        'B_stars': lambda q: q['lang'] == 'B' and q['illus'] == 'S',
        'B_text': lambda q: q['lang'] == 'B' and q['illus'] == 'T',
        'A_all': lambda q: q['lang'] == 'A',
    }
    rows = {}
    for name, f in groups.items():
        lines = [[w for w in ln['words']] for k in order if f(p[k])
                 for ln in p[k]['lines'] if ln['typ'] == 'P' and ln['words']]
        if sum(len(x) for x in lines) < 500:
            continue
        flat = W9.tokens(lines)
        s = W9.count_stats(lines)
        s['pg_ratio'] = W9.clustering(flat, 82)['ratio']
        s['same'] = W9.page_split(flat, 82)['dbl_same_share']
        rows[name] = s
    W9.csv('e08_sections.csv', ['section', 'tokens', 'types', 'hapax', 'doubleton',
                                'tripleton', 'kink', 'r21', 'pg_ratio', 'same_page'],
           [[k, v['tokens'], v['types'], round(v['hapax'], 4), round(v['doubleton'], 4),
             round(v['tripleton'], 4), round(v['kink'], 3), round(v['r21'], 3),
             round(v['pg_ratio'], 2), round(v['same'], 4)] for k, v in rows.items()])
    W9.save('e08_sections.json', rows)
    print('e08  sections')
    for k, v in rows.items():
        print('     %-16s n=%5d types=%4d hapax %.4f dbl %.4f trip %.4f kink %+.3f pg %.2f same %.4f'
              % (k, v['tokens'], v['types'], v['hapax'], v['doubleton'], v['tripleton'],
                 v['kink'], v['pg_ratio'], v['same']))
    return rows


# ---------------------------------------------------------------------------
def e09():
    """Is the deficit the manuscript's, or Currier B's?

    The branch's corpus is Currier B prose.  Currier A is the other half of the
    same manuscript, written at a different size, so it is scored against real
    corpora at its own size; and the two are pooled and scored against real
    corpora at the pooled size.
    """
    C = W9.corpora()
    full = W9.full_texts()
    real = [t for t in C if t not in W9.MANU]
    a = W9.tokens(_lang_lines('A'))
    b = W9.tokens(C['voynich'])
    ab = a + b
    out = {}
    for name, flat in (('currier_A', a), ('currier_B_window', b), ('currier_AB', ab)):
        if name == 'currier_B_window':
            # B cut to A's size, twenty windows, so the comparison is size-matched
            size = len(a)
            ws = W9.windows(flat, size, 20)
        else:
            size = len(flat)
            ws = [flat]
        null = {}
        for t in real:
            if len(full[t]) < size:
                continue
            w = W9.windows(full[t], size, 20)
            ss = [W9.quick_stats(x) for x in w]
            null[t] = dict(doubleton=[x['doubleton'] for x in ss],
                           hapax=[x['hapax'] for x in ss],
                           kink=[x['kink'] for x in ss],
                           same=[W9.page_split(x, 82)['dbl_same_share'] for x in w])
        rows = []
        for x in ws:
            s = W9.quick_stats(x)
            s['same'] = W9.page_split(x, 82)['dbl_same_share']
            rows.append(s)
        stats = {}
        for k in ('doubleton', 'hapax', 'kink', 'same'):
            allv = [v for t in null for v in null[t][k]]
            med = float(np.median([r[k] for r in rows]))
            stats[k] = dict(median=med, lo=float(min(r[k] for r in rows)),
                            hi=float(max(r[k] for r in rows)),
                            real_min=float(min(allv)), real_max=float(max(allv)),
                            rank_med=int(sum(1 for v in allv if v < med)) + 1, of=len(allv) + 1,
                            inside=bool(min(allv) <= med <= max(allv)))
        out[name] = dict(size=size, corpora_available=len(null), stats=stats)
    W9.save('e09_composition.json', out)
    print('e09  is it the manuscript or Currier B?')
    for name, v in out.items():
        st = v['stats']
        print('     %-16s n=%6d  doubleton %.4f rank %d/%d (real %.4f-%.4f) %s'
              % (name, v['size'], st['doubleton']['median'], st['doubleton']['rank_med'],
                 st['doubleton']['of'], st['doubleton']['real_min'], st['doubleton']['real_max'],
                 'inside' if st['doubleton']['inside'] else 'OUTSIDE'))
        print('     %-16s          hapax %.4f %s | kink %+.3f %s | same-page %.4f %s'
              % ('', st['hapax']['median'], 'in' if st['hapax']['inside'] else 'OUT',
                 st['kink']['median'], 'in' if st['kink']['inside'] else 'OUT',
                 st['same']['median'], 'in' if st['same']['inside'] else 'OUT'))
    return out


# ---------------------------------------------------------------------------
if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    todo = ['e01', 'e02', 'e03', 'e04', 'e05', 'e06', 'e07', 'e08', 'e09'] if what == 'all' else [what]
    rows = None
    for step in todo:
        if step == 'e01':
            rows = e01()
        elif step == 'e02':
            rows = rows or {t: W9.count_stats(ln) for t, ln in W9.corpora().items()}
            e02(rows)
        elif step == 'e03':
            e03()
        elif step == 'e04':
            e04()
        elif step == 'e05':
            e05()
        elif step == 'e06':
            e06()
        elif step == 'e07':
            e07()
        elif step == 'e08':
            e08()
        elif step == 'e09':
            e09()
        else:
            raise SystemExit('unknown experiment %s' % step)
