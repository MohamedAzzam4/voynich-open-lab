"""Wave 5 lane A: shared machinery for the phrase-reuse / lexical-concentration lane.

Corpus handling reuses the branch's corrected IVTFF parse and metric definitions from
labs/instinct/wave4/generator/code (vparse.py, vmetrics.py) so every number here is on
the same parse and the same definitions as wave 4. Nothing in this file re-implements
the parse.

Currier B prose only (locus type P), pages and lines as the file orders them.
"""
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
W4 = os.path.abspath(os.path.join(HERE, '..', '..', '..', 'wave4', 'generator', 'code'))
if W4 not in sys.path:
    sys.path.insert(0, W4)
import vparse                      # noqa: E402
import vmetrics as VM              # noqa: E402
import wave4 as W4G                # noqa: E402

REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..', '..'))
ZL = os.path.join(REPO, 'data', 'ZL3b-n.txt')
IT = os.path.join(REPO, 'data', 'IT2a-n.txt')


# ---------------------------------------------------------------------------
# corpus
# ---------------------------------------------------------------------------

def load(path, lang='B'):
    """Currier B prose pages in file order: page, section, hand, quire, lines.

    Each line is dict(words, locus, typ).  Metadata comes from the page's own header
    and '#' comment lines; IT2a has none, so pass meta= from ZL3b.
    """
    pages, order = vparse.parse(path)
    out = []
    for k in order:
        p = pages[k]
        if lang is not None and p['lang'] != lang:
            continue
        lines = [dict(words=L['words'], locus=L['locus'], typ=L['typ'])
                 for L in p['lines'] if L['words']]
        if not any(L['typ'] == 'P' for L in lines):
            continue
        out.append(dict(page=k, section=p['illus'], hand=p['hand'], quire=p['quire'],
                        lang=p['lang'], lines=lines))
    return out


def attach_meta(pages, ref):
    """IT2a carries no Currier/hand/quire comments: carry them across by page id."""
    m = {p['page']: p for p in ref}
    for p in pages:
        r = m.get(p['page'])
        if r:
            p['section'] = r['section']
            p['hand'] = r['hand']
            p['quire'] = r['quire']
            p['lang'] = r['lang']
    return pages


def prose_lines(pages):
    return [L['words'] for p in pages for L in p['lines'] if L['typ'] == 'P' and L['words']]


def page_prose(pages):
    """[(page_dict, [word-lists])] for pages with prose."""
    out = []
    for p in pages:
        ws = [L['words'] for L in p['lines'] if L['typ'] == 'P' and L['words']]
        if ws:
            out.append((p, ws))
    return out


# ---------------------------------------------------------------------------
# n-gram occurrences and the excess split
# ---------------------------------------------------------------------------

LEVELS = ['overlap', 'adjacent', 'within_line', 'within_page', 'within_quire', 'cross_quire']


def occurrences(pp, k=3):
    """type -> [(page_index, line_index, start_index)] over within-line k-grams."""
    occ = defaultdict(list)
    for pi, (p, ws) in enumerate(pp):
        for li, L in enumerate(ws):
            for i in range(len(L) - k + 1):
                occ[tuple(L[i:i + k])].append((pi, li, i))
    return occ


def _level(a, b, quire, k):
    if a[0] == b[0]:
        if a[1] == b[1]:
            gap = b[2] - a[2]
            return 'overlap' if gap < k else ('adjacent' if gap == k else 'within_line')
        return 'within_page'
    return 'within_quire' if quire[a[0]] == quire[b[0]] else 'cross_quire'


def split_excess(pp, k=3):
    """Decompose the repeated-k-gram excess by where each repeat's nearest earlier
    occurrence sits.  Returns types, excess-by-level, types-by-tightest-level."""
    occ = occurrences(pp, k)
    quire = {i: p['quire'] for i, (p, ws) in enumerate(pp)}
    rep = {t: sorted(v) for t, v in occ.items() if len(v) >= 2}
    excess = Counter()
    tight = Counter()
    for t, v in rep.items():
        lvls = {_level(a, b, quire, k) for a, b in zip(v, v[1:])}
        tight[[l for l in LEVELS if l in lvls][0]] += 1
        for a, b in zip(v, v[1:]):
            excess[_level(a, b, quire, k)] += 1
    return dict(types=len(occ), repeated=len(rep), excess=sum(excess.values()),
                excess_by_level=dict(excess), types_by_level=dict(tight),
                repeated_occurrences=sum(len(v) for v in rep.values()))


def rep_stats(lines, k=3):
    c = Counter()
    for L in lines:
        for i in range(len(L) - k + 1):
            c[tuple(L[i:i + k])] += 1
    rep = {t: n for t, n in c.items() if n >= 2}
    return len(rep), sum(n - 1 for n in rep.values()), len(c)


# ---------------------------------------------------------------------------
# nulls
# ---------------------------------------------------------------------------

def null_iid(lines, rng):
    pool = [w for L in lines for w in L]
    rng.shuffle(pool)
    out = []
    i = 0
    for L in lines:
        out.append(pool[i:i + len(L)])
        i += len(L)
    return out


def null_within_line(lines, rng):
    out = []
    for L in lines:
        x = L[:]
        rng.shuffle(x)
        out.append(x)
    return out


def null_within_page(pp, rng):
    """Keeps each page's own word multiset and its line lengths: the 'the writer
    prefers these words on this page' null."""
    out = []
    for p, ws in pp:
        pool = [w for L in ws for w in L]
        rng.shuffle(pool)
        i = 0
        for L in ws:
            out.append(pool[i:i + len(L)])
            i += len(L)
    return out


def null_markov(lines, rng, alpha=20.0):
    """First-order word chain fitted to the same corpus, weighted backoff to the
    unigram table.  The strongest lexical-dependence null the corpus's own bigram
    table supports."""
    uni = Counter(w for L in lines for w in L)
    N = sum(uni.values())
    vocab = sorted(uni)
    wts = [uni[w] for w in vocab]
    big = defaultdict(Counter)
    for L in lines:
        for a, b in zip(L, L[1:]):
            big[a][b] += 1
    tot = {a: sum(c.values()) for a, c in big.items()}
    start = [L[0] for L in lines]
    out = []
    for L in lines:
        o = [rng.choice(start)]
        for _ in range(len(L) - 1):
            a = o[-1]
            n = tot.get(a, 0)
            if n == 0 or rng.random() < alpha / (n + alpha):
                o.append(rng.choices(vocab, weights=wts)[0])
            else:
                c = big[a]
                ks = list(c)
                o.append(rng.choices(ks, weights=[c[k] for k in ks])[0])
        out.append(o)
    return out


# ---------------------------------------------------------------------------
# self-citation
# ---------------------------------------------------------------------------

def seen_share(pp, k=3):
    """For every k-gram occurrence beyond the first of its type, how many of its k
    words had already been used earlier on the same page."""
    occ = occurrences(pp, k)
    hist = Counter()
    for t, v in occ.items():
        if len(v) < 2:
            continue
        for pi, li, i in v[1:]:
            seen = set()
            for lj in range(li + 1):
                L = pp[pi][1][lj]
                seen.update(L[:i] if lj == li else L)
            hist[sum(1 for w in t if w in seen)] += 1
    return dict(hist=dict(sorted(hist.items())), n=sum(hist.values()))
