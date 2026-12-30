#!/usr/bin/env python3
"""Wave 24 lane A runner: the boundary table and the cap on one surface.

Stages, each writing its own file before the next starts:

  check     the instrument is the branch's: the bands, B, the five manuscript
            objects, the 28 real corpora at B's size, the held-out information
            at every weight, and wave 23's own arms reproduced
  grid      the surface: weight x bound, three seeds, all fifteen
  dir       the same surface for the Dirichlet family, so the weight axis is not
            one family's artefact
  drop      the cap's other implementation at the frontier cells
  surface   what the grid holds, which measurement binds, and what the band
            corner costs
  tables    every table from the data files

Every arm and seed writes its own part file under data/parts/ before the next
arm starts, and every stage skips parts that already exist, so a stopped run
leaves what it has and resumes from the first missing part.
"""
import json
import math
import os
import random
import statistics
import sys
import time
from collections import Counter, OrderedDict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w24lib as M                                                     # noqa: E402

A = M.A
B14 = M.B14
L = M.L
W = M.W

DATA = M.DATA
TAB = M.TAB
BAND = M.BAND
B_VAL = M.B_VAL
SEEDS = M.SEEDS

REF = os.path.join(HERE, '..', '..', '..', 'wave21', 'saturation', 'data',
                   'e01_reference.json')


def save(name, obj):
    return M.save(name, obj)


def r4(x):
    return None if x is None else round(float(x), 4)


# ---------------------------------------------------------------------------
# check: the instrument, and the warrant for each band
# ---------------------------------------------------------------------------

def flat_of(obj):
    return {k: A.dig(obj, k) for k in A.TARGETS}


def exp_check():
    """Three things before any arm is run.

    1. The fifteen bands and B's value for each, from wave 22's file.
    2. Every object the branch already measures at or near B's size, scored on
       the fifteen: the four manuscript sections, IT:B, and the 28 real corpora
       at 6,259 tokens.  This is the warrant for question two: a band that a
       second transcription of the same pages fails is not a test of the text.
    3. The held-out information of the table at every weight on the axis, and
       wave 23's own arms reproduced through this lane's code path.
    """
    ref = json.load(open(REF))
    out = dict(bands={k: list(v) for k, v in BAND.items()}, B=B_VAL,
               objects=[], weights=[])

    for obj in ref['objects']:
        tag = obj['tag']
        if tag not in ('ZL:B', 'ZL:S', 'ZL:H', 'ZL:T', 'IT:B') and \
                not tag.startswith('real:'):
            continue
        flat = flat_of(obj)
        sc = A.score(flat, BAND)
        toks = A.dig(obj, 'support.tokens')
        out['objects'].append(dict(
            tag=tag, tokens=toks, pass_=sum(1 for v in sc.values() if v['pass_']),
            n=len(sc),
            failed=[dict(measurement=k, value=sc[k]['value'], margin=sc[k]['margin'])
                    for k in sc if not sc[k]['pass_']],
            values={k: sc[k]['value'] for k in sc},
            margins={k: sc[k]['margin'] for k in sc}))

    # the held-out information at every weight on the axis, at B's size
    lines = M.M.corpus_lines()
    ip = B14.inline_pairs(lines)
    for lam in M.LAMS + (0.98,):
        tab = M.jm_table(lam)
        rec = dict(lam=lam, model_mi_B=tab.model_mi(ip),
                   ce_B=tab.cross_entropy_bits(ip),
                   cv=M.M.cv_info(lines, 1, [lam], folds=5))
        out['weights'].append(rec)
    for a in M.DIR_A:
        tab = M.dir_table(a)
        out['weights'].append(dict(a=a, model_mi_B=tab.model_mi(ip),
                                   ce_B=tab.cross_entropy_bits(ip)))

    save('e00_instrument', out)
    for o in out['objects']:
        if o['tag'] in ('ZL:B', 'ZL:S', 'ZL:H', 'ZL:T', 'IT:B'):
            print(o['tag'], o['tokens'], o['pass_'], o['failed'])
    for w in out['weights']:
        print({k: r4(v) if isinstance(v, float) else v for k, v in w.items()
               if k in ('lam', 'a', 'model_mi_B', 'ce_B')},
              'cv', r4(w['cv']['cv_mi']) if 'cv' in w else None)


def exp_repro():
    """Wave 23's four arms through this lane's code path: the plain line
    machine, weights 0.90 and 0.95 unbounded, and the nine-glyph cap at 0.95.
    If these do not reproduce, the surface is not comparable with the record."""
    todo = []
    for seed in SEEDS:
        todo.append(('repro_plain', None, None, seed))
        todo.append(('repro_jm090', 0.90, None, seed))
        todo.append(('repro_jm095', 0.95, None, seed))
        todo.append(('repro_jm095_b9', 0.95, 9, seed))
    done = []
    for tag, lam, bound, seed in todo:
        if M.has_part(tag, seed):
            continue
        if tag == 'repro_plain':
            rng = random.Random(seed)
            gl, gp = M.M.gen_plain(rng)
            flat = M.M.measure(gl, gp, seed)
        else:
            flat = M.run_cell(M.jm_table(lam), bound, seed, tag=tag)
        flat['tag'] = tag
        M.write_part(tag, seed, flat)
        done.append(flat)
    arms = M.read_parts({t[0] for t in todo})
    out = dict(arms=[dict(tag=a['tag'], seed=a['seed'],
                          mi_in=a.get('line.mi_in'),
                          types=a.get('support.types'),
                          doubleton=a.get('support.doubleton'),
                          top10=a.get('support.top10')) for a in arms])
    save('e01_repro', out)
    for a in out['arms']:
        print(a['tag'], a['seed'], r4(a['mi_in']), a['types'], r4(a['doubleton']))


# ---------------------------------------------------------------------------
# grid: the surface
# ---------------------------------------------------------------------------

def cells_jm():
    return [(M.cell_tag('jm', lam, b), 'jm', lam, b) for lam in M.LAMS
            for b in M.BOUNDS]


def cells_dir():
    return [(M.cell_tag('dir', a, b), 'dir', a, b) for a in (12, 35)
            for b in (9, 10, 11)]


def cells_drop():
    return [('drop_jm095_b%d' % b, 'drop', 0.95, b) for b in (9, 10, 11)]


def run_cells(cells, budget=None):
    """Run every cell-seed that has no part yet, in order, until the budget in
    seconds runs out.  Each arm writes its part before the next starts."""
    t0 = time.time()
    ran, skipped = 0, 0
    for tag, fam, param, bound in cells:
        tab = None
        for seed in SEEDS:
            if M.has_part(tag, seed):
                skipped += 1
                continue
            if budget is not None and time.time() - t0 > budget:
                print('budget reached after %d arms' % ran)
                return ran
            if tab is None:
                tab = (M.jm_table(param) if fam in ('jm', 'drop')
                       else M.dir_table(param))
            mode = 'drop' if fam == 'drop' else 'redraw'
            flat = M.run_cell(tab, bound, seed, mode=mode, tag=tag)
            flat['fam'] = fam
            flat['param'] = param
            M.write_part(tag, seed, flat)
            ran += 1
            print('%-18s seed %3d  mi_in %s  types %s  doubleton %s  holds %s'
                  % (tag, seed, r4(flat.get('line.mi_in')), flat.get('support.types'),
                     r4(flat.get('support.doubleton')),
                     sum(1 for k, v in A.score(flat, BAND).items() if v['pass_'])))
    print('ran %d, %d already present' % (ran, skipped))
    return ran


def exp_grid(budget=None):
    cells = cells_jm()
    run_cells(cells, budget)
    merge('e02_grid', cells)


def exp_dir(budget=None):
    cells = cells_dir()
    run_cells(cells, budget)
    merge('e03_dir', cells)


def exp_drop(budget=None):
    cells = cells_drop()
    run_cells(cells, budget)
    merge('e04_drop', cells)


def merge(name, cells):
    """One summary per cell, from the parts, written only for complete cells."""
    tags = {c[0] for c in cells}
    arms = M.read_parts(tags)
    by = {}
    for a in arms:
        by.setdefault(a['tag'], []).append(a)
    out = dict(cells=[], incomplete=[])
    for tag, fam, param, bound in cells:
        aa = sorted(by.get(tag, []), key=lambda x: x['seed'])
        if len(aa) < len(SEEDS):
            out['incomplete'].append(dict(tag=tag, have=len(aa)))
            continue
        s = M.cell_summary(aa)
        s.update(tag=tag, fam=fam, param=param, bound=bound,
                 asserted_mi=sum(a.get('asserted_mi') or 0 for a in aa) / len(aa))
        out['cells'].append(s)
    save(name, out)
    for c in out['cells']:
        print('%-18s holds %2d/15  per-seed %s  failed %s'
              % (c['tag'], c['holds'], c['passed_per_seed'],
                 ','.join(k.split('.')[-1] for k in c['failed'])))
    return out


STAGES = OrderedDict(check=exp_check, repro=exp_repro, grid=exp_grid, dir=exp_dir,
                     drop=exp_drop)

if __name__ == '__main__':
    budget = None
    args = [a for a in sys.argv[1:]]
    if '--budget' in args:
        i = args.index('--budget')
        budget = float(args[i + 1])
        del args[i:i + 2]
    for name in args:
        print('==', name, flush=True)
        fn = STAGES[name]
        if name in ('grid', 'dir', 'drop'):
            fn(budget)
        else:
            fn()
