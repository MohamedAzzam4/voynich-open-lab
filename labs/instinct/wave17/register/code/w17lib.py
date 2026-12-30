#!/usr/bin/env python3
"""Wave 17 lane A: is section B's page-level repetition a register or a grammar?

Wave 16 measured B's repetition in its own right.  At a fixed 100 tokens per page
all 19 of B's pages give 0.727 types per token against 0.807 to 0.840 in the other
four sections, and the shape is head concentration rather than a thin vocabulary.
It left one question open: whether any real corpus of B's size shows a 0.62
page-level types-per-token profile, which would separate "B's register" from
"B's grammar".

This library builds that comparison.  Every corpus the branch already uses, plus
four registers it did not have (a bookseller's catalogue, a liturgy, a devotional
treatise and a letter collection), is cut to B's token count and paginated at B's
page size, and the page-level types-per-token profile is measured the same way
wave 16 measured B's.

Everything is imported, not re-implemented: the parse and the manuscript corpus
from `wave10/linebreak/code/w10lib.py`; the character model from
`wave12/joint/code/w12lib.py`; the instrument, the page budgets and the length
control from `wave15/inventory/code/w15lib.py`; the page measurement, the profile
and the rank bands from `wave16/repetition/code/w16lib.py`; and the construction
of every real corpus from `wave6/fingerprint/code/fingerprint.py` and
`wave7/genre/code/genre.py`, unchanged.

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
G = os.path.abspath(os.path.join(HERE, '..'))
DATA = os.path.join(G, 'data')
SRC = os.path.join(DATA, 'sources')
W4 = os.path.join(LAB, 'wave4', 'generator', 'code')
W5D = os.path.join(LAB, 'wave5', 'discriminator')
W6 = os.path.join(LAB, 'wave6', 'fingerprint', 'code')
W7 = os.path.join(LAB, 'wave7', 'genre', 'code')
W10 = os.path.join(LAB, 'wave10', 'linebreak', 'code')
W11 = os.path.join(LAB, 'wave11', 'lookahead', 'code')
W12 = os.path.join(LAB, 'wave12', 'joint', 'code')
W15 = os.path.join(LAB, 'wave15', 'inventory', 'code')
W16 = os.path.join(LAB, 'wave16', 'repetition', 'code')
for _p in (W4, W5D, W6, W7, W10, W11, W12, W15, W16):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w10lib as L                                                   # noqa: E402
import w12lib as W12                                                 # noqa: E402
import w15lib as X                                                   # noqa: E402
import w16lib as R                                                   # noqa: E402
import fingerprint as F6                                             # noqa: E402
import genre as G7                                                   # noqa: E402

N_TOK = 23143            # the branch's corpus size (wave 6)
N_B = 6259               # section B's token count (wave 16 e02)
PAGE = 329               # B's mean page size: 6,259 tokens over 19 pages
SECTIONS = ('B', 'S', 'H', 'T', 'C')
LAM = [0.0, 0.2, 0.2, 0.4, 0.2]      # wave 12 e01, held-out weights

# The four registers this lane adds, with the metadata genre.META uses.
ADDED = {
    'english_catalogue': ('English', 'non-narrative', 'bookseller catalogue',
                          'Franklin Bookshop, Nature Books Popular and Scientific (1910)'),
    'english_prayer': ('English', 'non-narrative', 'liturgy',
                       'The Book of Common Prayer (Episcopal Church in Scotland)'),
    'english_imitation': ('English', 'non-narrative', 'devotional treatise',
                          'Thomas a Kempis, The Imitation of Christ (English)'),
    'latin_plin_ep': ('Latin', 'non-narrative', 'correspondence',
                      'Pliny the Younger, Epistulae'),
}
BRANCH = [t for t in G7.ALL if t != 'voynich']        # the 24 branch corpora
REAL = BRANCH + list(ADDED)                           # 28 real corpora
META = dict(G7.META)
for _t, (_l, _f, _r, _n) in ADDED.items():
    META[_t] = dict(language=_l, family=_f, register=_r, note=_n)
TAGS = (['voynich'] + ['ZL:%s' % s for s in SECTIONS] + ['IT:%s' % s for s in SECTIONS]
        + REAL)


# ---------------------------------------------------------------------------
# the corpora, at B's size and page size
# ---------------------------------------------------------------------------

def added_stream(tag):
    return [ln.split() for ln in open(os.path.join(SRC, tag + '.txt'), encoding='utf-8')
            if ln.strip()]


_FULL = {}


def full_lines(tag):
    """A corpus at the branch's own size: 23,143 tokens, 82 pages."""
    if tag in _FULL:
        return _FULL[tag]
    if tag == 'voynich':
        out = [list(x) for x in L.corpus('ZL')['lines']]
    elif tag in ADDED:
        lines, _ = F6.cut(added_stream(tag), N_TOK)
        out = [list(x) for x in lines]
    else:
        pages, order = G7.corpus(tag)
        out = [list(Ln) for p in (order or list(pages)) for Ln in pages[p]]
    _FULL[tag] = out
    return out


def section_lines(tag):
    which, sec = tag.split(':')
    c = L.corpus(which)
    rows, _ = R.section_rows(c, sec)
    return [list(x) for x in rows]


def middle(lines, n=N_B):
    """The middle n tokens of a line list, whole lines except the last."""
    tot = sum(len(x) for x in lines)
    off = 0 if tot <= n else (tot - n) // 2
    acc, i = 0, 0
    for i, Ln in enumerate(lines):
        if acc >= off:
            break
        acc += len(Ln)
    sub, _ = F6.cut(lines[i:], n)
    return sub


def window(tag, n=N_B):
    """One corpus at B's size: a middle window of n tokens."""
    lines = section_lines(tag) if ':' in tag else full_lines(tag)
    return middle(lines, n)


def pages_at(tag, n=N_B, page=PAGE):
    """The same window, paginated at a fixed page size (wave 6's paginator)."""
    lines = window(tag, n)
    tot = sum(len(x) for x in lines)
    npages = max(1, int(round(tot / page)))
    return F6.paginate(lines, npages)


def page_measure(pages, n=100, reps=200, seed=11):
    """Wave 16's page measurement: types per token at a fixed n, per page."""
    out = []
    for Lns in pages:
        r = R.rarefied(Lns, n=n, reps=reps, seed=seed)
        if r is None:
            continue
        out.append(dict(tokens=sum(len(x) for x in Lns), lines=len(Lns),
                        ttr=r['ttr'], top10=r['top10']))
    return out


def tokens(pages):
    return [w for Lns in pages for Ln in Lns for w in Ln]


# ---------------------------------------------------------------------------
# the profile behind the number
# ---------------------------------------------------------------------------

def analytic_ttr(pages, n=100):
    """Expected types in an i.i.d. sample of n drawn from the window's own
    unigram.  The page measurement is this quantity plus whatever local
    repetition a contiguous page has beyond its own frequency profile."""
    t = tokens(pages)
    c = Counter(t)
    N = sum(c.values())
    return sum(1.0 - (1.0 - k / N) ** n for k in c.values()) / n


def profile(pages):
    rows = [Ln for page in pages for Ln in page]
    p = R.profile(rows)
    p['k2_share'] = p['k2'] / p['types'] if p['types'] else None
    p['k3_share'] = p['k3'] / p['types'] if p['types'] else None
    p['mid_share'] = (sum(v for v in Counter(tokens(pages)).values() if 2 <= v <= 5)
                      / p['tokens'])
    return p


def band_table(pages, ref_counter, n_ref):
    rows = [Ln for page in pages for Ln in page]
    return R.band_table(rows, ref_counter, n_ref)


_POOL = {}


def language_pool(lang, tags=None):
    """The unigram of every corpus of one language, each at the branch's size."""
    if lang in _POOL and tags is None:
        return _POOL[lang]
    use = [t for t in (tags or REAL) if META[t]['language'] == lang]
    c = Counter()
    for t in use:
        c.update(tokens([full_lines(t)]))
    if tags is None:
        _POOL[lang] = (c, use)
    return c, use


# ---------------------------------------------------------------------------
# the character level: how predictable the next glyph is
# ---------------------------------------------------------------------------

def glyph_stats(lines, order=4):
    """Wave 16's breadth measure (mean predictive entropy of the next glyph, in
    bits) at a chosen order, with the alphabet size and the glyph unigram
    entropy, which are the two things that set its scale."""
    cnt = Counter(w for w in (x for Ln in lines for x in Ln))
    glyphs = Counter()
    for w, c in cnt.items():
        for ch in w:
            glyphs[ch] += c
    n = sum(glyphs.values())
    h1 = -sum((v / n) * math.log2(v / n) for v in glyphs.values())
    wm = W12.WordModel(order, LAM).train(W12.word_stream(lines))
    return dict(order=order, alphabet=len(glyphs), h1=h1,
                breadth=R.grammar_breadth({'w_all': wm}, lines))


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------

def mean(v):
    v = [x for x in v if x is not None]
    return statistics.mean(v) if v else None


def sd(v):
    v = [x for x in v if x is not None]
    return statistics.pstdev(v) if len(v) > 1 else 0.0


def r4(x):
    if isinstance(x, dict):
        return {str(k): r4(v) for k, v in x.items()}
    if isinstance(x, list):
        return [r4(v) for v in x]
    if isinstance(x, float):
        return None if (math.isnan(x) or math.isinf(x)) else round(x, 5)
    if isinstance(x, tuple):
        return [r4(v) for v in x]
    return x


def ols(x, y):
    """Simple least squares with R^2, for a table a reader can check by eye."""
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    b, a = np.polyfit(x, y, 1)
    pred = a + b * x
    ss_res = float(((y - pred) ** 2).sum())
    ss_tot = float(((y - y.mean()) ** 2).sum())
    return dict(slope=float(b), intercept=float(a),
                r2=1.0 - ss_res / ss_tot if ss_tot else None,
                resid=dict(zip([str(i) for i in range(len(x))], (y - pred).tolist())))
