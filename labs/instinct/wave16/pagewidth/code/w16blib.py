#!/usr/bin/env python3
"""Wave 16 lane B: is the page-mean character width correlation real?

Wave 15 found corr(page mean chars per line, next page's) = 0.260 at z 2.5 over
81 page boundaries and left it open, calling it "a slower process at the page
scale, in width rather than in words".  That z was computed against a null that
shuffles the 82 page means over the whole manuscript, which assumes the pages
are exchangeable.  They are not: the pages come in five contiguous section
blocks, 70 of the 81 adjacent pairs are inside one section, and 41 per cent of
the variance of page-mean character width is between sections.

This library rebuilds the statistic with the null it needs -- a permutation
inside the block the page belongs to -- and then asks what, if anything, is
left.  It also carries the second half of the brief, wave 14's line character
width cv (0.277 against the models' 0.33), because the page mean of characters
per line is the same quantity one scale up.

Nothing here is a decipherment.  No number here says what a word means.
"""
import bisect
import collections
import itertools
import json
import math
import os
import random
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ROOT = os.path.abspath(os.path.join(LAB, '..', '..'))
W15 = os.path.join(LAB, 'wave15', 'linelength', 'code')
W12 = os.path.join(LAB, 'wave12', 'joint', 'code')
for _p in (W15, W12):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w15lib as W                                      # noqa: E402
import w12lib as J                                      # noqa: E402
L = W.L

DATA = os.path.join(HERE, '..', 'data')
TAB = os.path.join(HERE, '..', 'tables')

# the page-level quantities this lane tests, and what each one is
SERIES = ('chars', 'glyphs', 'words', 'cpw', 'gpw', 'lines', 'pfin',
          'ttr', 'hapax', 'lfm')


def save(name, obj):
    os.makedirs(DATA, exist_ok=True)
    p = os.path.join(DATA, name + '.json')
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=1, default=float)
    return p


# ---------------------------------------------------------------------------
# 1. the corpus, with the page labels every null in this lane needs
# ---------------------------------------------------------------------------

def corpus(which='ZL', lang='B'):
    """Wave 15's corpus (which is wave 10's parse) plus the hand label per page.

    Section and quire are wave 15's, taken from the illustration label ($I=) and
    the quire tag ($Q=).  Hand is the transcription's own hand annotation, which
    wave 15 did not carry; 16 of the 82 Currier B pages have none.
    """
    c = W.corpus_lang(which, lang)
    zp, _ = L.parse_marks(L.ZL)
    hand = {k: v['hand'] for k, v in zp.items()}
    c['hand'] = {p: hand.get(p) for p in c['pages']}
    return c


def page_table(c):
    """Every page-level quantity the lane uses, computed once per page.

    chars/line is the mean over the page's lines of the line's character count;
    cpw is the page's total characters over its total words, so that
    chars/line = words/line * cpw exactly (checked in e01).  glyphs and gpw use
    the merged-digraph glyph count, so the EVA digraph convention cannot carry a
    result on its own.
    """
    page_of = c['page_of']
    idx = collections.defaultdict(list)
    for i, p in enumerate(page_of):
        idx[p].append(i)
    chars = W.measure(c, 'chars')
    words = W.measure(c, 'words')
    glyphs = W.measure(c, 'glyphs')
    n = len(c['lines'])
    last = [1 if c['pos_of'][i] == c['para_len'][c['para_of'][i]] - 1 else 0
            for i in range(n)]
    pt = {}
    for p in c['pages']:
        ii = idx[p]
        toks = [w for i in ii for w in c['lines'][i]]
        cnt = collections.Counter(toks)
        nw = sum(words[i] for i in ii)
        nc = sum(chars[i] for i in ii)
        nf = [chars[i] for i in ii if not last[i]]
        pt[p] = dict(
            page=p, lines=len(ii), nwords=nw, nchars=nc,
            chars=nc / len(ii), words=nw / len(ii),
            glyphs=sum(glyphs[i] for i in ii) / len(ii),
            cpw=nc / nw, gpw=sum(glyphs[i] for i in ii) / nw,
            pfin=statistics.mean([last[i] for i in ii]),
            ttr=len(set(toks)) / len(toks),
            hapax=sum(1 for v in cnt.values() if v == 1) / len(set(toks)),
            lfm=statistics.mean([1 if c['lines'][i][-1].endswith('m') else 0 for i in ii]),
            chars_nonfinal=statistics.mean(nf) if nf else None,
            chars_median=statistics.median([chars[i] for i in ii]),
            paras=len(set(c['para_of'][i] for i in ii)),
        )
    return pt


def series(pt, key, order):
    return [pt[p][key] for p in order]


def block_labels(c, kind):
    """The block label of each page in transcription order.

    'section' is the illustration label, 'quire' the gathering, 'hand' the
    transcription's hand annotation (None where it has none).
    """
    if kind == 'section':
        m = {p: c['sec_of'][i] for i, p in enumerate(c['page_of'])}
    elif kind == 'quire':
        m = {p: c['quire_of'][i] for i, p in enumerate(c['page_of'])}
    elif kind == 'hand':
        m = c['hand']
    else:
        raise ValueError(kind)
    return [m[p] for p in c['pages']]


def layout(c, kind):
    lab = block_labels(c, kind)
    order = c['pages']
    pairs = len(order) - 1
    same = sum(1 for i in range(pairs) if lab[i] == lab[i + 1])
    return dict(blocks=len(set(lab)), pages=len(order), pairs=pairs,
                same_block_pairs=same, frac_same=same / pairs,
                sizes=dict(collections.Counter(lab)))


# ---------------------------------------------------------------------------
# 2. the two nulls
# ---------------------------------------------------------------------------

def lag1(vals):
    return statistics.correlation(vals[:-1], vals[1:])


def perm(vals, block=None, reps=4000, seed=7):
    """Lag-1 correlation of a page series, against a permutation null.

    block=None is wave 15's null: shuffle the page values over the whole
    manuscript.  With a block label, values are shuffled only inside their own
    block, so the null keeps the manuscript's block layout -- which pages are
    next to which -- and destroys only the order within a block.  The p-value is
    one-sided for a positive correlation: the share of null draws at or above
    the observed value.
    """
    r = lag1(vals)
    rng = random.Random(seed)
    if block is None:
        groups = {0: list(range(len(vals)))}
    else:
        groups = collections.defaultdict(list)
        for i, b in enumerate(block):
            groups[b].append(i)
    out = []
    for _ in range(reps):
        sh = list(vals)
        for _, ii in groups.items():
            v = [vals[i] for i in ii]
            rng.shuffle(v)
            for i, x in zip(ii, v):
                sh[i] = x
        out.append(lag1(sh))
    m = statistics.mean(out)
    s = statistics.pstdev(out)
    return dict(r=r, null_mean=m, null_sd=s, z=(r - m) / s if s else None,
                p=sum(1 for x in out if x >= r) / len(out), reps=reps,
                null_q=[statistics.quantiles(out, n=20)[0],
                        statistics.quantiles(out, n=20)[-1]] if reps > 40 else None)


def wave15_null(c, kind='chars'):
    """Wave 15's own function on line-level values, so the reproduction is its
    code and not a copy."""
    return W.page_mean_serial(W.measure(c, kind), c['page_of'],
                              reps=2000, seed=19)


def centred(vals, block):
    g = collections.defaultdict(list)
    for i, b in enumerate(block):
        g[b].append(vals[i])
    mu = {b: statistics.mean(v) for b, v in g.items()}
    return [vals[i] - mu[block[i]] for i in range(len(vals))]


def same_block_lag1(vals, block):
    a, b = [], []
    for i in range(len(vals) - 1):
        if block[i] == block[i + 1]:
            a.append(vals[i])
            b.append(vals[i + 1])
    return dict(r=statistics.correlation(a, b), n=len(a))


def var_share(vals, block):
    """Share of the variance of a page series that is between blocks."""
    grand = statistics.mean(vals)
    g = collections.defaultdict(list)
    for i, b in enumerate(block):
        g[b].append(vals[i])
    ss_tot = sum((v - grand) ** 2 for v in vals)
    ss_b = sum(len(v) * (statistics.mean(v) - grand) ** 2 for v in g.values())
    return dict(share=ss_b / ss_tot, between_sd=math.sqrt(ss_b / len(vals)),
                within_sd=math.sqrt((ss_tot - ss_b) / len(vals)))


def block_means(vals, block):
    g = collections.defaultdict(list)
    for i, b in enumerate(block):
        g[b].append(vals[i])
    return {b: dict(n=len(v), mean=statistics.mean(v),
                    sd=statistics.pstdev(v) if len(v) > 1 else None)
            for b, v in g.items()}


# ---------------------------------------------------------------------------
# 3. line character width: the cv, and the covariance that sets it
# ---------------------------------------------------------------------------

def line_cv(c):
    """The line character width distribution wave 14 left open.

    chars per line = words per line x the line's mean word length, so the cv of
    the character width is not the cv of the word count.  The covariance term
    is the one the generators do not have.
    """
    C = W.measure(c, 'chars')
    N = W.measure(c, 'words')
    X = [ch / w for w, ch in zip(N, C) if w]
    keep = [i for i, w in enumerate(N) if w]
    Ck = [C[i] for i in keep]
    Nk = [N[i] for i in keep]
    return dict(n=len(Ck), mean=statistics.mean(Ck), sd=statistics.pstdev(Ck),
                cv=statistics.pstdev(Ck) / statistics.mean(Ck),
                words_mean=statistics.mean(Nk), words_sd=statistics.pstdev(Nk),
                words_cv=statistics.pstdev(Nk) / statistics.mean(Nk),
                x_mean=statistics.mean(X), x_sd=statistics.pstdev(X),
                x_cv=statistics.pstdev(X) / statistics.mean(X),
                corr_words_x=statistics.correlation(Nk, X),
                cov_words_x=statistics.covariance(Nk, X))


def cv_perm(c, reps=400, seed=13):
    """Break the words-per-line x mean-word-length covariance two ways and
    recompute the character cv.  If the corpus's low cv is that covariance, the
    cv rises to the models' value as soon as the pairing is destroyed."""
    C = W.measure(c, 'chars')
    N = W.measure(c, 'words')
    keep = [i for i, w in enumerate(N) if w]
    Ck = [C[i] for i in keep]
    Nk = [N[i] for i in keep]
    Xk = [ch / w for w, ch in zip(Nk, Ck)]
    rng = random.Random(seed)
    sx, sn = [], []
    for _ in range(reps):
        xs = list(Xk)
        rng.shuffle(xs)
        sx.append(statistics.pstdev([a * b for a, b in zip(Nk, xs)]) /
                  statistics.mean([a * b for a, b in zip(Nk, xs)]))
        ns = list(Nk)
        rng.shuffle(ns)
        sn.append(statistics.pstdev([a * b for a, b in zip(ns, Xk)]) /
                  statistics.mean([a * b for a, b in zip(ns, Xk)]))
    return dict(observed=statistics.pstdev(Ck) / statistics.mean(Ck),
                shuffle_x_mean=statistics.mean(sx),
                shuffle_x_sd=statistics.pstdev(sx),
                shuffle_n_mean=statistics.mean(sn),
                shuffle_n_sd=statistics.pstdev(sn),
                reps=reps)


def hazard_model(c, reps=60, seed=17):
    """Wave 12's width hazard, with the corpus's own words drawn independently
    of position.

    Line lengths in words are drawn from the fitted hazard, so the word-count
    distribution is the model's and not the corpus's; the words filling each
    line are drawn from the corpus's frequency list, so the word-length
    distribution is the corpus's.  Nothing couples the two, which is the point:
    this is what the branch's generators do to the width.
    """
    hz = J.fit_width_hazard(c['lines'], order=2)
    h = J.hazard_fn(hz['theta'])
    kmax = max(len(x) for x in c['lines'])
    surv, pk = 1.0, []
    for k in range(1, kmax + 1):
        pk.append(surv * h(k))
        surv *= (1 - h(k))
    tot = sum(pk)
    cum = list(itertools.accumulate([x / tot for x in pk]))

    pool = [w for Ln in c['lines'] for w in Ln]
    freq = collections.Counter(pool)
    vocab = list(freq)
    weights = [freq[w] for w in vocab]
    budgets = []
    i, po = 0, c['page_of']
    while i < len(po):
        j = i
        while j + 1 < len(po) and po[j + 1] == po[i]:
            j += 1
        budgets.append(sum(len(x) for x in c['lines'][i:j + 1]))
        i = j + 1

    rng = random.Random(seed)
    cvs, cors, sds = [], [], []
    for _ in range(reps):
        lens, X = [], []
        for b in budgets:
            left = b
            while left > 0:
                k = min(bisect.bisect_left(cum, rng.random()) + 1, left)
                ws = rng.choices(vocab, weights=weights, k=k)
                lens.append(k)
                X.append(sum(len(w) for w in ws) / k)
                left -= k
        C = [a * b for a, b in zip(lens, X)]
        cvs.append(statistics.pstdev(C) / statistics.mean(C))
        cors.append(statistics.correlation(lens, X))
        sds.append(statistics.pstdev(lens))
    return dict(theta=hz['theta'],
                cv=statistics.mean(cvs), cv_sd=statistics.pstdev(cvs),
                corr_words_x=statistics.mean(cors),
                words_sd=statistics.mean(sds), reps=reps)


# ---------------------------------------------------------------------------
# 4. the branch's model arms, read from the files that hold them
# ---------------------------------------------------------------------------

def model_arms():
    """char cv of every generator arm in wave 12 and wave 14, from their data."""
    out = {}
    p12 = os.path.join(LAB, 'wave12', 'joint', 'data', 'e02_models.json')
    p14 = os.path.join(LAB, 'wave14', 'boundary', 'data', 'e03_generate.json')
    with open(p12, encoding='utf-8') as f:
        d = json.load(f)
    for name, v in d['models'].items():
        mm = v.get('mean', v)
        out['w12_' + name] = dict(char_cv=mm.get('char_cv'),
                                  tok_sd=mm.get('tok_sd'),
                                  source='wave12/joint/data/e02_models.json')
    with open(p14, encoding='utf-8') as f:
        d = json.load(f)
    for name, v in d['models'].items():
        mm = v.get('mean', v)
        out['w14_' + name] = dict(char_cv=mm.get('char_cv'),
                                  tok_sd=mm.get('tok_sd'),
                                  source='wave14/boundary/data/e03_generate.json')
    return out
