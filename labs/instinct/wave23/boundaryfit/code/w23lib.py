#!/usr/bin/env python3
"""Wave 23 lane A: the boundary form term fitted at section B's own size.

Wave 22 left one measurement no arm reaches and no length term moves: the in-line
boundary mutual information, 0.232 to 0.245 against a band floor of 0.2716, with
section B at 0.316.  Wave 14's finer form table, fitted on the whole 23,143-token
Currier B stream, closes 81 per cent of the corpus's 0.261; imported to the
6,259-token protocol it reads 62 per cent, and at B's size it reads below wave
12's coarser sandhi table.

This lane asks the question wave 22 handed on: what does a boundary table fitted
at B's own size, from B's own pairs and held out the way the branch holds things
out, actually carry, and does what it carries close the measurement.

The lane's instruments are all imports.  The only new objects are:

1. `cv_info` - the five-fold, line-held-out information a table fitted at B's
   size carries about lines it was not estimated on.  Wave 14's number of the
   same name is computed at corpus size; this one is computed at B's size, which
   is the point.
2. `realize` - a word-for-word reading of a table on real contexts: every word of
   a real line keeps its place and its body, and only its first glyph is drawn
   from the table given the real previous word.  It separates the table from the
   character model, and it is not a generator of the text.
3. The size controls: the same table fitted on a random 6,259-token subsample of
   the 23,143-token stream and generated at B's size, and the same table fitted on
   B and generated at 23,143 tokens, so the fit's sample size and the stream's
   sample size are not confused.

Nothing here is a decipherment.  No number here says what a word means.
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
W22 = os.path.join(LAB, 'wave22', 'combination', 'code')
W21 = os.path.join(LAB, 'wave21', 'saturation', 'code')
W14 = os.path.join(LAB, 'wave14', 'boundary', 'code')
for _p in (W22, W21, W14):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w22lib as A                                                   # noqa: E402
import w21lib as W                                                   # noqa: E402
import w14lib as B14                                                 # noqa: E402
import w12lib as W12                                                 # noqa: E402
import w10lib as L                                                   # noqa: E402
import w15lib as X                                                   # noqa: E402

N_B = A.N_B                       # 6,259
PAGE = A.PAGE                     # 329
SEEDS = A.SEEDS                   # (15, 116, 217)
REPS = A.REPS
B_SRC, B_PAG = A.B_SRC, A.B_PAG

FLOOR = 0.2716                    # wave 21's band floor for line.mi_in
B_MI = 0.316                      # section B's in-line MI


# ---------------------------------------------------------------------------
# the corpus objects
# ---------------------------------------------------------------------------

def corpus_lines():
    """The whole Currier B stream the branch fits everything on: 2,467 lines."""
    return B_SRC


def tokens_of(lines):
    return sum(len(Ln) for Ln in lines)


def sub_lines(lines, n_tokens, seed):
    """A prefix-free random subsample of whole lines, drawn until the token count
    is at or just under n_tokens.  Whole lines, so the pair set stays a set of
    in-line pairs and the held-out split can still be by line."""
    rng = random.Random(seed)
    idx = list(range(len(lines)))
    rng.shuffle(idx)
    out, tot = [], 0
    for i in idx:
        Ln = lines[i]
        if tot + len(Ln) > n_tokens:
            continue
        out.append(Ln)
        tot += len(Ln)
        if tot >= n_tokens - 60:
            break
    keep = sorted(i for i in idx if lines[i] in out)
    return [lines[i] for i in keep]


def b_size_slice(lines, seed=1):
    """Section B's own first 6,259 tokens, which is what `B_SRC` is: the branch's
    protocol object.  Kept as a function so the size is stated once."""
    return lines


# ---------------------------------------------------------------------------
# the table at a given size: fit, held out, and what it carries
# ---------------------------------------------------------------------------

def table_fit(lines, k=1, lam=None, folds=0):
    """A FormTable fitted on the in-line pairs of `lines`.

    lam=None tunes the Jelinek-Mercer weights by wave 14's protocol: even lines
    train, odd lines score, coordinate ascent on the grid.  The table is then
    refitted on every pair, which is wave 14's own choice and is what a generator
    uses.  `folds` > 0 instead reports the five-fold, line-held-out information:
    each fold fits on four fifths of the lines and scores the fifth.
    """
    pairs = B14.inline_pairs(lines)
    if lam is None:
        lam = B14.tune_lambdas(lines, k)[0]
    tab = B14.FormTable(k, lam).fit(pairs)
    out = dict(k=k, lam=list(lam), pairs=len(pairs), lines=len(lines),
               tokens=tokens_of(lines), cells=len(tab.tab[k]) if k >= 1 else 1,
               cells_1=len(tab.tab[1]) if k >= 1 else 1,
               alphabet=len(tab.alphabet))
    if folds:
        out['cv'] = cv_info(lines, k, lam, folds=folds)
    return tab, out


def cv_info(lines, k, lam, folds=5, seed=3):
    """Five-fold, line-held-out information, in bits.

    The folds are over lines, so no pair of a held-out line was in the fit.  For
    each fold the table is fitted on the other folds and scored on this one:
    `ce` is the mean conditional cross-entropy of the held-out first glyph in
    bits, `h` the held-out marginal entropy of the first glyph, and `cv_mi` their
    difference, which is what the table knows about lines it has not seen.  The
    table's own `model_mi` on the same held-out pairs is reported beside it: that
    is what its joint asserts at the held-out context distribution, and the
    difference between the two is the price of the smoothing.
    """
    n = len(lines)
    idx = list(range(n))
    random.Random(seed).shuffle(idx)
    fold_of = {i: j % folds for j, i in enumerate(idx)}
    tot = dict(pairs=0, ll=0.0, mmi=0.0, h=0.0)
    per = []
    for f in range(folds):
        tr = [lines[i] for i in range(n) if fold_of[i] != f]
        te = [lines[i] for i in range(n) if fold_of[i] == f]
        tp = B14.inline_pairs(tr)
        ep = B14.inline_pairs(te)
        if not ep:
            continue
        t = B14.FormTable(k, lam).fit(tp)
        ce = t.cross_entropy_bits(ep)
        h = B14.ent(Counter(L.firstg(b) for a, b in ep))
        mmi = t.model_mi(ep)
        per.append(dict(fold=f, pairs=len(ep), ce=ce, h=h, cv_mi=h - ce,
                        model_mi=mmi))
        tot['pairs'] += len(ep)
        tot['ll'] += ce * len(ep)
        tot['h'] += h * len(ep)
        tot['mmi'] += mmi * len(ep)
    p = max(1, tot['pairs'])
    ce = tot['ll'] / p
    h = tot['h'] / p
    return dict(folds=folds, pairs=tot['pairs'], ce=ce, h=h, cv_mi=h - ce,
                model_mi=tot['mmi'] / p,
                sd=statistics.pstdev([r['cv_mi'] for r in per]) if len(per) > 1 else 0.0,
                per_fold=per)


def model_mi(pairs, tab):
    """The table's own joint MI at a pair set's context distribution."""
    return tab.model_mi(pairs)


# ---------------------------------------------------------------------------
# the real-context reading: the table alone, with no character model
# ---------------------------------------------------------------------------

def realize(lines, tab, seed=5, keep_len=True):
    """Every word of every real line, with its first glyph drawn from the table
    given the real previous word.  Nothing else changes: the word's remaining
    glyphs, the line breaks, the line lengths and the token count are the
    corpus's.  This is what the table delivers when the context distribution is
    the corpus's and the character model is out of the way, so it separates the
    table's information from the machine's realisation of it.

    It is an instrument, not a generator: the words are the corpus's.
    """
    rng = random.Random(seed)
    out = []
    for Ln in lines:
        cur = []
        for i, w in enumerate(Ln):
            if i == 0:
                cur.append(w)
                continue
            g = tab.sample(cur[-1], rng)
            e = B14.eva_of(g)
            body = L.digraph(w)
            rest = body[1:] if body else ''
            cur.append(e + rest)
        out.append(cur)
    return out


# ---------------------------------------------------------------------------
# scoring
# ---------------------------------------------------------------------------

def mi_of(lines):
    """The branch's in-line and cross-break MI, raw, with the permutation null
    on the in-line one.  Wave 14's definitions, imported."""
    ip = B14.inline_pairs(lines)
    cp = B14.cross_pairs(lines)
    adj = B14.mi_adj(ip, L.lastg, L.firstg, reps=200, seed=7)
    return dict(pairs=len(ip), mi_in=B14.mi_raw(ip, L.lastg, L.firstg),
                mi_in_adj=adj['adj'], null=adj['null'], z=adj['z'],
                mi_cross=B14.mi_raw(cp, L.lastg, L.firstg) if cp else None,
                H_first=B14.ent(Counter(L.firstg(b) for a, b in ip)),
                H_last=B14.ent(Counter(L.lastg(a) for a, b in ip)),
                contexts=len(Counter(L.lastg(a) for a, b in ip)))


def save(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        json.dump(obj, f, indent=1, default=float)
    print('wrote', path)


def csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(','.join(header) + '\n')
        for r in rows:
            f.write(','.join('' if v is None else str(v) for v in r) + '\n')
    print('wrote', path)


# ---------------------------------------------------------------------------
# the generator: S2 with a given table at the boundary, no length term
# ---------------------------------------------------------------------------

def gen_table(tab, rng):
    """S2 as the branch fits it on section B, with `tab` supplying the first
    glyph of every word that has a predecessor in its line.  The same code path
    as wave 22's `table` arm, with the table passed in instead of imported, so a
    table fitted on any line set can be run through the same machine."""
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
            cur.append(wm.word(rng, prefix))
            made += 1
            if close:
                lines.append(cur)
                page_of.append(page)
                cur = []
        if cur:
            lines.append(cur)
            page_of.append(page)
    return [Ln for Ln in lines if Ln], page_of


def gen_plain(rng):
    """S2 + wave 12's sandhi table, no length term: the line machine alone."""
    return A.gen('plain', rng)


def measure(lines, page_of, seed):
    lines, page_of = W.pag_lines(lines)
    rec = W.battery(lines, page_of, reps=REPS, seed=seed, want_line=True)
    flat = W.flatten(rec)
    flat['seed'] = seed
    flat['line.tokens'] = sum(len(x) for x in lines)
    flat['line.lines'] = len(lines)
    return flat


def arm(tab, seed, tag=''):
    rng = random.Random(seed)
    lines, page_of = gen_table(tab, rng)
    flat = measure(lines, page_of, seed)
    ip = B14.inline_pairs(lines)
    flat['asserted_mi'] = tab.model_mi(ip) if ip else None
    flat['ctx_cells'] = len(Counter(L.lastg(a) for a, b in ip))
    flat['tag'] = tag
    return flat


# ---------------------------------------------------------------------------
# a second smoothing family: Dirichlet toward the marginal
# ---------------------------------------------------------------------------

class DirTable:
    """P(first glyph | the last k glyphs of the previous word) with a Dirichlet
    prior toward the marginal first-glyph distribution:

        p(g | c) = (n(c, g) + a * p(g)) / (n(c) + a)

    Wave 14 smoothed by Jelinek-Mercer, which is this with a = lam/(1-lam) * n(c)
    varying per cell.  A fixed a is a different family: it shrinks the sparse
    cells and leaves the well-filled ones nearly alone, so it can carry more
    information at the same held-out likelihood.  `a` is chosen on held-out
    lines and nothing else.
    """

    def __init__(self, k=1, a=1.0):
        self.k = k
        self.a = a
        self.cell = defaultdict(Counter)
        self.tot = Counter()
        self.marg = Counter()
        self.alphabet = []

    def fit(self, pairs):
        self.cell = defaultdict(Counter)
        self.tot = Counter()
        self.marg = Counter()
        for x, b in pairs:
            key = B14.ctx(x, self.k)
            g = L.firstg(b)
            self.cell[key][g] += 1
            self.tot[key] += 1
            self.marg[g] += 1
        n = sum(self.marg.values())
        self.alphabet = sorted(self.marg)
        self.pm = {g: self.marg[g] / n for g in self.alphabet}
        return self

    def prob(self, a, g):
        key = B14.ctx(a, self.k)
        n = self.tot.get(key, 0)
        c = self.cell.get(key, {})
        return (c.get(g, 0) + self.a * self.pm.get(g, 0.0)) / (n + self.a)

    def dist(self, a):
        p = np.array([self.prob(a, g) for g in self.alphabet], float)
        s = p.sum()
        return self.alphabet, (p / s if s > 0 else np.ones(len(p)) / len(p))

    def sample(self, a, rng):
        keys, p = self.dist(a)
        return keys[int(np.searchsorted(np.cumsum(p), rng.random()))]

    def prefix(self, a, rng):
        return B14.eva_of(self.sample(a, rng))

    def cross_entropy_bits(self, pairs):
        ll = 0.0
        for a, b in pairs:
            ll += math.log(max(1e-12, self.prob(a, L.firstg(b))))
        return -ll / max(1, len(pairs)) / math.log(2)

    def model_mi(self, pairs):
        n = len(pairs)
        cache = {}
        pg = Counter()
        for a, b in pairs:
            if a not in cache:
                cache[a] = dict(zip(*self.dist(a)))
            for g, q in cache[a].items():
                pg[g] += q
        for g in list(pg):
            pg[g] /= n
        tot = 0.0
        for a, b in pairs:
            for g, q in cache[a].items():
                if q > 0 and pg[g] > 0:
                    tot += q * math.log2(q / pg[g]) / n
        return tot


def dir_tune(lines, k=1, grid=(0.5, 1, 2, 3, 5, 8, 12, 20, 35, 60, 100), folds=5, seed=3):
    """Pick `a` by five-fold line-held-out cross-entropy, then report the table
    fitted on every pair at that a."""
    n = len(lines)
    idx = list(range(n))
    random.Random(seed).shuffle(idx)
    fold_of = {i: j % folds for j, i in enumerate(idx)}
    rows = []
    for a in grid:
        ce = 0.0
        tot = 0
        for f in range(folds):
            tr = [lines[i] for i in range(n) if fold_of[i] != f]
            te = [lines[i] for i in range(n) if fold_of[i] == f]
            ep = B14.inline_pairs(te)
            if not ep:
                continue
            t = DirTable(k, a).fit(B14.inline_pairs(tr))
            ce += t.cross_entropy_bits(ep) * len(ep)
            tot += len(ep)
        rows.append(dict(a=a, ce=ce / max(1, tot), pairs=tot))
    best = min(rows, key=lambda r: r['ce'])
    return best, rows
