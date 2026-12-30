#!/usr/bin/env python3
"""Wave 24 lane A: what the surface holds, and which measurement binds.

Reads the cell summaries written by `w24run.py` and writes `e05_surface.json`
and every table the report cites.  No generation happens here: this stage only
counts and compares what the parts already say.

Three questions are answered in order.

1. Which cells hold all fifteen, a measurement being held when all three seeds
   are inside its band.  The looser reading, a pass on any one seed, is
   reported beside it, because the two readings disagree and the branch has
   been quoting both.
2. Where the two mechanisms cost each other, measurement by measurement: which
   bound each of the type count and the doubleton needs, and what the other
   reads at that bound.
3. If no cell holds the fifteen, which single measurement to stop asking for.
   The test is leave-one-out: drop one measurement, and ask whether the surface
   is non-empty without it.  The answer is ranked, and the warrant for each
   candidate is read off the branch's own objects in `e00_instrument.json`.
"""
import json
import math
import os
import statistics
import sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w24lib as M                                                     # noqa: E402

A = M.A
DATA = M.DATA
TAB = M.TAB
BAND = M.BAND
B_VAL = M.B_VAL
SEEDS = M.SEEDS
MEAS = list(A.TARGETS)


def load(name):
    return json.load(open(os.path.join(DATA, name + '.json')))


def csv(name, header, rows):
    path = os.path.join(TAB, name)
    with open(path, 'w') as f:
        f.write(','.join(header) + '\n')
        for r in rows:
            f.write(','.join('' if v is None else str(v) for v in r) + '\n')
    print('wrote', path)


def parts(tags=None):
    return M.read_parts(set(tags) if tags else None)


# ---------------------------------------------------------------------------

def main():
    grid = load('e02_grid')
    dirs = load('e03_dir')
    drop = load('e04_drop')
    inst = load('e00_instrument')
    repro = load('e01_repro')

    cells = grid['cells']
    allc = cells + dirs['cells'] + drop['cells']
    out = dict(n_cells=len(cells), n_cells_all=len(allc), incomplete=grid['incomplete'],
               grid=[], per_measure={}, leave_one_out=[], relation={}, objects={},
               frontier={}, single_seed=[])

    # 1. the grid, cell by cell
    for c in cells:
        row = dict(tag=c['tag'], lam=c['param'], bound=c['bound'], holds=c['holds'],
                   per_seed=c['passed_per_seed'], failed=c['failed'],
                   asserted_mi=round(c['asserted_mi'], 4),
                   meas={k: dict(mean=round(v['mean'], 4), margin_min=round(v['margin_min'], 4),
                                 seeds_passing=v['seeds_passing'], held=v['held'])
                         for k, v in c['meas'].items()})
        out['grid'].append(row)

    # 2. per measurement: which cells hold it, and its worst margin
    for m in MEAS:
        held = [c['tag'] for c in allc if c['meas'][m]['held']]
        worst = min(c['meas'][m]['margin_min'] for c in allc)
        best = max(c['meas'][m]['margin_min'] for c in allc)
        out['per_measure'][m] = dict(
            cells_held=len(held), cells=len(allc), tags_held=held,
            worst_margin=round(worst, 4), best_margin=round(best, 4),
            band=list(BAND[m]), B=B_VAL[m],
            cells_failing=len(allc) - len(held))

    # 3. the single-seed reading: the highest pass count any one seed reached
    for c in allc:
        for i, seed in enumerate(c['seeds']):
            n = c['passed_per_seed'][i]
            if n >= 14:
                out['single_seed'].append(dict(tag=c['tag'], seed=seed, passed=n))
    out['single_seed'].sort(key=lambda r: -r['passed'])

    # 4. leave one out
    for m in MEAS:
        keep = [c for c in allc if all(c['meas'][k]['held'] for k in MEAS if k != m)]
        out['leave_one_out'].append(dict(
            dropped=m, cells_without_it=len(keep),
            max_holds_elsewhere=max([c['holds'] for c in allc], default=0),
            tags=[c['tag'] for c in keep]))
    out['leave_one_out'].sort(key=lambda r: -r['cells_without_it'])

    # 5. the type count against the doubleton, over every arm and seed
    arms = parts({c['tag'] for c in cells})
    pts = [(a['support.types'], a['support.doubleton'], a['tag'], a['seed']) for a in arms]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    n = len(pts)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    slope = sxy / sxx
    inter = my - slope * mx
    ss = sum((y - (inter + slope * x)) ** 2 for x, y in zip(xs, ys))
    sst = sum((y - my) ** 2 for y in ys)
    tc = BAND['support.types'][1]
    dc = BAND['support.doubleton'][1]
    w_d = BAND['support.doubleton'][1] - BAND['support.doubleton'][0]
    out['relation'] = dict(
        n=n, slope=slope, intercept=inter, r2=1 - ss / sst,
        resid_sd=math.sqrt(ss / (n - 2)),
        predicted_doubleton_at_types_ceiling=inter + slope * tc,
        doubleton_ceiling=dc,
        gap_band_widths=(inter + slope * tc - dc) / w_d,
        types_where_line_meets_doubleton_ceiling=(dc - inter) / slope,
        types_at_max_band=tc,
        observed_min_doubleton_at_types_below_ceiling=min(
            [y for x, y in zip(xs, ys) if x <= tc]) if any(x <= tc for x in xs) else None,
        arms_below_types_ceiling=sum(1 for x in xs if x <= tc),
        arms_below_both=sum(1 for x, y in zip(xs, ys) if x <= tc and y <= dc))

    # 6. the frontier: for each weight, the bounds each of the two needs
    fr = {}
    for lam in M.LAMS:
        cs = [c for c in cells if c['param'] == lam]
        fr['%0.2f' % lam] = dict(
            types_holds=[c['bound'] for c in cs if c['meas']['support.types']['held']],
            doubleton_holds=[c['bound'] for c in cs if c['meas']['support.doubleton']['held']],
            mi_in_holds=[c['bound'] for c in cs if c['meas']['line.mi_in']['held']],
            top10_holds=[c['bound'] for c in cs if c['meas']['support.top10']['held']],
            hapax_holds=[c['bound'] for c in cs if c['meas']['support.hapax']['held']],
            holds={c['bound']: c['holds'] for c in cs})
    out['frontier'] = fr

    # 7. what the type count costs the doubleton and the reverse
    def mean_margin(sel, m):
        v = [c['meas'][m]['margin_min'] for c in allc if sel(c)]
        return round(sum(v) / len(v), 4) if v else None
    out['cost'] = dict(
        cells_where_types_held=[c['tag'] for c in allc if c['meas']['support.types']['held']],
        doubleton_margin_where_types_held=mean_margin(
            lambda c: c['meas']['support.types']['held'], 'support.doubleton'),
        types_margin_where_doubleton_held=mean_margin(
            lambda c: c['meas']['support.doubleton']['held'], 'support.types'),
        cells_where_doubleton_held=[c['tag'] for c in allc
                                    if c['meas']['support.doubleton']['held']],
        top10_margin_where_mi_in_held=mean_margin(
            lambda c: c['meas']['line.mi_in']['held'], 'support.top10'))

    # 8. the branch's own objects, as the warrant for each band
    objs = inst['objects']
    types_band, db_band = BAND['support.types'], BAND['support.doubleton']
    inside_both = [o['tag'] for o in objs
                   if types_band[0] <= o['values']['support.types'] <= types_band[1]
                   and db_band[0] <= o['values']['support.doubleton'] <= db_band[1]]
    in_types = [o for o in objs
                if types_band[0] <= o['values']['support.types'] <= types_band[1]]
    out['objects'] = dict(
        n=len(objs), inside_both_bands=inside_both,
        in_types_band=[dict(tag=o['tag'], types=o['values']['support.types'],
                            doubleton=o['values']['support.doubleton'],
                            margin=(o['values']['support.doubleton'] - db_band[1]) /
                                   (db_band[1] - db_band[0])) for o in in_types],
        it_b=next(o for o in objs if o['tag'] == 'IT:B'),
        zl_b=next(o for o in objs if o['tag'] == 'ZL:B'),
        transcriptions={o['tag']: dict(tokens=o['tokens'],
                                       doubleton=o['values']['support.doubleton'],
                                       hapax=o['values']['support.hapax'],
                                       types=o['values']['support.types'],
                                       pass_=o['pass_'])
                        for o in objs if o['tag'] in ('ZL:B', 'IT:B')})

    M.save('e05_surface', out)

    # ---- tables -----------------------------------------------------------
    csv('t01_grid.csv',
        ['lam', 'bound', 'holds', 'per_seed_s15', 'per_seed_s116', 'per_seed_s217',
         'failed', 'asserted_mi'] + [m.split('.')[-1] + '_margin' for m in MEAS],
        [['%0.2f' % c['param'], c['bound'], c['holds']] + c['passed_per_seed']
         + [' '.join(k.split('.')[-1] for k in c['failed']), round(c['asserted_mi'], 4)]
         + [round(c['meas'][m]['margin_min'], 4) for m in MEAS] for c in cells])

    csv('t02_holds.csv', ['cell', 'family', 'param', 'bound', 'holds', 'failed',
                          'per_seed'],
        [[c['tag'], c['fam'], c['param'], c['bound'], c['holds'],
          ' '.join(k.split('.')[-1] for k in c['failed']), '/'.join(map(str, c['passed_per_seed']))]
         for c in allc])

    csv('t03_per_measure.csv', ['measurement', 'B', 'band_lo', 'band_hi', 'cells_held',
                                'cells', 'worst_margin', 'best_margin'],
        [[m, B_VAL[m], BAND[m][0], BAND[m][1], out['per_measure'][m]['cells_held'],
          out['per_measure'][m]['cells'], out['per_measure'][m]['worst_margin'],
          out['per_measure'][m]['best_margin']] for m in MEAS])

    csv('t04_leave_one_out.csv', ['dropped', 'cells_holding_the_other_fourteen', 'tags'],
        [[r['dropped'], r['cells_without_it'], ' '.join(r['tags'][:6])]
         for r in out['leave_one_out']])

    csv('t05_relation.csv', ['quantity', 'value'],
        [['arms', n], ['slope_doubleton_per_type', round(slope, 8)],
         ['intercept', round(inter, 4)], ['r2', round(1 - ss / sst, 4)],
         ['resid_sd', round(math.sqrt(ss / (n - 2)), 5)],
         ['predicted_doubleton_at_types_ceiling',
          round(inter + slope * tc, 4)],
         ['doubleton_ceiling', dc],
         ['gap_band_widths', round((inter + slope * tc - dc) / w_d, 3)],
         ['types_where_line_meets_ceiling', round((dc - inter) / slope, 1)],
         ['arms_below_types_ceiling', sum(1 for x in xs if x <= tc)],
         ['arms_below_both', sum(1 for x, y in zip(xs, ys) if x <= tc and y <= dc)]])

    csv('t06_repro.csv', ['arm', 'seed', 'mi_in', 'types', 'doubleton', 'top10'],
        [[a['tag'], a['seed'], a['mi_in'], a['types'], a['doubleton'], a['top10']]
         for a in repro['arms']])

    csv('t07_objects.csv', ['tag', 'tokens', 'passed', 'failed_measurements'],
        [[o['tag'], o['tokens'], o['pass_'],
          ' '.join(f['measurement'].split('.')[-1] for f in o['failed'])]
         for o in objs])

    print(json.dumps({k: v for k, v in out['relation'].items()}, indent=1, default=float))
    print('max holds', max(c['holds'] for c in allc))
    print('single-seed 15:', [r for r in out['single_seed'] if r['passed'] == 15])
    for r in out['leave_one_out'][:6]:
        print('drop %-24s -> %d cells' % (r['dropped'], r['cells_without_it']))
    print('inside both bands:', inside_both)


if __name__ == '__main__':
    main()
