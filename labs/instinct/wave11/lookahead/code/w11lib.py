#!/usr/bin/env python3
"""Wave 11 lane A: the look-ahead line model.

Wave 10 built eleven break procedures and none reproduced the corpus.  Its own
diagnosis was that the line is organised around its `-m` word, and that no
procedure deciding at a boundary could express "this line contains an -m word,
so it ends there".  This lane builds the procedures that can: a writer who
plans the line as a unit, either by choosing the line-final word first and
filling around it, by planning a target length and placing the -m word at the
end, or by composing a clause and ending it at its -m word.

The instrument is wave 10's, imported rather than re-implemented: the same
parse with separator marks, the same Currier B corpus (2,467 lines, 23,143
tokens), the same class cut at 0.5, the same MI with its permutation null, the
same logistic hazard.  Every generator runs page by page on the real token
stream, so only break positions are generated, exactly as in wave 10.

Nothing here is a decipherment.  No number here says what a word means.
"""
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))          # labs/instinct
ROOT = os.path.abspath(os.path.join(LAB, '..', '..'))
W10 = os.path.join(LAB, 'wave10', 'linebreak', 'code')
if W10 not in sys.path:
    sys.path.insert(0, W10)
import w10lib as L                                                   # noqa: E402

KMAX = 20            # position dummies, 20 standing for 20 or more
FORM_MIN = 30        # a last-3-glyph key must occur this often to get a slot


# ---------------------------------------------------------------------------
# form resolution: the last three glyphs, backed off to the final glyph
# ---------------------------------------------------------------------------

def df(w):
    return L.digraph(w)


def last3(w):
    s = df(w)
    return s[-3:] if len(s) >= 3 else s


def form_keys(lines, mincount=FORM_MIN):
    cnt = Counter()
    for Ln in lines:
        for w in Ln:
            cnt[last3(w)] += 1
    keys = sorted(k for k, v in cnt.items() if v >= mincount)
    slots = sorted({slot(w, keys, cnt) for Ln in lines for w in Ln})
    return cnt, keys, slots


def slot(w, keys, cnt):
    k = last3(w)
    if k in cnt and cnt[k] >= FORM_MIN and k in keys:
        return k
    s = df(w)
    return '#' + (s[-1] if s else '_')


def form_slots(lines, keys, cnt):
    return sorted({slot(w, keys, cnt) for Ln in lines for w in Ln})


# ---------------------------------------------------------------------------
# extended scoring: wave 10's five measurements plus the -m law as a law
# ---------------------------------------------------------------------------

def m_law(lines):
    """The `-m` law stated as conditional probabilities rather than as counts.

    wave 10 reported 446 of 481 single-`-m` lines ending at it.  446 is the
    number of line-final `-m` tokens in the whole corpus and 481 is the number
    of lines with exactly one `-m` word; the two counts are of different things
    and their ratio is not the rate it was reported as.  Both rates are computed
    here from scratch.
    """
    nfin_m = 0
    ntok_m = 0
    bylen = Counter()
    bylen_m = Counter()
    single = 0
    single_end = 0
    multi = 0
    multi_end = 0
    pos_break = defaultdict(lambda: [0, 0])
    lines_by_m = Counter()
    len_end_m, len_other = [], []
    for Ln in lines:
        c = sum(1 for w in Ln if w.endswith('m'))
        lines_by_m[c] += 1
        bylen[len(Ln)] += 1
        if Ln[-1].endswith('m'):
            bylen_m[len(Ln)] += 1
        if Ln[-1].endswith('m'):
            len_end_m.append(len(Ln))
        else:
            len_other.append(len(Ln))
        if c == 1:
            single += 1
            single_end += 1 if Ln[-1].endswith('m') else 0
        elif c > 1:
            multi += 1
            multi_end += 1 if Ln[-1].endswith('m') else 0
        m = len(Ln)
        for i, w in enumerate(Ln):
            if not w.endswith('m'):
                continue
            ntok_m += 1
            if i == m - 1:
                nfin_m += 1
            kk = min(i + 1, 14)
            pos_break[kk][1] += 1
            if i == m - 1:
                pos_break[kk][0] += 1
    return dict(
        m_tokens=ntok_m, m_final=nfin_m,
        p_final_given_m=(nfin_m / ntok_m) if ntok_m else None,
        single_m_lines=single, single_m_end=single_end,
        single_m_rate=(single_end / single) if single else None,
        multi_m_lines=multi, multi_m_end=multi_end,
        multi_m_rate=(multi_end / multi) if multi else None,
        lines_by_m=dict(sorted(lines_by_m.items())),
        pos_break={k: [v[0], v[1], (v[0] / v[1] if v[1] else None)]
                   for k, v in sorted(pos_break.items())},
        len_end_m_mean=statistics.mean(len_end_m) if len_end_m else None,
        len_end_m_sd=statistics.pstdev(len_end_m) if len(len_end_m) > 1 else None,
        len_other_mean=statistics.mean(len_other) if len_other else None,
        len_other_sd=statistics.pstdev(len_other) if len(len_other) > 1 else None,
        n_end_m=len(len_end_m),
        c_by_len={k: [bylen[k], bylen_m[k],
                      (bylen_m[k] / bylen[k]) if bylen[k] else None]
                  for k in sorted(bylen)},
    )


def class_decomp(lines, cut=L.CUT):
    """The class split by frequency band, so a generator's coverage can be read
    against where the real coverage comes from."""
    n, k = L.type_tables(lines)
    nfin = sum(k.values())
    cls = [t for t in n if k[t] / n[t] >= cut]
    out = dict(cls=len(cls), coverage=(sum(k[t] for t in cls) / nfin) if nfin else None)
    bands = [(1, 1), (2, 2), (3, 5), (6, 20), (21, 10 ** 9)]
    for lo, hi in bands:
        mem = [t for t in cls if lo <= n[t] <= hi]
        out['band_%d_%s' % (lo, 'inf' if hi > 10 ** 6 else hi)] = dict(
            types=len(mem), slots=sum(k[t] for t in mem),
            share=(sum(k[t] for t in mem) / nfin) if nfin else None)
    return out


def mi_fast(lines):
    """Cross-break and in-line boundary MI, raw (no permutation null), plus the
    `-y` to `qo-` lift.  Cheap enough to run for every generator."""
    inp = [(Ln[i], Ln[i + 1]) for Ln in lines for i in range(len(Ln) - 1)]
    xp = [(Ln[-1], lines[i + 1][0]) for i, Ln in enumerate(lines[:-1])]

    def lift(pairs):
        base = sum(1 for a, b in pairs if b.startswith('qo')) / max(1, len(pairs))
        num = sum(1 for a, b in pairs if a.endswith('y') and b.startswith('qo'))
        den = sum(1 for a, b in pairs if a.endswith('y'))
        return (num / den) / base if den and base else None
    return dict(mi_in_raw=L.mi(inp, L.lastg, L.firstg),
                mi_cross_raw=L.mi(xp, L.lastg, L.firstg) if len(xp) > 10 else None,
                lift_in=lift(inp), lift_cross=lift(xp))


def score_ext(lines, full=False):
    """wave 10's score() plus the -m law, the class decomposition and fast MI."""
    lines = [Ln for Ln in lines if Ln]
    s = L.score(lines) if full else dict(
        lines=len(lines), tokens=sum(len(x) for x in lines),
        tok_mean=statistics.mean(len(x) for x in lines),
        tok_sd=statistics.pstdev(len(x) for x in lines),
        char_mean=statistics.mean(sum(len(w) for w in x) for x in lines),
        char_cv=(statistics.pstdev([sum(len(w) for w in x) for x in lines]) /
                 statistics.mean([sum(len(w) for w in x) for x in lines])),
        lf_m=sum(1 for x in lines if x[-1].endswith('m')) / len(lines),
        lf_gallows=sum(1 for x in lines if L.onset(x[-1]) == 'G') / len(lines),
        li_gallows=sum(1 for x in lines if L.onset(x[0]) == 'G') / len(lines),
        li_ch=sum(1 for x in lines if L.onset(x[0]) == 'C') / len(lines),
        end_am=L.ending_rates(lines).get('am', {}).get('rate'),
        len_pos_ratio=L.length_position(lines)['ratio'],
        baseline=L.class_stat(lines)['baseline'],
    )
    if not full:
        cd = class_decomp(lines)
        s.update(cls=cd['cls'], coverage=cd['coverage'])
        s.update(mi_fast(lines))
    s['m'] = m_law(lines)
    s['class_decomp'] = class_decomp(lines)
    return s


def tabulate(scores, keys):
    """A list of (name, score) into printable rows."""
    rows = []
    for name, s in scores:
        row = [name]
        for k in keys:
            v = s.get(k)
            if k.startswith('m.'):
                v = s['m'].get(k[2:])
            row.append(None if v is None else (round(v, 4) if isinstance(v, float) else v))
        rows.append(row)
    return rows


def gen_hazard(tokens, hz, rng):
    """Sequential hazard, page by page.

    wave 10's version appends the page's last line twice: it breaks out of the
    loop after appending `cur` and then appends `cur` again.  The effect on its
    published scores is small (82 duplicate lines in 2,467, 3.3 per cent) but
    it is a bug, and this copy does not repeat it."""
    out, cur = [], []
    n = len(tokens)
    for i, w in enumerate(tokens):
        cur.append(w)
        if i == n - 1:
            break
        if rng.random() < hz(len(cur), w, tokens[i + 1]):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return [x for x in out if x]


# ---------------------------------------------------------------------------
# the memoryless family: a hazard on position and form
# ---------------------------------------------------------------------------

def pos_feat(k, kmax=KMAX):
    f = [0.0] * kmax
    f[min(int(k), kmax) - 1] = 1.0
    return f


FIN = ['y', 'm', 'n', 'l', 'r', 's', 'd']


def form_feat(a, b, slots, right_final=True):
    """The form of the two words at the boundary: the last three glyphs of the
    left word, the onset of the right word, both lengths, and (optionally) the
    FINAL GLYPH OF THE RIGHT WORD, which wave 10's hazard did not carry."""
    n = len(slots) + len(L.ONSETS) + 2 + (len(FIN) + 1 if right_final else 0)
    f = [0.0] * n
    f[slots.index(a)] = 1.0
    f[len(slots) + L.ONSETS.index(L.onset(b))] = 1.0
    f[-2 - (len(FIN) + 1 if right_final else 0)] = L.glen(a) - 5.0
    f[-1 - (len(FIN) + 1 if right_final else 0)] = L.glen(b) - 5.0
    if right_final:
        lg = L.lastg(b)
        f[-1 - (len(FIN) + 1) + 1 + (FIN.index(lg) if lg in FIN else len(FIN))] = 1.0
    return f


def design(rows, keys, cnt, slots, pos=True, form=True, pair=None,
           m_inter=False, kmax=KMAX, right_final=True):
    cols = []
    if pos:
        cols.append(np.array([pos_feat(r['k'], kmax) for r in rows]))
    if form:
        cols.append(np.array([form_feat(slot(r['a'], keys, cnt), r['b'], slots,
                                         right_final) for r in rows]))
    if m_inter:
        cols.append(np.array([pos_feat(r['k'], kmax) if r['a'].endswith('m')
                              else [0.0] * kmax for r in rows]))
    if pair is not None:
        cols.append(np.array([math.log1p(pair.get((r['a'], r['b']), 0))
                              for r in rows]).reshape(-1, 1))
    return np.hstack(cols)


def hazard_from(beta, keys, cnt, slots, pos=True, form=True, pair=None,
                m_inter=False, kmax=KMAX, right_final=True):
    def f(kk, a, b):
        x = []
        if pos:
            x += pos_feat(kk, kmax)
        if form:
            x += form_feat(slot(a, keys, cnt), b, slots, right_final)
        if m_inter and a.endswith('m'):
            x += pos_feat(kk, kmax)
        elif m_inter:
            x += [0.0] * kmax
        if pair is not None:
            x.append(math.log1p(pair.get((a, b), 0)))
        return 1.0 / (1.0 + math.exp(-float(np.dot(beta, x))))
    return f


def saturated_m_hazard(rows, kmax=14):
    """The most permissive memoryless model: the break rate in each
    (position, ends-in--m) cell, taken straight from the corpus, with the
    all-words position hazard elsewhere.  No line-level term of any kind."""
    cell = defaultdict(lambda: [0, 0])
    pos = defaultdict(lambda: [0, 0])
    for r in rows:
        kk = min(r['k'], kmax)
        pos[kk][1] += 1
        pos[kk][0] += r['brk']
        cell[(kk, r['a'].endswith('m'))][1] += 1
        cell[(kk, r['a'].endswith('m'))][0] += r['brk']

    def f(kk, a, b):
        k = min(kk, kmax)
        key = (k, a.endswith('m'))
        if cell[key][1] >= 20:
            return cell[key][0] / cell[key][1]
        return (pos[k][0] + 1) / (pos[k][1] + 2)
    return f, {('%d_%s' % k): [v[0], v[1], v[0] / v[1] if v[1] else None]
               for k, v in sorted(cell.items())}


# ---------------------------------------------------------------------------
# the look-ahead family: procedures that decide the line as a unit
# ---------------------------------------------------------------------------

def gen_anchor_first(tokens, kmin, kmax, target, test=None):
    """(1) Choose the line-final word first, then fill the line to it.

    The writer scans forward from where the line starts for a word of the
    line-final form; the first one at or after `kmin` and no later than `kmax`
    is where the line will end, and the line is the material up to it.  With no
    such word in the window the line ends at the target length."""
    test = test or (lambda w: w.endswith('m'))
    out, i, n = [], 0, len(tokens)
    while i < n:
        if n - i <= kmin:
            out.append(tokens[i:])
            break
        cut = None
        for j in range(i + kmin, min(i + kmax, n - 1) + 1):
            if test(tokens[j]):
                cut = j + 1
                break
        if cut is None:
            cut = min(n, i + target)
        out.append(tokens[i:cut])
        i = cut
    return [x for x in out if x]


def gen_target_anchor(tokens, target, halfwidth, test=None):
    """(2) Plan a line of the target length and put the -m word at its end.

    The length is decided first; the word that ends the line is the form word
    nearest that length inside a window.  This is the procedure a writer uses
    who counts a line before writing it."""
    test = test or (lambda w: w.endswith('m'))
    out, i, n = [], 0, len(tokens)
    while i < n:
        if n - i <= 3:
            out.append(tokens[i:])
            break
        lo = max(i + 3, i + target - halfwidth)
        hi = min(n - 1, i + target + halfwidth)
        cand = [j for j in range(lo, hi + 1) if test(tokens[j])]
        if cand:
            j = min(cand, key=lambda j: (abs((j - i + 1) - target), j))
            cut = j + 1
        else:
            cut = min(n, i + target)
        out.append(tokens[i:cut])
        i = cut
    return [x for x in out if x]


def gen_clause_anchor(tokens, paircount, kmin, kmax, target, test=None):
    """(3) Compose a clause and end it at its -m word.

    A clause boundary is a joint the text itself leaves loose: a pair attested
    once or not at all, followed by a word that starts fresh.  The line ends at
    a form word that is also such a joint; failing that at the first form word
    in the window; failing that at the target length."""
    test = test or (lambda w: w.endswith('m'))
    out, i, n = [], 0, len(tokens)
    while i < n:
        if n - i <= kmin:
            out.append(tokens[i:])
            break
        cut = None
        for j in range(i + kmin, min(i + kmax, n - 1) + 1):
            if (test(tokens[j]) and j + 1 < n
                    and paircount.get((tokens[j], tokens[j + 1]), 0) <= 1):
                cut = j + 1
                break
        if cut is None:
            for j in range(i + kmin, min(i + kmax, n - 1) + 1):
                if test(tokens[j]):
                    cut = j + 1
                    break
        if cut is None:
            cut = min(n, i + target)
        out.append(tokens[i:cut])
        i = cut
    return [x for x in out if x]


def gen_mstop(tokens, hz, kmin, rng):
    """The line-state model: a position hazard for the ordinary boundary, and a
    hard stop at any `-m` word once the line has `kmin` words in it.

    This is the smallest rule that expresses wave 10's diagnosis ("a line with
    an -m word ends at it") without any look-ahead: the only state it reads is
    the position in the line, which the writer has already written."""
    out, cur = [], []
    n = len(tokens)
    for i, w in enumerate(tokens):
        cur.append(w)
        if i == n - 1:
            break
        if w.endswith('m') and len(cur) >= kmin:
            out.append(cur)
            cur = []
            continue
        if rng.random() < hz(len(cur), w, tokens[i + 1]):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return [x for x in out if x]


def gen_plan_then_hazard(tokens, hz, target, halfwidth, rng, test=None):
    """(4) Plan the length, then let the form hazard choose the exact cut.

    The line is planned at `target` words; inside the window around the target
    the break is the memoryless hazard of wave 10, and outside it the line is
    forced to continue.  A plan with a local tie-break."""
    test = test or (lambda w: w.endswith('m'))
    out, cur = [], []
    n = len(tokens)
    for i, w in enumerate(tokens):
        cur.append(w)
        if i == n - 1:
            out.append(cur)
            break
        k = len(cur)
        lo = max(2, target - halfwidth)
        hi = target + halfwidth
        if k < lo:
            continue
        if k >= hi:
            out.append(cur)
            cur = []
            continue
        if rng.random() < hz(k, w, tokens[i + 1]):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return [x for x in out if x]
