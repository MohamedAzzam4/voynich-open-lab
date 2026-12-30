#!/usr/bin/env python3
"""Wave 22 lane A: does the nine-glyph cap plus the line machine hold all
fifteen of wave 21's standing measurements at once?

Wave 21 reduced the branch to one parameter.  Bounding S2 at nine glyphs, B's own
99.5th percentile of word length, moves the type count from 1,600 to 1,443 and
the novel-form share from 0.187 to 0.157, at a cost in next-glyph breadth
(1.595 to 1.562) and the doubleton share (0.113 to 0.126).  It is added to the
line machine rather than replacing it, so the branch's question is now whether
that one parameter holds every standing measurement at once, and not only the
two facts it was chosen for.

This library does four things and imports everything else.

1. It derives the fifteen pass bands from wave 21's own reference file, by wave
   21's own rule, so the bands are the record's and not this lane's.
2. It carries the cap in the two implementations that differ by what happens to
   a word that is too long: `drop` removes it from the stream (wave 21's code,
   `w21lib.c_s2`), `redraw` draws it again from the same position vocabulary
   (wave 21's text, "rejected and redrawn").  The two are not the same mechanism
   and section 3 measures the difference.
3. It carries the branch's length law beside the cap, because a cap and a length
   distribution are two parameterisations of one mechanism and the record's
   question is which of them the battery is asking for.
4. It scores every arm with wave 21's battery, unchanged, and reports each
   measurement with its margin to the band edge in band widths, so a failure is
   a named measurement with a size and not an arm's overall score.

Imported, not re-implemented: wave 21's battery, protocol and candidates
(`w21lib`), which brings wave 10's parse and corpus, wave 12's character model,
width hazard, sandhi table and score battery, wave 15's instrument, the length
control and the page budgets, wave 16's breadth, wave 17's page measure and the
28 real corpora, wave 19's protocol and wave 20's merge.  Wave 14's boundary
form table is imported for the two arms that ask whether the in-line MI is the
parameter's or the line machine's.  Nothing in those files is edited.

Nothing here is a decipherment.  No number here says what a word means.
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
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))       # labs/instinct
W21 = os.path.join(LAB, 'wave21', 'saturation', 'code')
W14 = os.path.join(LAB, 'wave14', 'boundary', 'code')
for _p in (W21, W14):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w21lib as W                                                   # noqa: E402
import w14lib as B14                                                 # noqa: E402
import w15lib as X                                                   # noqa: E402
import w12lib as W12                                                 # noqa: E402
import w10lib as L                                                   # noqa: E402

N_B = W.N_B                  # 6,259 tokens, section B's size
PAGE = W.PAGE                # 329 tokens a page
SEEDS = (15, 116, 217)       # wave 19's three replication seeds
REPS = W.REPS                # 3, for the held-out half of the battery
WIDEN = 0.15                 # wave 21's band widening, e05

B_SRC, B_PAG = W.B_SRC, W.B_PAG
GRID = (7, 8, 9, 10, 11, 12, 14, 16)     # the cap's own gradient; 16 is w12lib.MAXW

# Wave 21's fifteen, verbatim from w21run.TARGETS (checked against the `targets`
# block of wave21/saturation/data/e05_verdict.json by `w22run.py check`).
TARGETS = {
    'support.types': 'types in 6,259 tokens (B 1,403)',
    'support.mean_len': 'mean word length in glyphs (B 5.00)',
    'support.hapax': 'hapax share of types (B 0.666)',
    'support.doubleton': 'doubleton share of types (B 0.103)',
    'support.top10': 'token mass in the top 10 types (B 0.234)',
    'support.top100': 'top-100 coverage (B 0.626)',
    'breadth4.heldout.breadth': 'next-glyph breadth at order 4 (B 1.608)',
    'held.novel': 'novel-form share (B 0.174)',
    'word.page_ttr100': 'page types per token at 100 (B 0.734)',
    'line.m_law': 'P(line-final | -m) (B 0.983 on 59 tokens)',
    'line.mi_in': 'in-line boundary MI (B 0.316)',
    'line.mi_cross': 'cross-break boundary MI (B 0.123)',
    'line.len_pos_ratio': 'line-final over line-initial length (B 2.14)',
    'line.li_gallows': 'line-initial gallows rate (B 0.164)',
    'heaps.beta': 'type-discovery slope 1,000 to 6,259 tokens (B 0.673)',
}


# ---------------------------------------------------------------------------
# the bands: wave 21's rule, on wave 21's reference file
# ---------------------------------------------------------------------------

def dig(rec, path):
    cur = rec
    for k in path.split('.'):
        if not isinstance(cur, dict):
            return None
        cur = cur.get(k)
    return cur if isinstance(cur, (int, float)) and not isinstance(cur, bool) else None


def bands(ref):
    """The band for each of the fifteen, exactly as wave 21's e05 derived it.

    The band is the range the manuscript's four fittable sections span for that
    measurement, widened by 15 per cent of its own width on each side.  The type
    count is the exception: its band is B's own 1,403 plus or minus 12 per cent,
    because the sections hold different numbers of tokens and their range is a
    range across sizes.
    """
    manu = [r for r in ref['objects'] if r['tag'] in ('ZL:B', 'ZL:S', 'ZL:H', 'ZL:T')]
    out = dict(manuscript={}, band={})
    for k in TARGETS:
        v = [dig(r, k) for r in manu]
        v = [x for x in v if x is not None]
        if not v:
            continue
        lo, hi = min(v), max(v)
        w = (hi - lo) * WIDEN
        out['band'][k] = [lo - w, hi + w]
        out['manuscript'][k] = dict(lo=lo, hi=hi, n=len(v), values=v)
    b = [r for r in ref['objects'] if r['tag'] == 'ZL:B'][0]
    t0 = dig(b, 'support.types')
    out['band']['support.types'] = [t0 * 0.88, t0 * 1.12]
    out['manuscript']['support.types']['band'] = out['band']['support.types']
    out['manuscript']['support.types']['note'] = 'band is B +-12%, not the section range'
    out['B'] = {k: dig(b, k) for k in TARGETS}
    return out


def score(flat, band):
    """One arm's profile: value, band, pass, and the margin in band widths.

    A positive margin is how far inside the band the value sits, as a share of
    the band's width, so 0.10 means a tenth of the band to spare and -0.05 means
    outside by a twentieth.  This is the number the lane reports instead of an
    arm's overall score: a failure's size, and which side of the band it is on.
    """
    out = {}
    for k, (lo, hi) in band.items():
        v = flat.get(k)
        if not isinstance(v, (int, float)) or isinstance(v, bool):
            continue
        w = hi - lo
        if lo <= v <= hi:
            m = min(v - lo, hi - v) / w
        else:
            m = -min(abs(v - lo), abs(v - hi)) / w
        out[k] = dict(value=v, band=[lo, hi], pass_=bool(lo <= v <= hi),
                      margin=m, label=TARGETS[k])
    return out


# ---------------------------------------------------------------------------
# the generators: one mechanism, four parameterisations
# ---------------------------------------------------------------------------

_M = None
_LENCDF = None
_TABLE = None


def instrument():
    """S2 as wave 12 and wave 15 fit it on section B: three position
    vocabularies, the width hazard, the sandhi table.  Fitted once."""
    global _M
    if _M is None:
        _M = X.fit_instrument(B_SRC)
    return _M


def length_law():
    """Wave 15's length control: section B's own token-weighted word-length
    distribution, as a cdf to be imposed by rejection."""
    global _LENCDF
    if _LENCDF is None:
        _LENCDF = X.length_dist(B_SRC)
    return _LENCDF


def fine_table(k=1):
    """Wave 14's boundary form table: P(first glyph | the last k glyphs of the
    previous word), smoothed by Jelinek-Mercer weights fitted on held-out lines.
    k = 1 is wave 14's F1, the arm that reached 0.211 of the corpus's 0.261."""
    global _TABLE
    if _TABLE is None or _TABLE[0] != k:
        lam = B14.tune_lambdas(B_SRC, k)[0]
        tab = B14.FormTable(k, lam).fit(B14.inline_pairs(B_SRC))
        _TABLE = (k, tab, lam)
    return _TABLE[1], _TABLE[2]


def budgets():
    return X.budgets_from(B_SRC, B_PAG)


def gen(kind, rng, b=None, k=1):
    """One stream at section B's own page and token budgets.

    kind:
      plain    S2 + the sandhi table, no length term (the line machine alone)
      drop     S2 + the sandhi table, words longer than `b` removed from the
               line and redrawn from scratch (wave 21's `c_s2(bound=b)`)
      redraw   S2 + the sandhi table, a word longer than `b` rejected and drawn
               again from the same position vocabulary (wave 21's sentence)
      lenlaw_w21  wave 15's length control verbatim, which never passes the
               sandhi table (wave 21's `s2_lenctrl`, run here for the record)
      lenlaw   S2 + the sandhi table + section B's length distribution imposed
               by rejection (wave 15's control, with the boundary term restored)
      table    as `lenlaw` or `redraw`, with wave 14's form table supplying the
               first glyph of every word that has a predecessor in its line
    """
    if kind == 'lenlaw_w21':
        g, gp = X.gen_len_controlled(instrument(), budgets(), rng, length_law())
        return [Ln for Ln in g if Ln], gp
    M = instrument()
    use_tab = kind.endswith('_table')
    tab = fine_table(k)[0] if use_tab else None
    len_cdf = length_law() if kind.startswith('lenlaw') else None
    lines, page_of = [], []
    for page, ntoks in budgets():
        made, cur = 0, []
        while made < ntoks:
            kk = len(cur) + 1
            prev = cur[-1] if cur else None
            close = rng.random() < M['hz'](kk)
            role = 'fin' if close else ('ini' if kk == 1 else 'int')
            wm = {'fin': M['w_fin'], 'int': M['w_int'], 'ini': M['w_ini']}[role]
            if tab is not None and prev is not None:
                prefix = tab.prefix(prev, rng)
            elif prev is not None:
                prefix = W12.sandhi_choice(M['sandhi'], L.lastg(prev), rng)
            else:
                prefix = ''
            if len_cdf is not None:
                ks, cdf = len_cdf
                t = ks[int(np.searchsorted(cdf, rng.random() * cdf[-1]))]
                w = wm.word(rng, prefix, lambda x, t=t: L.glen(x) == t)
            elif kind.startswith('redraw') or kind.startswith('cap'):
                w = wm.word(rng, prefix)
                if b is not None and L.glen(w) > b:
                    for _ in range(400):
                        w = wm.word(rng, prefix)
                        if L.glen(w) <= b:
                            break
            elif kind == 'drop':
                w = wm.word(rng, prefix)
                if L.glen(w) > b:
                    continue                     # removed; the budget still wants a token
            else:
                w = wm.word(rng, prefix)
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


# ---------------------------------------------------------------------------
# one arm, one seed
# ---------------------------------------------------------------------------

def measure(kind, seed, b=None, k=1):
    rng = random.Random(seed)
    lines, page_of = gen(kind, rng, b=b, k=k)
    lines, page_of = W.pag_lines(lines)
    rec = W.battery(lines, page_of, reps=REPS, seed=seed, want_line=True)
    flat = W.flatten(rec)
    flat['arm'] = '%s%s' % (kind, '' if b is None else str(b))
    flat['kind'] = kind
    flat['bound'] = b
    flat['seed'] = seed
    flat['line.tokens'] = sum(len(x) for x in lines)
    flat['line.lines'] = len(lines)
    return flat


def arms():
    """Every arm this lane runs, as (name, kind, bound) triples."""
    out = [('unbound', 'plain', None),
           ('lenlaw', 'lenlaw', None),
           ('lenlaw_table', 'lenlaw_table', None),
           ('cap9_drop', 'drop', 9),
           ('cap11_table', 'redraw_table', 11),
           ('lenlaw_w21', 'lenlaw_w21', None),
           ('cap16_table', 'redraw_table', 16)]
    for b in GRID:
        out.append(('cap%d_drop' % b, 'drop', b))
    for b in GRID:
        out.append(('cap%d_redraw' % b, 'redraw', b))
    return out


def r4(x):
    return W.r4(x)
