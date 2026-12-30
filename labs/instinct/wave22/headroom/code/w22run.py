#!/usr/bin/env python3
"""Wave 22 lane B: the experiments.

    python3 w22run.py e01     # the 33-object table, and the reproduction check
    python3 w22run.py e02     # the functional form, out of sample, and the residual
    python3 w22run.py e03     # the tilt on every object, with its null
    python3 w22run.py e04     # can any process the branch carries generate the tilt?
    python3 w22run.py all     # all four

Each stage writes its own JSON under ../data and its own CSV under ../tables, so
a reader can run one and read one.  Python 3.10, numpy and scipy, one core, no
network.
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w22lib as W                                                   # noqa: E402
from w22lib import DATA, TAB                                         # noqa: E402

W17D = os.path.join(W.LAB, 'wave17', 'register', 'data')
W21D = W.W21D
COLS = ['tag', 'manuscript', 'tokens', 'types', 'mean_len', 'breadth4', 'novel',
        'ratio', 'headroom', 'reach_mean', 'reach_tok', 'headroom_tok', 'len_sd',
        'top10', 'hapax', 'page_ttr100', 'xent4', 'long_share', 'beta']


# ---------------------------------------------------------------------------
# e01: the table the whole lane reads, and the reproduction of wave 21's fit
# ---------------------------------------------------------------------------

def e01(check=True):
    rows = W.enrich(W.objects())
    for r in rows:
        if r['types_check'] != r['types']:
            print('WARNING %s types %d vs %d' % (r['tag'], r['types_check'], r['types']))
    fit = W.ols([r['headroom'] for r in rows], [r['novel'] for r in rows])
    for r, res in zip(rows, fit['resid']):
        r['resid'] = res
        r['pred'] = r['novel'] - res
    out = dict(
        note='the 33 objects wave 21 scored, with the headroom and its two '
             'restatements; the breadth and the novel share are wave 21\'s protocol, '
             'read from its parts, and the corpus-side columns are measured here',
        link=fit, objects=rows)
    if check:
        rep = {}
        for tag in ('ZL:B', 'real:english_prayer'):
            lines, page_of = W.lines_and_pages(tag)
            rec = W.W21.battery(lines, page_of, reps=3, want_line=False)
            rep[tag] = dict(breadth4=rec['breadth4']['heldout']['breadth'],
                            novel=rec['held']['novel'],
                            types=rec['support']['types'],
                            mean_len=rec['support']['mean_len'])
        out['reproduction'] = rep
        gaps = {}
        for tag, v in rep.items():
            r = next(x for x in rows if x['tag'] == tag)
            gaps[tag] = dict(breadth4=v['breadth4'] - r['breadth'],
                             novel=v['novel'] - r['novel'])
        out['reproduction_gap'] = gaps
    W.dump(os.path.join(DATA, 'e01_relation.json'), out)
    W.csv(os.path.join(TAB, 't01_relation.csv'), rows, COLS)
    print('e01: %d objects, slope %.4f intercept %.4f r2 %.4f, resid sd %.4f'
          % (len(rows), fit['slope'], fit['intercept'], fit['r2'], fit['resid_sd']))
    return out


# ---------------------------------------------------------------------------
# e02: the functional form, out of sample, and what the residual is made of
# ---------------------------------------------------------------------------

def e02():
    d = json.load(open(os.path.join(DATA, 'e01_relation.json'), encoding='utf-8'))
    rows = d['objects']
    x = np.array([r['headroom'] for r in rows])
    y = np.array([r['novel'] for r in rows])
    man = np.array([r['manuscript'] for r in rows], bool)
    tags = np.array([r['tag'] for r in rows])
    out = dict(note='every form is fitted on the same 33 objects; the out-of-sample '
                     'column is leave-one-out, and the extrapolation block fits on the '
                     '28 real corpora alone and predicts the five manuscript objects')

    forms = {}
    lin = W.ols(x, y)
    forms['linear'] = dict(in_sample=lin, loo=W.loo(x, y, 'ols'))
    q = W.poly(x, y, 2)
    forms['quadratic'] = dict(in_sample=q, loo=W.loo(x, y, 'poly', deg=2))
    cub = W.poly(x, y, 3)
    forms['cubic'] = dict(in_sample=cub, loo=W.loo(x, y, 'poly', deg=3))
    lg = W.logistic(x, y, free_asymptote=True)
    forms['logistic_free'] = dict(in_sample=lg, loo=W.loo(x, y, 'logistic', free=True))
    lg1 = W.logistic(x, y, free_asymptote=False)
    forms['logistic_unit'] = dict(in_sample=lg1, loo=W.loo(x, y, 'logistic', free=False))
    xt = np.array([r['headroom_tok'] for r in rows])
    forms['token_weighted_reach'] = dict(in_sample=W.ols(xt, y), loo=W.loo(xt, y, 'ols'))
    X = np.column_stack([np.ones_like(x), np.array([r['reach_mean'] for r in rows]),
                         np.array([r['log2_types'] for r in rows])])
    free = W.ols_multi(X, y, ['const', 'reach', 'log2_types'])
    ss_free = float(((y - np.array(free['pred'])) ** 2).sum())
    ss_res = float(((y - np.array(lin['pred'])) ** 2).sum())
    F = (ss_res - ss_free) / (ss_free / (len(x) - 3))
    forms['free_weights'] = dict(in_sample=free, F_restriction=float(F),
                                 p_restriction=float(1 - W.ST.f.cdf(F, 1, len(x) - 3)))
    X2 = np.column_stack([np.ones_like(x), x, np.array([r['long_share'] for r in rows])])
    forms['headroom_plus_tail'] = dict(in_sample=W.ols_multi(
        X2, y, ['const', 'headroom', 'long_share']))
    X3 = np.column_stack([np.ones_like(x), x, man.astype(float)])
    ind = W.ols_multi(X3, y, ['const', 'headroom', 'manuscript'])
    forms['manuscript_indicator'] = dict(in_sample=ind)
    out['forms'] = forms

    out['manuscript_residual'] = {
        k: {t: float(v) for t, v in zip(tags[man], np.array(v)[man])}
        for k, v in (('linear', lin['resid']), ('quadratic', q['resid']),
                     ('cubic', cub['resid']), ('logistic_free', lg['resid']),
                     ('logistic_unit', lg1['resid']),
                     ('token_weighted_reach', forms['token_weighted_reach']['in_sample']['resid']),
                     ('free_weights', free['resid']),
                     ('headroom_plus_tail', forms['headroom_plus_tail']['in_sample']['resid']),
                     ('manuscript_indicator', ind['resid']))}

    ex = {}
    for name, deg in (('linear', 1), ('quadratic', 2), ('cubic', 3)):
        p = W.poly(x[~man], y[~man], deg)
        pred = np.polyval(list(reversed(p['coef'])), x[man])
        ex[name] = dict(pred={t: float(v) for t, v in zip(tags[man], pred)},
                        resid={t: float(v) for t, v in zip(tags[man], y[man] - pred)},
                        coef=p['coef'], resid_sd_real=p['resid_sd'])
    lg_r = W.logistic(x[~man], y[~man], free_asymptote=True)
    a, b, L0 = lg_r['params']
    pred = L0 / (1.0 + np.exp(-(a + b * x[man])))
    ex['logistic_free'] = dict(pred={t: float(v) for t, v in zip(tags[man], pred)},
                               resid={t: float(v) for t, v in zip(tags[man], y[man] - pred)},
                               params=lg_r['params'])
    pt = W.ols(xt[~man], y[~man])
    pred = pt['intercept'] + pt['slope'] * xt[man]
    ex['token_weighted_reach'] = dict(
        pred={t: float(v) for t, v in zip(tags[man], pred)},
        resid={t: float(v) for t, v in zip(tags[man], y[man] - pred)},
        slope=pt['slope'], intercept=pt['intercept'])
    out['extrapolate'] = ex

    X = np.column_stack([np.ones_like(x), x])
    XtXi = np.linalg.inv(X.T @ X)
    hat = np.array([float(row @ XtXi @ row) for row in X])
    xr = x[~man]
    out['range'] = dict(
        real_lo=float(xr.min()), real_hi=float(xr.max()),
        man_lo=float(x[man].min()), man_hi=float(x[man].max()),
        gap_units=float(xr.min() - x[man].max()),
        hat_max=float(hat.max()),
        hat_man=[float(v) for v, m in zip(hat, man) if m],
        hat_man_share=float(hat[man].sum() / hat.sum()),
        n_real=int((~man).sum()), n_man=int(man.sum()),
        resid_mean_man=float(np.mean(np.array(lin['resid'])[man])),
        resid_in_headroom_units=float(np.mean(np.array(lin['resid'])[man]) / lin['slope']),
        resid_ratio_man=float(np.mean(np.array(lin['resid'])[man]) / np.mean(y[man])))

    res = np.array(lin['resid'])
    out['residual_shape'] = dict(
        spearman_real=dict(zip(['rho', 'p'],
                               [float(v) for v in W.ST.spearmanr(x[~man], res[~man])])),
        spearman_all=dict(zip(['rho', 'p'], [float(v) for v in W.ST.spearmanr(x, res)])),
        man_resid_sd=float(np.std(res[man], ddof=1)),
        real_resid_sd=float(np.std(res[~man], ddof=1)),
        real_resid_min=float(res[~man].min()), real_resid_max=float(res[~man].max()),
        n_real_below_man_mean=int((res[~man] <= res[man].mean()).sum()))
    W.dump(os.path.join(DATA, 'e02_form.json'), out)
    W.csv(os.path.join(TAB, 't02_forms.csv'),
          [dict(form=k,
                r2=v['in_sample']['r2'],
                loo_rmse=(v['loo']['rmse'] if 'loo' in v else None),
                resid_sd=v['in_sample']['resid_sd'],
                man_resid_mean=statistics.mean(out['manuscript_residual'][k].values()),
                man_resid_lo=min(out['manuscript_residual'][k].values()),
                man_resid_hi=max(out['manuscript_residual'][k].values()),
                extrap_resid_mean=(statistics.mean(ex[k]['resid'].values())
                                   if k in ex else None))
           for k, v in forms.items()],
          ['form', 'r2', 'loo_rmse', 'resid_sd', 'man_resid_mean', 'man_resid_lo',
           'man_resid_hi', 'extrap_resid_mean'])
    print('e02: linear r2 %.4f loo %.4f | quad r2 %.4f loo %.4f'
          % (lin['r2'], forms['linear']['loo']['rmse'], q['r2'],
             forms['quadratic']['loo']['rmse']))
    return out


# ---------------------------------------------------------------------------
# e03: the tilt on every object, and its null
# ---------------------------------------------------------------------------

LIVE = ('ZL:B', 'ZL:S', 'ZL:H', 'ZL:T', 'IT:B', 'real:english_prayer',
        'real:latin_nat', 'real:english_tech')


def e03():
    d = json.load(open(os.path.join(DATA, 'e01_relation.json'), encoding='utf-8'))
    rows = d['objects']
    stored = json.load(open(os.path.join(W17D, 'e03_bands.json'), encoding='utf-8'))['corpora']
    out = dict(note='observed over expected token mass by reference-unigram rank band; '
                     'the reference is the ZL corpus for the manuscript\'s sections and '
                     'the language pool for a real corpus, which is wave 17\'s '
                     'instrument.  Eight objects are recomputed here from the corpora '
                     'and the rest are read from wave 17\'s data file; the check '
                     'column is the difference for the eight.')
    tilts = {}
    for r in rows:
        tag = r['tag']
        key = tag.replace('real:', '')
        if tag in LIVE:
            t = W.band_ratios(W.lines_of(tag), W.reference(tag))
            t['source'] = 'recomputed'
            if key in stored:
                t['stored_check'] = dict(head=t['head'] - stored[key]['head'],
                                         tail_401=t['tail_401'] - stored[key]['tail'])
        else:
            s = stored[key]
            tail = [b for b in s['bands'] if b['lo'] >= 401]
            t = dict(head=s['head'],
                     tail_401=next((b['ratio'] for b in s['bands'] if b['lo'] == 401), None),
                     tail=(sum(b['observed'] for b in tail) / sum(b['expected'] for b in tail)
                           if sum(b['expected'] for b in tail) else None),
                     bands=s['bands'], source='wave17/e03_bands.json')
        tilts[tag] = t
    tilts['ZL:C'] = dict(W.band_ratios(W.lines_of('ZL:C'), W.zl_counter()),
                         source='recomputed')
    out['tilt'] = tilts

    out['null'] = {}
    for tag in ('ZL:B', 'real:english_prayer'):
        ref = W.reference(tag)
        n = sum(len(Ln) for Ln in W.lines_of(tag))
        nu = W.tilt_null(ref, n, reps=200)
        nu['z_head'] = (tilts[tag]['head'] - nu['head_mean']) / nu['head_sd']
        nu['z_tail'] = (tilts[tag]['tail'] - nu['tail_mean']) / nu['tail_sd']
        out['null'][tag] = nu

    def rel(a, b, lab, subset):
        aa = np.array([a[t] for t in subset], float)
        bb = np.array([b[t] for t in subset], float)
        sl, ic, rv, p, se = W.ST.linregress(aa, bb)
        return dict(label=lab, n=len(aa), r2=float(rv ** 2), slope=float(sl),
                    intercept=float(ic), p=float(p))
    real = [r['tag'] for r in rows if not r['manuscript']]
    allt = [r['tag'] for r in rows]
    head = {t: tilts[t]['head'] for t in allt}
    tail = {t: tilts[t]['tail'] for t in allt}
    hr = {r['tag']: r['headroom'] for r in rows}
    res = {r['tag']: r['resid'] for r in rows}
    br = {r['tag']: r['breadth'] for r in rows}
    nov = {r['tag']: r['novel'] for r in rows}
    out['relations'] = dict(
        head_breadth_real=rel(br, head, 'head ~ breadth, 28 real', real),
        head_headroom_real=rel(hr, head, 'head ~ headroom, 28 real', real),
        head_novel_real=rel(nov, head, 'head ~ novel share, 28 real', real),
        head_resid_all=rel(head, res, 'head ~ residual, 33', allt),
        head_resid_real=rel(head, res, 'head ~ residual, 28 real', real),
        top10_resid_all=rel({r['tag']: r['top10'] for r in rows}, res,
                            'top-10 mass ~ residual, 33', allt),
        tail_breadth_real=rel(br, tail, 'tail ~ breadth, 28 real', real),
        tail_resid_all=rel(tail, res, 'tail ~ residual, 33', allt))
    out['manuscript_spread'] = dict(
        resid={t: res[t] for t in W.MANUSCRIPT}, head={t: head[t] for t in W.MANUSCRIPT},
        tail={t: tail[t] for t in W.MANUSCRIPT},
        resid_range=float(max(res[t] for t in W.MANUSCRIPT) -
                          min(res[t] for t in W.MANUSCRIPT)),
        head_range=float(max(head[t] for t in W.MANUSCRIPT) -
                         min(head[t] for t in W.MANUSCRIPT)))
    out['bands_table'] = {t: tilts[t]['bands'] for t in allt + ['ZL:C']}
    W.dump(os.path.join(DATA, 'e03_tilt.json'), out)
    W.csv(os.path.join(TAB, 't03_tilt.csv'),
          [dict(tag=t, manuscript=t in W.MANUSCRIPT, head=tilts[t]['head'],
                tail_401=tilts[t]['tail_401'], tail=tilts[t]['tail'],
                headroom=hr.get(t), resid=res.get(t), breadth=br.get(t),
                top10=next((r['top10'] for r in rows if r['tag'] == t), None),
                source=tilts[t]['source']) for t in allt + ['ZL:C']],
          ['tag', 'manuscript', 'head', 'tail_401', 'tail', 'headroom', 'resid',
           'breadth', 'top10', 'source'])
    print('e03: head %s' % {t: round(head[t], 2) for t in W.MANUSCRIPT})
    return out


# ---------------------------------------------------------------------------
# e04: can any process the branch carries generate the tilt?
# ---------------------------------------------------------------------------

def e04(seed=15):
    d = json.load(open(os.path.join(DATA, 'e01_relation.json'), encoding='utf-8'))
    b = next(r for r in d['objects'] if r['tag'] == 'ZL:B')
    tilt = json.load(open(os.path.join(DATA, 'e03_tilt.json'), encoding='utf-8'))['tilt']
    arms = json.load(open(os.path.join(W21D, 'e03_arms.json'), encoding='utf-8'))['arms']
    byarm = {a['arm']: a for a in arms}
    ref = W.zl_counter()
    M = W.W21.X.fit_instrument(W.W21.B_SRC)
    hz = M['hz']
    out = dict(note='one seed each, at B\'s token count, on the same generator wave 21 '
                    'scored; the tilt is measured against the same ZL corpus reference '
                    'the manuscript sections use, so the column is comparable to '
                    'section B\'s 1.42 / 0.68')
    rng = random.Random(seed)
    gens = {
        's2_plain': lambda: W.W21.c_s2(rng, n=W.N_B, M=M),
        's2_bound9': lambda: W.W21.c_s2(rng, n=W.N_B, M=M, bound=9),
        's2_lenctrl': lambda: W.W21.c_s2(rng, n=W.N_B, M=M,
                                         length=W.W21.X.length_dist(W.W21.B_SRC)),
        'lex_iid': lambda: W.W21.c_lex_iid(rng, n=W.N_B, hz=hz),
        'lex_pos': lambda: W.W21.c_lex_pos(rng, n=W.N_B, hz=hz),
        'template': lambda: W.W21.c_template(rng, n=W.N_B, hz=hz),
    }
    res = {}
    for name, fn in gens.items():
        lines, _ = fn()
        lines = [Ln for Ln in lines if Ln]
        t = W.band_ratios(lines, ref)
        toks = [w for Ln in lines for w in Ln]
        a = byarm.get(name, {})
        res[name] = dict(head=t['head'], tail_401=t['tail_401'], tail=t['tail'],
                         top10=sum(c for _, c in Counter(toks).most_common(10)) / len(toks),
                         breadth4=a.get('breadth4.heldout.breadth'),
                         novel=a.get('held.novel'), types=a.get('support.types'),
                         hapax=a.get('support.hapax'), beta=a.get('heaps.beta'))
        print('e04 %-11s head %.2f tail %.2f top10 %.3f' % (name, t['head'], t['tail'],
                                                            res[name]['top10']))
    out['arms'] = res
    out['B'] = dict(head=tilt['ZL:B']['head'], tail_401=tilt['ZL:B']['tail_401'],
                    tail=tilt['ZL:B']['tail'], top10=b['top10'], breadth4=b['breadth'],
                    novel=b['novel'], types=b['types'], hapax=b['hapax'], beta=b['beta'])
    W.dump(os.path.join(DATA, 'e04_mechanism.json'), out)
    W.csv(os.path.join(TAB, 't04_mechanism.csv'),
          [dict(arm='ZL:B', **out['B'])] + [dict(arm=k, **v) for k, v in res.items()],
          ['arm', 'head', 'tail_401', 'tail', 'top10', 'breadth4', 'novel', 'types',
           'hapax', 'beta'])
    print('e04: %d arms' % len(res))
    return out


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if what in ('e01', 'all'):
        e01()
    if what in ('e02', 'all'):
        e02()
    if what in ('e03', 'all'):
        e03()
    if what in ('e04', 'all'):
        e04()


if __name__ == '__main__':
    main()
