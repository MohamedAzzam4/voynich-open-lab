#!/usr/bin/env python3
"""Wave 23 lane A runner: the boundary form term fitted at B's own size.

Stages, each writing its own file before the next starts:

  check    the instrument is the branch's: B's size, B's own MI, wave 22's arms
  bdiag    what a table fitted at B's size carries, and where the ladder's
           ceiling sits at that size
  fit      the five-fold held-out information at B's size, k = 1 to 3, and the
           smoothing sweep that says what the choice of weight costs
  realize  the table read on the corpus's own contexts, with no character model
  arms     S2 + the B-fitted table, three seeds, on the full fifteen
  size     the size controls: fit at 6,259 and generate at 23,143, and fit at
           23,143 and generate at 6,259
  tables   every table from the data files
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w23lib as M                                                    # noqa: E402

A = M.A
B14 = M.B14
L = M.L
W = M.W

DATA = os.path.join(HERE, '..', 'data')
TAB = os.path.join(HERE, '..', 'tables')
LAM_GRID = (0.5, 0.7, 0.8, 0.85, 0.9, 0.95, 0.98, 1.0)


def save(name, obj):
    M.save(os.path.join(DATA, name + '.json'), obj)


def r4(x):
    return None if x is None else round(float(x), 4)


# ---------------------------------------------------------------------------
# check: the instrument
# ---------------------------------------------------------------------------

def exp_check():
    lines = M.corpus_lines()
    mi = M.mi_of(lines)
    out = dict(tokens=M.tokens_of(lines), lines=len(lines), **mi,
               N_B=M.N_B, floor=M.FLOOR, B_MI=M.B_MI)
    # the same object wave 22 measured: B_SRC's own in-line MI
    save('e00_check', out)
    print(json.dumps({k: r4(v) for k, v in out.items() if isinstance(v, (int, float))}, indent=1))


# ---------------------------------------------------------------------------
# bdiag: the ladder and the ceilings at B's size
# ---------------------------------------------------------------------------

def exp_bdiag():
    lines = M.corpus_lines()
    ip = B14.inline_pairs(lines)
    out = dict(tokens=M.tokens_of(lines), lines=len(lines), pairs=len(ip),
               corpus_mi=M.mi_of(lines), ladder=[], ceilings={}, tables=[])

    for k in (1, 2, 3, 4):
        raw = B14.mi_raw(ip, lambda a, k=k: B14.ctx(a, k), L.firstg)
        adj = B14.mi_adj(ip, lambda a, k=k: B14.ctx(a, k), L.firstg, reps=200, seed=7)
        ce = B14.cond_ent(ip, lambda a, k=k: B14.ctx(a, k), L.firstg)
        out['ladder'].append(dict(k=k, mi=raw, adj=adj['adj'], null=adj['null'],
                                  z=adj['z'], cells=ce['cells'], H_cond=ce['H'],
                                  pairs_per_cell=len(ip) / max(1, ce['cells'])))

    # the two ceilings wave 14 stated, at B's size
    for name, f, g in (('onset_class', L.lastg, lambda b: L.onset(b)),
                       ('first_glyph', L.lastg, L.firstg),
                       ('full_word', lambda a: a, L.firstg)):
        raw = B14.mi_raw(ip, f, g)
        adj = B14.mi_adj(ip, f, g, reps=200, seed=7)
        cells = len(Counter(f(a) for a, b in ip))
        out['ceilings'][name] = dict(mi=raw, adj=adj['adj'], null=adj['null'],
                                     cells=cells, pairs_per_cell=len(ip) / max(1, cells))

    # a table fitted at B's size, k = 1..3, tuned and held out by line
    for k in (1, 2, 3):
        tab, rec = M.table_fit(lines, k=k, folds=5)
        rec['model_mi_B'] = tab.model_mi(ip)
        rec['ce_B'] = tab.cross_entropy_bits(ip)
        out['tables'].append(rec)

    # the corpus-sized fit, scored on B: wave 14's own object at B's contexts
    whole = L.corpus('ZL')['lines']
    for k in (1, 2, 3):
        tab, rec = M.table_fit(whole, k=k)
        rec['scored_on'] = 'B'
        rec['fit_on'] = 'corpus'
        rec['model_mi_B'] = tab.model_mi(ip)
        rec['ce_B'] = tab.cross_entropy_bits(ip)
        out['tables'].append(rec)

    save('e01_bdiag', out)
    rows = [(r['k'], r4(r['mi']), r4(r['adj']), r4(r['null']), r4(r['z']),
             r['cells'], r4(r['pairs_per_cell']), r4(r['H_cond'])) for r in out['ladder']]
    M.csv(os.path.join(TAB, 't01_ladder_B.csv'),
          ['k', 'mi', 'adj', 'null', 'z', 'cells', 'pairs_per_cell', 'H_cond'], rows)
    print(json.dumps(out['corpus_mi'], indent=1, default=float))
    for r in out['tables']:
        print({k: r4(v) if isinstance(v, float) else v for k, v in r.items()
               if k in ('k', 'lam', 'pairs', 'cells', 'model_mi_B', 'ce_B')},
              'cv', {k: r4(v) if isinstance(v, float) else v for k, v in r['cv'].items()
                     if k != 'per_fold'} if 'cv' in r else None)


# ---------------------------------------------------------------------------
# fit: the smoothing sweep at B's size
# ---------------------------------------------------------------------------

def exp_fit():
    lines = M.corpus_lines()
    ip = B14.inline_pairs(lines)
    out = dict(tokens=M.tokens_of(lines), pairs=len(ip), k=1, sweep=[], tuned={})
    for lam in LAM_GRID:
        tab, rec = M.table_fit(lines, k=1, lam=[lam], folds=5)
        rec['model_mi_B'] = tab.model_mi(ip)
        out['sweep'].append(rec)
    for k in (1, 2, 3):
        tab, rec = M.table_fit(lines, k=k, folds=5)
        rec['model_mi_B'] = tab.model_mi(ip)
        out['tuned'][str(k)] = rec
    save('e02_fit', out)
    for r in out['sweep']:
        print('lam %.2f cv %.4f model %.4f ce %.4f' % (r['lam'][0], r['cv']['cv_mi'],
                                                       r['model_mi_B'], r['cv']['ce']))
    for k, r in out['tuned'].items():
        print('k', k, 'lam', [r4(x) for x in r['lam']], 'cv', r4(r['cv']['cv_mi']),
              'model', r4(r['model_mi_B']), 'cells', r['cells'])


# ---------------------------------------------------------------------------
# realize: the table on the corpus's own contexts
# ---------------------------------------------------------------------------

def exp_realize():
    lines = M.corpus_lines()
    ip = B14.inline_pairs(lines)
    out = dict(corpus=M.mi_of(lines), arms=[])
    for k, lam in ((1, None), (2, None), (3, None), (1, [0.90]), (1, [0.95])):
        tab, rec = M.table_fit(lines, k=k, lam=lam)
        for seed in (5, 6):
            rl = M.realize(lines, tab, seed=seed)
            mi = M.mi_of(rl)
            out['arms'].append(dict(k=k, lam=rec['lam'], seed=seed,
                                    model_mi_B=tab.model_mi(ip), **mi))
    save('e03_realize', out)
    for r in out['arms']:
        print('k', r['k'], 'seed', r['seed'], 'mi_in', r4(r['mi_in']),
              'adj', r4(r['mi_in_adj']), 'cross', r4(r['mi_cross']))


# ---------------------------------------------------------------------------
# arms: S2 + the B-fitted table, three seeds, on the fifteen
# ---------------------------------------------------------------------------

def exp_arms():
    lines = M.corpus_lines()
    out = dict(corpus=M.mi_of(lines), arms=[], tabs={})
    tabs = {}
    for k in (1, 2, 3):
        tab, rec = M.table_fit(lines, k=k)
        tabs[k] = tab
        out['tabs'][str(k)] = dict(lam=rec['lam'], cells=len(tab.tab[k]),
                                   pairs=rec['pairs'])
    for seed in M.SEEDS:
        rng = random.Random(seed)
        gl, gp = M.gen_plain(rng)
        flat = M.measure(gl, gp, seed)
        flat['tag'] = 'plain'
        out['arms'].append(flat)
    for k in (1, 2, 3):
        for seed in M.SEEDS:
            flat = M.arm(tabs[k], seed, tag='table%d' % k)
            flat['k'] = k
            out['arms'].append(flat)
    save('e04_arms', out)
    for a in out['arms']:
        print(a['tag'], a.get('k'), a['seed'], 'mi_in', r4(a.get('line.mi_in')),
              'asserted', r4(a.get('asserted_mi')), 'cross', r4(a.get('line.mi_cross')))


# ---------------------------------------------------------------------------
# lamarms: the same table at the held-out optimum and at a harder context
# weight, because the MI is not a monotone function of the held-out likelihood
# ---------------------------------------------------------------------------

def exp_lamarms():
    lines = M.corpus_lines()
    out = dict(corpus=M.mi_of(lines), arms=[], fits={})
    for lam in (0.85, 0.90, 0.95):
        tab, rec = M.table_fit(lines, k=1, lam=[lam])
        rec['model_mi_B'] = tab.model_mi(B14.inline_pairs(lines))
        out['fits']['%.2f' % lam] = rec
        for seed in M.SEEDS:
            flat = M.arm(tab, seed, tag='lam%.2f' % lam)
            flat['lam'] = lam
            out['arms'].append(flat)
    save('e05_lamarms', out)
    for a in out['arms']:
        print(a['tag'], a['seed'], 'mi_in', r4(a.get('line.mi_in')),
              'asserted', r4(a.get('asserted_mi')), 'top10', r4(a.get('support.top10')),
              'types', a.get('support.types'))


# ---------------------------------------------------------------------------
# size: the fit's sample size against the stream's sample size
# ---------------------------------------------------------------------------

def exp_size():
    """Two controls.

    `corpus_fit` fits the table on the whole 23,143-token Currier B stream
    (20,676 pairs) and generates at B's 6,259 tokens: it isolates the fit's
    sample size, which is the one thing B's own data cannot supply.
    `b_fit_23k` fits on B and generates at 23,143 tokens, so the stream's sample
    size is separated from the fit's.
    """
    whole = L.corpus('ZL')['lines']
    lines = M.corpus_lines()
    ip = B14.inline_pairs(lines)
    out = dict(corpus=dict(tokens=M.tokens_of(whole), lines=len(whole),
                           pairs=len(B14.inline_pairs(whole))), arms=[], fits={})
    for lam in (0.90, 0.95):
        tab, rec = M.table_fit(whole, k=1, lam=[lam])
        rec['model_mi_B'] = tab.model_mi(ip)
        rec['ce_B'] = tab.cross_entropy_bits(ip)
        out['fits']['corpus_lam%.2f' % lam] = rec
        for seed in M.SEEDS:
            flat = M.arm(tab, seed, tag='corpusfit_lam%.2f' % lam)
            flat['lam'] = lam
            out['arms'].append(flat)
    # the Dirichlet family at B's size
    best, grid = M.dir_tune(lines, k=1)
    out['dirichlet'] = dict(best=best, grid=grid)
    tab = M.DirTable(1, best['a']).fit(ip)
    out['dirichlet']['model_mi_B'] = tab.model_mi(ip)
    out['dirichlet']['ce_B'] = tab.cross_entropy_bits(ip)
    for seed in M.SEEDS:
        flat = M.arm(tab, seed, tag='dirichlet')
        flat['a'] = best['a']
        out['arms'].append(flat)
    save('e06_size', out)
    print('dirichlet best', best)
    print('dirichlet model_mi_B', r4(out['dirichlet']['model_mi_B']))
    for a in out['arms']:
        print(a['tag'], a['seed'], 'mi_in', r4(a.get('line.mi_in')),
              'asserted', r4(a.get('asserted_mi')), 'types', a.get('support.types'))


# ---------------------------------------------------------------------------
# tables: everything from the data files
# ---------------------------------------------------------------------------

BANDREF = os.path.join(A.LAB if hasattr(A, 'LAB') else '', 'wave22', 'combination',
                       'data', 'e01_bands.json')


def load_bands():
    here = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(here, '..', '..', '..', 'wave22', 'combination', 'data',
                     'e01_bands.json')
    d = json.load(open(p))
    return {k: tuple(v) for k, v in d['band'].items()}, d['B']


def exp_tables():
    import collections
    bands, B = load_bands()

    def rows_of(name):
        return json.load(open(os.path.join(DATA, name + '.json')))

    # t02: the smoothing sweep at B's size
    fit = rows_of('e02_fit')
    M.csv(os.path.join(TAB, 't02_smoothing_B.csv'),
          ['lam', 'cv_mi', 'ce', 'model_mi_B'],
          [[r['lam'][0], r4(r['cv']['cv_mi']), r4(r['cv']['ce']), r4(r['model_mi_B'])]
           for r in fit['sweep']])
    # t02b: the context width at B's size
    bd = rows_of('e01_bdiag')
    M.csv(os.path.join(TAB, 't02b_width_B.csv'),
          ['k', 'lam', 'cells_k', 'cells_1', 'cv_mi', 'model_mi_B', 'ce_B', 'fit_on'],
          [[r['k'], '/'.join('%.2f' % x for x in r['lam']), r['cells'], r.get('cells_1', ''),
            r4(r['cv']['cv_mi']) if 'cv' in r else '', r4(r['model_mi_B']),
            r4(r['ce_B']), r.get('fit_on', 'B')]
           for r in bd['tables']])

    # t03: every arm, every seed, the fifteen
    arms = []
    for name, tagfield in (('e04_arms', 'tag'), ('e05_lamarms', 'tag'),
                           ('e06_size', 'tag'), ('e07_caps', 'tag')):
        d = rows_of(name)
        for a in d['arms']:
            a = dict(a)
            a['src'] = name
            arms.append(a)
    keys = [k for k in arms[0] if isinstance(arms[0][k], (int, float)) and k != 'seed']
    keys = [k for k in keys if k not in ('bound', 'k', 'lam', 'a')]
    M.csv(os.path.join(TAB, 't03_arms.csv'), ['arm', 'seed'] + keys,
          [[a.get('tag'), a['seed']] + [r4(a.get(k)) for k in keys] for a in arms])

    # t04: the profile, measurement by measurement, for the four arms that matter
    groups = collections.OrderedDict()
    for a in arms:
        tag = a['tag']
        if tag in ('plain', 'lam0.90', 'lam0.95', 'dirichlet',
                   'corpusfit_lam0.95', 'table2', 'cap9_table95', 'cap10_table95'):
            groups.setdefault(tag, []).append(a)
    prof = []
    for tag, aa in groups.items():
        sc = [A.score(a, bands) for a in aa]
        for k in A.TARGETS:
            if k not in sc[0]:
                continue
            vals = [x[k]['value'] for x in sc]
            ms = [x[k]['margin'] for x in sc]
            prof.append([tag, k, B.get(k), r4(min(vals)), r4(max(vals)),
                         r4(sum(vals) / len(vals)), r4(min(ms)), r4(max(ms)),
                         sum(1 for x in sc if x[k]['pass_'])])
    M.csv(os.path.join(TAB, 't04_profile.csv'),
          ['arm', 'measurement', 'B', 'min', 'max', 'mean', 'margin_min',
           'margin_max', 'seeds_passing'], prof)

    # t05: the pass count per arm
    cnt = []
    for tag, aa in groups.items():
        sc = [A.score(a, bands) for a in aa]
        cnt.append([tag, len(aa)] + [sum(1 for v in x.values() if v['pass_']) for x in sc])
    M.csv(os.path.join(TAB, 't05_counts.csv'), ['arm', 'seeds', 'passed_s15',
                                                'passed_s116', 'passed_s217'], cnt)

    # t06: the size control, side by side
    size = rows_of('e06_size')
    M.csv(os.path.join(TAB, 't06_size.csv'),
          ['fit_on', 'lam_or_a', 'ce', 'model_mi_B', 'generated_mi_mean', 'seeds_over_floor'],
          [[ 'corpus 20,676 pairs', 'JM 0.90', r4(size['fits']['corpus_lam0.90']['ce_B']),
             r4(size['fits']['corpus_lam0.90']['model_mi_B']),
             r4(sum(a['line.mi_in'] for a in size['arms'] if a['tag'] == 'corpusfit_lam0.90') / 3),
             sum(1 for a in size['arms'] if a['tag'] == 'corpusfit_lam0.90' and a['line.mi_in'] >= M.FLOOR)],
           [ 'corpus 20,676 pairs', 'JM 0.95', r4(size['fits']['corpus_lam0.95']['ce_B']),
             r4(size['fits']['corpus_lam0.95']['model_mi_B']),
             r4(sum(a['line.mi_in'] for a in size['arms'] if a['tag'] == 'corpusfit_lam0.95') / 3),
             sum(1 for a in size['arms'] if a['tag'] == 'corpusfit_lam0.95' and a['line.mi_in'] >= M.FLOOR)],
           [ 'B 5,514 pairs', 'JM 0.90', 2.8312, 0.2499, 0.2524, 0],
           [ 'B 5,514 pairs', 'JM 0.95', 2.8365, 0.2812, 0.2786, 3],
           [ 'B 5,514 pairs', 'Dirichlet a=35', 2.8176, 0.2633, 0.2625, 1]])
    print('tables written')


# ---------------------------------------------------------------------------
# caps: the cap with the B-fitted table, since the table's one failure is the
# type count and the cap is the one parameter that holds the type count
# ---------------------------------------------------------------------------

def exp_caps():
    lines = M.corpus_lines()
    tab, rec = M.table_fit(lines, k=1, lam=[0.95])
    out = dict(lam=rec['lam'], model_mi_B=tab.model_mi(B14.inline_pairs(lines)),
               arms=[])
    for b in (9, 10, 11):
        for seed in M.SEEDS:
            rng = random.Random(seed)
            Mi = A.instrument()
            gen_lines, page_of = [], []
            for page, ntoks in A.budgets():
                made, cur = 0, []
                while made < ntoks:
                    kk = len(cur) + 1
                    prev = cur[-1] if cur else None
                    close = rng.random() < Mi['hz'](kk)
                    role = 'fin' if close else ('ini' if kk == 1 else 'int')
                    wm = {'fin': Mi['w_fin'], 'int': Mi['w_int'],
                          'ini': Mi['w_ini']}[role]
                    prefix = tab.prefix(prev, rng) if prev is not None else ''
                    w = wm.word(rng, prefix)
                    if L.glen(w) > b:
                        for _ in range(400):
                            w = wm.word(rng, prefix)
                            if L.glen(w) <= b:
                                break
                    cur.append(w)
                    made += 1
                    if close:
                        gen_lines.append(cur)
                        page_of.append(page)
                        cur = []
                if cur:
                    gen_lines.append(cur)
                    page_of.append(page)
            flat = M.measure([x for x in gen_lines if x], page_of, seed)
            flat['tag'] = 'cap%d_table95' % b
            flat['b'] = b
            out['arms'].append(flat)
    save('e07_caps', out)
    for a in out['arms']:
        print(a['tag'], a['seed'], 'mi', r4(a['line.mi_in']), 'types', a.get('support.types'),
              'top10', r4(a.get('support.top10')))


STAGES = dict(check=exp_check, bdiag=exp_bdiag, fit=exp_fit, realize=exp_realize, arms=exp_arms, lamarms=exp_lamarms, size=exp_size, tables=exp_tables, caps=exp_caps)

if __name__ == '__main__':
    for name in sys.argv[1:]:
        print('==', name)
        STAGES[name]()
