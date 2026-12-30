#!/usr/bin/env python3
"""Wave 18 lane A: the rule-built generator arm, re-measured with the exact E.

Wave 12 lane B compared two arms on one statistic:

    assoc = sum over pairs with O >= 5 of  O * log2(O / E) / sum(O)

in bits per attested token, over adjacent in-line pairs, form-unrelated pairs
only, with E the expectation under a frequency-matched shuffle and the shuffle's
own value subtracted.  The manuscript read 1.68 and the rule-built generator
0.59, and the sentence the branch carried out of it was "the form generator sits
at the shuffle floor".

Wave 17 showed the 1.68 was made of arithmetic: E was a five-draw Monte Carlo
estimate of a small expectation, exactly zero for pairs expected under about
0.2, and with the closed-form E the manuscript reads 1.13 at the iid rung and
0.49 at the edge rung.  It did not re-measure the generator arm, so the 0.59 was
left standing in the data and withdrawn in the prose.

This module does that re-measurement and nothing else.  Same corpora, same
parse, same form split, same statistic, same thresholds, same rungs.  The only
thing that changes is the expectation, and then the null chain wave 17 built.

WHAT IS IMPORTED, AND WHAT IS NEW

Imported, unchanged:

    w12lib        corpora, vocab, the form split, wave 12's `dist_profile`
                  (used here only to reproduce the published numbers)
    wave4         `RuleGen`, the generator itself
    w10lib        the manuscript as pages
    w17blib       the exact expectations E_iid/E_section/E_page/E_line/E_edge,
                  the five rungs, `counts`, `wpm` and the shuffles

New here: the generator corpora carried with their page and section labels, so
the rungs can be run on a generated text exactly as they are run on a real one;
wave 12's five-shuffle E reproduced for the generator arm; and the ratio and
retention statistics that put the two arms in the cross-corpus frame.

Nothing here is a decipherment.  No number here says what a word means.

    import w18alib as A
    P = A.prep_gen('voynich', 'rulegen', seed=1)   # the generator, with labels
    B.chain(P, reps=200)                           # the same five rungs
"""
import json
import os
import random
import sys
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LANE = os.path.abspath(os.path.join(HERE, '..'))
LAB = os.path.abspath(os.path.join(LANE, '..', '..'))
_W17 = os.path.join(LAB, 'wave17', 'distributional', 'code')
if _W17 not in sys.path:
    sys.path.insert(0, _W17)
import w17blib as B                      # noqa: E402  exact E, the rungs, counts
import w12lib as W                       # noqa: E402  corpora, form split

W4 = W.W4                                # wave 4's RuleGen, reached through w12lib

DATA = os.path.join(LANE, 'data')
TAB = os.path.join(LANE, 'tables')
W12DATA = os.path.join(B.LAB, 'wave12', 'semantics', 'data', 'e02_dist.json')
MANU = ('voynich', 'it2a')
RUNGS = B.RUNGS


# ---------------------------------------------------------------------------
# the generator, carried with its page and section labels
# ---------------------------------------------------------------------------

def gen_manu(seed=1, tag='ZL'):
    """Wave 4's RuleGen on the manuscript's own page layout, page by page.

    Identical arithmetic to `w12lib.rulegen` - the same pages dict, the same
    layout, the same seed, the same RuleGen call - except that the lines come
    back with the page and section they were generated for instead of flattened.
    `check_manu` asserts the flattened text is the published surrogate.
    """
    pages = {}
    for p in W.manu_pages(tag):
        ls = [Ln for Ln in p['lines'] if Ln]
        if not ls:
            continue
        pages[p['page']] = dict(lines=ls, section=p['section'],
                                tokens=sum(len(x) for x in ls))
    layout = [(k, v['section'], v['tokens']) for k, v in pages.items()]
    g = W4.RuleGen(pages, seed=seed, inventory=True)
    gen = g.gen_corpus(layout)
    lines, sec, pg = [], [], []
    for i, k in enumerate(sorted(gen)):
        for Ln in gen[k]:
            if Ln:
                lines.append(Ln)
                sec.append(pages[k]['section'])
                pg.append(i)
    return dict(lines=lines, sec=sec, pg=pg)


def labels_arith(lines):
    """The branch's arithmetic page and section labels for an arbitrary text.

    Wave 9's and wave 10's construction, exactly as `w17blib.labels` applies it
    to a corpus that is not the manuscript: 82 page blocks cut at equal token
    counts and 5 contiguous section blocks over them.  A generated text has no
    real pages, so it gets the same construction a real corpus gets.
    """
    n_pages, n_sec = 82, 5
    tok = [len(Ln) for Ln in lines]
    tot = sum(tok)
    page_of = [i * n_pages // tot for i in range(tot)]
    pg, prev = [], 0
    for Ln in lines:
        pg.append(page_of[prev] if prev < tot else n_pages - 1)
        prev += len(Ln)
    keys = sorted(set(pg))
    idx = {k: j for j, k in enumerate(keys)}
    sec = [idx[p] * n_sec // len(keys) for p in pg]
    return sec, pg


def gen_real(tag, seed=1):
    """Wave 4's RuleGen fitted to a real corpus, on the arithmetic page layout.

    `w12lib.rulegen_for` unchanged, plus the labels that corpus gets: its own
    real pages if it is the manuscript, `labels_arith` otherwise.  Wave 12's
    `surrogate()` sent every tag except voynich down this path, IT2a included,
    and this lane keeps that choice so the only change is the expectation.
    """
    lines = W.rulegen_for(W.corpora([tag])[tag], seed=seed)
    if tag in MANU:
        sec, pg = labels_arith(lines)
    else:
        sec, pg = B.labels(tag, lines)
    return dict(lines=lines, sec=sec, pg=pg)


def check_manu():
    """The generator text this lane uses is the one wave 12 measured."""
    out = {}
    for tag in MANU:
        zl = 'ZL' if tag == 'voynich' else 'IT'
        g = gen_manu(1, zl)
        ref = W.rulegen(1, zl)
        out[tag] = dict(identical=(g['lines'] == ref),
                        lines=len(g['lines']),
                        tokens=sum(len(x) for x in g['lines']))
    return out


# ---------------------------------------------------------------------------
# a corpus prepared the way w17blib.prep prepares one
# ---------------------------------------------------------------------------

def prep_lines(tag, lines, sec, pg):
    """`w17blib.prep`'s structure, built from given lines and labels.

    Same vocabulary cut (cmin = 5), same form mask over the type pairs, same
    off-diagonal mask.  Used for a generated text, which has no corpus tag of
    its own.
    """
    types, cnt = W.vocab(lines, 5)
    ix = {w: i for i, w in enumerate(types)}
    rel = B.form_mask(types)
    off = ~np.eye(len(types), dtype=bool)
    return dict(tag=tag, lines=lines, types=types, cnt=cnt, ix=ix, n=len(types),
                rel=rel, unrel=(~rel) & off, off=off, sec=sec, pg=pg,
                relined=False)


def prep_gen(tag, arm, seed=1):
    """'real' is the corpus itself; 'rulegen' is wave 4's generator on it."""
    if arm == 'real':
        return B.prep(tag)
    if arm != 'rulegen':
        raise ValueError(arm)
    if tag == 'voynich':
        g = gen_manu(seed, 'ZL')
    else:
        g = gen_real(tag, seed)
    return prep_lines('rulegen_%s_s%d' % (tag, seed), g['lines'], g['sec'], g['pg'])


# ---------------------------------------------------------------------------
# wave 12's expectation, reproduced
# ---------------------------------------------------------------------------

def e5_expectation(S, seed=11, reps=5, d=1):
    """Wave 12's E, exactly as `dist_profile` built it: one RNG, `reps`
    sequential shuffles, averaged."""
    lines = S['lines']
    lens = [len(Ln) for Ln in lines]
    pool = [w for Ln in lines for w in Ln]
    rng = random.Random(seed)
    acc = None
    for _ in range(reps):
        sh = pool[:]
        rng.shuffle(sh)
        shl, k = [], 0
        for m in lens:
            shl.append(sh[k:k + m])
            k += m
        T = dict(S)
        T['lines'] = shl
        c = B.counts(T, d)
        acc = c if acc is None else acc + c
    return acc / reps


def buckets(S, E5, Ex, d=1, thr=5, cls='unrel'):
    """The attested pairs split by their five-shuffle expectation.

    Same four buckets wave 17 used on the manuscript (e01), so the generator
    arm can be read the same way: which share of the published number was
    carried by pairs whose five-shuffle expectation came out as zero.
    """
    O = B.counts(S, d)
    mask = S['unrel'] if cls == 'unrel' else S['rel']
    m = (O >= thr) & mask
    o = O[mask]
    bits5 = O[m] * np.log2(O[m] / np.maximum(E5[m], 1e-12))
    bitse = O[m] * np.log2(O[m] / np.maximum(Ex[m], 1e-12))
    tot5, tote = float(bits5.sum()), float(bitse.sum())
    out = {}
    for name, cond in (('zero', E5[m] == 0),
                       ('under1', (E5[m] > 0) & (E5[m] < 1)),
                       ('under5', (E5[m] >= 1) & (E5[m] < 5)),
                       ('over5', E5[m] >= 5)):
        out[name] = dict(pairs=int(cond.sum()),
                         mass=float(O[m][cond].sum()),
                         share_published=float(bits5[cond].sum() / tot5) if tot5 else None,
                         share_exact=float(bitse[cond].sum() / tote) if tote else None)
    out['total'] = dict(pairs=int(m.sum()), mass=float(O[m].sum()),
                        published_sum=tot5, exact_sum=tote)
    return out


def published():
    return json.load(open(W12DATA))


def published_arm(tag, arm, d=1):
    """Wave 12's published row for one corpus and one arm, at one distance."""
    P = published()
    rows = P[tag][arm]['rows']
    row = next(r for r in rows if r['d'] == d)
    u = row['unrel']
    return dict(assoc=u['assoc'], null=u['null'], excess=u['excess'],
                attested=u['attested'], mass=u['attested_mass'],
                reps=P[tag][arm]['reps'], n=P[tag][arm]['n'])


# ---------------------------------------------------------------------------
# the statistics this lane adds
# ---------------------------------------------------------------------------

def rung_value(S, kind, reps=40, d=1, thr=5, cls='unrel', seed=5):
    return B.rung(S, kind, d=d, reps=reps, thr=thr, cls=cls, seed=seed)


def chain(S, reps=40, d=1, thr=5, cls='unrel', seed=5):
    return [rung_value(S, k, reps, d, thr, cls, seed) for k, _ in RUNGS]


def compare(real, gen, kind, reps=40):
    """Both arms at one rung, and the three ways to read the difference."""
    a = rung_value(real, kind, reps)
    b = rung_value(gen, kind, reps)
    return dict(rung=kind,
                real_excess=a['excess'], gen_excess=b['excess'],
                gap=a['excess'] - b['excess'],
                ratio=a['excess'] / b['excess'] if b['excess'] else None,
                retention=b['excess'] / a['excess'] if a['excess'] else None,
                real=dict(raw=a['raw'], null=a['null'], null_sd=a['null_sd'],
                          attested=a['attested'], mass=a['mass']),
                gen=dict(raw=b['raw'], null=b['null'], null_sd=b['null_sd'],
                         attested=b['attested'], mass=b['mass']))


def z_of(value, xs):
    """Standard score of one value in a sample, and its rank (1 = lowest)."""
    mu = sum(xs) / len(xs)
    sd = (sum((x - mu) ** 2 for x in xs) / (len(xs) - 1)) ** 0.5
    return dict(mean=mu, sd=sd, z=(value - mu) / sd if sd else None,
                rank=1 + sum(1 for x in xs if x < value), of=1 + len(xs))


def jnum(x):
    return B.jnum(x)


def save(name, obj):
    os.makedirs(DATA, exist_ok=True)
    path = os.path.join(DATA, name + '.json')
    json.dump(jnum(obj), open(path, 'w'), indent=1, sort_keys=True)
    print('wrote', path)


def load(name):
    path = os.path.join(DATA, name + '.json')
    if os.path.exists(path):
        return json.load(open(path))
    return {}


def table(name, rows, header):
    os.makedirs(TAB, exist_ok=True)
    path = os.path.join(TAB, name + '.csv')
    with open(path, 'w') as f:
        f.write(','.join(header) + '\n')
        for r in rows:
            f.write(','.join('' if r.get(h) is None else str(r.get(h))
                             for h in header) + '\n')
    print('wrote', path)


def order():
    return ['voynich', 'it2a'] + sorted(W.real_tags())


def line_stats(lines):
    lens = [len(x) for x in lines]
    return dict(lines=len(lens), tokens=sum(lens),
                mean=sum(lens) / len(lens),
                min=min(lens), max=max(lens))
