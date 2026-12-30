#!/usr/bin/env python3
"""Wave 20 lane A: is the character level a transcription measurement?

EVA writes one manuscript glyph as one, two or three ASCII letters.  `ch` is a
single glyph written `c` + `h`; `sh` is `s` + `h`; `cth`, `ckh`, `cph` and `cfh`
are single glyphs written as three letters.  The branch's character model runs on
those letter strings, so on the manuscript it sees a symbol stream in which a
glyph is sometimes two symbols, one of which is almost perfectly predictable from
the other.  Wave 19's alphabet control merged *rare* glyphs and could not test
this.  This lane merges *frequent pairs* of a real corpus into single symbols,
the operation EVA performs on the manuscript, and re-runs both measurements with
everything else held fixed.

Everything is imported, not re-implemented: the parse and the manuscript corpus
from `wave10/linebreak/code/w10lib.py` (including its own EVA digraph map,
`w10lib.MERGE`), the character model and the held-out weights from
`wave12/joint/code/w12lib.py`, the instrument, the page budgets and the length
control from `wave15/inventory/code/w15lib.py`, the section slicing, the fits and
the breadth measure from `wave16/repetition/code/w16lib.py`, the 28 real corpora
at B's size, the paginator and the page measure from
`wave17/register/code/w17lib.py`, and wave 19's protocol wrapper from
`wave19/residual/code/w19alib.py`.

Nothing here is a decipherment.  No number here says what a word means.
"""
import math
import os
import random
import statistics
import sys
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))          # labs/instinct
W19 = os.path.join(LAB, 'wave19', 'residual', 'code')
W10 = os.path.join(LAB, 'wave10', 'linebreak', 'code')
W12 = os.path.join(LAB, 'wave12', 'joint', 'code')
W16 = os.path.join(LAB, 'wave16', 'repetition', 'code')
W17 = os.path.join(LAB, 'wave17', 'register', 'code')
for _p in (W19, W10, W12, W16, W17):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w19alib as A                                                  # noqa: E402
import w10lib as L                                                   # noqa: E402
import w12lib as W12                                                 # noqa: E402
import w16lib as R                                                   # noqa: E402
import w17lib as V                                                   # noqa: E402

N_B = A.N_B                 # 6,259 tokens, section B's size
PAGE = A.PAGE               # 329 tokens a page
REAL = A.REAL               # the 28 real corpora, wave 17's set
META = A.META
SECTIONS = A.SECTIONS       # B S H T C
REPS = 3
SEED = 15

# Symbol pool for merged pairs.  Must avoid '^' and '$' (the model's word
# markers) and every symbol the corpora already use.  Latin, Greek, Cyrillic and
# Arabic-script corpora are all covered by taking what is left over at run time.
POOL = ('#@%&*+=~?!0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        '§¶∆∏∑√∫≈≠≤≥€£¥¢µ·°')

# Wave 19's number for the manuscript's own merge degree, computed here rather
# than quoted, so the calibration has a source in this lane's data.
MASS_TARGET_KEY = 'ZL:B'


# ---------------------------------------------------------------------------
# the operation EVA performs: turn a frequent letter pair into one symbol
# ---------------------------------------------------------------------------

def _symbols(lines):
    return set(ch for Ln in lines for w in Ln for ch in w)


def pair_counts(lines):
    """Adjacent symbol pairs inside words.  Word boundaries are not pairs."""
    c = Counter()
    for Ln in lines:
        for w in Ln:
            for i in range(len(w) - 1):
                c[(w[i], w[i + 1])] += 1
    return c


def apply_rule(lines, pair, sym):
    """Replace every non-overlapping occurrence of `pair`, left to right."""
    a, b = pair
    out = []
    for Ln in lines:
        nl = []
        for w in Ln:
            r, i, n = [], 0, len(w)
            while i < n:
                if i < n - 1 and w[i] == a and w[i + 1] == b:
                    r.append(sym)
                    i += 2
                else:
                    r.append(w[i])
                    i += 1
            nl.append(''.join(r))
        out.append(nl)
    return out


def merge_rules(lines, m, mode='top', seed=7, letters_only=False):
    """Pick m merge rules and apply them in order, recomputing the pair counts
    after each one, which is what a transcriber adding digraph glyphs one at a
    time does.  `mode` chooses which pairs:

    `top`    the m commonest pairs, greedily re-counted after each merge;
    `random` m pairs drawn at random, each draw weighted by its own count, so the
             control absorbs about as much symbol mass as `top` without being
             the commonest pairs;
    `rare`   the m rarest attested pairs, the smallest mass a merge can absorb.

    `letters_only` refuses pairs that contain a symbol produced by an earlier
    merge, so every rule is a pair of original letters.  Off by default: EVA
    itself merges `cth` and `ckh`, which are compounds, so compound rules are
    part of what the convention does.
    """
    lines = [list(Ln) for Ln in lines]
    used = _symbols(lines)
    pool = [c for c in POOL if c not in used]
    original = set(used)
    rng = random.Random(seed)
    rules = []
    for k in range(min(m, len(pool))):
        c = pair_counts(lines)
        if letters_only:
            c = Counter({p: n for p, n in c.items() if p[0] in original and p[1] in original})
        if not c:
            break
        if mode == 'top':
            pair = max(c.items(), key=lambda x: (x[1], x[0]))[0]
        elif mode == 'rare':
            pair = min(c.items(), key=lambda x: (x[1], x[0]))[0]
        elif mode == 'random':
            tot = sum(c.values())
            t = rng.random() * tot
            acc = 0
            pair = None
            for p, n in c.items():
                acc += n
                if acc >= t:
                    pair = p
                    break
            pair = pair or next(iter(c))
        else:
            raise ValueError(mode)
        cnt = c[pair]
        sym = pool[k]
        lines = apply_rule(lines, pair, sym)
        rules.append(dict(rule=pair[0] + pair[1], sym=sym, count=cnt))
    return lines, rules


EVA_ORDER = ('cth', 'ckh', 'cph', 'cfh', 'ch', 'sh')   # w10lib.MERGE_ORDER


def eva_rules(lines, k=6, with_ct=False):
    """The manuscript's own digraph rules, longest first as `w10lib.digraph`
    applies them, cut to the k most frequent, and applied the same way.

    `with_ct` adds `ct`, which wave 19's limit sentence names alongside `ch` and
    `sh` but which the branch's own map does not merge.  Both are run because the
    sentence and the code disagree.
    """
    order = list(EVA_ORDER) + (['ct'] if with_ct else [])
    sym = {'cth': 'T', 'ckh': 'K', 'cph': 'P', 'cfh': 'F', 'ch': 'C', 'sh': 'S', 'ct': 'J'}
    # frequency of each rule on this corpus, so "the k commonest" is measured
    counts = {}
    for r in order:
        counts[r] = sum(w.count(r) for Ln in lines for w in Ln)
    order = sorted(order, key=lambda r: (-counts[r], -len(r), r))
    rules = []
    for r in order[:k]:
        n = sum(w.count(r) for Ln in lines for w in Ln)
        lines = apply_rule(lines, (r[0], r[1]), sym[r]) if len(r) == 2 else _apply_str(lines, r, sym[r])
        rules.append(dict(rule=r, sym=sym[r], count=n))
    return lines, rules


def _apply_str(lines, seq, sym):
    out = []
    for Ln in lines:
        nl = []
        for w in Ln:
            nl.append(w.replace(seq, sym))
        out.append(nl)
    return out


def merge_eva(lines, k=6, with_ct=False):
    """The manuscript with its digraphs written as single glyphs."""
    return eva_rules(lines, k=k, with_ct=with_ct)


# ---------------------------------------------------------------------------
# the calibration: how much of the text the merge absorbs
# ---------------------------------------------------------------------------

def positions(lines):
    return sum(len(w) for w in A.tokens(lines))


def absorbed(before, after):
    """Share of symbol positions the merge absorbed: 0 means nothing merged."""
    p0, p1 = positions(before), positions(after)
    return (p0 - p1) / p0 if p0 else None


def m_for_mass(lines, target, cap=40, mode='top'):
    """How many top-pair merges it takes to absorb `target` of the positions,
    which is the calibration that holds the merge *degree* fixed rather than the
    rule count."""
    cur = [list(Ln) for Ln in lines]
    used = _symbols(cur)
    pool = [c for c in POOL if c not in used]
    p0 = positions(cur)
    rules = []
    for k in range(min(cap, len(pool))):
        c = pair_counts(cur)
        if not c:
            break
        pair = max(c.items(), key=lambda x: (x[1], x[0]))[0]
        cur = apply_rule(cur, pair, pool[k])
        rules.append(dict(rule=pair[0] + pair[1], sym=pool[k], count=c[pair]))
        if (p0 - positions(cur)) / p0 >= target:
            return k + 1, rules, absorbed(lines, cur)
    return len(rules), rules, absorbed(lines, cur)


# ---------------------------------------------------------------------------
# the two measurements, unchanged, on a merged corpus
# ---------------------------------------------------------------------------

def measure(lines, page_of, order=4, reps=REPS, seed=SEED, both_orders=True):
    """Wave 19's two numbers on one object: held-out next-glyph breadth at order
    four (and one), and the held-out type ratio with the novel-form share."""
    b4 = A.breadth_pair(lines, page_of, order=4)
    rec = dict(tokens=positions(lines),
               mean_len=positions(lines) / len(A.tokens(lines)),
               alphabet=b4['heldout']['alphabet'],
               breadth4=b4['heldout']['breadth'],
               breadth4_insample=b4['insample']['breadth'],
               breadth4_gap=b4['gap'])
    if both_orders:
        b1 = A.breadth_pair(lines, page_of, order=1)
        rec['breadth1'] = b1['heldout']['breadth']
        rec['breadth1_insample'] = b1['insample']['breadth']
    tr, te, tp = A.even_odd(lines, page_of)
    if len(te) < 20 or len(set(tp)) < 2:
        rec.update(ratio=None, novel=None)
        return rec
    g = A.fit_gen(tr, te, tp, reps=reps, seed=seed,
                  vocab=(set(A.tokens(tr)), set(A.tokens(te))))
    rec.update(real_types=g['real_types'], gen_types=g['gen_types'],
               ratio=g['gen_types'] / g['real_types'] if g['real_types'] else None,
               novel=g['novel'], train_tokens=sum(len(x) for x in tr))
    return rec


def measure_merged(lines, page_of, rules_kw=None, reps=REPS, seed=SEED):
    """The same corpus before and after a merge, so the delta is the merge."""
    kw = rules_kw or {}
    before = measure(lines, page_of, reps=reps, seed=seed)
    merged, rules = merge_rules(lines, kw.get('m', 0), mode=kw.get('mode', 'top'),
                                seed=kw.get('seed', 7),
                                letters_only=kw.get('letters_only', False))
    after = measure(merged, page_of, reps=reps, seed=seed)
    after['absorbed'] = absorbed(lines, merged)
    after['rules'] = rules
    return dict(before=before, after=after,
                delta={k: (after[k] - before[k]) if (before.get(k) is not None and
                                                     after.get(k) is not None) else None
                       for k in ('breadth4', 'breadth1', 'ratio', 'novel', 'alphabet')})


# ---------------------------------------------------------------------------
# where the manuscript sits, so every comparison has one reference
# ---------------------------------------------------------------------------

def manuscript_sections(which='ZL', sections=SECTIONS):
    """Each section on its own lines and pages, wave 19's estimator."""
    c = L.corpus(which)
    out = {}
    for s in sections:
        sr, sp = R.section_rows(c, s)
        if positions(sr) < 400:
            continue
        out['%s:%s' % (which, s)] = (sr, sp)
    return out


def real_range(rows, key):
    v = [r[key] for r in rows if r.get(key) is not None]
    return (min(v), max(v)) if v else (None, None)


def ols(x, y):
    return A.ols(x, y)


def spearman(x, y):
    return A.spearman(x, y)


def r4(x):
    return A.r4(x)
