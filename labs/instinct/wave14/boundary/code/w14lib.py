#!/usr/bin/env python3
"""Wave 14 lane A: the boundary form term, finished or bounded.

Wave 12 and 13 left one reachable residual: the word-to-word term at the
boundary inside the line.  An 8x8 table of P(onset class | previous word's final
glyph) closes 70 per cent of the in-line MI and 88 per cent of the sandhi gap.
This lane asks what the remaining 30 per cent is made of, builds the finer table
(two and three glyphs of context, output at the actual first glyph, smoothed and
held out), says where the ceiling is, and then tests the part no form table can
reach: the sandhi's line-scoping.

Imported, not re-implemented: wave 10's parse, corpus, class cut, MI with its
permutation null and the boundary rows; wave 11's `-m` law and fast MI; wave 12's
character word model, width hazard, joint generator and measurement battery;
wave 13's corpus with quire labels and its trigram machinery.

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
W11 = os.path.join(LAB, 'wave11', 'lookahead', 'code')
W12 = os.path.join(LAB, 'wave12', 'joint', 'code')
W13 = os.path.join(LAB, 'wave13', 'wordterm', 'code')
W5D = os.path.join(LAB, 'wave5', 'discriminator')
for _p in (W10, W11, W12, W13, W5D):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w10lib as L                                                    # noqa: E402
import w11lib as W11                                                  # noqa: E402
import w12lib as W12                                                  # noqa: E402
import w13lib as W13                                                  # noqa: E402
import corpus_disc as CD                                              # noqa: E402


# ---------------------------------------------------------------------------
# glyph context: the last k glyphs of a word, with a start marker for short words
# ---------------------------------------------------------------------------

def glyphs(w):
    return L.digraph(w)


def ctx(w, k):
    """The last k glyphs of the word, left-padded with the start marker so that
    a word shorter than k still has its own key rather than a spurious suffix."""
    s = glyphs(w)
    if k <= 0:
        return ''
    if len(s) >= k:
        return s[-k:]
    return '#' * (k - len(s)) + s


def firstn(w, k):
    s = glyphs(w)
    return s[:k] if len(s) >= k else s + '#' * (k - len(s))


# the EVA string a merged glyph is written with, so a chosen first glyph can be
# handed to the character model as a prefix
GLYPH_EVA = {'C': 'ch', 'S': 'sh', 'T': 'cth', 'K': 'ckh', 'P': 'cph', 'F': 'cfh'}


def eva_of(g):
    return GLYPH_EVA.get(g, g)


# ---------------------------------------------------------------------------
# the in-line pair set, and the MI ladder
# ---------------------------------------------------------------------------

def inline_pairs(lines):
    return [(Ln[i], Ln[i + 1]) for Ln in lines for i in range(len(Ln) - 1)]


def cross_pairs(lines):
    return [(Ln[-1], lines[i + 1][0]) for i, Ln in enumerate(lines[:-1])]


def mi_raw(pairs, f, g):
    return L.mi(pairs, f, g)


def mi_adj(pairs, f, g, reps=200, seed=7):
    return L.mi_adj(pairs, f, g, reps=reps, seed=seed)


def ent(counts):
    t = sum(counts.values())
    if not t:
        return None
    return -sum((v / t) * math.log2(v / t) for v in counts.values() if v)


def cond_ent(pairs, f, g):
    """H(g | f) on a pair list, in bits, and the number of f cells."""
    by = defaultdict(Counter)
    for a, b in pairs:
        by[f(a)][g(b)] += 1
    n = len(pairs)
    tot = 0.0
    for k, c in by.items():
        t = sum(c.values())
        tot += (t / n) * ent(c)
    return dict(H=tot, cells=len(by), n=n)


def ladder(lines, widths=(1, 2, 3, 4), right=(1, 2, 3), reps=200):
    """MI between the end of one word and the start of the next, at every
    resolution the branch could be asking about.

    `ctx k -> first glyph` is the ladder the form table lives on.  `last glyph ->
    first k glyphs` is the same joint seen from the other side.  `word -> first
    glyph` is the ceiling for any table conditioned on the previous word, however
    finely.  `last glyph -> onset class` is the ceiling for wave 12's 8-class
    output, which is the number that says whether S4 was limited by its context
    or by its alphabet.
    """
    ip = inline_pairs(lines)
    out = dict(n_pairs=len(ip),
               H_first=ent(Counter(L.firstg(b) for a, b in ip)),
               H_last=ent(Counter(L.lastg(a) for a, b in ip)),
               ladder=[], right=[], ceilings={})
    for k in widths:
        raw = mi_raw(ip, lambda a, k=k: ctx(a, k), L.firstg)
        adj = mi_adj(ip, lambda a, k=k: ctx(a, k), L.firstg, reps=reps)
        ce = cond_ent(ip, lambda a, k=k: ctx(a, k), L.firstg)
        out['ladder'].append(dict(k=k, mi=raw, adj=adj['adj'], null=adj['null'],
                                  z=adj['z'], cells=ce['cells'],
                                  H_cond=ce['H'],
                                  pairs_per_cell=len(ip) / max(1, ce['cells'])))
    for k in right:
        raw = mi_raw(ip, L.lastg, lambda b, k=k: firstn(b, k))
        adj = mi_adj(ip, L.lastg, lambda b, k=k: firstn(b, k), reps=reps)
        out['right'].append(dict(k=k, mi=raw, adj=adj['adj'], null=adj['null']))
    # the two ceilings
    cl = mi_raw(ip, L.lastg, lambda b: L.onset(b))
    cla = mi_adj(ip, L.lastg, lambda b: L.onset(b), reps=reps)
    wd = mi_raw(ip, lambda a: a, L.firstg)
    wda = mi_adj(ip, lambda a: a, L.firstg, reps=reps)
    out['ceilings'] = dict(
        onset_class=dict(mi=cl, adj=cla['adj'], cells=len(L.ONSETS),
                         H=ent(Counter(L.onset(b) for a, b in ip))),
        first_glyph=dict(mi=mi_raw(ip, L.lastg, L.firstg), cells=len(
            Counter(L.firstg(b) for a, b in ip))),
        full_word=dict(mi=wd, adj=wda['adj'], cells=len(Counter(a for a, b in ip)),
                       pairs_per_cell=len(ip) / max(1, len(Counter(a for a, b in ip)))))
    return out


# ---------------------------------------------------------------------------
# the form table: P(first glyph | last k glyphs), interpolated and held out
# ---------------------------------------------------------------------------

class FormTable:
    """P(first glyph of the right word | the last k glyphs of the left word).

    Levels 0..k, each an empirical table, mixed by Jelinek-Mercer weights that
    are fitted on held-out lines and on nothing else.  Level 0 is the marginal
    first-glyph distribution.  `sample` returns a merged glyph; `prefix` turns it
    into the EVA string the character model continues from.
    """

    def __init__(self, k, lam=None):
        self.k = k
        self.lam = list(lam) if lam else [0.5] * k
        self.tab = [defaultdict(Counter) for _ in range(k + 1)]
        self.tot = [Counter() for _ in range(k + 1)]
        self.alphabet = []

    def fit(self, pairs):
        for kk in range(self.k + 1):
            self.tab[kk] = defaultdict(Counter)
            self.tot[kk] = Counter()
        for a, b in pairs:
            g = L.firstg(b)
            for kk in range(self.k + 1):
                key = ctx(a, kk)
                self.tab[kk][key][g] += 1
                self.tot[kk][key] += 1
        self.alphabet = sorted(self.tab[0][''])
        return self

    def ml(self, kk, key, g):
        c = self.tab[kk].get(key)
        if not c:
            return 0.0
        return c.get(g, 0) / self.tot[kk][key]

    def prob(self, a, g):
        p = self.ml(0, '', g)
        for kk in range(1, self.k + 1):
            p = self.lam[kk - 1] * self.ml(kk, ctx(a, kk), g) + (1 - self.lam[kk - 1]) * p
        return p

    def dist(self, a):
        p = np.array([self.prob(a, g) for g in self.alphabet], float)
        s = p.sum()
        return self.alphabet, (p / s if s > 0 else np.ones(len(p)) / len(p))

    def sample(self, a, rng):
        keys, p = self.dist(a)
        return keys[int(np.searchsorted(np.cumsum(p), rng.random()))]

    def prefix(self, a, rng):
        return eva_of(self.sample(a, rng))

    def heldout_ll(self, pairs):
        """Mean log-likelihood per pair, in NATS (divide by log 2 for bits)."""
        ll = 0.0
        for a, b in pairs:
            p = self.prob(a, L.firstg(b))
            ll += math.log(max(1e-12, p))
        return ll / max(1, len(pairs))

    def cross_entropy_bits(self, pairs):
        return -self.heldout_ll(pairs) / math.log(2)

    def model_mi(self, pairs):
        """MI(context_k -> first glyph) under this table, weighted by the
        corpus's own context distribution: sum_c p(c) sum_g P(g|c)
        log2(P(g|c)/p(g)).  With an exact table this is the corpus's own MI at
        the same resolution; with a finite one it is the ceiling the table can
        reach on the corpus's own contexts.  Generation is what tests it."""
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

    def cond_entropy(self, pairs):
        """The table's mean conditional entropy on a pair list, in bits."""
        return self.cross_entropy_bits(pairs)


def tune_lambdas(lines, k, grid=(0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9), iters=3):
    """Held-out Jelinek-Mercer weights: train on the even lines, score the odd
    ones.  Coordinate ascent on a grid, from the flat start.  Nothing the corpus
    is scored on enters."""
    tr = inline_pairs([Ln for i, Ln in enumerate(lines) if i % 2 == 0])
    te = inline_pairs([Ln for i, Ln in enumerate(lines) if i % 2 == 1])
    t = FormTable(k, [0.5] * k).fit(tr)
    # per held-out pair, the ML probability at each level
    rows = []
    for a, b in te:
        g = L.firstg(b)
        rows.append([t.ml(kk, ctx(a, kk), g) for kk in range(k + 1)])
    X = np.array(rows, float)

    def ll_of(lam):
        p = X[:, 0].copy()
        for kk in range(1, k + 1):
            p = lam[kk - 1] * X[:, kk] + (1 - lam[kk - 1]) * p
        return float(np.mean(np.log(np.clip(p, 1e-12, None))))

    lam = [0.5] * k
    best = ll_of(lam)
    for _ in range(iters):
        for j in range(k):
            for v in grid:
                cand = list(lam)
                cand[j] = v
                s = ll_of(cand)
                if s > best + 1e-9:
                    best, lam = s, cand
    t.lam = lam
    return lam, best, ll_of([0.0] * k), ll_of([1.0] * k)


# ---------------------------------------------------------------------------
# the generators: wave 12's state machine with a form table at the boundary
# ---------------------------------------------------------------------------

def gen_form(c, hz, rng, wms, table, cross=False):
    """Wave 12's joint state machine (three position vocabularies + the width
    hazard), with the next word's first glyph drawn from `table` given the
    previous word's end.

    `cross` also applies the table to the first word of a line, using the last
    word of the previous line.  It is a control, not a candidate: the corpus's
    cross-break gap is 0.060, so both applying the rule there (which gives the
    in-line 0.40) and not applying it (which gives about 0.00) are wrong, and
    the number says by how much.
    """
    lines, page_of = [], []
    for page, ntoks in W12.page_budgets(c):
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            close = rng.random() < hz(k)
            role = 'fin' if close else ('ini' if k == 1 else 'int')
            prev = cur[-1] if cur else None
            prefix = ''
            if prev is not None:
                prefix = table.prefix(prev, rng)
            elif cross and lines:
                prefix = table.prefix(lines[-1][-1], rng)
            cur.append(wms[role].word(rng, prefix))
            made += 1
            if close:
                lines.append(cur)
                page_of.append(page)
                cur = []
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


def gen_s4(c, hz, rng, wms, sandhi):
    """Wave 12's S4, reproduced: the 8-class onset table, prefix chosen from the
    class, the rest of the word from the character model."""
    lines, page_of = [], []
    for page, ntoks in W12.page_budgets(c):
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            close = rng.random() < hz(k)
            role = 'fin' if close else ('ini' if k == 1 else 'int')
            prev = cur[-1] if cur else None
            prefix = W12.sandhi_choice(sandhi, L.lastg(prev), rng) if prev is not None else ''
            cur.append(wms[role].word(rng, prefix))
            made += 1
            if close:
                lines.append(cur)
                page_of.append(page)
                cur = []
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


def score(lines, real=None, reps=0):
    """The branch's battery plus the MI ladder the boundary term is scored on."""
    lines = [Ln for Ln in lines if Ln]
    s = W12.score_all(lines, real=real, reps=reps)
    ip = inline_pairs(lines)
    s['mi_k'] = {str(k): L.mi(ip, lambda a, k=k: ctx(a, k), L.firstg) for k in (1, 2, 3)}
    s['mi_onset'] = L.mi(ip, L.lastg, lambda b: L.onset(b))
    s['lastg'] = dict(Counter(L.lastg(a) for a, b in ip).most_common(8))
    s['firstg'] = dict(Counter(L.firstg(b) for a, b in ip).most_common(8))
    return s


def mean_reps(reps_list, keys):
    out = {}
    for k in keys:
        vals = []
        for r in reps_list:
            v = r
            for part in k.split('.'):
                if v is None:
                    break
                v = v.get(part) if isinstance(v, dict) else None
            if isinstance(v, (int, float)) and v is not None:
                vals.append(float(v))
        out[k] = statistics.mean(vals) if vals else None
    return out


# ---------------------------------------------------------------------------
# cross-validation: what a table of this width actually delivers on new text
# ---------------------------------------------------------------------------

def model_joint(tab, pairs):
    """The MI and the sandhi gap implied by the table's OWN joint, at the
    corpus's context distribution.

    A generated corpus's MI is a property of the model, not of its accuracy: an
    under-smoothed table reproduces the corpus's 0.261 exactly by memorising the
    empirical conditionals.  This function states what the model asserts, so it
    can be compared with what the model delivers on new text.
    """
    n = len(pairs)
    cache = {}
    for a, b in pairs:
        if a not in cache:
            cache[a] = dict(zip(*tab.dist(a)))
    p_lg = Counter(L.lastg(a) for a, b in pairs)
    lg_words = defaultdict(Counter)
    for a, b in pairs:
        lg_words[L.lastg(a)][a] += 1
    P = {}
    for lg, wc in lg_words.items():
        tot = sum(wc.values())
        acc = Counter()
        for a, v in wc.items():
            for g, q in cache[a].items():
                acc[g] += q * v / tot
        P[lg] = acc
    pg = Counter()
    for lg, w in p_lg.items():
        for g, q in P[lg].items():
            pg[g] += q * w / n
    mi = 0.0
    for lg, w in p_lg.items():
        for g, q in P[lg].items():
            if q > 0 and pg[g] > 0:
                mi += (w / n) * q * math.log2(q / pg[g])

    def cond(firsts):
        num, den = 0.0, 0.0
        for lg, w in p_lg.items():
            q = sum(P[lg].get(g, 0) for g in firsts)
            den += (w / n) * q
            if lg == 'y':
                num += (w / n) * q
        return num / den if den else None
    qo, oo = cond(['q']), cond(['o'])
    return dict(mi=mi, p_y_given_qo=qo, p_y_given_o=oo,
                gap=(qo - oo) if (qo and oo) else None)


def cv_table(lines, k, lams, folds=5, seed=5):
    """K-fold cross-validation over lines: the conditional log-loss a table of
    this width and this smoothing gives on lines it was not estimated on."""
    idx = list(range(len(lines)))
    rng = random.Random(seed)
    rng.shuffle(idx)
    buckets = [[] for _ in range(folds)]
    for i, j in enumerate(idx):
        buckets[i % folds].append(j)
    tot, n = 0.0, 0
    for f in range(folds):
        tr = M_inline([lines[j] for j in range(len(lines)) if j not in set(buckets[f])])
        te = M_inline([lines[j] for j in buckets[f]])
        t = FormTable(k, lams).fit(tr)
        for a, b in te:
            tot += math.log(max(1e-12, t.prob(a, L.firstg(b))))
            n += 1
    return -tot / n / math.log(2)


def M_inline(lines):
    return inline_pairs(lines)
