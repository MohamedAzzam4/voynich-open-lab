#!/usr/bin/env python3
"""Wave 19 lane A: the experiments.

    python3 w19arun.py e01                 # the manuscript's five sections, two protocols
    python3 w19arun.py e02 TAG [TAG ...]   # one real corpus: the residual and the breadth
    python3 w19arun.py e03                 # the 28-corpus null table, merged
    python3 w19arun.py e04 TAG [TAG ...]   # the alphabet curve, one corpus at a time
    python3 w19arun.py e04m                # the alphabet curve, merged
    python3 w19arun.py e05                 # streams from the manuscript's own model
    python3 w19arun.py e06                 # the breadth estimator against its own sample size

Each stage writes its own JSON under ../data and its own CSV under ../tables, so
a reader can run one and read one.  e02 and e04 write one part per corpus and a
separate merge, so a run that is interrupted is resumed by re-running the corpus
that is missing.
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w19alib as A                                                   # noqa: E402
import w10lib as L                                                    # noqa: E402
import w12lib as W12                                                  # noqa: E402
import w15lib as X                                                    # noqa: E402
import w16lib as R                                                    # noqa: E402
import w17lib as V                                                    # noqa: E402

G = os.path.dirname(HERE)
DATA = os.path.join(G, 'data')
TAB = os.path.join(G, 'tables')
PARTS = os.path.join(DATA, 'parts')
for d in (DATA, TAB, PARTS):
    os.makedirs(d, exist_ok=True)

REPS = 3
SEED = 15


def save(name, obj):
    with open(os.path.join(DATA, name + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(A.r4(obj), fh, indent=1, sort_keys=True)
    return obj


def csv(name, header, rows):
    with open(os.path.join(TAB, name + '.csv'), 'w', encoding='utf-8') as fh:
        fh.write(','.join(header) + '\n')
        for r in rows:
            fh.write(','.join('' if v is None else str(v) for v in r) + '\n')


def save_part(stage, tag, obj):
    fn = '%s__%s.json' % (stage, tag.replace(':', '-'))
    with open(os.path.join(PARTS, fn), 'w', encoding='utf-8') as fh:
        json.dump(A.r4(obj), fh, indent=1, sort_keys=True)


def load_parts(stage):
    out = {}
    for fn in sorted(os.listdir(PARTS)):
        if fn.startswith(stage + '__') and fn.endswith('.json'):
            with open(os.path.join(PARTS, fn), encoding='utf-8') as fh:
                out[fn[len(stage) + 2:-5]] = json.load(fh)
    return out


def r3(v):
    return None if v is None else round(v, 3)


def rr(d, key, field='ratio'):
    if d is None or key not in d or d[key] is None:
        return None
    return d[key].get(field)


# ---------------------------------------------------------------------------
# e01: the manuscript's five sections, on its own pages and on the common paginator
# ---------------------------------------------------------------------------

def e01(which_list=('ZL', 'IT')):
    out = dict(protocol='sections of ZL and IT2a, own pages (wave 16) and re-paginated '
                        'at 329 (wave 17); every arm wave 16 ran, plus the tuned-weight '
                        'and length-controlled arms',
               reps=REPS, seed=SEED, sections={})
    rows = []
    for which in which_list:
        c = L.corpus(which)
        for s in A.SECTIONS:
            sr, sp = R.section_rows(c, s)
            if sum(len(x) for x in sr) < 400:
                continue
            own = A.residual_arms(sr, sp, reps=REPS, seed=SEED, tune=True)
            lines, page_of = A.pag_of_lines(sr)
            com = A.residual_arms(lines, page_of, reps=REPS, seed=SEED, tune=True)
            br = {}
            for o in (1, 2, 3, 4):
                br[o] = A.breadth_pair(sr, sp, order=o)
            rec = dict(which=which, section=s,
                       tokens=sum(len(x) for x in sr),
                       types=len(set(A.tokens(sr))),
                       own_pages=dict(n=len(set(sp)), arms=own),
                       common_paginator=dict(n=len(set(page_of)), arms=com),
                       breadth=br)
            out['sections']['%s:%s' % (which, s)] = rec
            if which == 'ZL':
                rows.append([s, rec['tokens'], rec['types'],
                             r3(rr(own, 'own_held')),
                             r3(rr(com, 'own_held')),
                             r3(rr(own, 'own_in')),
                             r3(rr(own, 'own_held_len')),
                             r3(rr(own, 'own_held_tuned')),
                             round(br[4]['heldout']['breadth'], 3),
                             round(br[1]['heldout']['breadth'], 3),
                             br[4]['insample']['alphabet']])
            print('%s:%s held %s len %s tuned %s | br4 %s br1 %s' % (
                which, s, r3(rr(own, 'own_held')), r3(rr(own, 'own_held_len')),
                r3(rr(own, 'own_held_tuned')),
                round(br[4]['heldout']['breadth'], 3), round(br[1]['heldout']['breadth'], 3)))
    save('e01_sections', out)
    csv('e01_sections', ['section', 'tokens', 'types', 'own_held_ratio',
                         'common_held_ratio', 'own_in_ratio', 'held_len_ratio',
                         'held_tuned_ratio', 'breadth_o4', 'breadth_o1', 'alphabet'], rows)
    return out


# ---------------------------------------------------------------------------
# e02: one real corpus through the same instrument
# ---------------------------------------------------------------------------

_POOL = {}


def lang_pool(lang, exclude, cap=23143):
    """The other corpora of one language at B's size, concatenated in a fixed
    order up to `cap` tokens.  The analogue of wave 16's pooled arm, whose
    training set was the manuscript minus the test pages, 20,207 tokens."""
    key = (lang, exclude)
    if key in _POOL:
        return _POOL[key]
    out, acc = [], 0
    for t in A.REAL:
        if t == exclude or A.META[t]['language'] != lang:
            continue
        lines, _ = A.pag(t)
        for Ln in lines:
            if acc >= cap:
                break
            out.append(list(Ln))
            acc += len(Ln)
        if acc >= cap:
            break
    _POOL[key] = out
    return out


def e02(tags):
    for tag in tags:
        lines, page_of = A.pag(tag)
        lang = A.META[tag]['language']
        pool = lang_pool(lang, tag)
        arms = A.residual_arms(lines, page_of, pooled_lines=(pool if pool else None),
                               reps=REPS, seed=SEED, tune=True)
        br = {}
        for o in (1, 4):
            br[o] = A.breadth_pair(lines, page_of, order=o)
        wl = A.word_level(lines, page_of)
        rec = dict(tag=tag, language=lang, register=A.META[tag]['register'],
                   tokens=sum(len(x) for x in lines),
                   types=len(set(A.tokens(lines))),
                   pool_tokens=sum(len(x) for x in pool),
                   arms=arms, breadth=br, word_level=wl)
        save_part('e02', tag, rec)
        print('%-20s held %s len %s tuned %s pool %s | br4 %.3f br1 %.3f a %d' % (
            tag, r3(rr(arms, 'own_held')), r3(rr(arms, 'own_held_len')),
            r3(rr(arms, 'own_held_tuned')), r3(rr(arms, 'pooled')),
            br[4]['heldout']['breadth'], br[1]['heldout']['breadth'],
            br[4]['insample']['alphabet']))


# ---------------------------------------------------------------------------
# e03: the 28-corpus null table
# ---------------------------------------------------------------------------

def e03():
    parts = load_parts('e02')
    out = dict(protocol=dict(tokens=A.N_B, page=A.PAGE, pages=A.NPAGES, reps=REPS,
                             seed=SEED,
                             note='each real corpus at 6,259 tokens, 19 pages of 329, '
                                  'even pages train, odd pages generate the odd budgets'),
               corpora=parts)
    rows = []
    for tag, d in parts.items():
        a, br, wl = d['arms'], d['breadth'], d['word_level']
        rows.append([tag, d['language'], d['register'], d['tokens'], d['types'],
                     a['own_held']['real'], round(a['own_held']['gen'], 1),
                     round(a['own_held']['ratio'], 3),
                     round(a['own_held']['sd'], 2),
                     round(a['own_held']['novel'], 3) if a['own_held']['novel'] is not None else None,
                     round(a['own_held']['real_mean_len'], 3),
                     round(a['own_held']['gen_mean_len'], 3),
                     round(a['own_held_len']['ratio'], 3),
                     round(a['own_held_tuned']['ratio'], 3),
                     round(a['pooled']['ratio'], 3) if 'pooled' in a else None,
                     round(br['4']['heldout']['breadth'], 3),
                     round(br['1']['heldout']['breadth'], 3),
                     round(br['4']['insample']['breadth'], 3),
                     br['4']['insample']['alphabet'],
                     round(br['4']['insample']['h1'], 3),
                     round(wl['page_ttr100'], 3)])
    rows.sort(key=lambda r: r[7])
    save('e03_real', out)
    csv('e03_real', ['corpus', 'language', 'register', 'tokens', 'types', 'held_real',
                     'held_gen', 'held_ratio', 'held_sd', 'novel_share',
                     'real_mean_len', 'gen_mean_len', 'held_len_ratio',
                     'held_tuned_ratio', 'pooled_ratio', 'breadth_o4', 'breadth_o1',
                     'breadth_o4_insample', 'alphabet', 'glyph_h1', 'page_ttr100'], rows)

    sec = json.load(open(os.path.join(DATA, 'e01_sections.json'), encoding='utf-8'))
    zl = {k: v for k, v in sec['sections'].items() if k.startswith('ZL:')}

    def col(key, field='ratio', src=parts, getter=None):
        out_ = []
        for d in src.values():
            if getter:
                v = getter(d, key, field)
            else:
                v = rr(d['arms'], key, field)
            if v is not None:
                out_.append(v)
        return out_

    def desc(v):
        v = [x for x in v if x is not None]
        if not v:
            return None
        return dict(n=len(v), mean=A.mean(v), sd=A.sd(v), min=min(v), max=max(v),
                    q10=A.quant(v, 0.1), q90=A.quant(v, 0.9))

    summary = dict(
        real_held=desc(col('own_held')),
        real_held_len=desc(col('own_held_len')),
        real_held_tuned=desc(col('own_held_tuned')),
        real_in=desc(col('own_in')),
        real_pooled=desc(col('pooled')),
        real_breadth_o4=desc([d['breadth']['4']['heldout']['breadth'] for d in parts.values()]),
        real_breadth_o1=desc([d['breadth']['1']['heldout']['breadth'] for d in parts.values()]),
        real_alphabet=desc([d['breadth']['4']['insample']['alphabet'] for d in parts.values()]),
        manuscript_held=desc([rr(v['own_pages']['arms'], 'own_held') for v in zl.values()
                              if v['own_pages']['arms']]),
        manuscript_held_len=desc([rr(v['own_pages']['arms'], 'own_held_len') for v in zl.values()
                                  if v['own_pages']['arms']]),
        manuscript_breadth_o4=desc([v['breadth']['4']['heldout']['breadth'] for v in zl.values()]),
        manuscript_breadth_o1=desc([v['breadth']['1']['heldout']['breadth'] for v in zl.values()]),
    )
    held = col('own_held')
    pos = {}
    for k, v in zl.items():
        if not v['own_pages'] or not v['own_pages']['arms']:
            continue
        r = rr(v['own_pages']['arms'], 'own_held')
        pos[k] = dict(ratio=r, real_below=sum(1 for x in held if x <= r), real_n=len(held),
                      z=(r - A.mean(held)) / A.sd(held) if A.sd(held) else None)
    summary['section_position'] = pos
    b4 = [d['breadth']['4']['heldout']['breadth'] for d in parts.values()]
    bpos = {}
    for k, v in zl.items():
        r = v['breadth']['4']['heldout']['breadth']
        bpos[k] = dict(breadth=r, real_below=sum(1 for x in b4 if x <= r), real_n=len(b4),
                       z=(r - A.mean(b4)) / A.sd(b4) if A.sd(b4) else None)
    summary['section_breadth_position'] = bpos

    # does the residual track the breadth?
    def link(xs, ys, label):
        pairs = [(x, y) for x, y in zip(xs, ys) if x is not None and y is not None]
        if len(pairs) < 4:
            return None
        x, y = [p[0] for p in pairs], [p[1] for p in pairs]
        return dict(label=label, n=len(pairs), ols=A.ols(x, y), spearman=A.spearman(x, y))

    real_b4 = [d['breadth']['4']['heldout']['breadth'] for d in parts.values()]
    real_b1 = [d['breadth']['1']['heldout']['breadth'] for d in parts.values()]
    real_r = [d['arms']['own_held']['ratio'] for d in parts.values()]
    real_a = [d['breadth']['4']['insample']['alphabet'] for d in parts.values()]
    real_len = [d['arms']['own_held']['real_mean_len'] for d in parts.values()]
    man_b4 = [v['breadth']['4']['heldout']['breadth'] for v in zl.values()]
    man_r = [rr(v['own_pages']['arms'], 'own_held') for v in zl.values()
             if v['own_pages']['arms']]
    man_a = [v['breadth']['4']['insample']['alphabet'] for v in zl.values()]
    man_len = [v['own_pages']['arms']['own_held']['real_mean_len'] for v in zl.values()
               if v['own_pages']['arms']]
    summary['link'] = dict(
        real_resid_vs_breadth4=link(real_b4, real_r, 'real: ratio ~ breadth o4'),
        real_resid_vs_breadth1=link(real_b1, real_r, 'real: ratio ~ breadth o1'),
        real_resid_vs_alphabet=link(real_a, real_r, 'real: ratio ~ alphabet'),
        real_resid_vs_meanlen=link(real_len, real_r, 'real: ratio ~ real mean word length'),
        real_breadth_vs_alphabet=link(real_a, real_b4, 'real: breadth o4 ~ alphabet'),
        all_resid_vs_breadth4=link(real_b4 + man_b4, real_r + man_r,
                                   'real + manuscript: ratio ~ breadth o4'),
        all_resid_vs_alphabet=link(real_a + man_a, real_r + man_r,
                                   'real + manuscript: ratio ~ alphabet'),
        all_resid_vs_meanlen=link(real_len + man_len, real_r + man_r,
                                  'real + manuscript: ratio ~ mean word length'))
    out['summary'] = summary
    save('e03_real', out)
    print(json.dumps(A.r4(summary), indent=1))
    return out


# ---------------------------------------------------------------------------
# e04: the alphabet curve
# ---------------------------------------------------------------------------

def e04(tags, ks=(14, 18, 21, 26)):
    for tag in tags:
        base, _ = A.pag(tag)
        row = dict(tag=tag, register=A.META[tag]['register'], points={})
        for k in ks:
            red, info = A.reduce_alphabet(base, k)
            page_of = A.pag_of_lines(red)[1]
            arms = A.residual_arms(red, page_of, reps=REPS, seed=SEED)
            br4 = A.breadth_pair(red, page_of, order=4)
            br1 = A.breadth_pair(red, page_of, order=1)
            row['points'][k] = dict(info=info, arms=arms, breadth4=br4, breadth1=br1)
            print('%-16s k=%2d held %.3f len %.3f br4 %.3f br1 %.3f types %d' % (
                tag, k, rr(arms, 'own_held'), rr(arms, 'own_held_len'),
                br4['heldout']['breadth'], br1['heldout']['breadth'],
                arms['real_all_types']))
        save_part('e04', tag, row)


def e04m():
    parts = load_parts('e04')
    out = dict(protocol=dict(note='the k-1 commonest glyphs keep their identity, every '
                                  'other glyph becomes one rare symbol; word boundaries '
                                  'and word lengths are untouched', reps=REPS, seed=SEED),
               corpora=parts)
    rows = []
    for tag, d in parts.items():
        for k, p in sorted(d['points'].items(), key=lambda kv: int(kv[0])):
            rows.append([tag, int(k), p['info']['alphabet'],
                         round(p['info']['merged_share'], 4),
                         p['arms']['real_all_types'],
                         round(rr(p['arms'], 'own_held'), 3),
                         round(rr(p['arms'], 'own_held_len'), 3),
                         round(p['breadth4']['heldout']['breadth'], 3),
                         round(p['breadth1']['heldout']['breadth'], 3)])
    save('e04_alphabet', out)
    csv('e04_alphabet', ['corpus', 'k', 'alphabet', 'merged_share', 'types',
                         'held_ratio', 'held_len_ratio', 'breadth_o4', 'breadth_o1'], rows)
    trend = {}
    for k in sorted({int(r[1]) for r in rows}):
        sel = [r for r in rows if int(r[1]) == k]
        trend[k] = dict(n=len(sel),
                        ratio_mean=A.mean([r[5] for r in sel]),
                        ratio_min=min(r[5] for r in sel), ratio_max=max(r[5] for r in sel),
                        ratio_len_mean=A.mean([r[6] for r in sel]),
                        breadth4_mean=A.mean([r[7] for r in sel]),
                        breadth1_mean=A.mean([r[8] for r in sel]))
    out['trend'] = trend
    save('e04_alphabet', out)
    print(json.dumps(A.r4(trend), indent=1))
    return out


# ---------------------------------------------------------------------------
# e05: streams from the manuscript's own character model
# ---------------------------------------------------------------------------

def e05():
    """One process, both measurements.  Fit the branch's instrument on the whole
    corpus and generate streams at section B's size and page structure, then put
    the generated streams through wave 17's word-level page measure and through
    wave 16's breadth measure, exactly as the manuscript's sections went through
    them."""
    c = L.corpus('ZL')
    lines, page_of = A.pag('ZL:B')
    budgets = X.budgets_from(lines, page_of)
    M = X.fit_instrument([list(x) for x in c['lines']])
    out = dict(protocol="S2 fitted on the whole ZL corpus, generating B's own page "
                        'budgets (6,259 tokens over 19 pages)', streams=[])
    for r in range(8):
        rng = random.Random(500 + r)
        g, gp = X.gen_s2(M, budgets, rng)
        wl = A.word_level(g, gp)
        br4 = A.breadth_pair(g, gp, order=4)
        br1 = A.breadth_pair(g, gp, order=1)
        rec = dict(rep=r, tokens=sum(len(x) for x in g), types=len(set(A.tokens(g))),
                   page_ttr100=wl['page_ttr100'],
                   page_ttr100_range=wl['page_ttr100_range'],
                   analytic_ttr100=wl['analytic_ttr100'],
                   hapax=wl['profile']['hapax'],
                   doubleton_share=wl['profile']['doubleton_share'],
                   top10=wl['profile']['top10'],
                   breadth4=br4['heldout']['breadth'],
                   breadth1=br1['heldout']['breadth'],
                   alphabet=br4['insample']['alphabet'])
        out['streams'].append(rec)
        print('stream %d page %.3f types %d br4 %.3f br1 %.3f' % (
            r, wl['page_ttr100'], rec['types'], rec['breadth4'], rec['breadth1']))
    def d(key):
        v = [s[key] for s in out['streams']]
        return dict(mean=A.mean(v), min=min(v), max=max(v), sd=A.sd(v))
    out['summary'] = {k: d(k) for k in ('page_ttr100', 'types', 'hapax', 'doubleton_share',
                                        'top10', 'breadth4', 'breadth1')}
    save('e05_generated', out)
    print(json.dumps(A.r4(out['summary']), indent=1))
    return out


# ---------------------------------------------------------------------------
# e06: the estimator's own null, before the breadth number is read
# ---------------------------------------------------------------------------

def e06(tags=('english_pp', 'latin_nat', 'german_recipes', 'ZL:B')):
    """Breadth as a function of how many tokens the estimator sees.  A statistic
    that moves with sample size cannot be compared across corpora of different
    sizes, and the manuscript's sections do not all have 6,259 tokens."""
    out = dict(protocol='the same corpus cut to n tokens, paginated, in-sample and '
                        'held-out breadth at each n', curves={})
    for tag in tags:
        base, _ = A.pag(tag, n=23143) if ':' not in tag else A.pag(tag)
        pts = {}
        for n in (1000, 2000, 4000, 6259, 9000, 12000):
            lines, _ = A.pag_of_lines(base)
            tot, cut = 0, []
            for Ln in lines:
                if tot >= n:
                    break
                cut.append(Ln)
                tot += len(Ln)
            if tot < n * 0.9:
                continue
            po = A.pag_of_lines(cut)[1]
            if len(set(po)) < 2:
                continue
            b4 = A.breadth_pair(cut, po, order=4)
            pts[n] = dict(tokens=tot, breadth4=b4)
            print('%-16s n=%5d insample %.3f heldout %.3f' % (
                tag, tot, b4['insample']['breadth'], b4['heldout']['breadth']))
        out['curves'][tag] = pts
    save('e06_estimator', out)
    return out


if __name__ == '__main__':
    stage = sys.argv[1] if len(sys.argv) > 1 else ''
    if stage == 'e01':
        e01(tuple(sys.argv[2:]) or e01.__defaults__[0])
    elif stage == 'e02':
        e02(sys.argv[2:])
    elif stage == 'e03':
        e03()
    elif stage == 'e04':
        e04([a for a in sys.argv[2:] if not a.startswith('k=')],
            tuple(int(a[2:]) for a in sys.argv[2:] if a.startswith('k=')) or e04.__defaults__[1])
    elif stage == 'e04m':
        e04m()
    elif stage == 'e05':
        e05()
    elif stage == 'e06':
        e06(tuple(sys.argv[2:]) or e06.__defaults__[0])
    else:
        print(__doc__)
