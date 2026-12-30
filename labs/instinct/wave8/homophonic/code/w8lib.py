#!/usr/bin/env python3
"""Wave 8 lane B: the library for testing a homophonic word-level cipher.

The only cipher wave 7 left standing is: a smaller underlying vocabulary, a few
extra written forms for the frequent types, and a line-local rule choosing among
the forms.  This module makes that hypothesis runnable, so it can be scored
instead of asserted.

Nothing here is re-implemented where the branch already has code.  The parse,
the corpus construction and the thirteen corpus-level features are imported from
wave 4 / wave 5 / wave 6; the only new code is the cipher itself and the
statistics that can see it.

    import w8lib as L
    zl = L.load_voynich('ZL')          # [[word, ...], ...] 2,467 lines
    f  = L.features(zl)                # the wave-6 feature set, validated
"""
import itertools
import json
import math
import os
import random
import re
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
W8 = os.path.abspath(os.path.join(HERE, '..'))
LAB = os.path.abspath(os.path.join(W8, '..', '..'))          # labs/instinct
ROOT = os.path.abspath(os.path.join(LAB, '..', '..'))
DATA = os.path.join(W8, 'data')
TAB = os.path.join(W8, 'tables')

sys_paths = [
    os.path.join(LAB, 'wave4', 'generator', 'code'),
    os.path.join(LAB, 'wave5', 'discriminator'),
]
import sys
for p in sys_paths:
    if p not in sys.path:
        sys.path.insert(0, p)
import vmetrics as VM          # noqa: E402
import corpus_disc as CD       # noqa: E402

N_TOKENS = 23143               # the manuscript's Currier B prose token count
N_PAGES = 82

SRC_W6 = os.path.join(LAB, 'wave6', 'fingerprint', 'data', 'sources')
SRC_W7 = os.path.join(LAB, 'wave7', 'genre', 'data', 'sources')

# the nine real languages of wave 6 plus the fifteen non-narrative corpora of
# wave 7 lane B: 23 real texts, all cut to the manuscript's size and structure
REAL_W6 = ['latin_conf', 'italian', 'german_effi', 'german_prozess', 'spanish',
           'english_pp', 'arabic', 'hebrew']
REAL_W7 = ['english_herbal', 'english_index', 'english_law', 'english_med',
           'english_recipes', 'english_recipes2', 'english_tech', 'german_pharm',
           'german_recipes', 'italian_recipes', 'latin_agri', 'latin_arch',
           'latin_law', 'latin_nat', 'latin_recipes']

# the three that are used as forward-simulation bases, one per language family,
# chosen because their inventories bracket the manuscript's
BASES = ['latin_nat', 'german_effi', 'english_tech', 'italian']


# ---------------------------------------------------------------------------
# corpora
# ---------------------------------------------------------------------------

def load_voynich(which='ZL'):
    c = CD.corpora()
    if which == 'ZL':
        pages, order = c['real'], c['order']
    else:
        pages, order = c['it'], c['it_order']
    return [list(L) for p in order for L in pages[p]]


def _cut(lines, n=N_TOKENS):
    out, acc = [], 0
    for L in lines:
        if acc + len(L) <= n:
            out.append(list(L)); acc += len(L)
        else:
            k = n - acc
            if k > 0:
                out.append(list(L[:k])); acc = n
            break
        if acc >= n:
            break
    return out


def load_real(tag):
    """A real corpus, cut to the manuscript's token count from its middle."""
    if tag in REAL_W6:
        path = os.path.join(SRC_W6, tag + '.txt')
    else:
        path = os.path.join(SRC_W7, tag + '.txt')
    L = [ln.split() for ln in open(path, encoding='utf-8') if ln.strip()]
    tot = sum(len(x) for x in L)
    off = max(0, (tot - N_TOKENS) // 2)
    acc, start = 0, 0
    for i, x in enumerate(L):
        if acc >= off:
            start = i
            break
        acc += len(x)
    return _cut(L[start:])


def all_real():
    return REAL_W6 + REAL_W7


# ---------------------------------------------------------------------------
# features (validated against corpus_disc.features)
# ---------------------------------------------------------------------------

def paginate(lines, n_pages=N_PAGES):
    tot = sum(len(L) for L in lines)
    target = tot / n_pages
    pages, cur, acc = [], [], 0
    for L in lines:
        cur.append(L); acc += len(L)
        if acc >= target * (len(pages) + 1) and len(pages) < n_pages - 1:
            pages.append(cur); cur = []
    if cur:
        pages.append(cur)
    return pages


def features(lines):
    """The wave-6 thirteen, plus doubleton and tripleton share."""
    pages = paginate(lines)
    order = list(range(len(pages)))
    pg = {i: pages[i] for i in order}
    f = CD.features(pg, order)
    cnt = Counter(w for L in lines for w in L)
    T = len(cnt)
    f['doubleton_share'] = sum(1 for v in cnt.values() if v == 2) / T
    f['tripleton_share'] = sum(1 for v in cnt.values() if v == 3) / T
    f['tokens'] = sum(len(L) for L in lines)
    f['lines'] = len(lines)
    return f


# ---------------------------------------------------------------------------
# the homophonic cipher
# ---------------------------------------------------------------------------

GLYPHS = 'abcdefghijklmnopqrstuvwxyz'


def _make_form(base, existing, rng, mode):
    """A new surface form for `base`, unique against `existing`."""
    for _ in range(200):
        if mode == 'variant':
            if len(base) < 2:
                continue
            r = rng.random()
            if r < 0.5:
                i = rng.randrange(len(base))
                s = base[:i] + rng.choice(GLYPHS) + base[i + 1:]
            elif r < 0.8:
                i = rng.randrange(len(base) + 1)
                s = base[:i] + rng.choice(GLYPHS) + base[i:]
            else:
                i = rng.randrange(len(base))
                s = base[:i] + base[i + 1:]
        elif mode == 'random':
            n = max(2, len(base) + rng.choice((-1, 0, 0, 1)))
            s = ''.join(rng.choice(GLYPHS) for _ in range(n))
        elif mode == 'onset':
            # the sandhi-compatible variant: a form that differs only in its
            # onset, which is the one place a homophone could manufacture the
            # qo- association wave 4 measured
            if base.startswith('qo'):
                s = base[2:]
            elif base.startswith('o'):
                s = base[1:]
            else:
                s = 'qo' + base
            if len(s) < 2:
                continue
        else:
            raise ValueError(mode)
        if s not in existing:
            return s
    return None


def expand(lines, M=20, k=2, rule='line', form='variant', seed=1, skew=None):
    """Apply the homophonic cipher to a corpus.

    M      how many of the most frequent types receive extra forms
    k      how many surface forms each of them has
    rule   'line'     one form per line, deterministic on the line index
           'token'    a fresh uniform draw per token (free variation)
           'position' form index = token position in the line, mod k
    form   how a new surface form is built
    skew   optional list of k weights for the 'line' and 'token' rules
    """
    rng = random.Random(seed)
    cnt = Counter(w for L in lines for w in L)
    top = [w for w, _ in cnt.most_common(M) if k > 1]
    existing = set(cnt)
    forms = {}
    for w in top:
        got = [w]
        for _ in range(k - 1):
            f = _make_form(w, existing, rng, form)
            if f is None and form != 'random':
                f = _make_form(w, existing, rng, 'random')
            if f is None:
                break
            existing.add(f)
            got.append(f)
        forms[w] = got
    wts = skew or [1.0] * k

    def pick(idx):
        if not skew:
            return idx % k
        r = rng.random() * sum(wts)
        acc = 0.0
        for i, x in enumerate(wts):
            acc += x
            if r <= acc:
                return i
        return k - 1

    out = []
    for li, L in enumerate(lines):
        new = []
        for ti, w in enumerate(L):
            if w not in forms:
                new.append(w); continue
            g = forms[w]
            if rule == 'line':
                new.append(g[pick(li) % len(g)])
            elif rule == 'position':
                new.append(g[ti % len(g)])
            elif rule == 'token':
                new.append(g[pick(rng.randrange(10 ** 9)) % len(g)])
            else:
                raise ValueError(rule)
        out.append(new)
    return out


# ---------------------------------------------------------------------------
# statistics that can see a line-local state
# ---------------------------------------------------------------------------

def line_sets(lines):
    ls = defaultdict(set)
    for i, L in enumerate(lines):
        for w in set(L):
            ls[w].add(i)
    return ls


def cooc_top(lines, ntop=20):
    """Zero-co-occurrence pairs among the ntop most frequent types."""
    cnt = Counter(w for L in lines for w in L)
    top = [w for w, _ in cnt.most_common(ntop)]
    ls = line_sets(lines)
    z = 0
    tot = 0
    pairs = []
    for a, b in itertools.combinations(top, 2):
        tot += 1
        if not (ls[a] & ls[b]):
            z += 1
            pairs.append([a, b])
    return dict(ntop=ntop, pairs=tot, zero=z, zero_pairs=pairs)


def max_disjoint_count(lines, w, mincount=1):
    """Largest count among types that never share a line with `w`."""
    cnt = Counter(x for L in lines for x in L)
    ls = line_sets(lines)
    A = ls[w]
    best, bestw = 0, None
    for v, c in cnt.items():
        if v == w or c < mincount:
            continue
        if not (A & ls[v]) and c > best:
            best, bestw = c, v
    return best, bestw


def capacity(lines, w, mincount=10):
    """An upper bound on how many of `w`'s tokens a line-local cipher could hide.

    The forms of one underlying word partition the lines where it occurs, so a
    sibling form must be line-disjoint from `w` and from every other sibling.
    Greedy maximum-weight set of mutually line-disjoint types, each disjoint
    from `w`, restricted to types with count >= mincount (a sibling below that
    is not concealing anything).
    """
    cnt = Counter(x for L in lines for x in L)
    ls = line_sets(lines)
    A = set(ls[w])
    cand = [(c, v) for v, c in cnt.items()
            if v != w and c >= mincount and not (A & ls[v])]
    cand.sort(reverse=True)
    used = set()
    total = 0
    picked = []
    for c, v in cand:
        if ls[v] & used:
            continue
        used |= ls[v]
        total += c
        picked.append(v)
    return total, cnt[w], picked


def excess_zero_pairs(lines, thr=10, emin=4.0):
    """Zero-co-occurrence pairs among frequent types, against a Poisson null."""
    cnt = Counter(w for L in lines for w in L)
    NL = len(lines)
    ls = line_sets(lines)
    big = [w for w, c in cnt.items() if c >= thr]
    n = z = 0
    exp = 0.0
    for a, b in itertools.combinations(big, 2):
        E = len(ls[a]) * len(ls[b]) / NL
        if E >= emin:
            n += 1
            exp += math.exp(-E)
            if not (ls[a] & ls[b]):
                z += 1
    return dict(threshold=thr, emin=emin, types=len(big), pairs=n, zero=z,
                expected=round(exp, 2), ratio=round(z / exp, 2) if exp else None)


def disjoint_matching(lines, ntop=40):
    """Maximum matching on the line-disjoint graph among the ntop types.

    A line-local cipher with k = 2 needs one line-disjoint partner per expanded
    type, so this is the number of types it could expand at all at the top.
    """
    cnt = Counter(w for L in lines for w in L)
    top = [w for w, _ in cnt.most_common(ntop)]
    ls = line_sets(lines)
    adj = {a: set() for a in top}
    for a, b in itertools.combinations(top, 2):
        if not (ls[a] & ls[b]):
            adj[a].add(b)
            adj[b].add(a)
    match = {}
    def try_aug(u, seen):
        for v in adj[u]:
            if v in seen:
                continue
            seen.add(v)
            if v not in match or try_aug(match[v], seen):
                match[v] = u
                match[u] = v
                return True
        return False
    size = 0
    for u in top:
        if u not in match:
            if try_aug(u, set()):
                size += 1
    return dict(ntop=ntop, matching=size, pairs=[[a, match[a]] for a in top if a in match and a < match[a]])


def equal_rate_pairs(lines, ntop=40, seed=5):
    """Held-out test of the equal-rate prediction.

    A homophonic cipher gives k forms of one word equal expected counts.  Fit
    the best pairing of the top ntop types by count on half A, then measure how
    equal those pairs are on half B, against a random-pairing null.
    """
    toks = [w for L in lines for w in L]
    half = len(toks) // 2
    A = Counter(toks[:half]); B = Counter(toks[half:])
    top = [w for w, _ in Counter(toks).most_common(ntop)]
    rng = random.Random(seed)
    best, bestv = None, 1e9
    for _ in range(4000):
        order = top[:]
        rng.shuffle(order)
        v = 0.0
        for i in range(0, ntop - 1, 2):
            a, b = order[i], order[i + 1]
            v += abs(math.log((A[a] + .5) / (A[b] + .5)))
        if v < bestv:
            bestv, best = v, order
    def score(order):
        v = []
        for i in range(0, ntop - 1, 2):
            a, b = order[i], order[i + 1]
            v.append(abs(math.log((B[a] + .5) / (B[b] + .5))))
        return float(np.mean(v))
    obs = score(best)
    null = []
    for _ in range(2000):
        order = top[:]
        rng.shuffle(order)
        null.append(score(order))
    null = np.array(null)
    return dict(ntop=ntop, heldout=round(obs, 4), null_mean=round(float(null.mean()), 4),
                null_sd=round(float(null.std()), 4),
                z=round(float((obs - null.mean()) / null.std()), 2))


# ---------------------------------------------------------------------------
# context profiles, for the free-variation version
# ---------------------------------------------------------------------------

def context_profile(lines, w, topn=40):
    """Distribution of a type over (previous word, next word, position bucket)."""
    cnt = Counter(x for L in lines for x in L)
    vocab = [x for x, _ in cnt.most_common(topn)]
    idx = {x: i for i, x in enumerate(vocab)}
    K = len(vocab) + 2
    prev = np.zeros(K)
    nxt = np.zeros(K)
    pos = np.zeros(5)
    n = 0
    for L in lines:
        nL = len(L)
        for i, x in enumerate(L):
            if x != w:
                continue
            n += 1
            p = idx.get(L[i - 1], K - 1) if i > 0 else K - 2
            q = idx.get(L[i + 1], K - 1) if i + 1 < nL else K - 2
            prev[p] += 1
            nxt[q] += 1
            pos[min(4, int(5 * i / max(1, nL)))] += 1
    if n == 0:
        return None
    prev /= prev.sum(); nxt /= nxt.sum(); pos /= pos.sum()
    return np.concatenate([prev, nxt, pos]), n


def js(p, q):
    m = 0.5 * (p + q)
    def kl(a, b):
        mask = a > 0
        return float(np.sum(a[mask] * np.log2(a[mask] / b[mask])))
    return 0.5 * kl(p, m) + 0.5 * kl(q, m)


def exchangeability(lines, ntop=30, topn=40):
    """The closest pair of context profiles among the top types, and the count
    of pairs indistinguishable at 0.01 bits."""
    cnt = Counter(w for L in lines for w in L)
    top = [w for w, _ in cnt.most_common(ntop)]
    profs = {}
    for w in top:
        r = context_profile(lines, w, topn)
        if r:
            profs[w] = r[0]
    keys = [w for w in top if w in profs]
    best = (9e9, None)
    near = 0
    vals = []
    for a, b in itertools.combinations(keys, 2):
        d = js(profs[a], profs[b])
        vals.append(d)
        if d < best[0]:
            best = (d, [a, b])
        if d < 0.01:
            near += 1
    return dict(ntop=ntop, pairs=len(vals), min_js=round(best[0], 4),
                min_pair=best[1], pairs_below_0_01=near,
                median_js=round(float(np.median(vals)), 4))


# ---------------------------------------------------------------------------
# io
# ---------------------------------------------------------------------------

def save(name, obj):
    os.makedirs(DATA, exist_ok=True)
    with open(os.path.join(DATA, name), 'w') as fh:
        json.dump(obj, fh, indent=1, default=str)


def write_csv(name, header, rows):
    os.makedirs(TAB, exist_ok=True)
    with open(os.path.join(TAB, name), 'w', newline='') as fh:
        import csv
        w = csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
