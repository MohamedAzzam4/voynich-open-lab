#!/usr/bin/env python3
"""Wave 16 lane A: what makes section B repeat itself.

Wave 15 left one open item on the text side: with the corpus's word-length
distribution imposed by rejection, sections S, H, T and C land within 6 per cent
of their real type counts and section B stays at 1.50 and 1.55.  B's types per
token is 0.224 against the model's 0.341 and its hapax share 0.666 against 0.724.

This lane localises that repetition: by page, by frequency rank, by position in
the line, and by where in the stream a repeat sits.  Then it asks the question
the localisation makes askable, whether the residual is a property of B's word
choices or of the distance between B's character statistics and the corpus
mixture the character model is fitted to.

Everything is imported, not re-implemented: the parse and the corpus from
`wave10/linebreak/code/w10lib.py`; the character model, the width hazard and the
joint generator from `wave12/joint/code/w12lib.py`; the instrument, the length
control and the page budgets from `wave15/inventory/code/w15lib.py`.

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
W10 = os.path.join(LAB, 'wave10', 'linebreak', 'code')
W11 = os.path.join(LAB, 'wave11', 'lookahead', 'code')
W12 = os.path.join(LAB, 'wave12', 'joint', 'code')
W15 = os.path.join(LAB, 'wave15', 'inventory', 'code')
W5D = os.path.join(LAB, 'wave5', 'discriminator')
for _p in (W10, W11, W12, W15, W5D):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w10lib as L                                                   # noqa: E402
import w12lib as W12                                                 # noqa: E402
import w15lib as X                                                   # noqa: E402

N_TOK = 23143
SECTIONS = ('B', 'S', 'H', 'T', 'C')


# ---------------------------------------------------------------------------
# slicing the corpus
# ---------------------------------------------------------------------------

def section_rows(c, sec):
    """(lines, pages) of one section, in reading order."""
    rows, pages = [], []
    for Ln, p, s in zip(c['lines'], c['page_of'], c['sec_of']):
        if s == sec:
            rows.append(Ln)
            pages.append(p)
    return rows, pages


def page_rows(rows, pages):
    """Group a section's lines by page, keeping page order."""
    out = defaultdict(list)
    for Ln, p in zip(rows, pages):
        out[p].append(Ln)
    return out


def page_index(c):
    return {p: i for i, p in enumerate(c['pages'])}


def split_pages(rows, pages, c):
    """Even and odd pages of one section, as (train lines, test lines, test pages)."""
    order = page_index(c)
    ps = sorted({p for p in pages}, key=lambda p: order.get(p, 0))
    even, odd = set(ps[0::2]), set(ps[1::2])
    tr = [Ln for Ln, p in zip(rows, pages) if p in even]
    te = [Ln for Ln, p in zip(rows, pages) if p in odd]
    tp = [p for Ln, p in zip(rows, pages) if p in odd]
    return tr, te, tp


# ---------------------------------------------------------------------------
# the repetition measurements
# ---------------------------------------------------------------------------

def tokens(rows):
    return [w for Ln in rows for w in Ln]


def profile(rows):
    """Counts, shares and the frequency profile of a token stream."""
    t = tokens(rows)
    cnt = Counter(t)
    nk = Counter(cnt.values())
    n, T = len(t), len(cnt)
    return dict(tokens=n, types=T, ttr=T / n if n else None,
                hapax=nk.get(1, 0) / T if T else None,
                doubleton_share=nk.get(2, 0) / T if T else None,
                k1=nk.get(1, 0), k2=nk.get(2, 0), k3=nk.get(3, 0), k4=nk.get(4, 0),
                top10=sum(c for _, c in cnt.most_common(10)) / n if n else None,
                top25=sum(c for _, c in cnt.most_common(25)) / n if n else None,
                top100=sum(c for _, c in cnt.most_common(100)) / n if n else None)


def rarefied(rows, n=200, reps=200, seed=11):
    """Types per token and top-10 share at a fixed token count, by subsampling.

    At a fixed n the type count is a property of the frequency profile alone, so
    two texts of different sizes can be compared page by page.
    """
    t = tokens(rows)
    if len(t) < n:
        return None
    rng = random.Random(seed)
    ttr, top = [], []
    for _ in range(reps):
        s = rng.sample(t, n)
        cnt = Counter(s)
        ttr.append(len(cnt) / n)
        top.append(sum(c for _, c in cnt.most_common(10)) / n)
    return dict(n=n, ttr=statistics.mean(ttr), top10=statistics.mean(top),
                reps=reps)


def null_profile(corpus_counter, n, reps=40, seed=7):
    """The model-free null: i.i.d. draws from the corpus's own unigram, at n.

    This is the corpus's own frequency profile with no section structure and no
    character model, so a section that differs from it differs in its word
    frequencies and nothing else.
    """
    keys = list(corpus_counter)
    p = np.array([corpus_counter[k] for k in keys], float)
    p /= p.sum()
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(reps):
        draw = rng.choice(len(keys), size=n, p=p)
        cnt = Counter(keys[i] for i in draw)
        nk = Counter(cnt.values())
        out.append(dict(types=len(cnt), k1=nk.get(1, 0), k2=nk.get(2, 0),
                        k3=nk.get(3, 0),
                        hapax=nk.get(1, 0) / len(cnt),
                        top10=sum(c for _, c in cnt.most_common(10)) / n,
                        top100=sum(c for _, c in cnt.most_common(100)) / n))
    return out


def rank_bands(corpus_counter, n_ref):
    """Corpus-frequency rank bands and the token mass each band carries at n_ref."""
    order = [w for w, _ in corpus_counter.most_common()]
    rank = {w: i + 1 for i, w in enumerate(order)}
    bands = [(1, 10), (11, 25), (26, 50), (51, 100), (101, 200),
             (201, 400), (401, 800), (801, 1600), (1601, 10 ** 9)]
    out = []
    for lo, hi in bands:
        exp = sum(c * n_ref / sum(corpus_counter.values())
                  for w, c in corpus_counter.items() if lo <= rank[w] <= hi)
        out.append(dict(lo=lo, hi=hi, expected=exp))
    return out, rank


def band_table(rows, corpus_counter, n_ref):
    """Observed against expected token mass per corpus-rank band."""
    bands, rank = rank_bands(corpus_counter, n_ref)
    cnt = Counter(tokens(rows))
    for b in bands:
        b['observed'] = sum(c for w, c in cnt.items() if b['lo'] <= rank[w] <= b['hi'])
        b['ratio'] = b['observed'] / b['expected'] if b['expected'] else None
    return bands


def position_split(rows, top100):
    """Tokens and types at line-initial, line-final and body positions, and how
    much of each class comes from the corpus's 100 most frequent types."""
    ini = [Ln[0] for Ln in rows if Ln]
    fin = [Ln[-1] for Ln in rows if Ln]
    body = [w for Ln in rows for w in Ln[1:-1]]
    out = {}
    for name, t in (('initial', ini), ('final', fin), ('body', body)):
        out[name] = dict(tokens=len(t), types=len(set(t)),
                         ttr=len(set(t)) / len(t) if t else None,
                         top100_cover=sum(1 for w in t if w in top100) / len(t) if t else None)
    return out


def repeat_spectrum(rows):
    """Where repeats sit in the stream: distance to the previous occurrence, for
    words and for word bigrams, and how much of the bigram repetition is local."""
    out = {}
    last, dists, same_line, prev_line, w3 = {}, [], 0, 0, 0
    pos = 0
    for li, Ln in enumerate(rows):
        for w in Ln:
            if w in last:
                p, pl = last[w]
                dists.append(pos - p)
                if pl == li:
                    same_line += 1
                elif li - pl == 1:
                    prev_line += 1
                if li - pl <= 3:
                    w3 += 1
            last[w] = (pos, li)
            pos += 1
    out['word'] = dict(tokens=pos, repeat_share=len(dists) / pos if pos else None,
                       same_line=same_line / pos if pos else None,
                       prev_line=prev_line / pos if pos else None,
                       within_three_lines=w3 / pos if pos else None,
                       median_distance=statistics.median(dists) if dists else None)
    occ, pos = defaultdict(list), 0
    for li, Ln in enumerate(rows):
        for j in range(len(Ln) - 1):
            occ[(Ln[j], Ln[j + 1])].append((pos + j, li))
        pos += len(Ln)
    nbi = sum(len(v) for v in occ.values())
    rep, sl, al, dd = 0, 0, 0, []
    for b, v in occ.items():
        for k in range(1, len(v)):
            rep += 1
            dd.append(v[k][0] - v[k - 1][0])
            if v[k][1] == v[k - 1][1]:
                sl += 1
            elif v[k][1] - v[k - 1][1] == 1:
                al += 1
    out['bigram'] = dict(tokens=nbi, types=len(occ),
                         distinct_share=len(occ) / nbi if nbi else None,
                         repeat_share=rep / nbi if nbi else None,
                         same_line=sl / nbi if nbi else None,
                         adjacent_line=al / nbi if nbi else None,
                         median_distance=statistics.median(dd) if dd else None)
    return out


def page_spread(rows, pages):
    """How many pages of its section each type appears on."""
    seen = defaultdict(set)
    for Ln, p in zip(rows, pages):
        for w in Ln:
            seen[w].add(p)
    tot = len(seen)
    cnt = Counter(len(v) for v in seen.values())
    return dict(types=tot,
                one_page=cnt[1] / tot if tot else None,
                two=cnt[2] / tot if tot else None,
                three_to_five=sum(cnt[k] for k in range(3, 6)) / tot if tot else None,
                six_plus=sum(cnt[k] for k in cnt if k >= 6) / tot if tot else None)


def head_family(rows, needle='ol'):
    """Tokens and types whose form contains a given glyph string."""
    t = tokens(rows)
    hit = [w for w in t if needle in w]
    return dict(tokens=len(t), hit_tokens=len(hit), hit_share=len(hit) / len(t) if t else None,
                hit_types=len(set(hit)))


# ---------------------------------------------------------------------------
# the instrument: fitted where, applied where
# ---------------------------------------------------------------------------

def fit_and_generate(train, test_rows, test_pages, reps=2, seed=15, length=None):
    """Fit S2 on `train`, generate the test pages' budgets, count types."""
    M = X.fit_instrument(train)
    budgets = X.budgets_from(test_rows, test_pages)
    real = len(set(tokens(test_rows)))
    out = []
    for r in range(reps):
        rng = random.Random(seed + 101 * r)
        if length is None:
            g, gp = X.gen_s2(M, budgets, rng)
        else:
            g, gp = X.gen_len_controlled(M, budgets, rng, length)
        cnt = Counter(tokens(g))
        out.append(dict(types=len(cnt), tokens=sum(cnt.values())))
    return dict(real_types=real, real_tokens=sum(len(x) for x in test_rows),
                gen_types=statistics.mean(x['types'] for x in out),
                gen_sd=statistics.pstdev([x['types'] for x in out]) if len(out) > 1 else 0.0,
                reps=out)


def equal_sample(rows, n, seed=99):
    """A contiguous-run sample of `rows` at about n tokens, for a matched-size fit."""
    rng = random.Random(seed)
    idx = list(range(len(rows)))
    rng.shuffle(idx)
    out, acc = [], 0
    for i in idx:
        if acc >= n:
            break
        out.append(rows[i])
        acc += len(rows[i])
    return out


def grammar_breadth(M, rows):
    """Mean entropy, in bits, of the model's next-glyph distribution over the
    glyph positions the section actually uses.  A narrower grammar leaves less
    open per glyph, which is what limits how many distinct forms it can emit."""
    wm = M['w_all']
    chars = set()
    for o in range(wm.order + 1):
        for tab in wm.tab[o].values():
            chars.update(tab)
    chars = sorted(chars)
    tot, n = 0.0, 0
    for w in tokens(rows):
        s = '^' * wm.order + w + '$'
        for i in range(wm.order, len(s)):
            ctx = s[i - wm.order:i]
            h = 0.0
            for ch in chars:
                p = wm.prob(ctx, ch)
                if p > 0:
                    h -= p * math.log2(p)
            tot += h
            n += 1
    return tot / n if n else None


def novel_share(gen_rows, vocab_a, vocab_b):
    """How much of a generated stream is words the corpus uses, by vocabulary."""
    t = tokens(gen_rows)
    return dict(tokens=len(t),
                in_a=sum(1 for w in t if w in vocab_a) / len(t) if t else None,
                in_b=sum(1 for w in t if w in vocab_b) / len(t) if t else None,
                novel=sum(1 for w in t if w not in vocab_a and w not in vocab_b) / len(t) if t else None)
