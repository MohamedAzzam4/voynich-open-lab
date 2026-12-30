#!/usr/bin/env python3
"""Wave 12 lane A: joint generation of words and breaks.

Every generator in waves 10 and 11 keeps the real token stream and generates
only where the lines end.  That is what makes their comparison exact, and it is
also the limit of what they can say: a model that also generates the words can
put `-m` words at line ends with no break rule at all, and nothing in the branch
rules that out.  This library builds those models.

The instrument is imported, not re-implemented: the parse, the Currier B corpus,
the class cut, the MI with its permutation null and the width statistics come
from `wave10/linebreak/code/w10lib.py` (which imports wave 4's parser and wave
5's corpus-level discriminator), and the corpus-level 13-feature verdict comes
from `wave5/discriminator/corpus_disc.py`.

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
W5D = os.path.join(LAB, 'wave5', 'discriminator')
for _p in (W10, W11, W5D):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w10lib as L                                                   # noqa: E402
import corpus_disc as CD                                             # noqa: E402
import w11lib as W11                                                 # noqa: E402

MAXW = 16          # longest word the character model will emit
N_TOK = 23143


# ---------------------------------------------------------------------------
# the word model: interpolated variable-order character model
# ---------------------------------------------------------------------------

def word_stream(lines, role=None):
    """Words by role: 'ini' (first in its line), 'fin' (last), 'int' (interior)."""
    out = Counter()
    for Ln in lines:
        for i, w in enumerate(Ln):
            if role is None:
                out[w] += 1
            elif role == 'ini' and i == 0:
                out[w] += 1
            elif role == 'fin' and i == len(Ln) - 1:
                out[w] += 1
            elif role == 'int' and 0 < i < len(Ln) - 1:
                out[w] += 1
    return out


class WordModel:
    """Interpolated character model over EVA glyph strings.

    Orders 0 to `order`, mixed by Jelinek-Mercer weights.  The weights are set
    by held-out likelihood on pages the model was not trained on (see
    `tune_lambdas`), so they are not fitted to any measurement the corpus is
    scored on.  The start and end of a word are marked with '^' and '$'.
    """

    def __init__(self, order=4, lambdas=None):
        self.order = order
        self.lam = list(lambdas) if lambdas else [1.0 / (order + 1)] * (order + 1)
        self.tab = [defaultdict(Counter) for _ in range(order + 1)]

    def train(self, cnts):
        for o in range(self.order + 1):
            self.tab[o] = defaultdict(Counter)
        for w, c in cnts.items():
            s = '^' * self.order + w + '$'
            for i in range(self.order, len(s)):
                for o in range(self.order + 1):
                    self.tab[o][s[i - o:i]][s[i]] += c
        return self

    def prob(self, ctx, ch):
        p = 0.0
        for o in range(self.order + 1):
            key = ctx[len(ctx) - o:] if o else ''
            tab = self.tab[o].get(key)
            if tab:
                tot = sum(tab.values())
                p += self.lam[o] * (tab.get(ch, 0) / tot)
        return p

    def step(self, ctx, rng):
        """Sample the next glyph given the last `order` glyphs of context."""
        p = np.empty(0)
        chars, probs = [], []
        acc = defaultdict(float)
        for o in range(self.order + 1):
            key = ctx[len(ctx) - o:] if o else ''
            tab = self.tab[o].get(key)
            if not tab:
                continue
            tot = sum(tab.values())
            wgt = self.lam[o] / tot
            for ch, c in tab.items():
                acc[ch] += wgt * c
        if not acc:
            return '$'
        chars = list(acc)
        probs = np.array([acc[c] for c in chars], float)
        probs /= probs.sum()
        return chars[int(np.searchsorted(np.cumsum(probs), rng.random() * probs.sum()))]

    def word(self, rng, prefix='', accept=None, tries=900):
        """One word.  `accept` is a form test applied by rejection, which is how
        a state imposes a form on a position-free vocabulary."""
        for _ in range(tries):
            w = self._word(rng, prefix)
            if w and (accept is None or accept(w)):
                return w
        return w if w else 'daiin'

    def _word(self, rng, prefix=''):
        out = prefix
        ctx = '^' * self.order + prefix
        while len(out) < MAXW:
            ch = self.step(ctx, rng)
            if ch == '$':
                break
            out += ch
            ctx = (ctx + ch)[-self.order:]
        return out


def tune_lambdas(lines, order=4, step=0.2, maxpos=6000):
    """Held-out Jelinek-Mercer weights.

    Train on the even lines, score the odd ones, and pick the weight vector that
    maximises held-out log-likelihood.  No measurement the corpus is scored on
    enters: this is the model's own generalisation, and it is the only thing the
    weights are fitted to.
    """
    tr = word_stream([Ln for i, Ln in enumerate(lines) if i % 2 == 0])
    te = word_stream([Ln for i, Ln in enumerate(lines) if i % 2 == 1])
    m = WordModel(order, [1.0 / (order + 1)] * (order + 1)).train(tr)
    # precompute the per-order probability of every held-out glyph in its context
    rows = []
    for w, c in te.items():
        s = '^' * order + w + '$'
        for i in range(order, len(s)):
            v = []
            for o in range(order + 1):
                key = s[i - o:i] if o else ''
                tab = m.tab[o].get(key)
                if not tab:
                    v.append(0.0)
                else:
                    v.append(tab.get(s[i], 0) / sum(tab.values()))
            rows.append((v, c))
        if len(rows) > maxpos:
            break
    X = np.array([r[0] for r in rows])
    Wt = np.array([r[1] for r in rows], float)
    best, bestll = None, -1e18
    grid = [i * step for i in range(int(1 / step) + 1)]
    for w4 in grid:
        for w3 in grid:
            if w4 + w3 > 1:
                continue
            for w2 in grid:
                if w4 + w3 + w2 > 1:
                    continue
                for w1 in grid:
                    if w4 + w3 + w2 + w1 > 1:
                        continue
                    lam = np.array([1 - w4 - w3 - w2 - w1, w1, w2, w3, w4])
                    p = np.clip(X @ lam, 1e-12, None)
                    ll = float(Wt @ np.log(p))
                    if ll > bestll:
                        bestll, best = ll, [float(x) for x in lam]
    m.lam = best
    return best, bestll


# ---------------------------------------------------------------------------
# the width hazard: where the line ends, in words
# ---------------------------------------------------------------------------

def fit_width_hazard(lines, order=2):
    """P(close at position k) = sigmoid(sum_j a_j * phi_j(k)), fitted by maximum
    likelihood to the corpus's own line lengths.

    `order` is the number of free parameters: 2 is a straight line in k, 3 adds
    k squared.  Nothing else is fitted here.
    """
    from scipy.optimize import minimize

    lens = [len(x) for x in lines if x]
    kmax = max(lens)

    def nll(theta):
        z = theta[0] + theta[1] * np.arange(1, kmax + 1)
        if order >= 3:
            z = z + theta[2] * np.arange(1, kmax + 1) ** 2
        h = 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))
        h = np.clip(h, 1e-9, 1 - 1e-9)
        c = np.concatenate([[0.0], np.cumsum(np.log(1 - h))])
        tot = 0.0
        for m in lens:
            tot -= math.log(h[m - 1]) + c[m - 1]
        return tot

    x0 = np.zeros(order)
    x0[0] = -6.0
    x0[1] = 0.6
    r = minimize(nll, x0, method='Nelder-Mead',
                 options=dict(maxiter=4000, xatol=1e-6, fatol=1e-6))
    theta = [float(v) for v in r.x]
    z = theta[0] + theta[1] * np.arange(1, kmax + 1)
    if order >= 3:
        z = z + theta[2] * np.arange(1, kmax + 1) ** 2
    h = 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))
    return dict(theta=theta, hazard=[float(v) for v in h], nll=float(r.fun),
                params=order)


def hazard_fn(theta):
    def h(k):
        z = theta[0] + theta[1] * k
        if len(theta) >= 3:
            z += theta[2] * k * k
        return 1.0 / (1.0 + math.exp(-max(-30.0, min(30.0, z))))
    return h


# ---------------------------------------------------------------------------
# the generators
# ---------------------------------------------------------------------------

def page_budgets(c):
    """The real page structure: the token count each page holds.  The number of
    lines a page ends up with is then an output of the model, not an input."""
    out = []
    i, po = 0, c['page_of']
    while i < len(po):
        j = i
        while j + 1 < len(po) and po[j + 1] == po[i]:
            j += 1
        out.append((po[i], sum(len(x) for x in c['lines'][i:j + 1])))
        i = j + 1
    return out


def unigram(c):
    freq = Counter(w for Ln in c['lines'] for w in Ln)
    keys = list(freq)
    p = np.array([freq[k] for k in keys], float)
    cdf = np.cumsum(p / p.sum())
    return keys, cdf


def pick(keys, cdf, rng):
    return keys[int(np.searchsorted(cdf, rng.random() * cdf[-1]))]


def gen_copy(c, hz, rng):
    """C0: control.  Words i.i.d. from the corpus unigram, breaks from the width
    hazard.  No state, no form rule, no line structure at all."""
    keys, cdf = unigram(c)
    lines, page_of = [], []
    for page, ntoks in page_budgets(c):
        made, cur = 0, []
        while made < ntoks:
            cur.append(pick(keys, cdf, rng))
            made += 1
            if rng.random() < hz(len(cur)):
                lines.append(cur)
                page_of.append(page)
                cur = []
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


def gen_states(c, hz, rng, wm_fin=None, wm_body=None, wm_ini=None, form=None,
               sandhi=None):
    """The joint generator: one state machine emits the word and decides the
    break in the same step.

    At each position the line closes with probability hz(k); if it closes, the
    word is drawn from the closing vocabulary and the line ends; otherwise the
    word is drawn from the opening vocabulary (k = 1) or the body vocabulary.
    The form rule is inside the vocabulary: nothing tests the boundary.

    `form`, when given, replaces the three position-conditioned models with one
    position-free model plus form rules on the states: 'm' and 'y' are the
    closing state's weights on a `-m`-final and a `-y`-final word, 'gallows' the
    opening state's weight on a gallows onset.
    """
    lines, page_of = [], []
    for page, ntoks in page_budgets(c):
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            close = rng.random() < hz(k)
            prev = cur[-1] if cur else None
            if close:
                cur.append(draw_word(wm_fin, wm_body, wm_ini, 'fin', rng, form,
                                     sandhi, prev))
                lines.append(cur)
                page_of.append(page)
                made += 1
                cur = []
            else:
                role = 'ini' if k == 1 else 'int'
                cur.append(draw_word(wm_fin, wm_body, wm_ini, role, rng, form,
                                     sandhi, prev))
                made += 1
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


def draw_word(wm_fin, wm_body, wm_ini, role, rng, form=None, sandhi=None,
              prev=None):
    """One word for a position with a known role.

    With `form`, a single position-free vocabulary is used and the state imposes
    a form on it by rejection.  Every form weight is the *net* rate it produces:
    a weight of 0.181 on `-m` gives a closing word that ends in `-m` 18.1 per
    cent of the time, because the plain draws are required not to.
    """
    prefix = ''
    if sandhi is not None and prev is not None:
        prefix = sandhi_choice(sandhi, L.lastg(prev), rng)
    if form is not None:
        if role == 'fin':
            u = rng.random()
            pm, py = form.get('m', 0.0), form.get('y', 0.0)
            ps = form.get('short', 0.0)
            if u < pm:
                return wm_body.word(rng, prefix, accept=lambda w: w.endswith('m'))
            if u < pm + py:
                return wm_body.word(rng, prefix, accept=lambda w: w.endswith('y'))
            if u < pm + py + ps:
                return wm_body.word(rng, prefix, accept=lambda w: L.glen(w) <= 5)
            return wm_body.word(rng, prefix,
                                accept=lambda w: not (w.endswith('m') or w.endswith('y')
                                                      or L.glen(w) <= 5))
        if role == 'ini' and form.get('gallows', 0.0) > 0:
            pg = form['gallows']
            if rng.random() < pg:
                return wm_body.word(rng, prefix, accept=lambda w: L.onset(w) == 'G')
            return wm_body.word(rng, prefix, accept=lambda w: L.onset(w) != 'G')
        if 'body_m' in form:
            if rng.random() < form['body_m']:
                return wm_body.word(rng, prefix, accept=lambda w: w.endswith('m'))
            return wm_body.word(rng, prefix, accept=lambda w: not w.endswith('m'))
        return wm_body.word(rng, prefix)
    if role == 'fin':
        return wm_fin.word(rng, prefix)
    if role == 'ini':
        return wm_ini.word(rng, prefix)
    return wm_body.word(rng, prefix)


def gen_pool(c, hz, rng, wm_body, pool_size, mix, sandhi=None, p_m=1.0):
    """L1: the line is a unit of content and its `-m` word is a paradigm choice.

    Each page draws a pool of `pool_size` word forms; a word is taken from the
    pool with probability `mix` and generated fresh otherwise.  The closing word
    is a terminator from the `-m` paradigm of the pool: its identity is chosen
    freely, which is what wave 11 measured (swapping two `-m` words between
    lines moves the line's relation to its neighbours by 0.004 bits).
    """
    lines, page_of = [], []
    for page, ntoks in page_budgets(c):
        pool = [wm_body.word(rng) for _ in range(pool_size)]
        mpool = [wm_body.word(rng, accept=lambda w: w.endswith('m')) for _ in range(8)]
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            prev = cur[-1] if cur else None
            if rng.random() < hz(k):
                if rng.random() < p_m:
                    w = mpool[rng.randrange(len(mpool))]
                else:
                    w = pool[rng.randrange(len(pool))]
                if sandhi is not None and prev is not None:
                    pre = sandhi_choice(sandhi, L.lastg(prev), rng)
                    if w.endswith('m'):
                        w = wm_body.word(rng, pre, accept=lambda x: x.endswith('m'))
                    else:
                        w = wm_body.word(rng, pre)
                cur.append(w)
                lines.append(cur)
                page_of.append(page)
                made += 1
                cur = []
            else:
                if rng.random() < mix:
                    cur.append(pool[rng.randrange(len(pool))])
                else:
                    pre = sandhi_choice(sandhi, L.lastg(prev), rng) if (sandhi and prev) else ''
                    cur.append(wm_body.word(rng, pre))
                made += 1
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


# ---------------------------------------------------------------------------
# the sandhi table: P(onset | final glyph of the previous word)
# ---------------------------------------------------------------------------

ONSET_STR = {'G': None, 'Q': 'qo', 'C': 'ch', 'S': 'sh', 'o': 'o', 'a': 'a',
             'd': 'd', 'x': ''}


def onset_table(lines):
    """P(onset of the right word | final glyph of the left word), estimated
    inside lines only.  The break never enters: this is the in-line joint."""
    tab = defaultdict(Counter)
    for Ln in lines:
        for i in range(len(Ln) - 1):
            tab[L.lastg(Ln[i])][L.onset(Ln[i + 1])] += 1
    out = {}
    for g, c in tab.items():
        tot = sum(c.values())
        out[g] = {o: v / tot for o, v in c.items()}
    return out


def sandhi_choice(tab, prev_glyph, rng):
    d = tab.get(prev_glyph)
    if not d:
        return ''
    keys = list(d)
    p = np.array([d[k] for k in keys], float)
    p /= p.sum()
    o = keys[int(np.searchsorted(np.cumsum(p), rng.random() * p.sum()))]
    if o == 'G':
        return rng.choice(['p', 't', 'k', 'f'])
    return ONSET_STR.get(o, '')


# ---------------------------------------------------------------------------
# measurement battery
# ---------------------------------------------------------------------------

def block_clustering(flat, nb):
    """Wave 9's size-free clustering statistic: how often a doubleton's two
    occurrences fall in the same block, over the same-block chance rate."""
    n = len(flat)
    sizes = Counter(i * nb // n for i in range(n))
    exp = sum(s * (s - 1) / 2 for s in sizes.values()) / (n * (n - 1) / 2)
    cnt = Counter(flat)
    where = defaultdict(set)
    for i, w in enumerate(flat):
        where[w].add(i * nb // n)
    dbl = [w for w, c in cnt.items() if c == 2]
    obs = sum(1 for w in dbl if len(where[w]) == 1)
    return dict(doubletons=len(dbl), same=obs, expected=exp,
                ratio=(obs / (len(dbl) * exp)) if dbl and exp else None)


def count_stats(lines):
    t = [w for Ln in lines for w in Ln]
    cnt = Counter(t)
    T = len(cnt)
    nk = {k: sum(1 for v in cnt.values() if v == k) for k in range(1, 7)}
    return dict(tokens=len(t), types=T, hapax=nk[1] / T, doubleton=nk[2] / T,
                tripleton=nk[3] / T, r21=nk[2] / nk[1] if nk[1] else None,
                kink=float(math.log(nk[2]) - 0.5 * (math.log(nk[1]) + math.log(nk[3])))
                if nk[2] and nk[1] and nk[3] else None)


def sandhi_profile(lines):
    """The branch's sandhi measurement, in-line and across the break."""
    inp = [(Ln[i], Ln[i + 1]) for Ln in lines for i in range(len(Ln) - 1)]
    xp = [(Ln[-1], lines[i + 1][0]) for i, Ln in enumerate(lines[:-1])]

    def prof(pairs):
        qo = [(a, b) for a, b in pairs if b.startswith('qo')]
        bo = [(a, b) for a, b in pairs if b.startswith('o') and not b.startswith('qo')]
        f = lambda ps: (sum(1 for a, b in ps if a.endswith('y')) / len(ps)) if ps else None
        base = sum(1 for a, b in pairs if b.startswith('qo')) / max(1, len(pairs))
        num = sum(1 for a, b in pairs if a.endswith('y') and b.startswith('qo'))
        den = sum(1 for a, b in pairs if a.endswith('y'))
        return dict(n=len(pairs), p_y_given_qo=f(qo), p_y_given_o=f(bo),
                    gap=(f(qo) - f(bo)) if (qo and bo) else None,
                    lift=(num / den) / base if den and base else None)
    return dict(inline=prof(inp), cross=prof(xp))


def run_structure(lines, page_of=None):
    """corr(length[i], length[i+1]) within a page, against a within-page shuffle.

    The null keeps every page's own length distribution and shuffles the order
    inside the page, then recomputes the same pooled statistic, so a page that
    happens to hold long lines does not count as serial dependence."""
    if page_of is None:
        groups = [list(range(len(lines)))]
    else:
        g = defaultdict(list)
        for i, p in enumerate(page_of):
            g[p].append(i)
        groups = list(g.values())
    idx_pairs = []
    for g in groups:
        idx_pairs += list(zip(g[:-1], g[1:]))
    if len(idx_pairs) < 10:
        return dict(r=None, null=None, z=None, n=len(idx_pairs))
    lens = [len(x) for x in lines]
    a = [lens[i] for i, j in idx_pairs]
    b = [lens[j] for i, j in idx_pairs]
    r = L.corr(a, b)
    rng = random.Random(11)
    null = []
    for _ in range(200):
        A, B = [], []
        for g in groups:
            seq = [lens[i] for i in g]
            rng.shuffle(seq)
            A += seq[:-1]
            B += seq[1:]
        null.append(L.corr(A, B))
    m = statistics.mean(null)
    sd = statistics.pstdev(null) or 1e-9
    return dict(r=r, null=m, sd=sd, z=(r - m) / sd, n=len(idx_pairs))


def score_all(lines, real=None, reps=60):
    """Everything the branch has established, on one generated corpus."""
    lines = [Ln for Ln in lines if Ln]
    s = {}
    cs = L.class_stat(lines)
    lp = L.length_position(lines)
    er = L.ending_rates(lines)
    toks, chars, glyphs = L.widths(lines)
    lasts = [Ln[-1] for Ln in lines]
    firsts = [Ln[0] for Ln in lines]
    s.update(lines=len(lines), tokens=cs['tokens'], types=cs['types'],
             baseline=cs['baseline'], tok_mean=statistics.mean(toks),
             tok_sd=statistics.pstdev(toks),
             tok_cv=statistics.pstdev(toks) / statistics.mean(toks),
             char_cv=statistics.pstdev(chars) / statistics.mean(chars),
             lf_m=sum(1 for w in lasts if w.endswith('m')) / len(lasts),
             lf_y=sum(1 for w in lasts if w.endswith('y')) / len(lasts),
             lf_gallows=sum(1 for w in lasts if L.onset(w) == 'G') / len(lasts),
             li_gallows=sum(1 for w in firsts if L.onset(w) == 'G') / len(firsts),
             li_ch=sum(1 for w in firsts if L.onset(w) == 'C') / len(firsts),
             cls=cs['cls'], coverage=cs['coverage'],
             never_interior=cs['never_interior'],
             len_pos_ratio=lp['ratio'], len_pos_short=lp['short'],
             len_pos_long=lp['long'])
    for e in ('am', 'ry', 'om', 'ly', 'an', 'ls', 'dy'):
        s['end_' + e] = er.get(e, {}).get('rate')
    # the -m law
    s['m'] = W11.m_law(lines)
    # boundaries
    s.update(W11.mi_fast(lines))
    s['sandhi'] = sandhi_profile(lines)
    s['count'] = count_stats(lines)
    flat = [w for Ln in lines for w in Ln]
    s['cluster'] = dict(page=block_clustering(flat, 82),
                        section=block_clustering(flat, 11))
    return s


# ---------------------------------------------------------------------------
# the real corpus's own values, and the 13-feature verdict
# ---------------------------------------------------------------------------

def pages_of(lines, page_of):
    out = defaultdict(list)
    for Ln, p in zip(lines, page_of):
        out[p].append(Ln)
    return out


def features13(lines, page_of):
    pg = pages_of(lines, page_of)
    order = [p for p in dict.fromkeys(page_of)]
    return CD.features(pg, order)


def real_band():
    """The 13 corpus-level features on the 23 real corpora the branch uses, at
    the manuscript's token count.  The band is the 10th to 90th percentile."""
    rows = {}
    for tag in L.all_real():
        try:
            lines = L.load_real(tag)
        except Exception:
            continue
        n = sum(len(x) for x in lines)
        po = []
        for i, Ln in enumerate(lines):
            po += [i // 4] * len(Ln)
        rows[tag] = features13(lines, po)
    out = {}
    for f in CD.CORPUS_LEVEL:
        v = np.array([r[f] for r in rows.values()], float)
        v = v[np.isfinite(v)]
        out[f] = dict(median=float(np.median(v)), lo=float(np.percentile(v, 10)),
                      hi=float(np.percentile(v, 90)),
                      mn=float(v.min()), mx=float(v.max()), n=len(v))
    return out, rows


def verdict13(feat, band, tol_factor=1.0):
    """Which of the 13 corpus-level features fall outside the real band, and by
    how much, in units of the band's own width."""
    out, sep = {}, []
    for f in CD.CORPUS_LEVEL:
        b = band[f]
        v = feat[f]
        w = max(1e-9, (b['hi'] - b['lo']) / 2.0)
        z = (v - b['median']) / w
        outside = (v < b['lo'] - tol_factor * 0) or (v > b['hi'])
        out[f] = dict(real=b['median'], cand=v, z=z, outside=bool(outside),
                      lo=b['lo'], hi=b['hi'])
        if outside:
            sep.append(f)
    return dict(rows=out, separated=sep, n_separated=len(sep),
                of=len(CD.CORPUS_LEVEL),
                verdict='rejected' if sep else 'not rejected')
