#!/usr/bin/env python3
"""Wave 13 lane B: the word-to-word term inside the line.

Wave 12 showed that in-line boundary MI 0.011 against 0.261, the `-y` to `qo-`
sandhi gap -0.002 against 0.401 and repeated trigrams 26 against 110 are one
failure with three faces, and that an 8x8 onset table conditioned on the
previous word's final glyph closes 70 per cent of the MI and 88 per cent of the
sandhi but leaves the trigrams at 44.  Wave 5 showed the repeated material is a
stock of short formulae built from the top of the frequency table, recurring
across pages, and that injecting them as a fixed multiset reproduces them but is
a copy of the answer rather than a mechanism.

This library builds the mechanism that produces the stock rather than copying
it, and the measurements that separate the candidates.

Three candidate mechanisms, each a process with a stated parameter count:

  M1  a writer returning to a formula he has already used when the context
      recurs, with a recency-limited memory (p_return, memory lifetime tau);
  M2  a lexicalised collocation table that grows as the text is written, with
      no decay (p_return only): a Polya urn over word sequences;
  M3  a closed lexical stock -- the formulae as a list (R7 in wave 5 terms),
      which is a copy of the answer and is carried here as the reference arm.

The test that separates them is the growth curve of the phrase stock through
the text, together with its locality: a writer who accumulates formulae shows
the stock growing with position, a fixed table shows it flat and shared across
the whole text, a recency-limited memory shows it local and drifting.

Everything below the phrase term is imported, not re-implemented: the parse,
the Currier B corpus, the class cut, the width statistics and the MI come from
wave 10's w10lib; the `-m` law and the fast MI from wave 11's w11lib; the
character word model, the width hazard, the joint generators and the whole
measurement battery from wave 12's w12lib; the 13 corpus-level features and the
split-half band from wave 5's corpus_disc.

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
W12 = os.path.join(LAB, 'wave12', 'joint', 'code')
W10 = os.path.join(LAB, 'wave10', 'linebreak', 'code')
W11 = os.path.join(LAB, 'wave11', 'lookahead', 'code')
W5D = os.path.join(LAB, 'wave5', 'discriminator')
for _p in (W12, W10, W11, W5D):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w12lib as W12                                                  # noqa: E402
import w10lib as L                                                    # noqa: E402
import w11lib as W11L                                                 # noqa: E402
import corpus_disc as CD                                              # noqa: E402


# ---------------------------------------------------------------------------
# the corpus, with the page-level labels the locality tests need
# ---------------------------------------------------------------------------

def corpus(which='ZL'):
    """Wave 10's Currier B corpus plus quire and section labels per line."""
    c = L.corpus(which)
    pages, order = L.parse_marks(L.ZL if which == 'ZL' else L.IT)
    quire = {k: pages[k]['quire'] for k in pages}
    c['quire_of'] = [quire.get(p) for p in c['page_of']]
    return c


def tri_slots(lines):
    """Trigram occurrences in reading order, within lines only (the branch's
    convention: a trigram never crosses a line break)."""
    return [tuple(Ln[i:i + 3]) for Ln in lines for i in range(len(Ln) - 2)]


def slot_labels(lines, labels_per_line):
    """A per-line label (page, quire, section) expanded to one label per trigram
    slot, which is the unit every locality statistic counts."""
    return [labels_per_line[li] for li, Ln in enumerate(lines)
            for _ in range(max(0, len(Ln) - 2))]


def tri_counts(lines):
    return Counter(tri_slots(lines))


def rep_types(cnt):
    return {k for k, v in cnt.items() if v >= 2}


# ---------------------------------------------------------------------------
# the stock: anatomy
# ---------------------------------------------------------------------------

def stock_anatomy(lines):
    """What the repeated trigrams are made of."""
    slots = tri_slots(lines)
    cnt = Counter(slots)
    rep = rep_types(cnt)
    freq = Counter(w for Ln in lines for w in Ln)
    rank = {w: i + 1 for i, (w, _) in enumerate(freq.most_common())}
    comps = [w for t in rep for w in t]
    top10 = set(list(rank)[:10])
    top70 = set(list(rank)[:70])
    return dict(slots=len(slots), distinct=len(cnt), rep=len(rep),
                occurrences=sum(cnt[t] for t in rep),
                excess=sum(cnt[t] for t in rep) - len(rep),
                words_in_stock=len(set(comps)),
                mean_component_rank=statistics.mean(rank[w] for w in comps),
                median_component_rank=statistics.median(rank[w] for w in comps),
                top10_share=sum(1 for w in comps if w in top10) / len(comps),
                top70_share=sum(1 for w in comps if w in top70) / len(comps),
                types=len(freq), tokens=len(slots) + 2 * len(lines))


def chain_expectation(lines, types=None):
    """Each trigram's expected count under the corpus's own first-order word
    chain.  The bigram table is the corpus's; only the second-order term is
    dropped.  This is the measurement of how much of the phrase stock is not a
    bigram effect."""
    freq = Counter(w for Ln in lines for w in Ln)
    N = sum(freq.values())
    bi = defaultdict(Counter)
    for Ln in lines:
        for i in range(len(Ln) - 1):
            bi[Ln[i]][Ln[i + 1]] += 1
    n_slots = sum(max(0, len(Ln) - 2) for Ln in lines)
    out = {}
    for t in (types if types is not None else rep_types(tri_counts(lines))):
        w1, w2, w3 = t
        p1 = freq[w1] / N
        p21 = bi[w1][w2] / freq[w1] if freq[w1] else 0.0
        p32 = bi[w2][w3] / freq[w2] if freq[w2] else 0.0
        out[t] = n_slots * p1 * p21 * p32
    return out


# ---------------------------------------------------------------------------
# the growth curve and the locality of the stock
# ---------------------------------------------------------------------------

def growth_curve(slots, rep, parts=5):
    """Repeat rate and new-repeated-type arrivals per `parts` of the text."""
    n = len(slots)
    seen = set()
    rows = []
    for d in range(parts):
        lo, hi = d * n // parts, (d + 1) * n // parts
        r = new = 0
        for t in slots[lo:hi]:
            if t in seen:
                r += 1
            else:
                seen.add(t)
                if t in rep:
                    new += 1
        rows.append(dict(lo=lo, hi=hi, n=hi - lo, repeat=r,
                         rate=r / (hi - lo) if hi > lo else None, new=new))
    return rows


def growth_null(slots, rep, parts=5, reps=200, seed=17, groups=None):
    """The exchangeable null for the growth curve: the same multiset of trigram
    tokens in the same slots, with the type identities shuffled.  With `groups`
    the shuffle happens inside each group (page or quire), so a corpus whose
    sections differ in their stocks is not credited for that."""
    rng = random.Random(seed)
    out = []
    for _ in range(reps):
        if groups is None:
            sh = list(slots)
            rng.shuffle(sh)
        else:
            sh = list(slots)
            idx = defaultdict(list)
            for i, g in enumerate(groups):
                idx[g].append(i)
            for g, ii in idx.items():
                vals = [sh[i] for i in ii]
                rng.shuffle(vals)
                for i, v in zip(ii, vals):
                    sh[i] = v
        # recompute which types are repeated in this draw
        c = Counter(sh)
        rp = rep_types(c)
        out.append(growth_curve(sh, rp, parts))
    return out


def locality(slots, rep, blocks):
    """How much of the excess is inside one block (page or quire), against the
    exchangeable null.  Returns the within-block share of successive pairs and
    the median gap in slots."""
    pos = defaultdict(list)
    for i, t in enumerate(slots):
        if t in rep:
            pos[t].append(i)
    within = tot = 0
    for t, ps in pos.items():
        for a, b in zip(ps, ps[1:]):
            tot += 1
            if blocks[a] == blocks[b]:
                within += 1
    gaps = [b - a for ps in pos.values() for a, b in zip(ps, ps[1:])]
    return dict(within=within, pairs=tot, share=within / tot if tot else None,
                mean_gap=statistics.mean(gaps) if gaps else None,
                median_gap=statistics.median(gaps) if gaps else None)


def locality_null(slots, blocks, reps=200, seed=23):
    rng = random.Random(seed)
    out = []
    for _ in range(reps):
        sh = list(slots)
        rng.shuffle(sh)
        c = Counter(sh)
        rp = rep_types(c)
        out.append(locality(sh, rp, blocks))
    return dict(share=statistics.mean(r['share'] for r in out),
                share_sd=statistics.pstdev(r['share'] for r in out),
                pairs=statistics.mean(r['pairs'] for r in out))


def split_share(lines, pages_sel_a, pages_sel_b, rep=None):
    """Of the trigram types repeated inside half B, how many occur at all in
    half A, against the baseline for any B type."""
    def tri(sel):
        out = Counter()
        for li in sel:
            Ln = lines[li]
            for i in range(len(Ln) - 2):
                out[tuple(Ln[i:i + 3])] += 1
        return out
    A, B = tri(pages_sel_a), tri(pages_sel_b)
    repB = rep_types(B)
    hit = sum(1 for t in repB if A.get(t, 0) >= 1)
    base = sum(1 for t in B if A.get(t, 0) >= 1) / len(B)
    return dict(repA=len(rep_types(A)), repB=len(repB),
                overlap=len(rep_types(A) & rep_types(B)),
                hit=hit, of=len(repB), share=hit / len(repB) if repB else None,
                baseline=base)


# ---------------------------------------------------------------------------
# the generators
#
# Every generator keeps wave 12's joint structure: one state machine emits the
# word and the break in the same step, the line closes with the hazard's
# probability, and the closing word comes from the closing vocabulary.  What
# this lane adds is a word-to-word term inside the line.
# ---------------------------------------------------------------------------

def tables(c):
    """The corpus's own position vocabularies as empirical tables.  This is the
    word table R1 that wave 4 and wave 5 spend; it is a description of the
    vocabulary, not a mechanism, and the phrase term on top is what this lane
    tests."""
    out = {}
    for role in ('ini', 'int', 'fin'):
        cnt = W12.word_stream(c['lines'], role)
        keys = list(cnt)
        p = np.array([cnt[k] for k in keys], float)
        out[role] = (keys, np.cumsum(p / p.sum()), p.sum())
    return out


def sample(tab, rng):
    keys, cdf, tot = tab
    return keys[int(np.searchsorted(cdf, rng.random() * cdf[-1]))]


def gen_base(c, hz, rng, tab, memory=None):
    """The base machine: position tables plus the width hazard, with an optional
    word-to-word memory.

    `memory` is a dict with keys
        p_ret   probability of a return when the context is in memory
        order   how many previous words form the context (1 or 2)
        tau     memory lifetime in tokens; None means no decay (a Polya urn)
        cap     how many successors are kept per context
        where   which positions may return: 'int' (interior only) or 'all'
        reset   None, 'page' or 'quire': clear the memory at the boundary
        rows    set of positions that get a return
    """
    lines, page_of = [], []
    mem = defaultdict(list)
    pos = 0
    last_page = None
    qpage = {p: q for p, q in zip(c['page_of'], c['quire_of'])}
    for page, ntoks in W12.page_budgets(c):
        if memory is not None:
            if memory.get('reset') == 'page' and page != last_page:
                mem.clear()
            elif memory.get('reset') == 'quire' and last_page is not None \
                    and qpage.get(page) != qpage.get(last_page):
                mem.clear()
        last_page = page
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            close = rng.random() < hz(k)
            role = 'fin' if close else ('ini' if k == 1 else 'int')
            w = None
            if memory is not None and role == 'int' and memory['p_ret'] > 0:
                order = memory['order']
                if len(cur) >= order:
                    ctx = tuple(cur[-order:])
                    ent = mem.get(ctx)
                    if ent and rng.random() < memory['p_ret']:
                        w = memory_pick2(ent, pos, memory, rng)
            if w is None:
                w = sample(tab[role], rng)
            if memory is not None and len(cur) >= memory['order']:
                ctx = tuple(cur[-memory['order']:])
                ent = mem[ctx]
                ent.append((w, pos))
                if len(ent) > memory['cap']:
                    del ent[0]
            cur.append(w)
            pos += 1
            made += 1
            if close:
                lines.append(cur)
                page_of.append(page)
                cur = []
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


def memory_pick(ent, now, tau, rng):
    if tau is None:
        return ent[rng.randrange(len(ent))][0]
    ws = [math.exp(-(now - p) / tau) for _, p in ent]
    tot = sum(ws)
    if tot <= 0:
        return ent[-1][0]
    u = rng.random() * tot
    acc = 0.0
    for (w, _), x in zip(ent, ws):
        acc += x
        if u <= acc:
            return w
    return ent[-1][0]


def gen_stock(c, hz, rng, tab, stock, p_stock=1.0, regional=False):
    """M3: the closed stock.  A fixed multiset of trigram occurrences, spent at
    a uniform rate over the text's interior positions.  This is wave 5's R7
    arm, carried as the reference: it copies the answer.

    With `regional`, each stock occurrence is assigned to a quire before the
    text is written, in proportion to the quire's length, and only spent when
    the generator is inside that quire.  Same content, same number of
    occurrences; only the placement differs."""
    n_int = sum(max(0, len(Ln) - 1) for Ln in c['lines'])
    rate = len(stock) / max(1, n_int) * p_stock
    by_q = defaultdict(list)
    if regional:
        qlen = Counter(c['quire_of'])
        qs = list(qlen)
        wts = np.array([qlen[q] for q in qs], float)
        wts /= wts.sum()
        for t in stock:
            by_q[qs[int(np.searchsorted(np.cumsum(wts), rng.random()))]].append(t)
        for q in by_q:
            rng.shuffle(by_q[q])
    else:
        by_q[None] = list(stock)
        rng.shuffle(by_q[None])
    idx = defaultdict(int)
    qpage = {p: q for p, q in zip(c['page_of'], c['quire_of'])}
    lines, page_of = [], []
    for page, ntoks in W12.page_budgets(c):
        q = qpage.get(page) if regional else None
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            close = rng.random() < hz(k)
            role = 'fin' if close else ('ini' if k == 1 else 'int')
            if (role == 'int' and len(cur) >= 2
                    and idx[q] < len(by_q.get(q, ())) and rng.random() < rate):
                cur.extend(by_q[q][idx[q]])
                idx[q] += 1
                made += 3
                continue
            cur.append(sample(tab[role], rng))
            made += 1
            if close:
                lines.append(cur)
                page_of.append(page)
                cur = []
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


# ---------------------------------------------------------------------------
# the character-model track: wave 12's joint model plus the same phrase term
# ---------------------------------------------------------------------------

def char_models(c):
    """Wave 12's three position-conditioned character models and the onset
    table, at wave 12's own held-out weights."""
    lam = [0.0, 0.2, 0.2, 0.4, 0.2]
    out = {}
    for role in ('ini', 'int', 'fin'):
        m = W12.WordModel(4, lam).train(W12.word_stream(c['lines'], role))
        out[role] = m
    return out


def gen_char(c, hz, rng, wms, sandhi=None, memory=None):
    """The joint state machine with generated words, plus an optional onset
    table and an optional phrase memory over the generated word strings."""
    lines, page_of = [], []
    mem = defaultdict(list)
    pos = 0
    for page, ntoks in W12.page_budgets(c):
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            close = rng.random() < hz(k)
            role = 'fin' if close else ('ini' if k == 1 else 'int')
            prefix = ''
            prev = cur[-1] if cur else None
            if sandhi is not None and prev is not None:
                prefix = W12.sandhi_choice(sandhi, L.lastg(prev), rng)
            w = None
            if memory is not None and role == 'int' and memory['p_ret'] > 0:
                order = memory['order']
                if len(cur) >= order:
                    ctx = tuple(cur[-order:])
                    ent = mem.get(ctx)
                    if ent and rng.random() < memory['p_ret']:
                        w = memory_pick2(ent, pos, memory, rng)
            if w is None:
                w = wms[role].word(rng, prefix)
            if memory is not None and len(cur) >= memory['order']:
                ctx = tuple(cur[-memory['order']:])
                ent = mem[ctx]
                ent.append((w, pos))
                if len(ent) > memory['cap']:
                    del ent[0]
            cur.append(w)
            pos += 1
            made += 1
            if close:
                lines.append(cur)
                page_of.append(page)
                cur = []
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


# ---------------------------------------------------------------------------
# scoring one generated corpus against everything the branch has established
# ---------------------------------------------------------------------------

def score_model(lines, real, which='ZL'):
    """The phrase term's own measurements plus wave 12's whole battery."""
    lines = [Ln for Ln in lines if Ln]
    s = W12.score_all(lines)
    cnt = tri_counts(lines)
    rep = rep_types(cnt)
    realrep = real['rep']
    s['rep3'] = len(rep)
    s['rep_occ'] = sum(cnt[t] for t in rep)
    s['stock_hit'] = sum(1 for t in realrep if cnt.get(t, 0) >= 2)
    s['stock_occ'] = sum(cnt.get(t, 0) for t in realrep) / len(realrep)
    s['stock_any'] = sum(1 for t in realrep if cnt.get(t, 0) >= 1) / len(realrep)
    s['types'] = s['count']['types']
    s['hapax'] = s['count']['hapax']
    s['doubleton'] = s['count']['doubleton']
    s['kink'] = s['count']['kink']
    return s


def score_phrase(lines, blocks, parts=5, null_reps=60, seed=31):
    """The phrase term's growth and locality, on a generated corpus, with the
    corpus's own exchangeable null so the mechanical accumulation is removed."""
    slots = tri_slots(lines)
    cnt = Counter(slots)
    rep = rep_types(cnt)
    g = growth_curve(slots, rep, parts)
    nl = growth_null(slots, rep, parts, reps=null_reps, seed=seed)
    gnull = [dict(rate=statistics.mean(n[d]['rate'] for n in nl),
                  new=statistics.mean(n[d]['new'] for n in nl),
                  rate_sd=statistics.pstdev(n[d]['rate'] for n in nl)) for d in range(parts)]
    z = [(g[d]['rate'] - gnull[d]['rate']) / (gnull[d]['rate_sd'] or 1e-9) for d in range(parts)]
    return dict(rep=len(rep), occ=sum(cnt[t] for t in rep),
                growth=g, growth_null=gnull, growth_z=z,
                loc=locality(slots, rep, blocks))


def real_refs(c):
    """Everything the real corpus is compared against, computed once."""
    lines = c['lines']
    cnt = tri_counts(lines)
    rep = rep_types(cnt)
    slots = tri_slots(lines)
    page_blocks = [c['page_of'][li] for li, Ln in enumerate(lines) for _ in range(max(0, len(Ln) - 2))]
    quire_blocks = [c['quire_of'][li] for li, Ln in enumerate(lines) for _ in range(max(0, len(Ln) - 2))]
    out = dict(rep=rep, cnt=cnt, slots=slots, slot_page=page_blocks, slot_quire=quire_blocks,
               anatomy=stock_anatomy(lines),
               loc_page=locality(slots, rep, page_blocks),
               loc_quire=locality(slots, rep, quire_blocks),
               growth=growth_curve(slots, rep, 5),
               chain=chain_expectation(lines, rep))
    lp = c['page_of']
    pages_l = list(dict.fromkeys(lp))
    half = len(pages_l) // 2
    hA = set(pages_l[:half])
    selA = [i for i, p in enumerate(lp) if p in hA]
    selB = [i for i, p in enumerate(lp) if p not in hA]
    out['split_pages'] = split_share(lines, selA, selB)
    out['split_alt'] = split_share(
        lines, [i for i, p in enumerate(lp) if pages_l.index(p) % 2 == 0],
        [i for i, p in enumerate(lp) if pages_l.index(p) % 2 == 1])
    sec = c['sec_of']
    out['slot_sec'] = [sec[li] for li, Ln in enumerate(lines) for _ in range(max(0, len(Ln) - 2))]
    for S in ('B', 'S'):
        li = [i for i in range(len(lines)) if sec[i] == S]
        h = len(li) // 2
        out['split_' + S] = split_share(lines, li[:h], li[h:])
    return out


# ---------------------------------------------------------------------------
# the chain term: the corpus's own word-to-word identity table
# ---------------------------------------------------------------------------

def chain_tables(c):
    """P(next word | previous word) inside lines, as a sampler per previous
    word, backed off to the position vocabulary.  This is the bigram identity
    term; it is the corpus's own table, so it is a description of the pair
    structure, not a mechanism."""
    bi = defaultdict(Counter)
    for Ln in c['lines']:
        for i in range(len(Ln) - 1):
            bi[Ln[i]][Ln[i + 1]] += 1
    out = {}
    for w, d in bi.items():
        keys = list(d)
        p = np.array([d[k] for k in keys], float)
        out[w] = (keys, np.cumsum(p / p.sum()), sum(d.values()))
    return out


def chain_sample(ct, tab, w, rng, kappa):
    """One draw from the chain for the previous word `w`, with a Dirichlet
    back-off to the position table: P(w'|w) = (c(w,w') + kappa*p_pos(w')) /
    (c(w) + kappa).  With kappa = 0 the chain is raw, which makes every rare
    word's single successor deterministic; kappa > 0 removes that."""
    if w is None or w not in ct:
        return sample(tab, rng)
    keys, cdf, n = ct[w]
    if kappa > 0 and rng.random() < kappa / (n + kappa):
        return sample(tab, rng)
    return keys[int(np.searchsorted(cdf, rng.random() * cdf[-1]))]


def gen_chain(c, hz, rng, tab, ct, kappa=2.0, memory=None):
    """The joint line machine with a word-identity chain, plus an optional
    phrase memory on top.

    `memory` keys:
        p_ret  probability of a return when the context is in memory
        order  1 or 2: how many previous words form the context
        mode   'polya' (count-weighted, no decay), 'recency' (exp decay), 'last'
        tau    decay length in tokens for mode 'recency'
        cap    successors kept per context
        reset  None, 'page' or 'quire'
    """
    lines, page_of = [], []
    mem = defaultdict(list)
    pos = 0
    last_block = None
    for page, ntoks in W12.page_budgets(c):
        block = page
        if memory is not None and memory.get('reset') == 'page' and page != last_block:
            mem.clear()
        last_block = page
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            close = rng.random() < hz(k)
            role = 'fin' if close else ('ini' if k == 1 else 'int')
            prev = cur[-1] if cur else None
            w = None
            if memory is not None and role == 'int' and memory['p_ret'] > 0:
                order = memory['order']
                if len(cur) >= order:
                    ctx = tuple(cur[-order:])
                    ent = mem.get(ctx)
                    if ent and rng.random() < memory['p_ret']:
                        w = memory_pick2(ent, pos, memory, rng)
            if w is None:
                if role == 'int' and prev is not None:
                    w = chain_sample(ct, tab['int'], prev, rng, kappa)
                else:
                    w = sample(tab[role], rng)
            if memory is not None and len(cur) >= memory['order']:
                ctx = tuple(cur[-memory['order']:])
                ent = mem[ctx]
                ent.append((w, pos))
                if len(ent) > memory['cap']:
                    del ent[0]
            cur.append(w)
            pos += 1
            made += 1
            if close:
                lines.append(cur)
                page_of.append(page)
                cur = []
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


def memory_pick2(ent, now, memory, rng):
    mode = memory.get('mode', 'polya')
    if mode == 'last':
        return ent[-1][0]
    if mode == 'polya':
        return ent[rng.randrange(len(ent))][0]
    tau = memory.get('tau') or 3000
    ws = [math.exp(-(now - p) / tau) for _, p in ent]
    tot = sum(ws)
    if tot <= 0:
        return ent[-1][0]
    u = rng.random() * tot
    acc = 0.0
    for (w, _), x in zip(ent, ws):
        acc += x
        if u <= acc:
            return w
    return ent[-1][0]


# ---------------------------------------------------------------------------
# the stock's internal structure: is it a formula or a modal continuation?
# ---------------------------------------------------------------------------

def stock_structure(lines):
    """For each repeated trigram: is its third word the modal successor of its
    pair, and what share of the pair's continuations does the third word hold?
    A memorised formula would sit near 1.0; a modal continuation of a frequent
    pair sits where the pair's own distribution puts it."""
    succ = defaultdict(Counter)
    for Ln in lines:
        for i in range(len(Ln) - 2):
            succ[(Ln[i], Ln[i + 1])][Ln[i + 2]] += 1
    cnt = tri_counts(lines)
    rep = rep_types(cnt)
    rows = []
    for t in rep:
        d = succ[t[:2]]
        n = sum(d.values())
        rows.append(dict(type=list(t), count=cnt[t], pair_count=n,
                         share=d[t[2]] / n, modal=(d.most_common(1)[0][0] == t[2])))
    return dict(n=len(rows), modal=sum(1 for r in rows if r['modal']),
                share_mean=statistics.mean(r['share'] for r in rows),
                share_median=statistics.median(r['share'] for r in rows),
                share_ge_half=sum(1 for r in rows if r['share'] >= 0.5),
                pair_count_ge5=sum(1 for r in rows if r['pair_count'] >= 5),
                rows=rows)


def class_model_expectation(lines, types=None):
    """The same expectation as `chain_expectation` but for a slot grammar: the
    word is conditioned on its form class, and the class on the previous class.
    Classes are the digraph-merged final two glyphs among those carrying at
    least one per cent of the tokens, backed off to the final glyph.  If a form
    class slot is the mechanism, this predicts the stock; if it does not, the
    stock is lexical."""
    tok = Counter(w for Ln in lines for w in Ln)
    N = sum(tok.values())
    suf = Counter()
    for w, n in tok.items():
        d = L.digraph(w)
        suf[d[-2:] if len(d) >= 2 else d] += n
    common = {s for s, n in suf.items() if n >= 0.01 * N}

    def cls(w):
        d = L.digraph(w)
        s = d[-2:] if len(d) >= 2 else d
        return s if s in common else '_' + (d[-1] if d else '?')

    cstart = Counter()
    cbi = defaultdict(Counter)
    wgc = defaultdict(Counter)
    for Ln in lines:
        cs = [cls(w) for w in Ln]
        cstart[cs[0]] += 1
        for i in range(len(cs) - 1):
            cbi[cs[i]][cs[i + 1]] += 1
    for w, n in tok.items():
        wgc[cls(w)][w] += n
    wgc = {k: {w: v / sum(c.values()) for w, v in c.items()} for k, c in wgc.items()}
    n_slots = sum(max(0, len(Ln) - 2) for Ln in lines)
    out = {}
    for t in (types if types is not None else rep_types(tri_counts(lines))):
        w1, w2, w3 = t
        c1, c2, c3 = cls(w1), cls(w2), cls(w3)
        p1 = cstart[c1] / len(lines)
        p21 = cbi[c1][c2] / max(1, sum(cbi[c1].values()))
        p32 = cbi[c2][c3] / max(1, sum(cbi[c2].values()))
        out[t] = n_slots * p1 * wgc[c1][w1] * p21 * wgc[c2][w2] * p32 * wgc[c3][w3]
    return out


def pair_agreement(lines, page_of):
    """When a word pair recurs, how often is the next word the same one?  Split
    by whether the two occurrences are on the same page.  This separates a
    phrase that is a page-level unit from one that is a lexical habit."""
    occ = defaultdict(list)
    for li, Ln in enumerate(lines):
        for i in range(len(Ln) - 2):
            occ[(Ln[i], Ln[i + 1])].append((Ln[i + 2], page_of[li]))
    same, diff = [], []
    num = tot = 0
    for p, lst in occ.items():
        n = len(lst)
        if n < 2:
            continue
        c3 = Counter(w for w, _ in lst)
        num += sum(v * (v - 1) for v in c3.values())
        tot += n * (n - 1)
        for a in range(n):
            for b in range(a + 1, n):
                same.append(lst[a][1] == lst[b][1])
                (same if lst[a][1] == lst[b][1] else diff).append(
                    lst[a][0] == lst[b][0])
    # rebuild cleanly
    same, diff = [], []
    for p, lst in occ.items():
        n = len(lst)
        if n < 2:
            continue
        for a in range(n):
            for b in range(a + 1, n):
                if lst[a][1] == lst[b][1]:
                    same.append(lst[a][0] == lst[b][0])
                else:
                    diff.append(lst[a][0] == lst[b][0])
    return dict(same_page_n=len(same),
                same_page=statistics.mean(same) if same else None,
                diff_page_n=len(diff),
                diff_page=statistics.mean(diff) if diff else None,
                exchangeable=num / tot if tot else None)


def locality_by_k(lines, page_of, quire_of, reps=100, seed=41):
    """The same locality statistic for words, bigrams and trigrams: does the
    phrase stock cluster more than the vocabulary it is built from?"""
    rng = random.Random(seed)
    out = {}
    seqs = {}
    seqs['word'] = ([w for Ln in lines for w in Ln],
                    [page_of[li] for li, Ln in enumerate(lines) for _ in Ln],
                    [quire_of[li] for li, Ln in enumerate(lines) for _ in Ln])
    seqs['bigram'] = ([tuple(Ln[i:i + 2]) for Ln in lines for i in range(len(Ln) - 1)],
                      [page_of[li] for li, Ln in enumerate(lines) for _ in range(max(0, len(Ln) - 1))],
                      [quire_of[li] for li, Ln in enumerate(lines) for _ in range(max(0, len(Ln) - 1))])
    seqs['trigram'] = (tri_slots(lines),
                       slot_labels(lines, page_of), slot_labels(lines, quire_of))
    for k, (seq, pg, qr) in seqs.items():
        cnt = Counter(seq)
        rep = rep_types(cnt)
        a = locality(seq, rep, pg)
        b = locality(seq, rep, qr)
        pn, qn = [], []
        for _ in range(reps):
            sh = list(seq)
            rng.shuffle(sh)
            c = Counter(sh)
            rp = rep_types(c)
            pn.append(locality(sh, rp, pg)['share'])
            qn.append(locality(sh, rp, qr)['share'])
        out[k] = dict(pairs=a['pairs'], page=a['share'], page_null=statistics.mean(pn),
                      quire=b['share'], quire_null=statistics.mean(qn),
                      page_ratio=(a['share'] / statistics.mean(pn)) if pn else None,
                      quire_ratio=(b['share'] / statistics.mean(qn)) if qn else None)
    return out
