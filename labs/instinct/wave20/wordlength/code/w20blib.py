#!/usr/bin/env python3
"""Wave 20 lane B: two word-length items carried from waves 14 and 16.

Item 1 is the page's mean word length, the serial correlation wave 16 measured
at 0.369 against a section null of 0.134 and then dropped when a quire null of
0.270 left it at z 1.2.  Nine quires is a thin null.  This lane runs the two
designs the branch's own next-steps list asks for: a wider set of gatherings
(the whole manuscript, sixteen quires, 207 pages) and a within-quire design
(the correlation computed only over pairs that are adjacent inside the same
quire, section and register, against a null that shuffles inside those cells).

Item 2 is the length-position ratio under a form table, 1.664 in the corpus
against 1.234 (F2) and 1.20 (S4).  The lane first settles which number belongs
to which arm, then asks whether the drop is a cost of the mechanism or a fact
about the text, by imposing the same first-glyph information without adding a
glyph.

Nothing here is a decipherment.  No number here says what a word means.
"""
import collections
import json
import math
import os
import random
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
W10 = os.path.join(LAB, 'wave10', 'linebreak', 'code')
W12 = os.path.join(LAB, 'wave12', 'joint', 'code')
W14 = os.path.join(LAB, 'wave14', 'boundary', 'code')
W15 = os.path.join(LAB, 'wave15', 'linelength', 'code')
W16 = os.path.join(LAB, 'wave16', 'pagewidth', 'code')
for _p in (W10, W12, W14, W15, W16):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import w16blib as B16                                                    # noqa: E402
import w14lib as M                                                       # noqa: E402
import w14run as R14                                                     # noqa: E402
import w12run as R12                                                     # noqa: E402

L = M.L
W = M.W12

DATA = os.path.join(HERE, '..', 'data')
TAB = os.path.join(HERE, '..', 'tables')


def save(name, obj):
    os.makedirs(DATA, exist_ok=True)
    p = os.path.join(DATA, name + '.json')
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=1, default=float)
    return p


def csv(name, header, rows):
    os.makedirs(TAB, exist_ok=True)
    p = os.path.join(TAB, name + '.csv')
    with open(p, 'w', encoding='utf-8') as f:
        f.write(','.join(header) + '\n')
        for r in rows:
            f.write(','.join('' if v is None else str(v) for v in r) + '\n')
    return p


def r4(x):
    return None if x is None else round(float(x), 4)


# ---------------------------------------------------------------------------
# 1. the page series, with every block label the two designs need
# ---------------------------------------------------------------------------

def page_corpus(which='ZL', lang='B'):
    """Wave 16's page table plus the register label, which wave 16 did not
    carry as a page field.

    `lang` is the Currier label from the ZL parse, which is how every lane in
    the branch scopes a corpus; on IT2a it is ZL's label for the same page, as
    wave 15 does.  Eleven pages of the whole manuscript carry no label at all
    (the astronomical and cosmological pages), and they are kept as their own
    register so that a null can be built inside them.
    """
    c = B16.corpus(which, lang)
    zp, _ = L.parse_marks(L.ZL)
    reg = {p: zp.get(p, {}).get('lang') for p in c['pages']}
    c['register'] = [reg[p] for p in c['pages']]
    return c


def series_table(c):
    """The page table, with the register column added."""
    pt = B16.page_table(c)
    for p, g in zip(c['pages'], c['register']):
        pt[p]['register'] = g
    return pt


def vals(pt, order, key):
    return [pt[p][key] for p in order]


def cells(c, kinds=('quire', 'section', 'register')):
    """One cell label per page, from the block labels named."""
    lab = {}
    for k in kinds:
        lab[k] = c['register'] if k == 'register' else B16.block_labels(c, k)
    return [tuple(lab[k][i] for k in kinds) for i in range(len(c['pages']))]


# ---------------------------------------------------------------------------
# 2. the two statistics
# ---------------------------------------------------------------------------

def whole_series(v, block, reps=4000, seed=7):
    """Wave 16's statistic, unchanged: the lag-1 correlation of the whole page
    series against a permutation inside `block`.  Every pair counts, including
    the eight that cross a quire boundary, and the null is diluted by them."""
    return B16.perm(v, block, reps=reps, seed=seed)


def same_cell_pairs(v, cell):
    a = [v[i] for i in range(len(v) - 1) if cell[i] == cell[i + 1]]
    b = [v[i + 1] for i in range(len(v) - 1) if cell[i] == cell[i + 1]]
    return a, b


def same_cell(v, cell):
    """The within-cell design: the correlation over the pairs that are adjacent
    inside one cell, and nothing else.  It is the same quantity as the whole
    series' lag-1 correlation restricted to the pairs the null can move."""
    a, b = same_cell_pairs(v, cell)
    if len(a) < 4:
        return dict(r=None, n=len(a))
    return dict(r=statistics.correlation(a, b), n=len(a),
                mean_a=statistics.mean(a), mean_b=statistics.mean(b))


def same_cell_centred(v, cell):
    """The same pairs, on cell-centred values.  Centring removes the cell means,
    so the statistic is the within-cell serial structure alone; its null is
    negative by construction, about -1/(n_cell - 1), which is why every number
    here is reported against its own permutation."""
    cv = B16.centred(v, cell)
    return same_cell(cv, cell)


def perm_cell(v, cell, stat, reps=4000, seed=11):
    """Permutation null for a same-cell statistic: shuffle the page values
    inside their own cell, which keeps the cell means and the cell layout."""
    obs = stat(v, cell)
    rng = random.Random(seed)
    groups = collections.defaultdict(list)
    for i, cc in enumerate(cell):
        groups[cc].append(i)
    out = []
    for _ in range(reps):
        sh = list(v)
        for _, ii in groups.items():
            vv = [v[i] for i in ii]
            rng.shuffle(vv)
            for i, x in zip(ii, vv):
                sh[i] = x
        out.append(stat(sh, cell)['r'])
    m = statistics.mean(out)
    s = statistics.pstdev(out)
    return dict(observed=obs['r'], n=obs['n'], null_mean=m, null_sd=s,
                z=(obs['r'] - m) / s if s else None,
                p=sum(1 for x in out if x >= obs['r']) / len(out), reps=reps,
                critical_95=sorted(out)[int(0.95 * len(out))])


# ---------------------------------------------------------------------------
# 3. the quire as a level: variance, sampling expectation, reliability
# ---------------------------------------------------------------------------

def expected_share(n_blocks, n):
    """The between-block share of the variance that exchangeable pages produce
    on their own: (k-1)/(n-1).  Anything at or below it is the design."""
    return (n_blocks - 1) / (n - 1)


def nested_share(v, outer, inner):
    """Between-block share after removing the outer block's means, i.e. how much
    of the within-outer variance is between inner blocks."""
    g = collections.defaultdict(list)
    for i, o in enumerate(outer):
        g[o].append(i)
    res = [0.0] * len(v)
    for o, ii in g.items():
        mu = statistics.mean([v[i] for i in ii])
        for i in ii:
            res[i] = v[i] - mu
    ss_tot = sum(x * x for x in res)
    gg = collections.defaultdict(list)
    for i, k in enumerate(inner):
        gg[(outer[i], k)].append(res[i])
    ss_b = sum(len(x) * statistics.mean(x) ** 2 for x in gg.values())
    return dict(share=ss_b / ss_tot if ss_tot else None,
                blocks=len(gg), n=len(v))


def split_half(c, key='cpw', seed=3):
    """Reliability of a page mean: split each page's tokens into two halves by
    position and correlate the halves across pages.  If the page mean were
    sampling noise this is zero; the Spearman-Brown value is what the full page
    mean is worth."""
    rng = random.Random(seed)
    halves = collections.defaultdict(lambda: [[], []])
    for i, Ln in enumerate(c['lines']):
        p = c['page_of'][i]
        for w in Ln:
            halves[p][rng.randrange(2)].append(w)
    a, b = [], []
    for p in c['pages']:
        h0, h1 = halves[p]
        if len(h0) < 20 or len(h1) < 20:
            continue
        a.append(sum(len(w) for w in h0) / len(h0))
        b.append(sum(len(w) for w in h1) / len(h1))
    r = statistics.correlation(a, b)
    return dict(r=r, n=len(a), spearman_brown=2 * r / (1 + r))


def quire_f(v, block):
    """Between-quire mean square over within-quire mean square, with the
    permutation p-value from shuffling the page values over the whole series."""
    g = collections.defaultdict(list)
    for i, b in enumerate(block):
        g[b].append(v[i])
    k = len(g)
    n = len(v)
    grand = statistics.mean(v)
    ss_b = sum(len(x) * (statistics.mean(x) - grand) ** 2 for x in g.values())
    ss_w = sum(sum((y - statistics.mean(x)) ** 2 for y in x) for x in g.values())
    F = (ss_b / (k - 1)) / (ss_w / (n - k))
    rng = random.Random(5)
    out = []
    for _ in range(2000):
        sh = list(v)
        rng.shuffle(sh)
        g2 = collections.defaultdict(list)
        for i, b in enumerate(block):
            g2[b].append(sh[i])
        b2 = sum(len(x) * (statistics.mean(x) - grand) ** 2 for x in g2.values())
        w2 = sum(sum((y - statistics.mean(x)) ** 2 for y in x) for x in g2.values())
        out.append((b2 / (k - 1)) / (w2 / (n - k)))
    return dict(F=F, df1=k - 1, df2=n - k,
                p=sum(1 for x in out if x >= F) / len(out))


# ---------------------------------------------------------------------------
# 4. power: what each design can see
# ---------------------------------------------------------------------------

def power(v, cell, rhos=(0.0, 0.05, 0.10, 0.15, 0.20, 0.30), reps=400,
          seed=23, null_reps=2000):
    """Detection rate for a within-cell AR(1) of size rho, at the 5 per cent
    critical value the real data's own permutation null sets.

    The synthetic series keeps the real cell means and the real within-cell
    spread, so the only thing varied is the serial structure inside a cell.
    """
    null = perm_cell(v, cell, same_cell_centred, reps=null_reps, seed=13)
    crit = null['critical_95']
    g = collections.defaultdict(list)
    for i, cc in enumerate(cell):
        g[cc].append(i)
    mu = {cc: statistics.mean([v[i] for i in ii]) for cc, ii in g.items()}
    sd = statistics.pstdev([v[i] - mu[cell[i]] for i in range(len(v))])
    rng = random.Random(seed)
    rows = []
    for rho in rhos:
        hits, est = 0, []
        for _ in range(reps):
            y = [0.0] * len(v)
            for cc, ii in g.items():
                e = rng.gauss(0, 1)
                for j, i in enumerate(ii):
                    if j:
                        e = rho * e + math.sqrt(max(0.0, 1 - rho * rho)) * rng.gauss(0, 1)
                    y[i] = mu[cc] + sd * e
            s = same_cell_centred(y, cell)
            est.append(s['r'])
            hits += 1 if s['r'] >= crit else 0
        rows.append(dict(rho=rho, detect=hits / reps,
                         mean_r=statistics.mean(est),
                         crit=crit, null_mean=null['null_mean']))
    return dict(rows=rows, null=null, within_sd=sd, cells=len(g))


# ---------------------------------------------------------------------------
# 5. the length-position ratio and the three ways to impose a first glyph
# ---------------------------------------------------------------------------

def len_pos(lines):
    """Wave 10's definition to the letter: P(line-final | bottom third of word
    length) over P(line-final | top third).  Above 1 means short words end
    lines."""
    return L.length_position([Ln for Ln in lines if Ln])


def prepend_one(lines, glyph='o'):
    """The mechanism's length arithmetic with no model behind it: one glyph on
    every word that is not line-initial, which is exactly the operation the
    prefix imposes."""
    return [[Ln[0]] + [glyph + w for w in Ln[1:]] for Ln in lines if Ln]


def prepend_all(lines, glyph='o'):
    return [[glyph + w for w in Ln] for Ln in lines if Ln]


def substitute_first(lines_gen):
    """Not a corpus operation: the generator variant is in gen_sub."""
    raise NotImplementedError


def fit_all(c):
    """Wave 12's models, through wave 12's own fitting code."""
    md = R12.fit_models(c)
    lines = c['lines']
    ip = M.inline_pairs(lines)
    lam, _, _, _ = M.tune_lambdas(lines, 2)
    tabs = {k: M.FormTable(k, M.tune_lambdas(lines, k)[0]).fit(ip) for k in (1, 2)}
    return md, tabs


def gen_s2(c, md, rng):
    """Wave 12's S2: three position vocabularies and the width hazard, no form
    term and no prefix."""
    return W.gen_states(c, md['hz'], rng, md['w_fin'], md['w_int'], md['w_ini'])


def gen_prefix(c, md, tab, rng, cross=False):
    """Wave 14's form table, imposed the way the branch imposes it: the chosen
    first glyph is the start the character model continues from, so the word
    carries one extra glyph."""
    return _gen_form(c, md, tab, rng, cross)


def _gen_form(c, md, tab, rng, cross=False):
    lines, page_of = [], []
    for page, ntoks in W.page_budgets(c):
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            close = rng.random() < md['hz'](k)
            role = 'fin' if close else ('ini' if k == 1 else 'int')
            prev = cur[-1] if cur else None
            prefix = ''
            if prev is not None:
                prefix = tab.prefix(prev, rng)
            elif cross and lines:
                prefix = tab.prefix(lines[-1][-1], rng)
            cur.append(md['w_' + {'fin': 'fin', 'ini': 'ini', 'int': 'int'}[role]].word(rng, prefix))
            made += 1
            if close:
                lines.append(cur)
                page_of.append(page)
                cur = []
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


def gen_sub(c, md, tab, rng):
    """The same table, the same information, imposed by substitution instead of
    prefixing: the word is generated with no prefix and its first glyph is
    replaced by the table's choice.  The length is the character model's own,
    so if the ratio survives here and dies under the prefix, the drop is the
    prefix and not the boundary term."""
    lines, page_of = [], []
    for page, ntoks in W.page_budgets(c):
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            close = rng.random() < md['hz'](k)
            role = 'fin' if close else ('ini' if k == 1 else 'int')
            prev = cur[-1] if cur else None
            wm = md['w_' + role]
            wd = wm.word(rng, '')
            if prev is not None and wd:
                wd = tab.prefix(prev, rng) + wd[1:]
            cur.append(wd)
            made += 1
            if close:
                lines.append(cur)
                page_of.append(page)
                cur = []
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


def gen_oracle(c, md, tab, rng):
    """Wave 14's oracle: words from the corpus's own position vocabulary,
    conditioned on the imposed first glyph.  Real word lengths, the same
    boundary information."""
    tabs = {r: R14.role_tables(c, r) for r in ('ini', 'int', 'fin')}
    return R14.gen_oracle(c, md['hz'], rng, tabs, tab)


def lengths_by_position(lines):
    """Mean word length at each position, which is what the ratio is built on."""
    fin = [Ln[-1] for Ln in lines if Ln]
    ini = [Ln[0] for Ln in lines if Ln]
    mid = [w for Ln in lines for w in Ln[1:-1]]
    f = lambda xs: statistics.mean(len(x) for x in xs) if xs else None
    return dict(fin=f(fin), ini=f(ini), int=f(mid),
                n_fin=len(fin), n_ini=len(ini), n_int=len(mid))
