#!/usr/bin/env python3
"""Wave 16 lane A: what makes section B repeat itself.  The experiments.

    python3 w16run.py e01     # the repetition page by page, both transcriptions
    python3 w16run.py e02     # the frequency profile against the corpus's own
    python3 w16run.py e03     # where in the stream the repeats sit
    python3 w16run.py e04     # the instrument fitted where, applied where
    python3 w16run.py e05     # IT2a replication of the pooling result

Each stage writes its own JSON under ../data and its own CSV under ../tables, so
a reader can run one and read one.
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w16lib as X                                                    # noqa: E402
import w10lib as L                                                    # noqa: E402
import w15lib as W15                                                  # noqa: E402

DATA = os.path.join(os.path.dirname(HERE), 'data')
TAB = os.path.join(os.path.dirname(HERE), 'tables')
os.makedirs(DATA, exist_ok=True)
os.makedirs(TAB, exist_ok=True)

REPS = 2
SEED = 15


def r4(x):
    if isinstance(x, dict):
        return {str(k): r4(v) for k, v in x.items()}
    if isinstance(x, list):
        return [r4(v) for v in x]
    if isinstance(x, float):
        return None if (math.isnan(x) or math.isinf(x)) else round(x, 5)
    if isinstance(x, tuple):
        return [r4(v) for v in x]
    return x


def save(name, obj):
    with open(os.path.join(DATA, name + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(r4(obj), fh, indent=1, sort_keys=True)
    return obj


def csv(name, header, rows):
    with open(os.path.join(TAB, name + '.csv'), 'w', encoding='utf-8') as fh:
        fh.write(','.join(header) + '\n')
        for r in rows:
            fh.write(','.join('' if v is None else str(v) for v in r) + '\n')


def mean(v):
    v = [x for x in v if x is not None]
    return statistics.mean(v) if v else None


def sd(v):
    v = [x for x in v if x is not None]
    return statistics.pstdev(v) if len(v) > 1 else 0.0


def zs(obs, nulls, key):
    vals = [x[key] for x in nulls if x.get(key) is not None]
    m, s = mean(vals), sd(vals)
    if m is None:
        return None
    return dict(obs=obs, null_mean=m, null_sd=s, z=((obs - m) / s) if s else None)


# ---------------------------------------------------------------------------
# e01: the repetition, page by page
# ---------------------------------------------------------------------------

def e01(which='ZL', tag='e01_pages'):
    c = L.corpus(which)
    out = dict(corpus=which, tokens=sum(len(x) for x in c['lines']),
               lines=len(c['lines']), pages=len(set(c['page_of'])), sections={})
    rows = []
    for s in X.SECTIONS:
        sr, sp = X.section_rows(c, s)
        pr = X.page_rows(sr, sp)
        pages = []
        for p, Lns in pr.items():
            r100 = X.rarefied(Lns, n=100, reps=200, seed=11)
            if r100 is None:
                continue
            r200 = X.rarefied(Lns, n=200, reps=200, seed=11)
            pages.append(dict(page=p, tokens=sum(len(x) for x in Lns),
                              lines=len(Lns), ttr100=r100['ttr'],
                              top10_100=r100['top10'],
                              ttr200=r200['ttr'] if r200 else None,
                              top10_200=r200['top10'] if r200 else None))
            rows.append([which, s, p, pages[-1]['tokens'], pages[-1]['lines'],
                         round(pages[-1]['ttr100'], 4), round(pages[-1]['top10_100'], 4),
                         None if pages[-1]['ttr200'] is None else round(pages[-1]['ttr200'], 4),
                         None if pages[-1]['top10_200'] is None else round(pages[-1]['top10_200'], 4)])
        if not pages:
            continue
        out['sections'][s] = dict(
            pages=len(pages),
            tokens=sum(len(x) for x in sr),
            types=len(set(X.tokens(sr))),
            ttr=len(set(X.tokens(sr))) / sum(len(x) for x in sr),
            page_ttr=mean([p['ttr100'] for p in pages]),
            page_ttr_sd=sd([p['ttr100'] for p in pages]),
            page_ttr_min=min(p['ttr100'] for p in pages),
            page_ttr_max=max(p['ttr100'] for p in pages),
            page_top10=mean([p['top10_100'] for p in pages]),
            page_top10_min=min(p['top10_100'] for p in pages),
            page_top10_max=max(p['top10_100'] for p in pages),
            page_ttr200=mean([p['ttr200'] for p in pages if p['ttr200'] is not None]),
            page_top10_200=mean([p['top10_200'] for p in pages if p['top10_200'] is not None]),
            pages_200=sum(1 for p in pages if p['ttr200'] is not None),
            tokens_per_page=mean([p['tokens'] for p in pages]),
            lines_per_page=mean([p['lines'] for p in pages]),
            per_page=pages)
    save(tag, out)
    csv(tag, ['corpus', 'section', 'page', 'tokens', 'lines', 'ttr100', 'top10_100',
              'ttr200', 'top10_200'], rows)
    for s, d in out['sections'].items():
        print('%s %s pages %2d ttr100 %.3f [%.3f %.3f] top10 %.3f | ttr200 %.3f (%d pages) tok/page %.0f'
              % (which, s, d['pages'], d['page_ttr'], d['page_ttr_min'],
                 d['page_ttr_max'], d['page_top10'],
                 d['page_ttr200'] if d['page_ttr200'] is not None else float('nan'),
                 d['pages_200'], d['tokens_per_page']))
    return out


# ---------------------------------------------------------------------------
# e02: the frequency profile against the corpus's own
# ---------------------------------------------------------------------------

def e02(which='ZL', tag='e02_profile'):
    c = L.corpus(which)
    allc = Counter(X.tokens(c['lines']))
    out = dict(corpus=which, corpus_types=len(allc),
               corpus_tokens=sum(allc.values()), sections={})
    rows = []
    for s in X.SECTIONS:
        sr, sp = X.section_rows(c, s)
        prof = X.profile(sr)
        n = prof['tokens']
        nulls = X.null_profile(allc, n, reps=40, seed=7)
        z = {k: zs(prof[k], nulls, k) for k in
             ('types', 'k1', 'k2', 'k3', 'hapax', 'top10', 'top100')}
        bands = X.band_table(sr, allc, n)
        for b in bands:
            rows.append([which, s, '%d-%s' % (b['lo'], b['hi'] if b['hi'] < 10 ** 9 else 'all'),
                         round(b['observed'], 1), round(b['expected'], 1),
                         round(b['ratio'], 3) if b['ratio'] else None])
        out['sections'][s] = dict(profile=prof, null={k: dict(mean=mean([x[k] for x in nulls]),
                                                              sd=sd([x[k] for x in nulls]))
                                                      for k in nulls[0]},
                                  z=z, bands=bands, null_reps=len(nulls))
    save(tag, out)
    csv(tag, ['corpus', 'section', 'corpus_rank_band', 'observed', 'expected', 'ratio'], rows)
    for s, d in out['sections'].items():
        z = d['z']
        print('%s %s types %5d (z %6.1f) hapax %.3f (z %5.1f) top10 %.3f (z %5.1f) k2 %d (z %5.1f)'
              % (which, s, d['profile']['types'], z['types']['z'], d['profile']['hapax'],
                 z['hapax']['z'], d['profile']['top10'], z['top10']['z'],
                 d['profile']['k2'], z['k2']['z']))
    return out


# ---------------------------------------------------------------------------
# e03: where in the stream the repeats sit
# ---------------------------------------------------------------------------

def e03(which='ZL', tag='e03_stream'):
    c = L.corpus(which)
    allc = Counter(X.tokens(c['lines']))
    top100 = {w for w, _ in allc.most_common(100)}
    out = dict(corpus=which, sections={})
    rows = []
    for s in X.SECTIONS:
        sr, sp = X.section_rows(c, s)
        pos = X.position_split(sr, top100)
        spec = X.repeat_spectrum(sr)
        spread = X.page_spread(sr, sp)
        fam = X.head_family(sr, 'ol')
        out['sections'][s] = dict(position=pos, repeat=spec, spread=spread, ol=fam,
                                  lines=len(sr),
                                  tokens_per_line=sum(len(x) for x in sr) / len(sr))
        for k in ('initial', 'final', 'body'):
            rows.append([which, s, k, pos[k]['tokens'], pos[k]['types'],
                         round(pos[k]['ttr'], 4), round(pos[k]['top100_cover'], 4)])
    save(tag, out)
    csv(tag, ['corpus', 'section', 'position', 'tokens', 'types', 'ttr', 'top100_cover'], rows)
    for s, d in out['sections'].items():
        p, r = d['position'], d['repeat']
        print('%s %s ini %.2f fin %.2f body %.2f | word repeat %.3f bigram distinct %.3f ol %.3f'
              % (which, s, p['initial']['top100_cover'], p['final']['top100_cover'],
                 p['body']['top100_cover'], r['word']['repeat_share'],
                 r['bigram']['distinct_share'], d['ol']['hit_share']))
    return out


# ---------------------------------------------------------------------------
# e04: the instrument fitted where, applied where
# ---------------------------------------------------------------------------

def e04(which='ZL', tag='e04_pooling'):
    c = L.corpus(which)
    out = dict(corpus=which, sections={})
    rows = []
    for s in X.SECTIONS:
        sr, sp = X.section_rows(c, s)
        tr, te, tp = X.split_pages(sr, sp, c)
        if len(te) < 50 or len(tp) < 2:
            continue
        rec = dict(section=s, section_tokens=sum(len(x) for x in sr),
                   section_types=len(set(X.tokens(sr))),
                   train_tokens=sum(len(x) for x in tr),
                   test_tokens=sum(len(x) for x in te),
                   test_pages=len(tp))
        own_in = X.fit_and_generate(sr, sr, sp, reps=REPS, seed=SEED)
        own_held = X.fit_and_generate(tr, te, tp, reps=REPS, seed=SEED)
        test_pages = set(tp)
        rest = [Ln for Ln, p in zip(c['lines'], c['page_of']) if p not in test_pages]
        rest_held = X.fit_and_generate(rest, te, tp, reps=REPS, seed=SEED)
        M_own = W15.fit_instrument(tr)
        rec.update(own_in=own_in, own_held=own_held, rest_held=rest_held,
                   breadth=dict(own=X.grammar_breadth(M_own, te)),
                   ratios=dict(own_in=own_in['gen_types'] / own_in['real_types'],
                               own_held=own_held['gen_types'] / own_held['real_types'],
                               rest_held=rest_held['gen_types'] / rest_held['real_types']))
        out['sections'][s] = rec
        rows.append([which, s, own_in['real_types'], round(own_in['gen_types'], 1),
                     round(rec['ratios']['own_in'], 3), own_held['real_types'],
                     round(own_held['gen_types'], 1), round(rec['ratios']['own_held'], 3),
                     rest_held['real_types'], round(rest_held['gen_types'], 1),
                     round(rec['ratios']['rest_held'], 3),
                     round(rec['breadth']['own'], 3)])
    save(tag, out)
    csv(tag, ['corpus', 'section', 'in_real', 'in_gen', 'in_ratio', 'held_real', 'held_gen',
              'held_ratio', 'rest_real', 'rest_gen', 'rest_ratio', 'own_breadth_bits'], rows)
    for s, d in out['sections'].items():
        print('%s %s own-in %.2f own-held %.2f rest-held %.2f breadth %.3f'
              % (which, s, d['ratios']['own_in'], d['ratios']['own_held'],
                 d['ratios']['rest_held'], d['breadth']['own']))
    return out


def e04b(which='ZL', tag='e04_controls'):
    """The controls for the pooling result, all on section B: matched-size
    training from elsewhere, the length distribution, and the reverse transfer."""
    c = L.corpus(which)
    allc = Counter(X.tokens(c['lines']))
    srB, spB = X.section_rows(c, 'B')
    trB, teB, tpB = X.split_pages(srB, spB, c)
    srS, spS = X.section_rows(c, 'S')
    trS, teS, tpS = X.split_pages(srS, spS, c)
    nB = sum(len(x) for x in trB)
    rest = [Ln for Ln, p, s in zip(c['lines'], c['page_of'], c['sec_of']) if s != 'B']
    sample_rest = X.equal_sample(rest, nB, seed=99)
    sample_S = X.equal_sample(trS, nB, seed=98)
    out = dict(corpus=which, b_train_tokens=nB,
               b_test_tokens=sum(len(x) for x in teB),
               b_test_types=len(set(X.tokens(teB))),
               s_test_tokens=sum(len(x) for x in teS),
               s_test_types=len(set(X.tokens(teS))))
    out['matched_rest_to_B'] = X.fit_and_generate(sample_rest, teB, tpB, reps=REPS, seed=SEED)
    out['matched_S_to_B'] = X.fit_and_generate(sample_S, teB, tpB, reps=REPS, seed=SEED)
    out['B_to_B'] = X.fit_and_generate(trB, teB, tpB, reps=REPS, seed=SEED)
    out['S_to_S'] = X.fit_and_generate(trS, teS, tpS, reps=REPS, seed=SEED)
    out['B_to_S'] = X.fit_and_generate(trB, teS, tpS, reps=REPS, seed=SEED)
    out['matched_rest_tokens'] = sum(len(x) for x in sample_rest)
    out['matched_S_tokens'] = sum(len(x) for x in sample_S)
    test_pages = set(tpB)
    other = [Ln for Ln, p in zip(c['lines'], c['page_of']) if p not in test_pages]
    out['corpus_to_B'] = X.fit_and_generate(other, teB, tpB, reps=REPS, seed=SEED)
    out['corpus_to_B_lenB'] = X.fit_and_generate(other, teB, tpB, reps=REPS, seed=SEED,
                                                 length=W15.length_dist(teB))
    out['B_to_B_lenB'] = X.fit_and_generate(trB, teB, tpB, reps=REPS, seed=SEED,
                                            length=W15.length_dist(teB))
    # how much of each generated stream is words the section actually uses
    M_own = W15.fit_instrument(trB)
    M_rest = W15.fit_instrument(other)
    Vtr, Vte = set(X.tokens(trB)), set(X.tokens(teB))
    budgets = W15.budgets_from(teB, tpB)
    nov = {}
    for tag2, M in (('own', M_own), ('rest', M_rest)):
        rng = random.Random(SEED)
        g, gp = W15.gen_s2(M, budgets, rng)
        nov[tag2] = X.novel_share(g, Vtr, Vte)
    out['novel'] = nov
    save(tag, out)
    csv(tag, ['arm', 'real_types', 'gen_types', 'ratio'], [
        [k, out[k]['real_types'], round(out[k]['gen_types'], 1),
         round(out[k]['gen_types'] / out[k]['real_types'], 4)]
        for k in ('B_to_B', 'B_to_B_lenB', 'corpus_to_B', 'corpus_to_B_lenB',
                  'matched_rest_to_B', 'matched_S_to_B', 'S_to_S', 'B_to_S')])
    for k in ('B_to_B', 'matched_rest_to_B', 'matched_S_to_B', 'corpus_to_B',
              'corpus_to_B_lenB', 'B_to_B_lenB', 'S_to_S', 'B_to_S'):
        d = out[k]
        print('%-18s real %4d gen %7.1f ratio %.3f' % (k, d['real_types'],
                                                       d['gen_types'],
                                                       d['gen_types'] / d['real_types']))
    print('novel', {k: {kk: round(vv, 3) for kk, vv in v.items() if kk != 'tokens'}
                    for k, v in nov.items()})
    return out


# ---------------------------------------------------------------------------
# e05: IT2a
# ---------------------------------------------------------------------------

def e05(tag='e05_it2a'):
    c = L.corpus('IT')
    allc = Counter(X.tokens(c['lines']))
    out = dict(corpus='IT', tokens=sum(allc.values()), types=len(allc), sections={})
    rows = []
    for s in X.SECTIONS:
        sr, sp = X.section_rows(c, s)
        pr = X.page_rows(sr, sp)
        pages = [X.rarefied(Lns, n=200, reps=200, seed=11) for Lns in pr.values()]
        pages = [p for p in pages if p]
        prof = X.profile(sr)
        nulls = X.null_profile(allc, prof['tokens'], reps=40, seed=7)
        rec = dict(tokens=prof['tokens'], types=prof['types'], ttr=prof['ttr'],
                   hapax=prof['hapax'], top10=prof['top10'], k2=prof['k2'],
                   page_ttr=mean([p['ttr'] for p in pages]) if pages else None,
                   page_top10=mean([p['top10'] for p in pages]) if pages else None,
                   pages=len(pages),
                   z=dict(types=zs(prof['types'], nulls, 'types'),
                          top10=zs(prof['top10'], nulls, 'top10'),
                          k2=zs(prof['k2'], nulls, 'k2'),
                          hapax=zs(prof['hapax'], nulls, 'hapax')),
                   ol=X.head_family(sr, 'ol'))
        out['sections'][s] = rec
        rows.append(['IT', s, rec['tokens'], rec['types'], round(rec['ttr'], 4),
                     round(rec['page_ttr'], 4) if rec['page_ttr'] else None,
                     round(rec['top10'], 4), round(rec['k2'], 4),
                     round(rec['z']['types']['z'], 1), round(rec['z']['top10']['z'], 1),
                     round(rec['ol']['hit_share'], 4)])
    # the pooling test on IT2a
    srB, spB = X.section_rows(c, 'B')
    trB, teB, tpB = X.split_pages(srB, spB, c)
    test_pages = set(tpB)
    other = [Ln for Ln, p in zip(c['lines'], c['page_of']) if p not in test_pages]
    out['B_pooling'] = dict(own=X.fit_and_generate(trB, teB, tpB, reps=REPS, seed=SEED),
                            rest=X.fit_and_generate(other, teB, tpB, reps=REPS, seed=SEED))
    save(tag, out)
    csv(tag, ['corpus', 'section', 'tokens', 'types', 'ttr', 'page_ttr200', 'top10',
              'k2', 'z_types', 'z_top10', 'ol_share'], rows)
    for s, d in out['sections'].items():
        print('IT %s ttr %.3f page_ttr200 %.3f top10 %.3f (z %.1f) types z %.1f ol %.3f'
              % (s, d['ttr'], d['page_ttr'] or 0, d['top10'], d['z']['top10']['z'],
                 d['z']['types']['z'], d['ol']['hit_share']))
    print('IT B pooling own %.2f rest %.2f'
          % (out['B_pooling']['own']['gen_types'] / out['B_pooling']['own']['real_types'],
             out['B_pooling']['rest']['gen_types'] / out['B_pooling']['rest']['real_types']))
    return out


def e06(which='ZL', tag='e06_forms'):
    """Which types B uses more than the rest of the corpus does."""
    c = L.corpus(which)
    allc = Counter(X.tokens(c['lines']))
    N = sum(allc.values())
    out = dict(corpus=which, sections={})
    rows = []
    for s in X.SECTIONS:
        sr, sp = X.section_rows(c, s)
        cnt = Counter(X.tokens(sr))
        n = sum(cnt.values())
        rest = {w: allc[w] - cnt.get(w, 0) for w in allc}
        nR = N - n
        cand = []
        for w, k in cnt.items():
            if k < 10 or rest[w] < 1:
                continue
            r = (k / n) / (rest[w] / nR)
            cand.append((r, w, k, rest[w]))
        cand.sort(reverse=True)
        over = sum(k for r, w, k, _ in cand if r > 1.5)
        out['sections'][s] = dict(tokens=n, types=len(cnt),
                                  over_1p5_tokens=over, over_1p5_share=over / n,
                                  top=[dict(type=w, count=k, rest=rc, ratio=r)
                                       for r, w, k, rc in cand[:20]])
        for r, w, k, rc in cand[:20]:
            rows.append([which, s, w, k, rc, round(r, 2)])
    save(tag, out)
    csv(tag, ['corpus', 'section', 'type', 'section_count', 'rest_count', 'rate_ratio'], rows)
    for s, d in out['sections'].items():
        print('%s %s over-1.5x tokens %d (%.3f) top %s'
              % (which, s, d['over_1p5_tokens'], d['over_1p5_share'],
                 [t['type'] for t in d['top'][:8]]))
    return out


if __name__ == '__main__':
    stage = sys.argv[1] if len(sys.argv) > 1 else 'e01'
    if stage == 'e01':
        e01('ZL', 'e01_pages')
        e01('IT', 'e01_pages_it')
    elif stage == 'e02':
        e02('ZL', 'e02_profile')
    elif stage == 'e03':
        e03('ZL', 'e03_stream')
    elif stage == 'e04':
        e04('ZL', 'e04_pooling')
    elif stage == 'e04b':
        e04b('ZL', 'e04_controls')
    elif stage == 'e05':
        e05('e05_it2a')
    elif stage == 'e06':
        e06('ZL', 'e06_forms')
    else:
        sys.stderr.write('unknown stage %s\n' % stage)
        sys.exit(2)
