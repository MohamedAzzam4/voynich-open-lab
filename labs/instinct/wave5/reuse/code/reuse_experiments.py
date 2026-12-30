#!/usr/bin/env python3
"""Wave 5, lane A: what the repeated-phrase and lexical-concentration residual is.

  python3 reuse_experiments.py all     # every experiment (~6 min)
  python3 reuse_experiments.py e01     # one experiment

Experiments
  e01  the split of the repeated trigrams (k=2..6) by where the repeat sits
  e02  nulls: i.i.d., within-line shuffle, within-page shuffle, first-order word chain
  e03  self-citation of words vs shared formula, and its share of the excess
  e04  sections, hands, line position, label adjacency, page concentration
  e05  cross-transcription replication on IT2a
  e06  Latin control, size-matched
  e07  three candidate generator changes, parameter fitted by a two-probe linear solve
  e08  the fitted change scored on the branch's metrics and its discriminative test
"""
import csv
import json
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w5lib as L           # noqa: E402
import w5gen as G           # noqa: E402
import wave4 as W4          # noqa: E402
import vmetrics as VM       # noqa: E402

DATA = os.path.abspath(os.path.join(HERE, '..', 'data'))
TAB = os.path.abspath(os.path.join(HERE, '..', 'tables'))
os.makedirs(DATA, exist_ok=True)
os.makedirs(TAB, exist_ok=True)

KEYS = ['tokens', 'types', 'hapax_share', 'ttr', 'top10_share', 'H1', 'H2',
        'H2_boundary', 'IoC', 'MPD_corpus', 'MPD_page', 'boundary_MI',
        'y_before_qo_pct', 'y_before_o_pct', 'crossline_y_before_qo_pct',
        'crossline_y_before_o_pct', 'lag1_repeat_pct', 'linefill_corr',
        'rep3', 'rep4', 'daiin', 'page_max_count', 'page_top3_share',
        'page_letter_tvd', 'h1_gap']


def jsonable(o):
    if isinstance(o, dict):
        return {str(k): jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [jsonable(v) for v in o]
    if isinstance(o, float):
        if o != o or o in (float('inf'), float('-inf')):
            return None
        return round(o, 6)
    return o


def save(name, obj):
    p = os.path.join(DATA, name)
    with open(p, 'w') as fh:
        json.dump(jsonable(obj), fh, indent=1, sort_keys=True)
    print('wrote', p)
    return p


def corpus():
    P = L.load(L.ZL)
    I = [p for p in L.attach_meta(L.load(L.IT, lang=None), P) if p.get('lang') == 'B']
    return P, I


def w4_pages(pages):
    out = {}
    for p in pages:
        ws = [L2['words'] for L2 in p['lines'] if L2['typ'] == 'P' and L2['words']]
        if not ws:
            continue
        out[p['page']] = dict(page=p['page'], section=p['section'], quire=p['quire'],
                              hand=p['hand'], lines=ws,
                              tokens=sum(len(x) for x in ws))
    return out


# ---------------------------------------------------------------------------

def e01(P):
    pp = L.page_prose(P)
    out = {'corpus': dict(pages=len(P), tokens=sum(len(x) for x in L.prose_lines(P)),
                          types=len(set(w for x in L.prose_lines(P) for w in x)))}
    for k in (2, 3, 4, 5, 6):
        out['k%d' % k] = L.split_excess(pp, k)
    # the 110 types themselves, with the bigram counts inside them
    lines = L.prose_lines(P)
    uni = Counter(w for x in lines for w in x)
    bi = Counter()
    for x in lines:
        for a, b in zip(x, x[1:]):
            bi[(a, b)] += 1
    occ = L.occurrences(pp, 3)
    sec = defaultdict(Counter)
    for t, v in occ.items():
        if len(v) < 2:
            continue
        for pi, li, i in v:
            sec[t][pp[pi][0]['section']] += 1
    rows = []
    for t, v in sorted(occ.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        if len(v) < 2:
            continue
        rows.append(dict(w1=t[0], w2=t[1], w3=t[2], count=len(v),
                         bigram_12=bi[(t[0], t[1])], bigram_23=bi[(t[1], t[2])],
                         freq=[uni[t[0]], uni[t[1]], uni[t[2]]],
                         sections=dict(sec[t])))
    out['repeated_trigram_rows'] = rows
    with open(os.path.join(TAB, 'repeated_trigrams.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['w1', 'w2', 'w3', 'count', 'bigram_12',
                                           'bigram_23', 'freq', 'sections'])
        w.writeheader()
        for r in rows:
            r = dict(r)
            r['freq'] = '/'.join(str(x) for x in r['freq'])
            r['sections'] = ';'.join('%s:%d' % kv for kv in sorted(r['sections'].items()))
            w.writerow(r)
    with open(os.path.join(TAB, 'split_by_level.csv'), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['k', 'distinct_types', 'repeated_types', 'excess'] + L.LEVELS)
        for k in (2, 3, 4, 5, 6):
            s = out['k%d' % k]
            w.writerow([k, s['types'], s['repeated'], s['excess']] +
                       [s['excess_by_level'].get(l, 0) for l in L.LEVELS])
    return save('e01_split.json', out)


def e02(P, n_shuffle=20, n_markov=5):
    pp = L.page_prose(P)
    lines = L.prose_lines(P)
    real = L.rep_stats(lines)
    out = dict(real=dict(repeated=real[0], excess=real[1], distinct=real[2]),
               split=L.split_excess(pp, 3),
               within_page_excess=L.split_excess(pp, 3)['excess_by_level'])
    for name, fn, n in (('iid_global', lambda r: L.null_iid(lines, r), n_shuffle),
                        ('within_line', lambda r: L.null_within_line(lines, r), n_shuffle),
                        ('within_page', lambda r: L.null_within_page(pp, r), n_shuffle),
                        ('markov1', lambda r: L.null_markov(lines, r), n_markov)):
        reps = []; excs = []; dis = []
        for s in range(n):
            ls = fn(random.Random(1000 + s))
            a, b, c = L.rep_stats(ls)
            reps.append(a); excs.append(b); dis.append(c)
        # identity: are the repeats the same ones the real text repeats?
        real_rep = {t for t, v in L.occurrences(pp, 3).items() if len(v) >= 2}
        ov = []; mc = []
        for s2 in range(min(n, 5)):
            ls = fn(random.Random(1000 + s2))
            c = tri_counter(ls)
            rp = {t for t, k in c.items() if k >= 2}
            ov.append(len(rp & real_rep))
            mc.append(statistics.mean(c.get(t, 0) for t in real_rep))
        out[name] = dict(n=n, repeated=statistics.mean(reps),
                         overlap_with_real=statistics.mean(ov),
                         mean_count_on_real_types=statistics.mean(mc),
                         repeated_sd=statistics.pstdev(reps) if n > 1 else 0.0,
                         excess=statistics.mean(excs), distinct=statistics.mean(dis),
                         repeated_min=min(reps), repeated_max=max(reps))
    return save('e02_nulls.json', out)


def e03(P):
    pp = L.page_prose(P)
    lines = L.prose_lines(P)
    out = dict(real_seen=L.seen_share(pp, 3),
               real_split=L.split_excess(pp, 3))
    for name, fn in (('within_line', lambda r: L.null_within_line(lines, r)),
                     ('within_page', lambda r: L.null_within_page(pp, r))):
        hists = defaultdict(list); sp = []
        for s in range(10):
            ls = fn(random.Random(2000 + s))
            fake = []
            i = 0
            for p, ws in pp:
                fake.append((p, ls[i:i + len(ws)]))
                i += len(ws)
            sh = L.seen_share(fake, 3)
            for k, v in sh['hist'].items():
                hists[k].append(v / max(1, sh['n']))
            sp.append(L.split_excess(fake, 3))
        out[name] = dict(
            seen_share={str(k): statistics.mean(v) for k, v in sorted(hists.items())},
            within_page_share=statistics.mean(
                s['excess_by_level'].get('within_page', 0) +
                s['excess_by_level'].get('overlap', 0) +
                s['excess_by_level'].get('within_line', 0) +
                s['excess_by_level'].get('adjacent', 0) for s in sp),
            repeated=statistics.mean(s['repeated'] for s in sp))
    tot = out['real_split']['excess']
    wp = sum(out['real_split']['excess_by_level'].get(l, 0)
             for l in ('overlap', 'adjacent', 'within_line', 'within_page'))
    out['within_page_excess_share'] = wp / tot
    out['cross_page_excess_share'] = 1 - wp / tot
    return save('e03_selfcitation.json', out)


def e04(P):
    pp = L.page_prose(P)
    occ = L.occurrences(pp, 3)
    rep = {t: v for t, v in occ.items() if len(v) >= 2}
    def table(sel):
        sec = Counter(); hand = Counter(); pos = Counter(); pages = Counter()
        for t, v in sel.items():
            for pi, li, i in v:
                p, ws = pp[pi]
                n = len(ws[li])
                sec[p['section']] += 1
                hand[p['hand']] += 1
                pos['start' if i == 0 else ('end' if i + 2 == n - 1 else 'mid')] += 1
                pages[p['page']] += 1
        return dict(section=dict(sec), hand={str(k): v for k, v in hand.items()},
                    position=dict(pos), pages=dict(pages))
    base = table(occ)
    r = table(rep)
    out = dict(baseline=base, repeated=r)
    # per-section rate and within-section null
    bysec = defaultdict(list)
    for p, ws in pp:
        for x in ws:
            bysec[p['section']].append(x)
    sect = {}
    for s, ls in sorted(bysec.items()):
        real = L.rep_stats(ls)[0]
        nulls = [L.rep_stats(L.null_within_line(ls, random.Random(300 + i)))[0]
                 for i in range(15)]
        sect[s] = dict(tokens=sum(len(x) for x in ls),
                       slots=sum(max(0, len(x) - 2) for x in ls),
                       real=real, null=statistics.mean(nulls),
                       ratio=real / statistics.mean(nulls) if statistics.mean(nulls) else None)
    out['by_section'] = sect
    # label adjacency
    lab = defaultdict(set)
    for p in P:
        for x in p['lines']:
            if x['typ'] == 'L':
                lab[p['page']].update(x['words'])
    hit = sum(1 for t, v in rep.items() for pi, li, i in v
              if any(w in lab.get(pp[pi][0]['page'], ()) for w in t))
    n_rep = sum(len(v) for v in rep.values())
    hitb = sum(1 for t, v in occ.items() for pi, li, i in v
               if any(w in lab.get(pp[pi][0]['page'], ()) for w in t))
    n_all = sum(len(v) for v in occ.values())
    out['label_word_reuse'] = dict(repeated=hit, repeated_n=n_rep,
                                   baseline=hitb, baseline_n=n_all)
    # page concentration
    pc = Counter()
    for t, v in rep.items():
        for pi, li, i in v:
            pc[pp[pi][0]['page']] += 1
    tot = sum(pc.values())
    out['pages_with_repeats'] = len(pc)
    out['pages_with_prose'] = len(pp)
    out['top10_page_share'] = sum(v for _, v in pc.most_common(10)) / tot
    out['top_pages'] = dict(pc.most_common(12))
    return save('e04_sections_positions.json', out)


def e05(P, I):
    out = {}
    for name, pages in (('ZL3b', P), ('IT2a', I)):
        pp = L.page_prose(pages)
        lines = L.prose_lines(pages)
        out[name] = dict(tokens=sum(len(x) for x in lines),
                         types=len(set(w for x in lines for w in x)),
                         pages=len(pp),
                         k2=L.rep_stats(lines, 2)[:2], k3=L.rep_stats(lines, 3)[:2],
                         k4=L.rep_stats(lines, 4)[:2], k5=L.rep_stats(lines, 5)[:2],
                         split3=L.split_excess(pp, 3))
    return save('e05_crosstranscription.json', out)


def e06(P):
    lat = [os.path.join(L.W4, 'gall%d.shtml' % i) for i in range(1, 9)]
    lat = [x for x in lat if os.path.exists(x)]
    if not lat:
        lat = ['/workspace/work/gall%d.shtml' % i for i in range(1, 9)]
    pages = W4.latin_corpus(lat)
    lines = [x for k in sorted(pages) for x in pages[k]['lines']]
    n_tok = len([w for x in lines for w in x])
    # size-match by dropping whole chapters at random to the Voynich token count
    target = sum(len(x) for x in L.prose_lines(P))
    subs = []
    rng = random.Random(7)
    keys = sorted(pages)
    for trial in range(3):
        ks = keys[:]
        rng.shuffle(ks)
        sel = []; n = 0
        for k in ks:
            if n + pages[k]['tokens'] <= target:
                sel.append(k); n += pages[k]['tokens']
        sub = [x for k in sorted(sel) for x in pages[k]['lines']]
        subs.append((n, sub))
    out = dict(full=dict(tokens=n_tok, types=len(set(w for x in lines for w in x))),
               subsamples=[])
    for n, sub in subs:
        r = {k: L.rep_stats(sub, k) for k in (2, 3, 4, 5)}
        nulls = [L.rep_stats(L.null_within_line(sub, random.Random(400 + i)), 3)[0]
                 for i in range(10)]
        out['subsamples'].append(dict(tokens=n, real=r,
                                      null_rep3=statistics.mean(nulls)))
    return save('e06_latin_control.json', out)


# ---------------------------------------------------------------------------
# generator changes
# ---------------------------------------------------------------------------

def real_block(P):
    return W4.metrics_block(w4_pages(P))


def run_gen(train, layout, cls, seeds, **kw):
    ms = []
    for sd in seeds:
        g = cls(train, seed=sd, sigma_letter=SIGMA, **kw)
        ms.append(W4.gen_metrics(g.gen_corpus(layout)))
    return ms


def fit_param(train, layout, cls, key, target, lo, hi, kw_name, seeds=(1, 2)):
    """Two-probe linear solve on one parameter, in the style of wave 4's sigma fit."""
    def at(x):
        ms = run_gen(train, layout, cls, seeds, **{kw_name: x})
        return statistics.mean(m[key] for m in ms)
    a, b = at(lo), at(hi)
    if abs(b - a) < 1e-9:
        return lo, dict(lo=[lo, a], hi=[hi, b])
    x = lo + (target - a) * (hi - lo) / (b - a)
    return x, dict(lo=[lo, a], hi=[hi, b], target=target)


SIGMA = 0.3


def identity(ms, real_rep):
    """Do the generated repeats sit on the real repeated trigrams, or elsewhere?"""
    from collections import Counter as C
    out = []
    for m in ms:
        c = m['_tri']
        out.append((len(set(c) & real_rep), statistics.mean(c.get(t, 0) for t in real_rep)))
    return dict(overlap=statistics.mean(x[0] for x in out),
                mean_count_on_real_types=statistics.mean(x[1] for x in out))


def tri_counter(lines):
    c = Counter()
    for x in lines:
        for i in range(len(x) - 2):
            c[tuple(x[i:i + 3])] += 1
    return c


def gen_meta(gen):
    """metrics block plus the trigram table, for the identity check."""
    lines = [x for k in sorted(gen) for x in gen[k] if x]
    m = W4.gen_metrics(gen)
    m['_tri'] = tri_counter(lines)
    return m


def e07(P):
    """Fit the one parameter of each candidate change; save the fits."""
    global SIGMA
    B = w4_pages(P)
    real = real_block(P)
    layout = W4.layout_of(B)
    import run_experiments as R4
    SIGMA, probes = R4.sigma_for(B, real)
    print('sigma_letter fitted by the wave-4 routine: %.3f' % SIGMA)
    out = dict(sigma_letter=SIGMA, sigma_probes=probes,
               real={k: real.get(k) for k in KEYS}, fits={})
    x, pr = fit_param(B, layout, G.TopicGen, 'page_max_count', real['page_max_count'],
                      0.0, 1.0, 'sigma_page')
    out['fits']['M1_topic'] = dict(cls='TopicGen', param='sigma_page', value=x, probes=pr)
    x, pr = fit_param(B, layout, G.GammaGen, 'top10_share', real['top10_share'],
                      1.0, 1.12, 'gamma')
    out['fits']['M3_gamma'] = dict(cls='GammaGen', param='gamma', value=x, probes=pr)
    x, pr = fit_param(B, layout, G.PhraseGen, 'rep3', real['rep3'], 0.2, 0.4, 'p_bi',
                      seeds=(1, 2, 3))
    out['fits']['M5_phrase'] = dict(cls='PhraseGen', param='p_bi', value=x, probes=pr,
                                    extra=dict(replace_mode=True))
    return save('e07_fits.json', out)


def e08(P):
    """Metric table for the baseline and for every candidate change at its fitted value."""
    global SIGMA
    B = w4_pages(P)
    real = real_block(P)
    layout = W4.layout_of(B)
    import run_experiments as R4
    SIGMA, _ = R4.sigma_for(B, real)
    f = json.load(open(os.path.join(DATA, 'e07_fits.json')))['fits']
    real_lines = W4.lines_of(B)
    real_rep = {t for t, n in tri_counter(real_lines).items() if n >= 2}
    configs = [('G1_baseline', W4.RuleGen, {}),
               ('M1_topic', G.TopicGen, dict(sigma_page=f['M1_topic']['value'])),
               ('M3_gamma', G.GammaGen, dict(gamma=f['M3_gamma']['value'])),
               ('M5_phrase', G.PhraseGen, dict(p_bi=f['M5_phrase']['value'],
                                               replace_mode=True)),
               ('M5_phrase_p35', G.PhraseGen, dict(p_bi=0.35, replace_mode=True)),
               ('R7_phrase_table', G.PhraseTableGen, {})]
    out = dict(sigma_letter=SIGMA, fits=f, real={k: real.get(k) for k in KEYS},
               real_repeated_types=len(real_rep), configs={})
    for name, cls, kw in configs:
        ms = []
        for sd in (1, 2, 3):
            g = cls(B, seed=sd, sigma_letter=SIGMA, **kw)
            ms.append(gen_meta(g.gen_corpus(layout)))
        row = {k: statistics.mean(m[k] for m in ms) for k in KEYS}
        row['_sd'] = {k: statistics.pstdev([m[k] for m in ms]) for k in KEYS}
        row['_identity'] = identity(ms, real_rep)
        out['configs'][name] = row
        print('%-16s rep3 %.1f types %.0f top10 %.2f lag1 %.3f bMI %.3f overlap %.1f' % (
            name, row['rep3'], row['types'], row['top10_share'], row['lag1_repeat_pct'],
            row['boundary_MI'], row['_identity']['overlap']))
    return save('e08_generator_change.json', out)


def e09(P):
    """The branch's discriminative test on the baseline and on the two changes that work."""
    global SIGMA
    B = w4_pages(P)
    real = real_block(P)
    layout = W4.layout_of(B)
    import run_experiments as R4
    SIGMA, _ = R4.sigma_for(B, real)
    f = json.load(open(os.path.join(DATA, 'e07_fits.json')))['fits']
    real_pages = W4.pages_of(B)
    groups = {k: str(v.get('quire')) for k, v in B.items()}
    out = dict(sigma_letter=SIGMA, p_bi=f['M5_phrase']['value'], runs={})
    for name, cls, kw in (('G1_baseline', W4.RuleGen, {}),
                          ('M5_phrase_p35', G.PhraseGen,
                           dict(p_bi=0.35, replace_mode=True)),
                          ('R7_phrase_table', G.PhraseTableGen, {})):
        g = cls(B, seed=1, sigma_letter=SIGMA, **kw)
        gen = g.gen_corpus(layout)
        gen_pages = {k: [w for L2 in v for w in L2] for k, v in gen.items()}
        a = W4.auc_test_multi(real_pages, gen_pages, groups, n_splits=20)
        m = W4.gen_metrics(gen)
        out['runs'][name] = dict(auc=a, metrics={k: m[k] for k in KEYS})
        print('%-16s AUC %.4f +- %.4f  single: top10 %.3f count_sd %.3f' % (
            name, a['mean'], a['sd'], a['single_feature_auc']['top10_share'],
            a['single_feature_auc']['count_sd']))
    return save('e09_auc.json', out)


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    P, I = corpus()
    fns = dict(e01=lambda: e01(P), e02=lambda: e02(P), e03=lambda: e03(P),
               e04=lambda: e04(P), e05=lambda: e05(P, I), e06=lambda: e06(P),
               e07=lambda: e07(P), e08=lambda: e08(P), e09=lambda: e09(P))
    for k in (list(fns) if which == 'all' else [which]):
        print('==', k, flush=True)
        fns[k]()


if __name__ == '__main__':
    main()
