#!/usr/bin/env python3
"""Wave 24 lane A: the boundary table and the cap on one surface.

Wave 23 closed the in-line boundary MI at section B's own size with a table
weighted at 0.95, and paid for it in the type count; the nine-glyph cap bought
the type count back and opened the doubleton.  Two mechanisms, measured
separately, each fixing what the other breaks.  This lane puts them on one grid
and reports the surface: the table's weight on one axis, the cap's bound on the
other, all fifteen measurements at every cell, three seeds.

Imported, not re-implemented: wave 23's lane A library (`w23lib`), which brings
wave 22's bands, batteries and generators, wave 21's battery, wave 19's
protocol, wave 15's instrument and page budgets, wave 14's form table and its
cross-validation, wave 12's character model, sandhi table and width hazard, and
wave 10's parse and corpus.  Nothing in those files is edited.

The only new objects here are the two-axis generator, the cell bookkeeping and
the surface arithmetic.  Nothing here is a decipherment.  No number here says
what a word means.
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))       # labs/instinct
W23 = os.path.join(LAB, 'wave23', 'boundaryfit', 'code')
if W23 not in sys.path:
    sys.path.insert(0, W23)
import w23lib as M                                                     # noqa: E402

A = M.A                       # w22lib: the fifteen, the bands, the scorer
B14 = M.B14                   # w14lib: the form table, its ladder, its cv
L = M.L                       # w10lib: the parse and the corpus
W = M.W                       # w21lib: the battery
W12 = M.W12                   # wave 12: the sandhi table
X = M.X                       # wave 15: the instrument and the budgets

DATA = os.path.abspath(os.path.join(HERE, '..', 'data'))
TAB = os.path.abspath(os.path.join(HERE, '..', 'tables'))
PARTS = os.path.join(DATA, 'parts')

N_B = M.N_B
SEEDS = M.SEEDS
FLOOR = M.FLOOR

# the two axes.  Weight 1.00 is carried as an edge row, not as a candidate: it
# is the unsmoothed maximum-likelihood table, the trap wave 14 named.
LAMS = (0.85, 0.90, 0.95, 1.00)
BOUNDS = (8, 9, 10, 11, 12, 14)
BOUND_MAX = 16                # w12lib.MAXW: the bound cannot bind here
DIR_A = (12, 35, 60)          # the Dirichlet family's concentration, a x bound


def bands():
    """Wave 21's fifteen bands, from wave 22's derived file.  Not re-derived
    here: the bands are the record's, and a lane that re-centred them would be
    judging its own verdict."""
    p = os.path.join(HERE, '..', '..', '..', 'wave22', 'combination', 'data',
                     'e01_bands.json')
    d = json.load(open(p))
    return {k: tuple(v) for k, v in d['band'].items()}, d['B']


BAND, B_VAL = bands()


def save(name, obj):
    os.makedirs(DATA, exist_ok=True)
    path = os.path.join(DATA, name + '.json')
    with open(path, 'w') as f:
        json.dump(obj, f, indent=1, default=float)
    print('wrote', path)
    return path


def r4(x):
    return None if x is None else round(float(x), 4)


# ---------------------------------------------------------------------------
# the two families of boundary table
# ---------------------------------------------------------------------------

_TAB = {}


def jm_table(lam, k=1):
    """A Jelinek-Mercer form table at a fixed weight, fitted on B's own in-line
    pairs.  lam=None would tune it; here the weight is the axis."""
    key = ('jm', lam, k)
    if key not in _TAB:
        tab = B14.FormTable(k, [lam] * k).fit(B14.inline_pairs(M.corpus_lines()))
        _TAB[key] = tab
    return _TAB[key]


def dir_table(a, k=1):
    key = ('dir', a, k)
    if key not in _TAB:
        tab = M.DirTable(k, a).fit(B14.inline_pairs(M.corpus_lines()))
        _TAB[key] = tab
    return _TAB[key]


def table_mi(tab, lines=None):
    ip = B14.inline_pairs(lines if lines is not None else M.corpus_lines())
    return tab.model_mi(ip)


# ---------------------------------------------------------------------------
# the generator: S2 with a table at the boundary and a bound on the word
# ---------------------------------------------------------------------------

def gen_arm(tab, bound, rng, mode='redraw'):
    """S2 as the branch fits it on section B, with `tab` supplying the first
    glyph of every word that has a predecessor in its line, and every word
    longer than `bound` glyphs treated by `mode`:

      redraw  the word is drawn again from the same position vocabulary, which
              is wave 21's sentence and wave 23's cap arm
      drop    the word is removed and the budget is made up elsewhere, which is
              wave 21's code

    `bound=None` runs the unbound arm through the same code path, so the two
    ends of the gradient are one path when the bound does not bind.
    """
    Mi = A.instrument()
    lines, page_of = [], []
    for page, ntoks in A.budgets():
        made, cur = 0, []
        while made < ntoks:
            kk = len(cur) + 1
            prev = cur[-1] if cur else None
            close = rng.random() < Mi['hz'](kk)
            role = 'fin' if close else ('ini' if kk == 1 else 'int')
            wm = {'fin': Mi['w_fin'], 'int': Mi['w_int'], 'ini': Mi['w_ini']}[role]
            prefix = tab.prefix(prev, rng) if prev is not None else ''
            w = wm.word(rng, prefix)
            if bound is not None and L.glen(w) > bound:
                if mode == 'drop':
                    continue
                for _ in range(400):
                    w = wm.word(rng, prefix)
                    if L.glen(w) <= bound:
                        break
            cur.append(w)
            made += 1
            if close:
                lines.append(cur)
                page_of.append(page)
                cur = []
        if cur:
            lines.append(cur)
            page_of.append(page)
    return [Ln for Ln in lines if Ln], page_of


def run_cell(tab, bound, seed, mode='redraw', tag=''):
    """One arm at one seed, measured on the fifteen by wave 21's battery."""
    rng = random.Random(seed)
    lines, page_of = gen_arm(tab, bound, rng, mode=mode)
    flat = M.measure(lines, page_of, seed)
    ip = B14.inline_pairs(lines)
    flat['asserted_mi'] = tab.model_mi(ip) if ip else None
    flat['ctx_cells'] = len(Counter(L.lastg(a) for a, b in ip))
    flat['tag'] = tag
    flat['seed'] = seed
    flat['bound'] = bound
    flat['mode'] = mode
    return flat


# ---------------------------------------------------------------------------
# parts: one file per arm and seed, so a stopped run leaves what it has
# ---------------------------------------------------------------------------

def part_name(tag, seed):
    return os.path.join(PARTS, '%s_s%d.json' % (tag, seed))


def has_part(tag, seed):
    return os.path.exists(part_name(tag, seed))


def write_part(tag, seed, flat):
    os.makedirs(PARTS, exist_ok=True)
    with open(part_name(tag, seed), 'w') as f:
        json.dump(flat, f, default=float)
    return part_name(tag, seed)


def read_parts(tags=None):
    out = []
    if not os.path.isdir(PARTS):
        return out
    for fn in sorted(os.listdir(PARTS)):
        if not fn.endswith('.json'):
            continue
        d = json.load(open(os.path.join(PARTS, fn)))
        if tags is None or d.get('tag') in tags:
            out.append(d)
    return out


# ---------------------------------------------------------------------------
# the surface
# ---------------------------------------------------------------------------

def cell_tag(fam, param, bound):
    if fam == 'jm':
        return 'jm%03d_b%s' % (round(param * 100), bound)
    return 'dir%s_b%s' % (param, bound)


def profile(flat):
    return A.score(flat, BAND)


def cell_summary(arms):
    """One cell's profile: per measurement the three seeds, whether every seed
    holds it, and the worst seed's margin.

    A measurement is `held` when all three seeds are inside the band.  That is
    stricter than counting seeds, and it is the rule the branch has been reading
    to when it says a value is over the floor; the per-seed count is reported
    beside it.
    """
    sc = [profile(a) for a in arms]
    out = dict(n=len(arms), seeds=[a['seed'] for a in arms], meas={},
               passed_per_seed=[sum(1 for v in s.values() if v['pass_']) for s in sc],
               holds=0, held=[], failed=[])
    for k in A.TARGETS:
        if k not in sc[0]:
            continue
        vals = [s[k]['value'] for s in sc]
        ms = [s[k]['margin'] for s in sc]
        held = all(s[k]['pass_'] for s in sc)
        out['meas'][k] = dict(values=vals, mean=sum(vals) / len(vals),
                              min=min(vals), max=max(vals),
                              margins=ms, margin_min=min(ms),
                              margin_mean=sum(ms) / len(ms),
                              band=list(BAND[k]), seeds_passing=sum(
                                  1 for s in sc if s[k]['pass_']), held=held)
        (out['held'] if held else out['failed']).append(k)
    out['holds'] = len(out['held'])
    return out
