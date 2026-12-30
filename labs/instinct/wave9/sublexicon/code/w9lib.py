#!/usr/bin/env python3
"""Wave 9 lane A: the 803-type line-final sub-lexicon, characterised.

Wave 8 lane A measured a positional class: 803 types (16.6 per cent of the
Currier B prose vocabulary) whose uses are mostly line-final, supplying 51.8 per
cent of line-final slots, of which 670 never appear interiorly at all.  Nobody
asked what the class is.  This library answers that question with four
instruments and refuses to answer it with anything the corpus does not show.

1. Rebuild the class exactly as wave 8 defined it (share of a type's uses that
   are line-final >= 0.5) on both transcriptions, and decompose it by frequency
   band against the null that a type's line-final positions are an exchangeable
   subset of its occurrences.  That null is the whole ballgame: a type used once
   has a 10.7 per cent chance of landing line-final for free, so the raw 803 is
   inflated by hapaxes before any structure is claimed.

2. Compare the class's formal properties (length, onset, final glyph, gallows,
   qo-, ch-, stem availability) against a frequency-matched control drawn from
   the same corpus, so that a property of rare words is not read as a property
   of the class.

3. Test whether the class is closed: does a never-interior type recur across
   pages, sections and hands at the rate a frequency-matched ordinary word
   recurs, or is it page-local?  A closed grammatical class recurs; a copyist's
   local spelling does not.

4. Run the same statistic on the real corpora the branch already uses, on their
   own line breaks and re-wrapped to the manuscript's own line-width
   distribution, and against the same exchangeable null.  That is the only
   measurement that can say whether a positional class of this size is a
   language signature or a property of any text cut into short lines.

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
W4 = os.path.join(LAB, 'wave4', 'generator', 'code')
W5D = os.path.join(LAB, 'wave5', 'discriminator')
W6A = os.path.join(LAB, 'wave6', 'generator-failure', 'code')
W7 = os.path.join(LAB, 'wave7', 'stateful', 'code')
W8B = os.path.join(LAB, 'wave8', 'homophonic', 'code')
for p in (W4, W5D, W6A, W7, W8B):
    if p not in sys.path:
        sys.path.insert(0, p)
import vparse                       # noqa: E402
import corpus_disc as CD            # noqa: E402

ZL = os.path.join(LAB, '..', '..', 'data', 'ZL3b-n.txt')
IT = os.path.join(LAB, '..', '..', 'data', 'IT2a-n.txt')

GALLOWS = set('ptkf')
VOWELS = set('aeiou')

CUT = 0.5            # wave 8's class definition: line-final share >= 0.5
N_TOKENS = 23143     # the manuscript's Currier B prose token count
N_PAGES = 82


# ---------------------------------------------------------------------------
# corpora
# ---------------------------------------------------------------------------

def manuscript(which='ZL'):
    """Currier B prose lines with page, section and hand, from the branch's own
    corpus construction (wave 5 corpus_disc -> wave 4 voynich_corpora), so every
    number here is on the same corpus wave 8 measured."""
    c = CD.corpora()
    if which == 'ZL':
        pages, order = c['real'], c['order']
    else:
        pages, order = c['it'], c['it_order']
    B = c['B'] if which == 'ZL' else c['I']
    lines, page_of, sec_of, hand_of, quire_of = [], [], [], [], []
    for p in order:
        for L in pages[p]:
            lines.append(list(L))
            page_of.append(p)
            sec_of.append(B[p].get('section'))
            hand_of.append(B[p].get('hand'))
            quire_of.append(B[p].get('quire'))
    return dict(lines=lines, page_of=page_of, sec_of=sec_of, hand_of=hand_of,
                quire_of=quire_of, pages=order)


def flat_lines(lines):
    return [list(L) for L in lines]


SRC_W6 = os.path.join(LAB, 'wave6', 'fingerprint', 'data', 'sources')
SRC_W7 = os.path.join(LAB, 'wave7', 'genre', 'data', 'sources')

REAL_W6 = ['latin_conf', 'italian', 'german_effi', 'german_prozess', 'spanish',
           'english_pp', 'arabic', 'hebrew']
REAL_W7 = ['english_herbal', 'english_index', 'english_law', 'english_med',
           'english_recipes', 'english_recipes2', 'english_tech', 'german_pharm',
           'german_recipes', 'italian_recipes', 'latin_agri', 'latin_arch',
           'latin_law', 'latin_nat', 'latin_recipes']


def all_real():
    return REAL_W6 + REAL_W7


def load_real(tag, n=N_TOKENS):
    """A real corpus from the branch's own sources, cut to the manuscript's
    token count from its middle, with its own line breaks.  This is wave 8 lane
    B's loader exactly (same sources, same cut), so the corpora are the ones the
    branch already uses."""
    if tag in REAL_W6:
        path = os.path.join(SRC_W6, tag + '.txt')
    else:
        path = os.path.join(SRC_W7, tag + '.txt')
    L = [ln.split() for ln in open(path, encoding='utf-8') if ln.strip()]
    tot = sum(len(x) for x in L)
    off = max(0, (tot - n) // 2)
    acc, start = 0, 0
    for i, x in enumerate(L):
        if acc >= off:
            start = i
            break
        acc += len(x)
    out, acc2 = [], 0
    for x in L[start:]:
        if acc2 + len(x) <= n:
            out.append(list(x))
            acc2 += len(x)
        else:
            k = n - acc2
            if k > 0:
                out.append(list(x[:k]))
            break
        if acc2 >= n:
            break
    return out


def rewrap(lines, widths, seed=0):
    """Re-cut a corpus's token stream into lines whose token counts are drawn
    i.i.d. from `widths`, so that a real text and the manuscript have the same
    line-length distribution and therefore the same baseline P(line-final)."""
    rng = random.Random(seed)
    toks = [w for L in lines for w in L]
    out, i = [], 0
    while i < len(toks):
        w = widths[rng.randrange(len(widths))]
        out.append(toks[i:i + w])
        i += w
    return [L for L in out if L]


def recut_manuscript(lines, seed=0):
    """The branch's own line-break null: keep the words in order, keep each
    page's own multiset of line widths, assign the widths to the stream at
    random.  Nothing about the words moves; only where the breaks fall."""
    rng = random.Random(seed)
    widths = [len(L) for L in lines]
    rng.shuffle(widths)
    toks = [w for L in lines for w in L]
    out, i = [], 0
    for w in widths:
        if i >= len(toks):
            break
        out.append(toks[i:i + w])
        i += w
    if i < len(toks):
        out.append(toks[i:])
    return out


def _shuffle_widths(ls, rng):
    widths = [len(L) for L in ls]
    rng.shuffle(widths)
    toks = [w for L in ls for w in L]
    out, i = [], 0
    for w in widths:
        if i >= len(toks):
            break
        out.append(toks[i:i + w])
        i += w
    if i < len(toks):
        out.append(toks[i:])
    return out


# ---------------------------------------------------------------------------
# the class
# ---------------------------------------------------------------------------

def type_table(lines):
    """Per type: n tokens, k line-final tokens, the pages it occurs on."""
    n, k = Counter(), Counter()
    pages = defaultdict(set)
    for li, L in enumerate(lines):
        m = len(L)
        for i, w in enumerate(L):
            n[w] += 1
            if i == m - 1:
                k[w] += 1
    return n, k


def type_table_meta(lines, page_of):
    n, k = Counter(), Counter()
    pages = defaultdict(set)
    for L, p in zip(lines, page_of):
        m = len(L)
        for i, w in enumerate(L):
            n[w] += 1
            pages[w].add(p)
            if i == m - 1:
                k[w] += 1
    return n, k, pages


def class_stat(lines, cut=CUT, n=None, k=None):
    """The wave 8 statistic: types whose line-final share is at least `cut`,
    how many types and tokens they hold, and the share of line-final slots they
    fill."""
    if n is None:
        n, k = type_table(lines)
    ntok = sum(n.values())
    nfin = sum(k.values())
    cls = [t for t in n if n[t] and k[t] / n[t] >= cut]
    ctok = sum(n[t] for t in cls)
    cfinal = sum(k[t] for t in cls)
    never = [t for t in n if k[t] == n[t]]
    all1 = [t for t in n if k[t] == n[t] and n[t] >= 2]
    return dict(lines=len(lines), tokens=ntok, types=len(n),
                line_final=nfin, baseline=nfin / ntok if ntok else None,
                cut=cut, cls=len(cls), cls_share_types=len(cls) / len(n),
                cls_tokens=ctok, cls_share_tokens=ctok / ntok,
                cls_final=cfinal,
                coverage=cfinal / nfin if nfin else None,
                never_interior=len(never),
                never_tokens=sum(n[t] for t in never),
                never_coverage=sum(k[t] for t in never) / nfin if nfin else None,
                all_final_n2plus=len(all1))


def bands():
    return [(1, 1), (2, 2), (3, 3), (4, 5), (6, 9), (10, 19), (20, 49),
            (50, 10 ** 9)]


def band_decomp(lines, cut=CUT):
    """Per frequency band: types, class members, and the expectation under the
    null that each type's line-final positions are an exchangeable subset of its
    occurrences (hypergeometric: N tokens, K line-final slots, n draws).

    This is the number wave 8 did not report.  A hapax is line-final for free
    10.7 per cent of the time, so a raw count of 803 types says nothing until
    each band is set against its own expectation."""
    n, k = type_table(lines)
    ntok = sum(n.values())
    nfin = sum(k.values())
    out = []
    for lo, hi in bands():
        ts = [t for t in n if lo <= n[t] <= hi]
        if not ts:
            continue
        mem = [t for t in ts if k[t] / n[t] >= cut]
        exp = 0.0
        for t in ts:
            # P(share >= cut) = P(k' >= ceil(cut*n)) for k' ~ Hypergeom(N,K,n)
            need = int(math.ceil(cut * n[t] - 1e-12))
            exp += hyper_sf(ntok, nfin, n[t], need)
        out.append(dict(lo=lo, hi=hi, types=len(ts), tokens=sum(n[t] for t in ts),
                        members=len(mem), expected=exp,
                        member_tokens=sum(n[t] for t in mem),
                        final_tokens=sum(k[t] for t in mem),
                        share_of_band=len(mem) / len(ts)))
    return out


def hyper_sf(N, K, n, need):
    """P(X >= need) for X ~ Hypergeometric(N, K, n), by the recurrence."""
    if need <= 0:
        return 1.0
    if need > min(n, K):
        return 0.0
    # pmf at need
    p = math.comb(K, need) * math.comb(N - K, n - need) / math.comb(N, n)
    tot = p
    x = need
    while x < min(n, K):
        p *= (K - x) / (x + 1) * (n - x) / (N - K - n + x + 1)
        x += 1
        tot += p
        if p < 1e-15:
            break
    return min(1.0, tot)


def null_exchangeable(lines, reps=200, cut=CUT, seed=11):
    """Monte Carlo of the class statistic under the exchangeable null: every
    type keeps its token count and draws its number of line-final occurrences
    from Hypergeometric(N, K, n).  Marginal P(line-final) is preserved exactly;
    any type-level preference for the position is destroyed."""
    n, k = type_table(lines)
    ntok = sum(n.values())
    nfin = sum(k.values())
    ts = list(n)
    ns = np.array([n[t] for t in ts])
    rng = np.random.default_rng(seed)
    reps_cls, reps_cov, reps_tok = [], [], []
    for _ in range(reps):
        # vectorised hypergeometric: numpy has no multivariate version, so draw
        # by inverse-cdf over the small support per distinct n
        ks = np.zeros(len(ts), dtype=np.int64)
        for v in np.unique(ns):
            idx = np.where(ns == v)[0]
            ks[idx] = _hyper_draw(ntok, nfin, int(v), len(idx), rng)
        share = ks / ns
        mem = share >= cut
        reps_cls.append(int(mem.sum()))
        reps_cov.append(float(ks[mem].sum()) / nfin)
        reps_tok.append(float(ns[mem].sum()) / ntok)
    return dict(reps=reps, cls_mean=float(np.mean(reps_cls)),
                cls_sd=float(np.std(reps_cls, ddof=1)),
                coverage_mean=float(np.mean(reps_cov)),
                coverage_sd=float(np.std(reps_cov, ddof=1)),
                token_share_mean=float(np.mean(reps_tok)),
                cls_q=(float(np.percentile(reps_cls, 2.5)),
                       float(np.percentile(reps_cls, 97.5))),
                coverage_q=(float(np.percentile(reps_cov, 2.5)),
                            float(np.percentile(reps_cov, 97.5))))


def _hyper_draw(N, K, n, size, rng):
    """Draw `size` variates from Hypergeometric(N, K, n) by inverse cdf."""
    lo = max(0, n - (N - K))
    hi = min(n, K)
    xs = np.arange(lo, hi + 1)
    # pmf by log-gamma
    from math import lgamma
    logp = np.array([
        lgamma(K + 1) - lgamma(x + 1) - lgamma(K - x + 1)
        + lgamma(N - K + 1) - lgamma(n - x + 1) - lgamma(N - K - n + x + 1)
        - (lgamma(N + 1) - lgamma(n + 1) - lgamma(N - n + 1))
        for x in xs])
    p = np.exp(logp)
    p = p / p.sum()
    c = np.cumsum(p)
    u = rng.random(size)
    return xs[np.searchsorted(c, u, side='right').clip(0, len(xs) - 1)]


# ---------------------------------------------------------------------------
# properties of a type
# ---------------------------------------------------------------------------

def props(w):
    d = dict(L=len(w), first=w[0], last=w[-1], pre2=w[:2], suf2=w[-2:],
             gallows=w[0] in GALLOWS, qo=w.startswith('qo'),
             o=w.startswith('o'), a=w.startswith('a'), d=w.startswith('d'),
             l=w.startswith('l'), ch='ch' in w, y=w.endswith('y'),
             m=w.endswith('m'), iin=w.endswith('iin'), dy=w.endswith('dy'),
             ol=w.endswith('ol'), double=bool(len(w) > 1 and w[-1] == w[-2]),
             nvow=sum(c in VOWELS for c in w),
             dash=('-' in w))
    d['cv'] = ''.join('V' if c in VOWELS else 'C' for c in w)
    return d


def matched_control(n, cls, rng, reps=200):
    """For each class type, a control type with the same token count drawn from
    the non-class types.  Returns `reps` index lists of control types."""
    byn = defaultdict(list)
    for t, v in n.items():
        if t not in cls:
            byn[v].append(t)
    keys = sorted(byn)
    out = []
    for _ in range(reps):
        pick = []
        for t in cls:
            v = n[t]
            pool = byn.get(v)
            if not pool:
                # nearest count with a pool
                cand = [kk for kk in keys if byn[kk]]
                v2 = min(cand, key=lambda kk: abs(kk - v))
                pool = byn[v2]
            pick.append(pool[rng.randrange(len(pool))])
        out.append(pick)
    return out


def property_test(lines, cut=CUT, reps=300, seed=5):
    """Token-weighted property profiles of the class against frequency-matched
    controls, with the bootstrap distribution of the difference."""
    n, k = type_table(lines)
    ntok = sum(n.values())
    nfin = sum(k.values())
    cls = [t for t in n if k[t] / n[t] >= cut]
    cls_set = set(cls)
    rng = random.Random(seed)
    P = {t: props(t) for t in n}
    types = list(n)

    def profile(ts):
        w = np.array([n[t] for t in ts], dtype=float)
        w = w / w.sum()
        d = {}
        d['len_mean'] = float(sum(wi * P[t]['L'] for wi, t in zip(w, ts)))
        d['len_sd'] = float(math.sqrt(
            sum(wi * (P[t]['L'] - d['len_mean']) ** 2 for wi, t in zip(w, ts))))
        for key, val in (('gallows', 'gallows'), ('qo', 'qo'), ('o', 'o'),
                         ('a', 'a'), ('d', 'd'), ('l', 'l'),
                         ('ch', 'ch'), ('y', 'y'), ('m', 'm'), ('iin', 'iin'),
                         ('dy', 'dy'), ('ol', 'ol'), ('double', 'double')):
            d['p_' + key] = float(sum(wi for wi, t in zip(w, ts) if P[t][val]))
        for key in ('first', 'last', 'pre2', 'suf2'):
            c = Counter()
            for wi, t in zip(w, ts):
                c[P[t][key]] += wi
            d[key] = dict(c.most_common())
        return d

    obs = profile(cls)
    ctrl = []
    for pick in matched_control(n, cls_set, rng, reps):
        ctrl.append(profile(pick))
    summ = {}
    for key in obs:
        if isinstance(obs[key], dict):
            continue
        vals = [c[key] for c in ctrl]
        mu = statistics.mean(vals)
        sd = statistics.pstdev(vals)
        summ[key] = dict(obs=obs[key], null_mean=mu, null_sd=sd,
                         z=(obs[key] - mu) / sd if sd else None,
                         p_hi=(sum(v >= obs[key] for v in vals) + 1) / (len(vals) + 1),
                         p_lo=(sum(v <= obs[key] for v in vals) + 1) / (len(vals) + 1))
    # categorical profiles: report the top entries with their null shares
    cats = {}
    for key in ('first', 'last', 'pre2', 'suf2'):
        nullshare = defaultdict(list)
        for c in ctrl:
            tot = sum(c[key].values())
            for g, v in c[key].items():
                nullshare[g].append(v / tot)
        rows = []
        for g, v in list(obs[key].items())[:12]:
            vals = nullshare.get(g, [0.0])
            rows.append(dict(g=g, obs=v, null_mean=statistics.mean(vals),
                             null_sd=statistics.pstdev(vals),
                             z=(v - statistics.mean(vals)) / statistics.pstdev(vals)
                             if statistics.pstdev(vals) else None))
        cats[key] = rows
    return dict(obs=obs, summ=summ, cats=cats, reps=reps,
                cls=len(cls), tokens=sum(n[t] for t in cls))


# ---------------------------------------------------------------------------
# recurrence: is the class closed?
# ---------------------------------------------------------------------------

def recurrence(lines, page_of, sec_of, hand_of, cut=CUT, reps=300, seed=9):
    """Do class types recur across pages/sections/hands at the rate a
    frequency-matched ordinary word recurs?"""
    n, k, pages = type_table_meta(lines, page_of)
    secs = defaultdict(set)
    hands = defaultdict(set)
    for L, p, s, h in zip(lines, page_of, sec_of, hand_of):
        for w in set(L):
            secs[w].add(s)
            hands[w].add(h)
    cls = set(t for t in n if k[t] / n[t] >= cut)
    never = set(t for t in n if k[t] == n[t])
    rng = random.Random(seed)
    P = {t: props(t) for t in n}

    def prof(ts):
        ts = list(ts)
        if not ts:
            return {}
        w = np.array([n[t] for t in ts], dtype=float)
        w = w / w.sum()
        d = dict(types=len(ts), tokens=int(sum(n[t] for t in ts)))
        for key, src in (('pages', pages), ('sections', secs), ('hands', hands)):
            d[key + '_mean'] = float(sum(wi * len(src[t]) for wi, t in zip(w, ts)))
            d[key + '_1'] = float(sum(wi for wi, t in zip(w, ts) if len(src[t]) == 1))
            d[key + '_3plus'] = float(sum(wi for wi, t in zip(w, ts) if len(src[t]) >= 3))
        return d

    out = dict(cls=prof(cls), never=prof(never), all=prof(n))
    # frequency-matched control for the class and for the never-interior set
    for name, S in (('cls', cls), ('never', never)):
        ctrl = []
        for pick in matched_control(n, S, rng, reps):
            ctrl.append(prof(pick))
        sm = {}
        for key in ('pages_mean', 'pages_1', 'pages_3plus', 'sections_mean',
                    'sections_1', 'sections_3plus', 'hands_mean'):
            vals = [c[key] for c in ctrl]
            sm[key] = dict(obs=out[name][key], null_mean=statistics.mean(vals),
                           null_sd=statistics.pstdev(vals),
                           z=(out[name][key] - statistics.mean(vals))
                           / statistics.pstdev(vals) if statistics.pstdev(vals) else None)
        out[name + '_null'] = sm
    # the class by page: how concentrated is it?
    cls_pages = Counter()
    for t in cls:
        for p in pages[t]:
            cls_pages[p] += 1
    out['cls_types_per_page'] = dict(
        n_pages=len(cls_pages),
        mean=statistics.mean(cls_pages.values()),
        min=min(cls_pages.values()), max=max(cls_pages.values()))
    # how many class types appear on >=2 pages, >=3 pages, unweighted
    out['cls_counts'] = dict(
        n=len(cls),
        pages2=sum(1 for t in cls if len(pages[t]) >= 2),
        pages3=sum(1 for t in cls if len(pages[t]) >= 3),
        secs2=sum(1 for t in cls if len(secs[t]) >= 2),
        hands2=sum(1 for t in cls if len(hands[t]) >= 2))
    out['never_counts'] = dict(
        n=len(never),
        pages2=sum(1 for t in never if len(pages[t]) >= 2),
        pages3=sum(1 for t in never if len(pages[t]) >= 3),
        secs2=sum(1 for t in never if len(secs[t]) >= 2),
        hands2=sum(1 for t in never if len(hands[t]) >= 2))
    return out


def section_consistency(lines, page_of, sec_of, cut=CUT, min_types=10):
    """Is it the same class in every section, or does each section have its own?
    For each pair of sections, the overlap of their class sets over the types
    both sections use, against the overlap expected if the class were a random
    selection of the same size."""
    n, k = Counter(), Counter()
    for L, s in zip(lines, sec_of):
        m = len(L)
        for i, w in enumerate(L):
            n[(s, w)] += 1
            if i == m - 1:
                k[(s, w)] += 1
    secs = sorted(set(s for s, _ in n))
    vocab = {s: set(w for (ss, w) in n if ss == s) for s in secs}
    cls = {s: set(w for (ss, w) in n if ss == s and k[(ss, w)] / n[(ss, w)] >= cut)
           for s in secs}
    rows = []
    for i in range(len(secs)):
        for j in range(i + 1, len(secs)):
            a, b = secs[i], secs[j]
            shared = vocab[a] & vocab[b]
            if len(shared) < min_types or not cls[a] or not cls[b]:
                continue
            both = len((cls[a] & cls[b]) & shared)
            exp = len(shared) * (len(cls[a]) / len(vocab[a])) * (len(cls[b]) / len(vocab[b]))
            rows.append(dict(a=a, b=b, shared_types=len(shared),
                             cls_a=len(cls[a]), cls_b=len(cls[b]),
                             both=both, expected=exp,
                             ratio=both / exp if exp else None))
    return dict(sections={s: dict(types=len(vocab[s]), cls=len(cls[s]),
                                 cls_share=len(cls[s]) / len(vocab[s]))
                          for s in secs}, pairs=rows)


# ---------------------------------------------------------------------------
# real corpora
# ---------------------------------------------------------------------------

def real_stat(tag, widths=None, cut=CUT, seed=0, reps=200):
    """The same statistic on a real corpus, on its own lines or re-wrapped to
    the manuscript's line-width distribution, with the exchangeable null."""
    lines = load_real(tag)
    if widths:
        lines = rewrap(lines, widths, seed=seed)
    st = class_stat(lines, cut=cut)
    st['null'] = null_exchangeable(lines, reps=reps, cut=cut)
    st['tag'] = tag
    st['rewrapped'] = bool(widths)
    return st


def greedy_fill(toks, char_widths):
    """Greedy filling to a character width: the last word of a line is the one
    that happened to fit in the residual space, so this reintroduces a
    word-length correlation with the break.  It is what a typesetter does, and
    it is what the branch's recut null does."""
    out, i = [], 0
    for W in char_widths:
        if i >= len(toks):
            break
        row, used = [], 0
        while i < len(toks) and used + len(toks[i]) <= W:
            row.append(toks[i])
            used += len(toks[i]) + 1
            i += 1
        if row:
            out.append(row)
        elif i < len(toks):
            out.append([toks[i]])
            i += 1
    if i < len(toks):
        out.append(toks[i:])
    return out


def char_widths(lines):
    return [sum(len(w) for w in L) + len(L) - 1 for L in lines if L]


def uniform_recut(lines, widths, seed=0):
    """Break positions independent of word identity: the token counts are drawn
    i.i.d. from `widths`, so every token has the same chance of being
    line-final."""
    rng = random.Random(seed)
    toks = [w for L in lines for w in L]
    out, i = [], 0
    while i < len(toks):
        w = max(1, widths[rng.randrange(len(widths))])
        out.append(toks[i:i + w])
        i += w
    return [L for L in out if L]


def am_lf(lines):
    """P(the line ends in -am), the branch's headline form of the law."""
    fin = [L[-1] for L in lines if L]
    return sum(1 for w in fin if w.endswith('am')) / len(fin) if fin else None


def mean_len_lf(lines):
    fin = [L[-1] for L in lines if L]
    intc = [w for L in lines[:-1] for w in L[:-1]]
    return (statistics.mean(len(w) for w in fin),
            statistics.mean(len(w) for w in intc))


def hyper_ek(N, K, n, need):
    """E[k * 1(k >= need)] for k ~ Hypergeometric(N, K, n): the expected number
    of line-final tokens a type contributes to the class, which is what the
    coverage of the class is built from.  E[k] alone is wrong: conditional on
    being in the class the type carries more than its unconditional mean."""
    lo = max(0, n - (N - K))
    hi = min(n, K)
    if need > hi:
        return 0.0
    need = max(need, lo)
    if need <= 0:
        return n * K / N
    from math import lgamma
    def logpmf(x):
        return (lgamma(K + 1) - lgamma(x + 1) - lgamma(K - x + 1)
                + lgamma(N - K + 1) - lgamma(n - x + 1)
                - lgamma(N - K - n + x + 1)
                - (lgamma(N + 1) - lgamma(n + 1) - lgamma(N - n + 1)))
    return sum(x * math.exp(logpmf(x)) for x in range(need, hi + 1))


def never_expected(lines):
    """Expected number of types that never appear interiorly if each type's
    line-final positions were an exchangeable subset of its occurrences."""
    n, k = type_table(lines)
    N, K = sum(n.values()), sum(k.values())
    return sum(hyper_sf(N, K, n[t], n[t]) for t in n)


def length_model(lines, cut=CUT):
    """Observed class size, the exchangeable expectation, and the expectation
    when each type is predicted from its own length group's line-final rate.
    The last number is the length channel: it is what a mechanical line fill
    produces, because the word that fits the residual space is short."""
    n, k = type_table(lines)
    N, K = sum(n.values()), sum(k.values())
    gt, gk = Counter(), Counter()
    for t in n:
        gt[len(t)] += n[t]
        gk[len(t)] += k[t]
    obs = sum(1 for t in n if k[t] / n[t] >= cut)
    glob = 0.0
    leng = 0.0
    for t in n:
        need = int(math.ceil(cut * n[t] - 1e-12))
        glob += hyper_sf(N, K, n[t], need)
        p = gk[len(t)] / gt[len(t)]
        if p <= 0:
            continue
        if p >= 1:
            leng += 1.0 if need <= n[t] else 0.0
            continue
        tot = 0.0
        for x in range(need, n[t] + 1):
            tot += math.exp(math.lgamma(n[t] + 1) - math.lgamma(x + 1)
                            - math.lgamma(n[t] - x + 1)
                            + x * math.log(p) + (n[t] - x) * math.log1p(-p))
        leng += tot
    return dict(obs=obs, expected=glob, length_expected=leng,
                hapax_share=sum(1 for t in n if n[t] == 1) / len(n))


def fragment_test(lines, cut=CUT, seed=1):
    """If the line-final class were words split across the break, the last word
    of a line and the first word of the next would join into an existing type
    more often than chance.  Also the reverse: the class word would be a
    fragment.  Measured against the same last words paired with a random line's
    first word."""
    L = [x for x in lines if x]
    n, k = type_table(L)
    types = set(n)
    firsts = [x[0] for x in L]
    pairs = [(L[i][-1], L[i + 1][0]) for i in range(len(L) - 1)]
    rng = random.Random(seed)
    hit = sum(1 for a, b in pairs if a + b in types)
    ctl = [(a, firsts[rng.randrange(len(firsts))]) for a, b in pairs]
    chit = sum(1 for a, b in ctl if a + b in types)
    cls = set(t for t in n if k[t] / n[t] >= cut)
    sel = [(a, b) for a, b in pairs if a in cls]
    h2 = sum(1 for a, b in sel if a + b in types)
    c2 = [(a, firsts[rng.randrange(len(firsts))]) for a, b in sel]
    c2h = sum(1 for a, b in c2 if a + b in types)
    return dict(pairs=len(pairs), joined=hit, rate=hit / len(pairs),
                control_rate=chit / len(ctl),
                cls_pairs=len(sel), cls_joined=h2,
                cls_rate=h2 / len(sel) if sel else None,
                cls_control_rate=c2h / len(c2) if c2 else None)


def fill_by_class(lines, cut=CUT):
    """The fill regression, run separately on lines whose last word is a class
    type and on the rest.  A filler sized to the gap would give a slope near
    -1 for the class; a word chosen for its identity regardless of space gives
    a slope near zero."""
    L = [x for x in lines if len(x) >= 2]
    n, k = type_table(L)
    cls = set(t for t in n if k[t] / n[t] >= cut)

    def slope(sub):
        rest, last = [], []
        for ws in sub:
            rest.append(sum(len(w) for w in ws[:-1]) + len(ws) - 2)
            last.append(len(ws[-1]))
        m = len(rest)
        if m < 3:
            return None
        mu = sum(rest) / m
        ml = sum(last) / m
        cov = sum((a - mu) * (b - ml) for a, b in zip(rest, last))
        vu = sum((a - mu) ** 2 for a in rest)
        return dict(n=m, slope=cov / vu if vu else None,
                    mean_last=ml, mean_rest=mu,
                    sd_last=statistics.pstdev(last))
    return dict(all=slope(L),
                cls=slope([x for x in L if x[-1] in cls]),
                other=slope([x for x in L if x[-1] not in cls]))


def section_profile(lines, sec_of, cut=CUT):
    """The class in each section: size, coverage, and what the class is made of
    (the share of its types ending in -m or -y)."""
    n, k = Counter(), Counter()
    for L, s in zip(lines, sec_of):
        m = len(L)
        for i, w in enumerate(L):
            n[(s, w)] += 1
            if i == m - 1:
                k[(s, w)] += 1
    out = {}
    for s in sorted(set(sec_of), key=lambda x: (x is None, x)):
        keys = [t for t in n if t[0] == s]
        cls = [t for t in keys if k[t] / n[t] >= cut]
        nf = sum(k[t] for t in keys)
        out[str(s)] = dict(types=len(keys), tokens=sum(n[t] for t in keys),
                           cls=len(cls), cls_share=len(cls) / len(keys),
                           coverage=sum(k[t] for t in cls) / nf if nf else None,
                           m_share=sum(1 for t in cls if t[1].endswith('m')) / len(cls)
                           if cls else None,
                           y_share=sum(1 for t in cls if t[1].endswith('y')) / len(cls)
                           if cls else None,
                           hapax_share=sum(1 for t in cls if n[t] == 1) / len(cls)
                           if cls else None)
    return out


def backoff_model(lines, keyfs, m=20.0, cut=CUT):
    """Expected class size when a type is predicted only from its form, with
    each finer form key backed off to the coarser one.  Every type is covered,
    so the numbers are comparable across models; a group with few tokens is
    pulled towards its parent instead of being trusted."""
    n, k = type_table(lines)
    N, K = sum(n.values()), sum(k.values())
    p0 = K / N
    counts = []
    for keyf in keyfs:
        gt, gk = Counter(), Counter()
        for t in n:
            g = keyf(t)
            gt[g] += n[t]
            gk[g] += k[t]
        counts.append((gt, gk))
    obs = 0
    exp = 0.0
    cov = 0.0
    for t in n:
        if k[t] / n[t] >= cut:
            obs += 1
        p = p0
        for gt, gk in counts:
            g = keyf_of(keyfs, counts, t) if False else None
        # walk coarse to fine, each level backed off to the previous p
        p = p0
        for i, keyf in enumerate(keyfs):
            gt, gk = counts[i]
            g = keyf(t)
            p = (gk[g] + m * p) / (gt[g] + m)
        need = int(math.ceil(cut * n[t] - 1e-12))
        if p <= 0:
            continue
        if p >= 1:
            if need <= n[t]:
                exp += 1.0
                cov += n[t]
            continue
        tot = 0.0
        ekt = 0.0
        for x in range(need, n[t] + 1):
            pr = math.exp(math.lgamma(n[t] + 1) - math.lgamma(x + 1)
                          - math.lgamma(n[t] - x + 1)
                          + x * math.log(p) + (n[t] - x) * math.log1p(-p))
            tot += pr
            ekt += x * pr
        exp += tot
        cov += ekt
    return dict(obs=obs, expected=exp, coverage_expected=cov / K, m=m,
                levels=len(keyfs))


def keyf_of(*a):
    return None


def matched_control2(n, cls, rng, reps=200, keyf=None):
    """Controls matched on frequency and on a second key (length), so a
    property that is really a property of short or of rare words cannot be read
    as a property of the class."""
    byk = defaultdict(list)
    for t, v in n.items():
        if t not in cls:
            byk[(v, keyf(t))].append(t)
    keys = list(byk)
    out = []
    for _ in range(reps):
        pick = []
        for t in cls:
            kk = (n[t], keyf(t))
            pool = byk.get(kk)
            if not pool:
                cand = [x for x in keys if x[0] == n[t]]
                if not cand:
                    cand = keys
                kk = min(cand, key=lambda x: abs(x[1] - keyf(t)) + 100 * abs(x[0] - n[t]))
                pool = byk[kk]
            pick.append(pool[rng.randrange(len(pool))])
        out.append(pick)
    return out


def length_position(lines):
    """P(line-final | the word is in the bottom third of the length
    distribution) over the same for the top third.  Above 1 means short words
    end lines; below 1 means long words do.  A line filled to a margin puts long
    words at the break, because a long word that fits leaves no room for the
    next one; a writer who stops the line himself need not."""
    toks = [w for L in lines for w in L]
    if not toks:
        return None
    lens = sorted(len(w) for w in toks)
    lo = lens[len(lens) // 3]
    hi = lens[2 * len(lens) // 3]
    fin = [L[-1] for L in lines if L]
    intc = [w for L in lines for w in L[:-1]]
    def rate(pred):
        a = sum(1 for w in fin if pred(w))
        b = sum(1 for w in intc if pred(w))
        return (a / (a + b)) if (a + b) else None
    short = rate(lambda w: len(w) <= lo)
    long_ = rate(lambda w: len(w) >= hi)
    return dict(cut_lo=lo, cut_hi=hi, p_lf_short=short, p_lf_long=long_,
                ratio=(short / long_) if (short and long_) else None)


def stem_within_suffix(lines, cut=CUT, min_n=5):
    """The stem test inside one ending family: among types that share a final
    bigram, do the class members have an existing stem more often than the
    non-members?  If the whole stem effect is the ending family, the two rates
    are equal."""
    n, k = type_table(lines)
    types = set(n)

    def has_stem(t):
        return (len(t) > 2 and t[:-1] in types) or (len(t) > 3 and t[:-2] in types)
    out = {}
    fams = Counter(t[-2:] for t in n)
    for suf, cnt in fams.most_common(12):
        if cnt < 40:
            continue
        ts = [t for t in n if t[-2:] == suf]
        cls = [t for t in ts if k[t] / n[t] >= cut]
        oth = [t for t in ts if k[t] / n[t] < cut]
        if len(cls) < min_n or len(oth) < min_n:
            continue
        out[suf] = dict(cls=len(cls), cls_stem=sum(has_stem(t) for t in cls) / len(cls),
                        other=len(oth),
                        other_stem=sum(has_stem(t) for t in oth) / len(oth))
    return out
