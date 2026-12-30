#!/usr/bin/env python3
"""Wave 19 lane B: what is actually in the phrase stock.

Wave 13 carried a phrase stock of 110 repeated trigram types built from 70
words.  Wave 15 found that three frequency-based mechanisms reproduce 0 or 1 of
the 110 types.  Wave 17 found that 82 per cent of the surviving 0.49 bits of
distributional adjacency sits on pairs of those 70 words.  None of the three
lanes said what the 70 words are.

This module answers that structurally: which glyph classes, where in the line,
whether the set is closed, whether it behaves like function words, whether it is
the same set on both transcriptions, and -- the control that decides whether any
of it is a property of the text or of the extraction -- whether the same
procedure run on a real corpus of the same size returns a set with the same
internal structure.

Nothing here is a decipherment.  No number here says what a word means.

Everything is imported, not re-implemented: the corpus and the trigram machinery
from wave 13 lane B (`w13lib`), the parse and the form functions from wave 10
(`w10lib`), the relining control from wave 17 lane B (`w17blib`), and the 23
real corpora from wave 10's loader plus the Latin control from wave 5's
`corpus_disc`.  What this lane adds is the anatomy of the stock's word set, the
cross-corpus control, the closed-class tests and the position and neighbour
measurements.

    import w19blib as B
    P = B.profile(B.manu_lines(), *B.manu_blocks())
    B.control()                       # 24 real corpora, three normalisations
"""
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
LANE = os.path.abspath(os.path.join(HERE, '..'))
LAB = os.path.abspath(os.path.join(LANE, '..', '..'))          # labs/instinct
W13 = os.path.join(LAB, 'wave13', 'wordterm', 'code')
W17 = os.path.join(LAB, 'wave17', 'distributional', 'code')
W5D = os.path.join(LAB, 'wave5', 'discriminator')
W10 = os.path.join(LAB, 'wave10', 'linebreak', 'code')
for _p in (W13, W17, W5D, W10):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w13lib as B13                                                    # noqa: E402
import w10lib as L                                                      # noqa: E402
import w17blib as B17                                                   # noqa: E402
import corpus_disc as CD                                                # noqa: E402

DATA = os.path.join(LANE, 'data')
TAB = os.path.join(LANE, 'tables')
N_TOK = 23143                    # the branch's size for every corpus
MANU = ('voynich', 'it2a')
N_PAGES = 82                     # the manuscript's page count
N_QUIRES = 9                     # the manuscript's quire count
REAL = L.all_real()              # 23 corpora at 23,143 tokens


# ---------------------------------------------------------------------------
# corpora and blocks
# ---------------------------------------------------------------------------

def manu_lines(tag='voynich'):
    """Currier B prose on the canonical parse, wave 13's corpus."""
    return B13.corpus('ZL' if tag == 'voynich' else 'IT')['lines']


def manu_blocks(tag='voynich'):
    """(page, quire) labels per line: the manuscript's own pages and quires."""
    c = B13.corpus('ZL' if tag == 'voynich' else 'IT')
    return list(c['page_of']), list(c['quire_of'])


def caesar_lines(n=N_TOK):
    """The wave-4/5 Latin control, built exactly as wave 9 builds it: Caesar
    from the Latin Library html through wave 5's own loader, then cut to the
    branch's 23,143 tokens.  Same pages, same order, same cut as wave 17's
    `latin_caesar`, so a comparison across lanes is a comparison of the same
    corpus."""
    html = [os.path.join(os.path.dirname(CD.__file__), 'latin', 'gall%d.html' % i)
            for i in range(1, 9)]
    pages = CD.latin_pages(html)
    lines = [ln for p in sorted(pages) for ln in pages[p]]
    out, acc = [], 0
    for Ln in lines:
        if acc + len(Ln) <= n:
            out.append(list(Ln))
            acc += len(Ln)
        else:
            k = n - acc
            if k > 0:
                out.append(list(Ln[:k]))
            break
        if acc >= n:
            break
    return out


def real_lines(tag, reline_manu=False):
    """One real corpus at 23,143 tokens; optionally relined to the manuscript's
    own line lengths (wave 17's control for line geometry)."""
    lines = caesar_lines() if tag == 'latin_caesar' else L.load_real(tag)
    if reline_manu:
        lines = B17.reline([w for Ln in lines for w in Ln],
                           [len(Ln) for Ln in manu_lines()])
    return lines


def arith_blocks(lines, nblocks):
    """Contiguous blocks of about equal token count, one label per line.

    The manuscript's own quires run from 46 to 1,084 tokens, so a real corpus
    cannot be cut into blocks of the same unequal sizes.  Equal-token blocks are
    the only construction that is the same on every corpus, and the manuscript
    is measured on both its own quires and these."""
    tot = sum(len(x) for x in lines)
    out, acc = [], 0
    for Ln in lines:
        out.append(min(nblocks - 1, acc * nblocks // max(1, tot)))
        acc += len(Ln)
    return out


def corpora(reline_manu=False):
    """Every corpus the control uses: the manuscript on both transcriptions and
    the 24 real corpora, all at 23,143 tokens."""
    out = {'voynich': manu_lines('voynich'), 'it2a': manu_lines('it2a')}
    for t in REAL:
        try:
            out[t] = real_lines(t, reline_manu)
        except Exception as e:                              # pragma: no cover
            sys.stderr.write('skip %s: %s\n' % (t, e))
    out['latin_caesar'] = real_lines('latin_caesar', reline_manu)
    return out


# ---------------------------------------------------------------------------
# the stock, and the three normalisations of it
# ---------------------------------------------------------------------------

def stock_of(lines):
    """The wave-13 procedure, unchanged: trigram slots inside lines, the types
    that occur at least twice."""
    cnt = B13.tri_counts(lines)
    rep = B13.rep_types(cnt)
    slots = B13.tri_slots(lines)
    freq = Counter(w for Ln in lines for w in Ln)
    rank = {w: i + 1 for i, (w, _) in enumerate(freq.most_common())}
    words = Counter(w for t in rep for w in t)         # one count per type
    return dict(cnt=cnt, rep=rep, slots=slots, freq=freq, rank=rank, words=words)


def size_matched(P, k=110):
    """The k most repeated trigram types.  The manuscript's stock is 110 types;
    this is what a real corpus's stock looks like when it is cut to the same
    number of types."""
    order = [t for t, c in P['cnt'].most_common(k) if c >= 2]
    return set(order)


def occurrence_matched(P, target=240):
    """The most repeated trigram types, taken until their occurrences reach the
    manuscript's 240.  Same number of occurrences, fewer or more types."""
    out, acc = set(), 0
    for t, c in P['cnt'].most_common():
        if c < 2 or acc >= target:
            break
        out.add(t)
        acc += c
    return out


# ---------------------------------------------------------------------------
# the anatomy of the word set
# ---------------------------------------------------------------------------

def head_profile(words, freq, rank):
    """How much of the stock is the head of the frequency table, and how much
    of the corpus's token mass the stock covers.

    `head_overlap` is the share of the stock's words that sit in the corpus's
    top-K words, K = the number of stock words.  It is the measure that is
    comparable across vocabularies of different size, because it asks the same
    question of every corpus: are these words the top of the table, or are they
    drawn from all of it?
    """
    W = list(words)
    K = len(W)
    topK = set(list(rank)[:K])
    N = sum(freq.values())
    mass = sum(freq[w] for w in W)
    head_mass = sum(freq[w] for w in topK)
    ranks = sorted(rank[w] for w in W)
    return dict(words=K,
                median_rank=statistics.median(ranks) if ranks else None,
                mean_rank=statistics.mean(ranks) if ranks else None,
                max_rank=max(ranks) if ranks else None,
                top10_types=sum(1 for w in W if rank[w] <= 10) / K if K else None,
                top70_types=sum(1 for w in W if rank[w] <= 70) / K if K else None,
                head_overlap=len(set(W) & topK) / K if K else None,
                mass_share=mass / N if N else None,
                head_mass_share=head_mass / N if N else None,
                mass_ratio=(mass / head_mass) if head_mass else None)


def slot_rank_share(rep, cnt, rank):
    """The occurrence-weighted version of the same question: of the 330
    component slots in the 110 types, how many are top-10 words."""
    slots = [w for t in rep for w in t]
    return dict(slots=len(slots),
                top10_slots=sum(1 for w in slots if rank[w] <= 10) / len(slots),
                median_slot_rank=statistics.median(rank[w] for w in slots))


ENDINGS = ['eedy', 'edy', 'aiin', 'ain', 'ey', 'dy', 'ol', 'or', 'ar', 'al',
           'am', 'an', 'y', 'n', 'r', 'l', 's', 'm', 'o']


def stem_of(w):
    """The stem a word carries once the longest ending in this lane's stated
    inventory is stripped.  The inventory is the branch's own endings (the nine
    of the stem-and-ending system plus the line-final six), longest match first,
    on the EVA string so that `ch` and `sh` stay whole."""
    for e in ENDINGS:
        if w.endswith(e) and len(w) > len(e):
            return w[:-len(e)]
    return w


def glyph_classes(words, freq):
    """EVA glyph classes of the stock's words: onset class (wave 10's), initial
    and final glyph, glyph length, and the stem family left when the branch's
    nine endings are stripped.  Weights are types and tokens."""
    out = {}
    for mode in ('types', 'tokens'):
        ini, fin, on = Counter(), Counter(), Counter()
        lens, tot = 0.0, 0.0
        for w in words:
            k = 1.0 if mode == 'types' else float(freq[w])
            d = L.digraph(w)
            ini[d[0]] += k
            fin[d[-1]] += k
            on[L.onset(w)] += k
            lens += len(d) * k
            tot += k
        out[mode] = dict(
            initial={g: round(v / tot, 4) for g, v in ini.most_common()},
            final={g: round(v / tot, 4) for g, v in fin.most_common()},
            onset={g: round(v / tot, 4) for g, v in on.most_common()},
            mean_len=lens / tot)
    fam = Counter()
    for w in words:
        fam[stem_of(w)] += freq[w]
    out['families'] = len(fam)
    out['family_types'] = Counter(stem_of(w) for w in words).most_common(12)
    out['family_tokens'] = fam.most_common(12)
    return out


def letter_profile(words, freq):
    """The language-neutral version of the glyph profile: word length in
    characters, and the entropy of the first and last character, each divided
    by the same entropy over the whole corpus at token weight.  A stock that
    lived on one glyph class would read low on this; a stock that is just the
    vocabulary at frequency would read near 1."""
    def ent(c, tot):
        return -sum((v / tot) * math.log2(v / tot) for v in c.values() if v)
    tok = Counter()
    for w, n in freq.items():
        tok[w] += n
    allf, alll, alllen = Counter(), Counter(), 0.0
    N = 0.0
    for w, n in freq.items():
        allf[w[0]] += n
        alll[w[-1]] += n
        alllen += len(w) * n
        N += n
    sf, sl, slen, S = Counter(), Counter(), 0.0, 0.0
    for w in words:
        n = float(freq[w])
        sf[w[0]] += n
        sl[w[-1]] += n
        slen += len(w) * n
        S += n
    return dict(first_H=ent(sf, S), first_H_corpus=ent(allf, N),
                first_ratio=ent(sf, S) / ent(allf, N) if ent(allf, N) else None,
                last_H=ent(sl, S), last_H_corpus=ent(alll, N),
                last_ratio=ent(sl, S) / ent(alll, N) if ent(alll, N) else None,
                mean_len=slen / S, mean_len_corpus=alllen / N)


# ---------------------------------------------------------------------------
# where the stock sits in the line
# ---------------------------------------------------------------------------

def position_profile(words, freq, lines):
    """The positional profile of a word set: the share of its tokens that are
    line-initial, interior and line-final, against the same three shares for
    the whole corpus."""
    pos = Counter()
    for Ln in lines:
        for i, w in enumerate(Ln):
            if i == 0:
                pos[(w, 'ini')] += 1
            if i == len(Ln) - 1:
                pos[(w, 'fin')] += 1
            if 0 < i < len(Ln) - 1:
                pos[(w, 'int')] += 1

    def prof(W):
        ini = sum(pos[(w, 'ini')] for w in W)
        fin = sum(pos[(w, 'fin')] for w in W)
        intr = sum(pos[(w, 'int')] for w in W)
        n = ini + fin + intr
        return dict(tokens=n, ini=ini / n, fin=fin / n, int=intr / n) if n else None
    return dict(stock=prof(set(words)), corpus=prof(set(freq)))


def trigram_placement(rep, lines):
    """Where in the line the stock's occurrences sit: the slot's distance from
    the start and from the end of its line, against every trigram slot."""
    start, end, allstart, allend = Counter(), Counter(), Counter(), Counter()
    for Ln in lines:
        n = len(Ln)
        for i in range(n - 2):
            s, e = i, n - 3 - i
            allstart[min(s, 5)] += 1
            allend[min(e, 5)] += 1
            if tuple(Ln[i:i + 3]) in rep:
                start[min(s, 5)] += 1
                end[min(e, 5)] += 1
    ns, na = sum(start.values()), sum(allstart.values())
    return dict(slots=ns, all_slots=na,
                from_start={k: start[k] / ns for k in sorted(start)} if ns else {},
                from_start_all={k: allstart[k] / na for k in sorted(allstart)},
                from_end={k: end[k] / ns for k in sorted(end)} if ns else {},
                from_end_all={k: allend[k] / na for k in sorted(allend)})


def trigram_shape(rep, cnt):
    """The internal shape of the 110 types: self-repeats, and how many distinct
    words they use at each position."""
    self_rep = sum(1 for t in rep if t[0] == t[1] or t[1] == t[2] or t[0] == t[2])
    w1 = len({t[0] for t in rep})
    w2 = len({t[1] for t in rep})
    w3 = len({t[2] for t in rep})
    return dict(types=len(rep), self_repeat=self_rep,
                distinct_w1=w1, distinct_w2=w2, distinct_w3=w3,
                mean_count=statistics.mean(cnt[t] for t in rep) if rep else None,
                max_count=max((cnt[t] for t in rep), default=None))


# ---------------------------------------------------------------------------
# neighbour diversity: does the stock behave like function words?
# ---------------------------------------------------------------------------

def neighbour_entropy(lines, freq):
    """For every word used at least 5 times: the entropy in bits of its right
    neighbours, and the number of distinct right neighbours divided by its
    count.  A function word has many interchangeable neighbours; a content word
    has few.  The comparison is always within one corpus, against words of the
    same frequency band, so nothing here depends on a language model."""
    right = defaultdict(Counter)
    for Ln in lines:
        for i in range(len(Ln) - 1):
            right[Ln[i]][Ln[i + 1]] += 1
    out = {}
    for w, c in freq.items():
        if c < 5:
            continue
        d = right.get(w)
        if not d:
            continue
        tot = sum(d.values())
        H = -sum((v / tot) * math.log2(v / tot) for v in d.values() if v)
        out[w] = dict(count=c, H=H, distinct=len(d), ratio=len(d) / c)
    return out


def band_of(c):
    for lo, hi, name in ((5, 9, '5-9'), (10, 20, '10-20'), (21, 50, '21-50'),
                         (51, 10 ** 9, '51+')):
        if lo <= c <= hi:
            return name
    return None


def _ols(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx if sxx else 0.0
    return my - b * mx, b


def neighbour_bands(lines, freq, words):
    """The stock's neighbour entropy against its frequency band's own
    distribution, and against the regression of entropy on log count over the
    whole vocabulary.  The regression is the one that removes frequency: a
    frequent word has more neighbours whatever else is true of it, so the
    residual is what is left after frequency is taken out."""
    ne = neighbour_entropy(lines, freq)
    xs = [math.log(d['count']) for d in ne.values()]
    ys = [d['H'] for d in ne.values()]
    a, slope = _ols(xs, ys)
    for d in ne.values():
        d['resid'] = d['H'] - (a + slope * math.log(d['count']))
    bands = defaultdict(list)
    for w, d in ne.items():
        bands[band_of(d['count'])].append(d['H'])
    med = {b: statistics.median(v) for b, v in bands.items() if v}
    rows = []
    for w in words:
        d = ne.get(w)
        if not d:
            continue
        b = band_of(d['count'])
        rows.append(dict(w=w, count=d['count'], H=d['H'], band=b,
                         band_median=med.get(b), delta=d['H'] - (med.get(b) or 0)))
    allH = sorted(d['H'] for d in ne.values())
    for r in rows:
        r['pctile'] = sum(1 for h in allH if h <= r['H']) / len(allH)
        r['resid'] = ne[r['w']]['resid']
    resid_all = [d['resid'] for d in ne.values()]
    return dict(bands={b: dict(n=len(v), median=statistics.median(v))
                       for b, v in bands.items()},
                stock_n=len(rows),
                stock_H_median=statistics.median(r['H'] for r in rows) if rows else None,
                stock_delta_median=statistics.median(r['delta'] for r in rows) if rows else None,
                stock_pctile_median=statistics.median(r['pctile'] for r in rows) if rows else None,
                stock_resid_median=statistics.median(r['resid'] for r in rows) if rows else None,
                corpus_resid_sd=statistics.pstdev(resid_all) if resid_all else None,
                slope=slope, rows=rows)


# ---------------------------------------------------------------------------
# second-order association beyond the bigram chain
# ---------------------------------------------------------------------------

def second_order(lines, reps=20, seed=5, subset=None):
    """I(w1; w3 | w2) in bits per trigram, with a null that keeps every bigram.

    The statistic is the association between a trigram's outer words once the
    middle word is known.  A first-order word chain has none by construction;
    any text with phrases has some.  The plug-in estimate is biased upward by
    sparsity, so the null is computed the way wave 17 insisted: the same
    estimator on the same slots with the first and third words permuted inside
    each middle word's own group, which keeps P(w1|w2) and P(w3|w2) exactly and
    destroys the outer-word association.  The excess over that null is the
    number to compare across corpora.
    """
    slots = [(Ln[i], Ln[i + 1], Ln[i + 2])
             for Ln in lines for i in range(len(Ln) - 2)]
    if subset is not None:
        slots = [t for t in slots if t in subset]
    N = len(slots)
    if N < 10:
        return dict(n=N, obs=None, null=None, excess=None)

    def I(sl):
        c3 = Counter(sl)
        c12 = Counter((a, b) for a, b, _ in sl)
        c23 = Counter((b, c) for _, b, c in sl)
        c2 = Counter(b for _, b, _ in sl)
        tot = 0.0
        for (a, b, c), n in c3.items():
            tot += (n / N) * math.log2(n * c2[b] / (c12[(a, b)] * c23[(b, c)]))
        return tot

    obs = I(slots)
    by_w2 = defaultdict(list)
    for i, (a, b, c) in enumerate(slots):
        by_w2[b].append(i)
    rng = random.Random(seed)
    nulls = []
    for _ in range(reps):
        sh = list(slots)
        for b, idx in by_w2.items():
            if len(idx) < 2:
                continue
            A = [slots[i][0] for i in idx]
            C = [slots[i][2] for i in idx]
            rng.shuffle(A)
            rng.shuffle(C)
            for i, a, c in zip(idx, A, C):
                sh[i] = (a, b, c)
        nulls.append(I(sh))
    mu = statistics.mean(nulls)
    return dict(n=N, obs=obs, null=mu, excess=obs - mu,
                sd=statistics.pstdev(nulls))


# ---------------------------------------------------------------------------
# is the set closed?
# ---------------------------------------------------------------------------

def saturation(lines, rep, parts=10):
    """How the stock's word set fills up as the text is read: the number of
    distinct stock words seen by each tenth, and the number of the corpus's
    types seen.  A closed class saturates early and stays; an open one keeps
    arriving."""
    words = {w for t in rep for w in t}
    seen, seenall = set(), set()
    rows = []
    n = sum(len(Ln) for Ln in lines)
    step = max(1, n // parts)
    k = 0
    acc = 0
    for Ln in lines:
        for i in range(len(Ln) - 2):
            t = tuple(Ln[i:i + 3])
            if t in rep:
                for w in t:
                    seen.add(w)
        for w in Ln:
            seenall.add(w)
        acc += len(Ln)
        if acc >= step * (k + 1) and k < parts - 1:
            k += 1
            rows.append(dict(decile=k, tokens=acc, stock_words=len(seen),
                             types=len(seenall)))
    if not rows or rows[-1]['decile'] != parts:
        rows.append(dict(decile=parts, tokens=acc, stock_words=len(seen),
                         types=len(seenall)))
    return dict(total_words=len(words), total_types=len(set(w for Ln in lines for w in Ln)),
                rows=rows,
                stock_at_half=rows[len(rows) // 2 - 1]['stock_words'],
                types_at_half=rows[len(rows) // 2 - 1]['types'])


def half_split_words(lines, rep):
    """How many of the stock's words appear in both halves of the text, and how
    many of its types.  Compared with the same measure for the corpus's whole
    vocabulary and for its top-70 words."""
    n = sum(len(Ln) for Ln in lines)
    half = n // 2
    A, B = set(), set()
    acc = 0
    for Ln in lines:
        for w in Ln:
            (A if acc < half else B).add(w)
        acc += len(Ln)
    freq = Counter(w for Ln in lines for w in Ln)
    top70 = {w for w, _ in freq.most_common(70)}
    words = {w for t in rep for w in t}
    A3, B3 = set(), set()
    acc = 0
    for Ln in lines:
        for i in range(len(Ln) - 2):
            t = tuple(Ln[i:i + 3])
            if t in rep:
                (A3 if acc < half else B3).add(t)
        acc += len(Ln)
    return dict(stock_words=len(words),
                stock_both=len(words & A & B),
                stock_both_share=len(words & A & B) / len(words) if words else None,
                top70_both_share=len(top70 & A & B) / len(top70) if top70 else None,
                vocab_both_share=len(A & B) / len(A | B),
                rep_types=len(rep), rep_both=len(A3 & B3),
                rep_both_share=len(A3 & B3) / len(rep) if rep else None)


# ---------------------------------------------------------------------------
# the whole profile of one corpus
# ---------------------------------------------------------------------------

def profile(lines, page_blocks, quire_blocks, reps=60, seed=71, stock=None,
            do_locality=True, keep_rows=False):
    """Every measurement this lane makes on one corpus and one stock.

    `stock` is the set of repeated types to profile; None means the corpus's own
    stock (the wave-13 procedure)."""
    lines = [Ln for Ln in lines if Ln]
    P = stock_of(lines)
    rep = P['rep'] if stock is None else set(stock)
    freq, rank = P['freq'], P['rank']
    words = Counter(w for t in rep for w in t)
    W = list(words)
    out = dict(n=sum(freq.values()), lines=len(lines),
               mean_line=sum(freq.values()) / max(1, len(lines)),
               types=len(freq), rep=len(rep),
               occ=sum(P['cnt'][t] for t in rep),
               excess=sum(P['cnt'][t] for t in rep) - len(rep),
               words=len(W))
    out['head'] = head_profile(W, freq, rank)
    out['slot_rank'] = slot_rank_share(rep, P['cnt'], rank)
    ch = B13.chain_expectation(lines, rep)
    exp = sum(ch.values())
    out['chain_exp'] = exp
    out['chain_ratio'] = (out['occ'] / exp) if exp else None
    out['chain_exp_types'] = sum(1 for t, e in ch.items() if e >= 2)
    st = B13.stock_structure(lines) if stock is None else _structure(lines, rep, P['cnt'])
    out['structure'] = dict(modal=st['modal'], n=st['n'],
                            share_mean=st['share_mean'],
                            share_median=st['share_median'],
                            share_ge_half=st['share_ge_half'],
                            pair_count_ge5=st['pair_count_ge5'])
    out['shape'] = trigram_shape(rep, P['cnt'])
    if stock is None:
        out['second_order'] = second_order(lines, reps=10)
        out['second_order_stock'] = second_order(lines, reps=10, subset=rep)
    else:
        out['second_order'] = None
        out['second_order_stock'] = None
    out['position'] = position_profile(W, freq, lines)
    out['letters'] = letter_profile(W, freq)
    out['neighbours'] = neighbour_bands(lines, freq, W)
    if not keep_rows:
        out['neighbours'].pop('rows', None)
    if do_locality:
        slots = B13.tri_slots(lines)
        sl_p = [page_blocks[li] for li, Ln in enumerate(lines)
                for _ in range(max(0, len(Ln) - 2))]
        sl_q = [quire_blocks[li] for li, Ln in enumerate(lines)
                for _ in range(max(0, len(Ln) - 2))]
        lp = B13.locality(slots, rep, sl_p)
        lq = B13.locality(slots, rep, sl_q)
        lpn = B13.locality_null(slots, sl_p, reps=reps, seed=seed)
        lqn = B13.locality_null(slots, sl_q, reps=reps, seed=seed + 1)
        out['locality'] = dict(
            page=lp['share'], page_null=lpn['share'],
            page_ratio=(lp['share'] / lpn['share']) if lpn['share'] else None,
            quire=lq['share'], quire_null=lqn['share'],
            quire_ratio=(lq['share'] / lqn['share']) if lqn['share'] else None,
            pairs=lp['pairs'], median_gap=lp['median_gap'])
    return out


def _structure(lines, rep, cnt):
    """B13.stock_structure for an arbitrary type set (B13 hardwires the corpus's
    own repeated set)."""
    succ = defaultdict(Counter)
    for Ln in lines:
        for i in range(len(Ln) - 2):
            succ[(Ln[i], Ln[i + 1])][Ln[i + 2]] += 1
    rows = []
    for t in rep:
        d = succ[t[:2]]
        n = sum(d.values())
        rows.append(dict(type=list(t), count=cnt[t], pair_count=n,
                         share=d[t[2]] / n if n else 0.0,
                         modal=(d.most_common(1)[0][0] == t[2]) if d else False))
    return dict(n=len(rows), modal=sum(1 for r in rows if r['modal']),
                share_mean=statistics.mean(r['share'] for r in rows) if rows else None,
                share_median=statistics.median(r['share'] for r in rows) if rows else None,
                share_ge_half=sum(1 for r in rows if r['share'] >= 0.5),
                pair_count_ge5=sum(1 for r in rows if r['pair_count'] >= 5),
                rows=rows)


# ---------------------------------------------------------------------------
# the frequency-only control: an i.i.d. corpus from the manuscript's own unigram
# ---------------------------------------------------------------------------

def iid_lines(lines, seed):
    """Tokens drawn i.i.d. from the corpus's own unigram, keeping its line
    lengths.  Nothing but the unigram and the line geometry survives."""
    rng = random.Random(seed)
    freq = Counter(w for Ln in lines for w in Ln)
    keys = list(freq)
    wts = [freq[k] for k in keys]
    return [rng.choices(keys, weights=wts, k=len(Ln)) for Ln in lines]


# ---------------------------------------------------------------------------
# small helpers for the tables
# ---------------------------------------------------------------------------

def flat(rows, keys):
    return [{k: r.get(k) for k in keys} for r in rows]
