#!/usr/bin/env python3
"""Wave 9 lane B: the doubleton deficit.

The manuscript's doubleton share - the fraction of its types that occur
exactly twice - is 0.1091, and the lowest of twenty-four real corpora at the
same size is 0.1208.  Wave 7's genre control withdrew every other inventory
anomaly and left this one; wave 8 showed a homophonic cipher only relocates it.
This module is the instrument for asking where in the count distribution the
deficit sits, how much of it is a sampling effect, and which process reproduces
it.

Nothing is re-implemented where the branch already has code.  The transcriptions,
the twenty-four real corpora, their size-and-page construction and the thirteen
corpus features come from wave 4 / wave 5 / wave 6 through wave 8's library.

    import w9lib as W9
    C = W9.corpora()                 # 24 real + ZL3b + IT2a, all at 23,143 tokens
    W9.count_stats(C['voynich'])     # tokens, types, n_k, hapax, doubleton, kink
"""
import os
import random
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
W9 = os.path.abspath(os.path.join(HERE, '..'))
LAB = os.path.abspath(os.path.join(W9, '..', '..'))
W8LIB = os.path.join(LAB, 'wave8', 'homophonic', 'code')
if W8LIB not in sys.path:
    sys.path.insert(0, W8LIB)
import w8lib as L                      # noqa: E402
import corpus_disc as CD               # noqa: E402
import vparse                          # noqa: E402

DATA = os.path.join(W9, 'data')
TAB = os.path.join(W9, 'tables')

N = L.N_TOKENS                         # 23,143
NPAGES = L.N_PAGES                     # 82
NSEC = 8                               # sections: 8 blocks of ~2,893 tokens
NTOK_IT = 22822

# the twenty-four real corpora: wave 6's nine (the Latin control, Caesar, is
# rebuilt from the Latin Library html through wave 5's own loader, so it is the
# same corpus wave 7 scored) plus wave 7's fifteen non-narrative texts
REAL = ['latin_caesar'] + L.REAL_W6 + L.REAL_W7

MANU = ['voynich', 'it2a']


# ---------------------------------------------------------------------------
# corpora
# ---------------------------------------------------------------------------

def _caesar():
    html = [os.path.join(os.path.dirname(CD.__file__), 'latin', 'gall%d.html' % i)
            for i in range(1, 9)]
    pages = CD.latin_pages(html)
    return L._cut([ln for p in sorted(pages) for ln in pages[p]])


_CACHE = {}


def corpora(which=None):
    """{tag: [[word, ...], ...]}, every real corpus at the manuscript's size."""
    if not _CACHE:
        _CACHE['voynich'] = L.load_voynich('ZL')
        _CACHE['it2a'] = L.load_voynich('IT')
        _CACHE['latin_caesar'] = _caesar()
        for t in L.all_real():
            _CACHE[t] = L.load_real(t)
    if which:
        return {t: _CACHE[t] for t in which}
    return dict(_CACHE)


def full_texts():
    """The whole token stream of each real source, before the 23,143-token cut.

    The window null has to be drawn from something larger than the comparison
    size, so it uses the sources themselves rather than the cut corpora.
    """
    import glob
    src6 = os.path.join(LAB, 'wave6', 'fingerprint', 'data', 'sources')
    src7 = os.path.join(LAB, 'wave7', 'genre', 'data', 'sources')
    out = {'latin_caesar': tokens(_caesar())}
    for t in L.REAL_W6 + L.REAL_W7:
        path = os.path.join(src6 if t in L.REAL_W6 else src7, t + '.txt')
        out[t] = [w for ln in open(path, encoding='utf-8') if ln.strip() for w in ln.split()]
    return out


def tokens(lines):
    return [w for ln in lines for w in ln]


def reline(flat, lines):
    """Rebuild a line list with the same line lengths from a flat token list."""
    out, i = [], 0
    for ln in lines:
        out.append(flat[i:i + len(ln)])
        i += len(ln)
    return out


# ---------------------------------------------------------------------------
# the count distribution
# ---------------------------------------------------------------------------

def count_stats(lines, kmax=12):
    """The full count distribution and the three derived shape statistics.

    kink is the log of n2 minus the mean of the logs of n1 and n3: it is
    positive when doubletons are in excess of a smooth interpolation between
    its two neighbours and negative when they are in deficit.  It is local by
    construction, which is the point - a shift of the whole rare end moves
    n1 and n3 with n2 and leaves it alone.
    """
    t = tokens(lines)
    cnt = Counter(t)
    T = len(cnt)
    nk = {k: sum(1 for v in cnt.values() if v == k) for k in range(1, kmax + 1)}
    out = dict(tokens=len(t), types=T)
    for k in range(1, kmax + 1):
        out['n%d' % k] = nk[k]
        out['s%d' % k] = nk[k] / T
    out['n13'] = sum(1 for v in cnt.values() if v >= 13)
    out['s13'] = out['n13'] / T
    out['hapax'] = nk[1] / T
    out['doubleton'] = nk[2] / T
    out['tripleton'] = nk[3] / T
    out['r21'] = nk[2] / nk[1]
    out['r32'] = nk[3] / nk[2]
    out['r43'] = nk[4] / nk[3] if nk[3] else float('nan')
    out['kink'] = float(np.log(nk[2]) - 0.5 * (np.log(nk[1]) + np.log(nk[3])))
    fr = [v for _, v in cnt.most_common(1000)]
    x = np.log10(np.arange(1, len(fr) + 1))
    y = np.log10(np.array(fr, dtype=float))
    out['zipf'] = float(np.polyfit(x, y, 1)[0])
    out['top10'] = 100 * sum(v for _, v in cnt.most_common(10)) / len(t)
    return out


def quick_stats(flat, npages=NPAGES, nsec=NSEC):
    """The statistics the simulations are scored on, from a flat token list."""
    cnt = Counter(flat)
    T = len(cnt)
    nk = {k: sum(1 for v in cnt.values() if v == k) for k in range(1, 7)}
    n = len(flat)
    out = dict(tokens=n, types=T, hapax=nk[1] / T, doubleton=nk[2] / T,
               tripleton=nk[3] / T, k4=nk[4] / T, k5=nk[5] / T, k6=nk[6] / T,
               r21=nk[2] / nk[1], r32=nk[3] / nk[2],
               kink=float(np.log(nk[2]) - 0.5 * (np.log(nk[1]) + np.log(nk[3]))))
    fr = [v for _, v in cnt.most_common(1000)]
    x = np.log10(np.arange(1, len(fr) + 1))
    y = np.log10(np.array(fr, dtype=float))
    out['zipf'] = float(np.polyfit(x, y, 1)[0])
    out['top10'] = 100 * sum(v for _, v in cnt.most_common(10)) / n
    out['pg_ratio'] = clustering(flat, npages)['ratio']
    out['sec_ratio'] = clustering(flat, nsec)['ratio']
    return out


# ---------------------------------------------------------------------------
# where the rare types recur: the clustering spectrum
# ---------------------------------------------------------------------------

def _block_sizes(n, nb):
    sizes = Counter(i * nb // n for i in range(n))
    return sizes


def clustering(flat, nb):
    """How often a doubleton's two occurrences fall in the same block.

    `ratio` is observed over chance, where chance is the same-block
    probability for two independent draws under the corpus's own block sizes.
    It is the size-free form of the statistic: 1.0 means the two occurrences
    are placed independently, and a real text's topical clumping puts it well
    above 1.
    """
    n = len(flat)
    sizes = _block_sizes(n, nb)
    exp = sum(s * (s - 1) / 2 for s in sizes.values()) / (n * (n - 1) / 2)
    cnt = Counter(flat)
    where = defaultdict(set)
    for i, w in enumerate(flat):
        where[w].add(i * nb // n)
    dbl = [w for w, c in cnt.items() if c == 2]
    obs = sum(1 for w in dbl if len(where[w]) == 1)
    return dict(blocks=nb, block_tokens=round(n / nb, 1), expected=exp,
                doubletons=len(dbl), same=obs,
                same_share=obs / len(dbl) if dbl else 0.0,
                ratio=obs / (len(dbl) * exp) if dbl else 0.0)


def page_split(flat, nb=NPAGES):
    """The decisive split: types that recur inside one block vs only across.

    A: types with count >= 2 that occur at least twice inside one block.
    B: types with count >= 2 whose every occurrence is in a different block.
    Also splits the doubletons themselves into same-block and cross-block.
    """
    n = len(flat)
    bid = [i * nb // n for i in range(n)]
    cnt = Counter(flat)
    per = defaultdict(Counter)
    for i, w in enumerate(flat):
        per[w][bid[i]] += 1
    A = [w for w, c in cnt.items() if c >= 2 and max(per[w].values()) >= 2]
    B = [w for w, c in cnt.items() if c >= 2 and max(per[w].values()) == 1]
    dbl = [w for w, c in cnt.items() if c == 2]
    same = [w for w in dbl if max(per[w].values()) >= 2]
    def dist(ws):
        cc = Counter(cnt[w] for w in ws)
        return {k: cc.get(k, 0) for k in range(2, 7)}, len(ws)
    da, na = dist(A)
    db, nb_ = dist(B)
    return dict(types=len(cnt), A=na, B=nb_, A_share=na / len(cnt),
                B_share=nb_ / len(cnt), A_dist=da, B_dist=db,
                A_mean=float(np.mean([cnt[w] for w in A])) if A else 0.0,
                B_mean=float(np.mean([cnt[w] for w in B])) if B else 0.0,
                A_blocks=float(np.mean([len(per[w]) for w in A])) if A else 0.0,
                B_blocks=float(np.mean([len(per[w]) for w in B])) if B else 0.0,
                doubletons=len(dbl), dbl_same=len(same),
                dbl_same_share=len(same) / len(dbl) if dbl else 0.0)


# ---------------------------------------------------------------------------
# windows and size
# ---------------------------------------------------------------------------

def windows(flat, size, k=20):
    """k contiguous windows of `size`, spread evenly over the token stream."""
    if len(flat) <= size:
        return [flat]
    starts = sorted({int(x) for x in np.linspace(0, len(flat) - size, k)})
    return [flat[s:s + size] for s in starts]


# ---------------------------------------------------------------------------
# the candidate processes
# ---------------------------------------------------------------------------

def _fresh(counter, base):
    """A unique synthetic type, alphabet-safe so features stay computable."""
    counter[0] += 1
    c = counter[0]
    s = ''
    while c:
        s = chr(97 + c % 26) + s
        c //= 26
    return base + 'zq' + s


def suppress(flat, nb, q, seed=1, minper=2):
    """Break within-block repetition of rare types at rate q.

    The inverse of a block-local pool: every type that occurs `minper` or more
    times inside one block keeps its first occurrence there and has the rest
    rewritten as fresh types with probability q.  Applying it to a real corpus
    asks what that corpus's block-local vocabulary is worth to its doubleton
    count.
    """
    rng = random.Random(seed)
    n = len(flat)
    bid = [i * nb // n for i in range(n)]
    occ = defaultdict(list)
    for i, (w, b) in enumerate(zip(flat, bid)):
        occ[(b, w)].append(i)
    new = list(flat)
    ctr = [0]
    for (b, w), idx in occ.items():
        if len(idx) < minper:
            continue
        if rng.random() < q:
            for i in idx[1:]:
                new[i] = _fresh(ctr, w)
    return new


def one_off(flat, phi, seed=1):
    """A class of tokens that are unique by nature: names, labels, one-offs.

    A fraction phi of token positions is replaced by a fresh type, so each
    contributes exactly one hapax and removes a token from whatever type held
    that position.
    """
    rng = random.Random(seed)
    idx = list(range(len(flat)))
    rng.shuffle(idx)
    new = list(flat)
    ctr = [0]
    for i in idx[:int(round(phi * len(flat)))]:
        new[i] = _fresh(ctr, flat[i])
    return new


def respell(flat, q, seed=1, maxcount=5):
    """A copyist whose source had a larger vocabulary: free form variation.

    Every occurrence of a type used `maxcount` times or fewer is independently
    rewritten as a fresh form with probability q.  A type used twice survives
    as a doubleton only if both occurrences keep the same form, so the rare end
    thins out at a rate that grows with the count.
    """
    rng = random.Random(seed)
    cnt = Counter(flat)
    new = list(flat)
    ctr = [0]
    for i, w in enumerate(flat):
        if cnt[w] <= maxcount and rng.random() < q:
            new[i] = _fresh(ctr, w)
    return new


# ---------------------------------------------------------------------------
# io
# ---------------------------------------------------------------------------

def save(name, obj):
    os.makedirs(DATA, exist_ok=True)
    import json
    with open(os.path.join(DATA, name), 'w') as fh:
        json.dump(obj, fh, indent=1, default=str)


def csv(name, header, rows):
    os.makedirs(TAB, exist_ok=True)
    import csv as _csv
    with open(os.path.join(TAB, name), 'w', newline='') as fh:
        w = _csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow(r)


def envelope(rows, key, manu=('voynich', 'it2a')):
    """ZL, IT2a, the real range and the manuscript's rank on one statistic."""
    real = [rows[t][key] for t in rows if t not in manu]
    zl = rows['voynich'][key]
    return dict(key=key, zl=zl, it=rows['it2a'][key], real_min=min(real),
                real_max=max(real), real_median=float(np.median(real)),
                rank=int(sum(1 for v in real if v < zl)) + 1, of=len(real) + 1,
                inside=min(real) <= zl <= max(real))
