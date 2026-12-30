#!/usr/bin/env python3
"""Wave 22 lane A: the experiments.

Run one stage at a time; every arm x seed is written to its own part file under
data/parts/, so a run resumes where it stopped and the merge stages rebuild every
table from the parts.

    python3 w22run.py check          # the fifteen are wave 21's fifteen
    python3 w22run.py bands          # the fifteen bands, from wave 21's reference
    python3 w22run.py ref            # the four sections re-measured (instrument check)
    python3 w22run.py arms 12        # run up to 12 arm-seeds this call
    python3 w22run.py tables         # the endpoint, the gradient, the margins, the frontier
"""
import json
import math
import os
import statistics
import sys

import numpy as np

import w22lib as W

HERE = os.path.dirname(os.path.abspath(__file__))
LANE = os.path.dirname(HERE)
DATA = os.path.join(LANE, 'data')
TAB = os.path.join(LANE, 'tables')
PARTS = os.path.join(DATA, 'parts')
for d in (DATA, TAB, PARTS):
    os.makedirs(d, exist_ok=True)

W21DATA = os.path.join(W.LAB, 'wave21', 'saturation', 'data')


def dump(path, obj):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(W.r4(obj), f, indent=1, sort_keys=True)


def load(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def part(name):
    return os.path.join(PARTS, name + '.json')


def csv(path, rows, cols):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(','.join(cols) + '\n')
        for r in rows:
            f.write(','.join('' if r.get(c) is None else str(r.get(c))
                             for c in cols) + '\n')


# ---------------------------------------------------------------------------
# check: the fifteen are wave 21's fifteen
# ---------------------------------------------------------------------------

def check():
    e05 = load(os.path.join(W21DATA, 'e05_verdict.json'))
    t21 = e05['targets']
    same = (t21 == W.TARGETS)
    print('fifteen identical to wave 21 e05 targets:', same)
    if not same:
        for k in sorted(set(t21) | set(W.TARGETS)):
            if t21.get(k) != W.TARGETS.get(k):
                print('  differs:', k, '|', t21.get(k), '|', W.TARGETS.get(k))
    dump(os.path.join(DATA, 'e00_check.json'),
         dict(identical=same, targets=dict(W.TARGETS), wave21_targets=t21,
              n=len(W.TARGETS)))


# ---------------------------------------------------------------------------
# bands: wave 21's rule on wave 21's reference
# ---------------------------------------------------------------------------

def bandfile():
    ref = load(os.path.join(W21DATA, 'e01_reference.json'))
    if ref is None:
        raise SystemExit('wave21/saturation/data/e01_reference.json is missing')
    b = W.bands(ref)
    b['source'] = 'wave21/saturation/data/e01_reference.json'
    b['rule'] = ('band = [min, max] of the four fittable sections, widened 0.15 of '
                 'its own width each side; types = B +-12%')
    # agreement with the bands wave 21 itself published
    e05 = load(os.path.join(W21DATA, 'e05_verdict.json'))
    dev = {}
    for k in W.TARGETS:
        a = e05['manuscript'].get(k, {}).get('band')
        c = b['band'].get(k)
        if a and c:
            dev[k] = max(abs(a[0] - c[0]), abs(a[1] - c[1]))
    b['agreement_with_wave21_max_abs'] = dev
    dump(os.path.join(DATA, 'e01_bands.json'), b)
    rows = []
    for k in W.TARGETS:
        rows.append(dict(target=k, label=W.TARGETS[k], B=b['B'].get(k),
                         sec_lo=b['manuscript'][k]['lo'], sec_hi=b['manuscript'][k]['hi'],
                         band_lo=b['band'][k][0], band_hi=b['band'][k][1],
                         width=b['band'][k][1] - b['band'][k][0]))
    csv(os.path.join(TAB, 't01_bands.csv'), rows,
        ['target', 'label', 'B', 'sec_lo', 'sec_hi', 'band_lo', 'band_hi', 'width'])
    print('bands: %d, max deviation from wave 21 published bands %.2e'
          % (len(b['band']), max(dev.values())))


# ---------------------------------------------------------------------------
# ref: the four sections, re-measured, as the instrument check
# ---------------------------------------------------------------------------

def ref():
    out = {}
    for sec in ('B', 'S', 'H', 'T'):
        lines, page_of = W.W.manuscript(sec)
        rec = W.W.battery(lines, page_of, reps=W.REPS, want_line=True)
        out[sec] = W.W.flatten(rec)
        print('ref', sec, round(out[sec]['support.types'], 1),
              round(out[sec]['breadth4.heldout.breadth'], 4),
              round(out[sec]['held.novel'], 4))
    dump(os.path.join(DATA, 'e00_reference.json'), out)
    # agreement with wave 21's own reference, measurement by measurement
    ref21 = load(os.path.join(W21DATA, 'e01_reference.json'))['objects']
    dev = {}
    for r in ref21:
        if not r['tag'].startswith('ZL:'):
            continue
        sec = r['tag'].split(':')[1]
        f = out.get(sec)
        if not f:
            continue
        for k in W.TARGETS:
            v21 = W.dig(r, k)
            v = f.get(k)
            if v21 is None or v is None:
                continue
            dev.setdefault(k, []).append(abs(v - v21))
    worst = {k: max(v) for k, v in dev.items()}
    dump(os.path.join(DATA, 'e00_agreement.json'),
         dict(max_abs_deviation=worst, n=len(worst)))
    print('ref: worst deviation from wave 21 e01 on the fifteen:',
          max(worst.values()) if worst else None)


# ---------------------------------------------------------------------------
# arms
# ---------------------------------------------------------------------------

def arms(budget=None):
    todo = []
    for name, kind, b in W.arms():
        for s in W.SEEDS:
            if not os.path.exists(part('arm_%s_s%d' % (name, s))):
                todo.append((name, kind, b, s))
    todo = [t for i, t in enumerate(todo)
            if t[0] not in [x[0] for x in todo[:i]] or True]
    done = 0
    for name, kind, b, s in todo:
        if os.path.exists(part('arm_%s_s%d' % (name, s))):
            continue
        rec = W.measure(kind, s, b=b)
        dump(part('arm_%s_s%d' % (name, s)), rec)
        done += 1
        print('arm %-14s seed %3d types %6.1f breadth %.4f novel %.4f doubleton %.4f'
              % (name, s, rec['support.types'], rec['breadth4.heldout.breadth'],
                 rec['held.novel'], rec['support.doubleton']))
        if budget and done >= int(budget):
            break
    left = sum(1 for name, kind, b in W.arms() for s in W.SEEDS
               if not os.path.exists(part('arm_%s_s%d' % (name, s))))
    print('arms: %d run this call, %d left' % (done, left))


# ---------------------------------------------------------------------------
# tables: the endpoint, the gradient, the margins, the frontier
# ---------------------------------------------------------------------------

def collect():
    bands = load(os.path.join(DATA, 'e01_bands.json'))
    out = {}
    for name, kind, b in W.arms():
        runs = []
        for s in W.SEEDS:
            r = load(part('arm_%s_s%d' % (name, s)))
            if r:
                runs.append(r)
        if runs:
            out[name] = dict(kind=kind, bound=b, seeds=[r['seed'] for r in runs],
                             runs=runs)
    return bands, out


def mean_of(runs, k):
    v = [r.get(k) for r in runs
         if isinstance(r.get(k), (int, float)) and not isinstance(r.get(k), bool)]
    return statistics.mean(v) if v else None


def tables():
    bands, arms = collect()
    band = {k: tuple(v) for k, v in bands['band'].items()}
    prof = {}
    for name, a in arms.items():
        flat = {k: mean_of(a['runs'], k) for k in W.TARGETS}
        flat = {k: v for k, v in flat.items() if v is not None}
        prof[name] = dict(kind=a['kind'], bound=a['bound'], n=len(a['runs']),
                          checks=W.score(flat, band),
                          spread={k: [min(r[k] for r in a['runs'] if k in r),
                                      max(r[k] for r in a['runs'] if k in r)]
                                  for k in flat if a['runs']})
    for name, p in prof.items():
        p['passed'] = sum(1 for c in p['checks'].values() if c['pass_'])
        p['total'] = len(p['checks'])
        p['failed'] = sorted(k for k, c in p['checks'].items() if not c['pass_'])
    dump(os.path.join(DATA, 'e02_profile.json'),
         dict(band=bands['band'], B=bands['B'], arms=prof, targets=dict(W.TARGETS)))

    # the endpoint table: the arm the record names, the arm the record describes,
    # the unbound line machine, and the length law
    ep = ['unbound', 'cap9_drop', 'cap9_redraw', 'lenlaw', 'lenlaw_table', 'cap11_table']
    rows = []
    for k in W.TARGETS:
        row = dict(target=k, label=W.TARGETS[k], band_lo=band[k][0], band_hi=band[k][1],
                   B=bands['B'].get(k))
        for name in ep:
            p = prof.get(name)
            if not p or k not in p['checks']:
                continue
            c = p['checks'][k]
            row[name] = round(c['value'], 4)
            row[name + '_m'] = round(c['margin'], 3)
            row[name + '_p'] = 1 if c['pass_'] else 0
        rows.append(row)
    csv(os.path.join(TAB, 't02_endpoint.csv'), rows,
        ['target', 'label', 'B', 'band_lo', 'band_hi']
        + [x for n in ep for x in (n, n + '_m', n + '_p')])

    # the gradient: every measurement against the cap, both implementations
    rows = []
    for k in W.TARGETS:
        for impl in ('drop', 'redraw'):
            row = dict(target=k, band_lo=band[k][0], band_hi=band[k][1])
            for b in W.GRID:
                p = prof.get('cap%d_%s' % (b, impl))
                if p and k in p['checks']:
                    row['b%d' % b] = round(p['checks'][k]['value'], 4)
                    row['b%d_p' % b] = 1 if p['checks'][k]['pass_'] else 0
            row['impl'] = impl
            row['unbound'] = round(prof['unbound']['checks'][k]['value'], 4) \
                if k in prof['unbound']['checks'] else None
            rows.append(row)
    cols = ['target', 'impl', 'unbound', 'band_lo', 'band_hi'] + \
           [x for b in W.GRID for x in ('b%d' % b, 'b%d_p' % b)]
    csv(os.path.join(TAB, 't03_gradient.csv'), rows, cols)
    dump(os.path.join(DATA, 'e03_gradient.json'),
         dict(grid=list(W.GRID), arms={n: p for n, p in prof.items()
                                       if n.startswith('cap')}))

    # the pass count at every setting, and the frontier
    counts = {n: dict(kind=p['kind'], bound=p['bound'], passed=p['passed'],
                      failed=p['failed']) for n, p in prof.items()}
    dump(os.path.join(DATA, 'e04_counts.json'), counts)
    rows = [dict(arm=n, kind=c['kind'], bound=c['bound'], passed=c['passed'],
                 failed='; '.join(c['failed'])) for n, c in sorted(counts.items())]
    csv(os.path.join(TAB, 't04_counts.csv'), rows, ['arm', 'kind', 'bound', 'passed', 'failed'])

    # the frontier: for every measurement the cap can move, the interval of
    # bounds that holds it, and whether the intervals intersect
    fr = {}
    for k in W.TARGETS:
        ok = {}
        for impl in ('drop', 'redraw'):
            ok[impl] = [b for b in W.GRID
                        if prof.get('cap%d_%s' % (b, impl))
                        and prof['cap%d_%s' % (b, impl)]['checks'].get(k, {}).get('pass_')]
        fr[k] = dict(bounds_that_pass=ok, band=list(band[k]),
                     movable=any(ok['drop'] or ok['redraw']),
                     unreachable=not (ok['drop'] or ok['redraw']))
    # the intersection over every measurement at least one bound holds
    for impl in ('drop', 'redraw'):
        sets = [set(fr[k]['bounds_that_pass'][impl]) for k in W.TARGETS
                if fr[k]['bounds_that_pass'][impl]]
        fr.setdefault('intersection', {})[impl] = sorted(set.intersection(*sets)) if sets else []
        fr['intersection'][impl + '_unreachable'] = [k for k in W.TARGETS
                                                     if not fr[k]['bounds_that_pass'][impl]]
    dump(os.path.join(DATA, 'e05_frontier.json'), fr)
    rows = [dict(target=k, drop=';'.join(str(x) for x in v['bounds_that_pass']['drop']),
                 redraw=';'.join(str(x) for x in v['bounds_that_pass']['redraw']))
            for k, v in fr.items() if isinstance(v, dict) and 'bounds_that_pass' in v]
    csv(os.path.join(TAB, 't05_frontier.csv'), rows, ['target', 'drop', 'redraw'])

    print('tables: %d arms profiled' % len(prof))
    for n in sorted(prof, key=lambda x: (-prof[x]['passed'], x)):
        print('  %-14s %2d/%2d  fails %s' % (n, prof[n]['passed'], prof[n]['total'],
                                             ','.join(prof[n]['failed'])))
    print('frontier intersection', fr.get('intersection'))


if __name__ == '__main__':
    stage = sys.argv[1] if len(sys.argv) > 1 else 'check'
    arg = sys.argv[2] if len(sys.argv) > 2 else None
    if stage == 'check':
        check()
    elif stage == 'bands':
        bandfile()
    elif stage == 'ref':
        ref()
    elif stage == 'arms':
        arms(arg)
    elif stage == 'tables':
        tables()
    else:
        raise SystemExit('unknown stage %s' % stage)
