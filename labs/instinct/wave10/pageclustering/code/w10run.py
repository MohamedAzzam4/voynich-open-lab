#!/usr/bin/env python3
"""Wave 10 lane B: the runnable experiments.

    python3 w10run.py e01   # page and section structure across 26 corpora
    python3 w10run.py e02   # decomposition: how much is section, how much page
    python3 w10run.py e03   # page size and line structure
    python3 w10run.py e04   # the page boundary
    python3 w10run.py e05   # continuity across the boundary
    python3 w10run.py e06   # who carries the page structure
    python3 w10run.py e07   # the label layer
    python3 w10run.py e08   # IT2a and Currier A
"""
import csv
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

import w10lib as W
import w9lib as W9


# ---------------------------------------------------------------------------

def e01():
    """Both statistics, one parse, one null: page and section association."""
    C = W9.corpora()
    rows = []
    for t in ['voynich', 'it2a'] + W9.REAL:
        f = W9.tokens(C[t])
        n = len(f)
        a82 = W.mi_excess(f, W.bid_arith(n, 82), reps=5)
        a5 = W.mi_excess(f, W.bid_arith(n, 5), reps=5)
        rows.append(dict(tag=t, tokens=n, types=len(set(f)),
                         page_excess=a82['excess'], page_mi=a82['mi'], page_null=a82['null'],
                         section_excess=a5['excess'], section_mi=a5['mi'], section_null=a5['null']))
    # the manuscript on its own physical pages and its own sections
    manu = {}
    for tag in ('ZL', 'IT'):
        P = W.manu(tag)
        f = W.flat(P)
        pid = W.page_ids(P)
        sid, secs = W.bid_section_real(P)
        rp = W.mi_excess(f, pid, reps=5)
        rs = W.mi_excess(f, sid, reps=5)
        both = [a * 100 + b for a, b in zip(sid, pid)]
        rj = W.mi_excess(f, both, reps=5)
        manu[tag] = dict(tag=tag, tokens=len(f), types=len(set(f)), pages=len(P), sections=secs,
                         real_page=rp, real_section=rs, real_joint=rj,
                         page_within_section=rj['excess'] - rs['excess'],
                         section_share_of_total=rs['excess'] / rj['excess'] if rj['excess'] else None,
                         arith82=W.mi_excess(f, W.bid_arith(len(f), 82), reps=5),
                         arith5=W.mi_excess(f, W.bid_arith(len(f), 5), reps=5))
    # wave 9's rare-word clustering ratio, on the same parse and both partitions
    for tag in ('ZL', 'IT'):
        P = W.manu(tag)
        f = W.flat(P)
        manu[tag]['clustering_real_pages'] = W.clustering_ids(f, W.page_ids(P), len(P))
        manu[tag]['clustering_arith82'] = W.clustering_ids(f, W.bid_arith(len(f), 82), 82)
    clus = []
    for t in W9.REAL:
        f = W9.tokens(C[t])
        clus.append(W.clustering_ids(f, W.bid_arith(len(f), 82), 82)['ratio'])
    real_pg = sorted(r['page_excess'] for r in rows if r['tag'] not in ('voynich', 'it2a'))
    real_sc = sorted(r['section_excess'] for r in rows if r['tag'] not in ('voynich', 'it2a'))
    zl = [r for r in rows if r['tag'] == 'voynich'][0]
    it = [r for r in rows if r['tag'] == 'it2a'][0]
    rank_pg = sum(1 for x in real_pg if x < zl['page_excess']) + 1
    rank_sc = sum(1 for x in real_sc if x < zl['section_excess']) + 1
    out = dict(corpora=rows, manuscript=manu,
               real_page_range=[min(real_pg), max(real_pg)], real_page_median=statistics.median(real_pg),
               real_section_range=[min(real_sc), max(real_sc)], real_section_median=statistics.median(real_sc),
               zl_page_rank=rank_pg, of=len(real_pg), zl_section_rank=rank_sc,
               it_page_rank=sum(1 for x in real_pg if x < it['page_excess']) + 1,
               it_section_rank=sum(1 for x in real_sc if x < it['section_excess']) + 1,
               real_clustering_range=[min(clus), max(clus)], real_clustering_median=statistics.median(clus),
               zl_clustering_rank=sum(1 for x in clus if x < manu['ZL']['clustering_arith82']['ratio']) + 1)
    W.save('e01_structure.json', out)
    W.table('e01_structure.csv', rows, ['tag', 'tokens', 'types', 'page_excess', 'page_mi', 'page_null',
                                        'section_excess', 'section_mi', 'section_null'])
    for r in sorted(rows, key=lambda r: r['page_excess']):
        print('%-16s page %.4f  section %.4f' % (r['tag'], r['page_excess'], r['section_excess']))
    print('ZL real pages %.4f (rank %d/%d) real sections %.4f (rank %d) page-within-section %.4f'
          % (manu['ZL']['real_page']['excess'], rank_pg, len(real_pg),
             manu['ZL']['real_section']['excess'], rank_sc, manu['ZL']['page_within_section']))
    print('ZL real_joint %.4f section share %.3f' % (manu['ZL']['real_joint']['excess'],
                                                     manu['ZL']['section_share_of_total']))
    print('rare-word clustering: real pages %.2f, arithmetic 82 %.2f; real corpora %.2f-%.2f (median %.2f), rank %d/25'
          % (manu['ZL']['clustering_real_pages']['ratio'], manu['ZL']['clustering_arith82']['ratio'],
             min(clus), max(clus), statistics.median(clus),
             sum(1 for x in clus if x < manu['ZL']['clustering_arith82']['ratio']) + 1))
    return out


# ---------------------------------------------------------------------------

def e02():
    """Where the association sits: section, page-within-section, frequency band."""
    out = {}
    C = W9.corpora()
    for tag in ('ZL', 'IT'):
        P = W.manu(tag)
        f = W.flat(P)
        pid = W.page_ids(P)
        sid, secs = W.bid_section_real(P)
        both = [a * 100 + b for a, b in zip(sid, pid)]
        out[tag] = dict(
            pages=len(P), sections=secs, tokens=len(f),
            page=W.mi_bands(f, pid, reps=5),
            section=W.mi_bands(f, sid, reps=5),
            joint=W.mi_bands(f, both, reps=5),
            arith82=W.mi_bands(f, W.bid_arith(len(f), 82), reps=5),
            arith5=W.mi_bands(f, W.bid_arith(len(f), 5), reps=5))
        out[tag]['page_within_section'] = (out[tag]['joint']['excess'] - out[tag]['section']['excess'])
    # the same band split on the real corpora, at the matched 82-block page
    bands = defaultdict(list)
    tot = []
    for t in W9.REAL:
        f = W9.tokens(C[t])
        m = W.mi_bands(f, W.bid_arith(len(f), 82), reps=3)
        tot.append(m['excess'])
        for k, v in m['bands'].items():
            bands[k].append(v['excess'])
    out['real82'] = dict(excess_range=[min(tot), max(tot)], excess_median=statistics.median(tot),
                         bands={k: dict(median=statistics.median(v), lo=min(v), hi=max(v))
                                for k, v in bands.items()})
    W.save('e02_decompose.json', out)
    rows = []
    for tag in ('ZL', 'IT'):
        for nm in ('page', 'section', 'joint', 'arith82', 'arith5'):
            r = dict(tag=tag, partition=nm, excess=out[tag][nm]['excess'])
            for k, v in out[tag][nm]['bands'].items():
                r['band_' + k] = v['excess']
            rows.append(r)
    for k, v in out['real82']['bands'].items():
        rows.append(dict(tag='real_median', partition='arith82', band_median=v['median'], band='%s' % k))
    W.table('e02_bands.csv', rows, ['tag', 'partition', 'excess', 'band', 'band_median',
                                    'band_1', 'band_2', 'band_3-5', 'band_6-20', 'band_21+'])
    for tag in ('ZL', 'IT'):
        o = out[tag]
        print('%s: page %.4f section %.4f joint %.4f page-within-section %.4f' %
              (tag, o['page']['excess'], o['section']['excess'], o['joint']['excess'], o['page_within_section']))
        for nm in ('page', 'section', 'joint'):
            print('   %-8s bands %s' % (nm, ' '.join('%s %.4f' % (k, v['excess'])
                                                     for k, v in o[nm]['bands'].items())))
    print('real82 total %.4f (%.4f-%.4f)' % (out['real82']['excess_median'], *out['real82']['excess_range']))
    print('real82 bands', {k: round(v['median'], 4) for k, v in out['real82']['bands'].items()})
    return out


# ---------------------------------------------------------------------------

def e03():
    """Is the page a fixed amount of text?  And are its ends marked?"""
    out = {}
    for tag in ('ZL', 'IT'):
        P = W.manu(tag)
        sizes = [sum(len(L) for L in p['lines']) for p in P]
        nlines = [len(p['lines']) for p in P]
        lastlen = [len(p['lines'][-1]) for p in P]
        ratios = []
        for p in P:
            if len(p['lines']) < 3:
                continue
            med = statistics.median(len(x) for x in p['lines'][:-1])
            if med:
                ratios.append(len(p['lines'][-1]) / med)
        rng = random.Random(1)
        ctrl = []
        for p in P:
            if len(p['lines']) < 4:
                continue
            i = rng.randrange(1, len(p['lines']) - 1)
            med = statistics.median(len(x) for j, x in enumerate(p['lines']) if j != i)
            if med:
                ctrl.append(len(p['lines'][i]) / med)
        # short line -> next line gallows-initial
        short, long_ = [], []
        for p in P:
            ls = p['lines']
            for i in range(len(ls) - 1):
                (short if len(ls[i]) <= 5 else long_).append(ls[i + 1][0][0] in W.GAL)
        # by section
        sec = {}
        for s in sorted({p['section'] for p in P}):
            q = [p for p in P if p['section'] == s]
            sec[s] = dict(pages=len(q), tokens=sum(sum(len(L) for L in p['lines']) for p in q),
                          mean_tokens=statistics.mean(sum(len(L) for L in p['lines']) for p in q),
                          mean_last_line=statistics.mean(len(p['lines'][-1]) for p in q),
                          mean_lines=statistics.mean(len(p['lines']) for p in q))
        out[tag] = dict(
            pages=len(P), tokens=sum(sizes),
            size_mean=statistics.mean(sizes), size_sd=statistics.stdev(sizes),
            size_cv=statistics.stdev(sizes) / statistics.mean(sizes),
            size_min=min(sizes), size_max=max(sizes),
            lines_mean=statistics.mean(nlines), lines_sd=statistics.stdev(nlines),
            last_line_mean=statistics.mean(lastlen),
            all_line_mean=statistics.mean(len(L) for p in P for L in p['lines']),
            last_over_own_median=statistics.mean(ratios), last_over_own_median_med=statistics.median(ratios),
            control_over_own_median=statistics.mean(ctrl), control_over_own_median_med=statistics.median(ctrl),
            p_next_gallows_after_short=sum(short) / len(short), n_short=len(short),
            p_next_gallows_after_long=sum(long_) / len(long_), n_long=len(long_),
            sections=sec)
        print('%s: %d pages, tokens %.0f sd %.0f cv %.2f (%.0f-%.0f), lines %.1f' %
              (tag, len(P), out[tag]['size_mean'], out[tag]['size_sd'], out[tag]['size_cv'],
               out[tag]['size_min'], out[tag]['size_max'], out[tag]['lines_mean']))
        print('   last line %.2f vs all %.2f; ratio to own median %.2f (control %.2f)' %
              (out[tag]['last_line_mean'], out[tag]['all_line_mean'],
               out[tag]['last_over_own_median'], out[tag]['control_over_own_median']))
        print('   P(next gallows | short line) %.3f (n=%d) vs long %.3f (n=%d)' %
              (out[tag]['p_next_gallows_after_short'], out[tag]['n_short'],
               out[tag]['p_next_gallows_after_long'], out[tag]['n_long']))
    W.save('e03_pagesize.json', out)
    rows = []
    for tag in ('ZL', 'IT'):
        o = out[tag]
        for s, v in o['sections'].items():
            rows.append(dict(tag=tag, section=s, pages=v['pages'], tokens=v['tokens'],
                             mean_tokens=v['mean_tokens'], mean_last_line=v['mean_last_line'],
                             mean_lines=v['mean_lines']))
    W.table('e03_sections.csv', rows, ['tag', 'section', 'pages', 'tokens', 'mean_tokens',
                                       'mean_last_line', 'mean_lines'])
    return out


# ---------------------------------------------------------------------------

def e04():
    """The page boundary, measured the way wave 4 measured the line break."""
    out = {}
    for tag in ('ZL', 'IT', 'A'):
        P = W.manu(tag)
        pr = W.pairs_by_position(P)
        pf = [p['lines'][0][0] for p in P]
        lf = [L[0] for p in P for i, L in enumerate(p['lines']) if i > 0]
        interior = [w for p in P for L in p['lines'] for w in L[1:]]
        pl = [p['lines'][-1][-1] for p in P]
        ll = [L[-1] for p in P for L in p['lines']]
        # length-matched control for the page-last word
        by_len = defaultdict(list)
        for p in P:
            for L in p['lines']:
                by_len[len(L)].append(L[-1])
        obs = sum(1 for p in P if p['lines'][-1][-1].endswith('y')) / len(P)
        obs_m = sum(1 for p in P if p['lines'][-1][-1].endswith('m')) / len(P)
        rng = random.Random(7)
        cy, cm = [], []
        for _ in range(500):
            samp = [rng.choice(by_len[len(p['lines'][-1])]) for p in P if by_len[len(p['lines'][-1])]]
            cy.append(sum(1 for w in samp if w.endswith('y')) / len(samp))
            cm.append(sum(1 for w in samp if w.endswith('m')) / len(samp))
        # strip-the-gallows test on the page-first word
        types = set(w for p in P for L in p['lines'] for w in L)
        galw = [w for p in P for L in p['lines'] for w in L if w[0] in W.GAL and len(w) > 2]
        strip_pf = sum(1 for w in pf if w[0] in W.GAL and len(w) > 2 and w[1:] in types) / len(pf)
        ctrl_strip = []
        for _ in range(200):
            s = rng.sample(galw, min(len(pf), len(galw)))
            ctrl_strip.append(sum(1 for w in s if w[1:] in types) / len(s))
        n_short_last = sum(1 for p in P if len(p['lines'][-1]) <= 5)
        n_gal_first = sum(1 for w in pf if w[0] in W.GAL)
        p_short_mid = sum(1 for p in P for L in p['lines'][:-1] if len(L) <= 5) / \
            sum(1 for p in P for L in p['lines'][:-1])
        p_gal_linefirst = sum(1 for w in lf if w[0] in W.GAL) / len(lf)
        out[tag] = dict(
            pages=len(P),
            ends=dict(short_last=n_short_last, of=len(P), p_mid_short=p_short_mid,
                      binomial_z=(n_short_last / len(P) - p_short_mid) /
                      math.sqrt(p_short_mid * (1 - p_short_mid) / len(P)),
                      gallows_first=n_gal_first, p_line_first_gallows=p_gal_linefirst,
                      gallows_z=(n_gal_first / len(P) - p_gal_linefirst) /
                      math.sqrt(p_gal_linefirst * (1 - p_gal_linefirst) / len(P))),
            page_first=W.position_profile(pf), line_first=W.position_profile(lf),
            interior=W.position_profile(interior),
            page_last=W.position_profile(pl), line_last=W.position_profile(ll),
            page_first_stripped=W.position_profile([W.strip_gallows(w) for w in pf]),
            page_last_y_matched=dict(observed=obs, control=statistics.mean(cy),
                                     control_sd=statistics.stdev(cy)),
            page_last_m_matched=dict(observed=obs_m, control=statistics.mean(cm),
                                     control_sd=statistics.stdev(cm)),
            strip_gallows=dict(page_first=strip_pf, control=statistics.mean(ctrl_strip),
                               control_sd=statistics.stdev(ctrl_strip)),
            boundary={k: dict(mi=W.boundary_mi(v), sandhi=W.sandhi(v)) for k, v in pr.items()})
        print('== %s (%d pages)' % (tag, len(P)))
        for nm in ('page_first', 'line_first', 'interior', 'page_last', 'line_last', 'page_first_stripped'):
            q = out[tag][nm]
            print('  %-20s n=%5d gal %.3f qo %.3f ch %.3f y %.3f m %.3f len %.2f' %
                  (nm, q['n'], q['gallows'], q['qo'], q['ch'], q['y_end'], q['m_end'], q['mean_len']))
        e = out[tag]['ends']
        print('  pages ending on a short line %d/%d (mid-page rate %.3f, z %.1f); starting gallows-initial %d/%d (line-first %.3f, z %.1f)' %
              (e['short_last'], e['of'], e['p_mid_short'], e['binomial_z'],
               e['gallows_first'], e['of'], e['p_line_first_gallows'], e['gallows_z']))
        print('  page-last y %.3f vs length-matched %.3f (sd %.3f); m %.3f vs %.3f' %
              (obs, statistics.mean(cy), statistics.stdev(cy), obs_m, statistics.mean(cm)))
        print('  strip-gallows existing type: page-first %.3f vs control %.3f (sd %.3f)' %
              (strip_pf, statistics.mean(ctrl_strip), statistics.stdev(ctrl_strip)))
        for k in ('within', 'linebrk', 'pagebrk'):
            b = out[tag]['boundary'][k]
            print('  %-8s n=%5d boundary MI %.4f null %.4f (z %.1f)  sandhi ratio %.2f  P(qo|-y) %.3f' %
                  (k, b['mi']['n'], b['mi']['mi'], b['mi']['null'], b['mi']['z'],
                   b['sandhi']['ratio'], b['sandhi']['p_qo_given_y']))
    W.save('e04_boundary.json', out)
    rows = []
    for tag in ('ZL', 'IT', 'A'):
        for nm in ('page_first', 'line_first', 'interior', 'page_last', 'line_last', 'page_first_stripped'):
            q = dict(out[tag][nm]); q['tag'] = tag; q['position'] = nm
            rows.append(q)
    W.table('e04_profiles.csv', rows, ['tag', 'position', 'n', 'gallows', 'qo', 'ch', 'o',
                                       'y_end', 'm_end', 'mean_len'])
    return out


# ---------------------------------------------------------------------------

def e05():
    """Does the text flow across the page break?  Distance-matched windows."""
    out = {}
    C = W9.corpora()
    for tag in ('ZL', 'IT'):
        P = W.manu(tag)
        sim = W.boundary_similarity(P, size=25)
        big = W.bigram_clustering(P)
        rep = W.repeat_crossings(P)
        dec = W.page_similarity_decay(W.flat(P), W.page_ids(P), 10)
        out[tag] = dict(similarity=sim, bigram=big, repeats=rep, decay={str(k): v for k, v in dec.items()})
        print('== %s' % tag)
        print('  window similarity across the break %.4f vs matched within %.4f (delta %.4f, z %.1f)' %
              (sim['cross'], sim['within'], sim['delta'], sim['delta_z']))
        print('  same at 81 random points: delta %.4f (sd %.4f)' % (sim['random_delta'], sim['random_delta_sd']))
        print('  repeated bigrams: %d pairs, %d same page, %.1f expected, ratio %.2f' %
              (big['pairs'], big['same'], big['expected'], big['ratio']))
        print('  lag-1 repeats %d, crossing a page %.3f vs chance %.3f' %
              (rep['lag1'], rep['lag1_cross_share'], rep['break_share']))
        print('  page-to-page cosine: d=1 %.3f d=5 %.3f d=10 %.3f, far %.3f' %
              (dec[1]['near'], dec[5]['near'], dec[10]['near'], dec[1]['far']))
    real = []
    for t in W9.REAL:
        f = W9.tokens(C[t])
        n = len(f)
        bid = W.bid_arith(n, 82)
        pages = [dict(lines=[[]]) for _ in range(82)]
        for w, b in zip(f, bid):
            pages[b]['lines'][0].append(w)
        real.append((W.bigram_clustering(pages)['ratio'], t))
    out['real_bigram'] = sorted(real)
    print('  real corpora bigram clustering ratio: %.2f - %.2f (median %.2f)' %
          (min(r[0] for r in real), max(r[0] for r in real), statistics.median(r[0] for r in real)))
    print('  manuscript ranks %d of %d' % (sum(1 for r in real if r[0] < out['ZL']['bigram']['ratio']) + 1,
                                           len(real) + 1))
    dec_real = []
    for t in W9.REAL:
        f = W9.tokens(C[t])
        d = W.page_similarity_decay(f, W.bid_arith(len(f), 82), 10)
        dec_real.append((d[1]['near'] / d[1]['far'], d[10]['near'] / d[1]['far'], t))
    out['real_decay'] = sorted(dec_real)
    print('  real d1/far ratio %.2f-%.2f (median %.2f); manuscript %.2f' %
          (min(x[0] for x in dec_real), max(x[0] for x in dec_real),
           statistics.median(x[0] for x in dec_real),
           out['ZL']['decay']['1']['near'] / out['ZL']['decay']['1']['far']))
    W.save('e05_continuity.json', out)
    return out


# ---------------------------------------------------------------------------

def e06():
    """Who carries the page structure, and is the vocabulary small and uniform?"""
    out = {}
    C = W9.corpora()
    for tag in ('ZL', 'IT'):
        P = W.manu(tag)
        f = W.flat(P)
        pid = W.page_ids(P)
        conc = W.mi_concentration(f, pid)
        cnt = Counter(f)
        # effective vocabulary: types needed for 90 per cent of tokens
        cum = 0
        need = 0
        for w, c in cnt.most_common():
            cum += c
            need += 1
            if cum >= 0.9 * len(f):
                break
        per_page_types = [len(set(w for L in p['lines'] for w in L)) for p in P]
        where = defaultdict(set)
        for i, b in enumerate(pid):
            where[f[i]].add(b)
        out[tag] = dict(concentration=conc, types=len(cnt), tokens=len(f),
                        effective_vocab90=need, effective_vocab90_share=need / len(cnt),
                        per_page_types_mean=statistics.mean(per_page_types),
                        per_page_ttr=statistics.mean(
                            len(set(w for L in p['lines'] for w in L)) / max(1, sum(len(L) for L in p['lines']))
                            for p in P),
                        type_page_breadth=statistics.mean(len(v) for v in where.values()),
                        single_page_type_share=sum(1 for v in where.values() if len(v) == 1) / len(where))
    real = defaultdict(list)
    for t in W9.REAL:
        f = W9.tokens(C[t])
        n = len(f)
        bid = W.bid_arith(n, 82)
        cnt = Counter(f)
        cum = 0
        need = 0
        for w, c in cnt.most_common():
            cum += c
            need += 1
            if cum >= 0.9 * n:
                break
        where = defaultdict(set)
        for i, b in enumerate(bid):
            where[f[i]].add(b)
        blocks = defaultdict(list)
        for i, b in enumerate(bid):
            blocks[b].append(f[i])
        real['effective_vocab90_share'].append(need / len(cnt))
        real['type_page_breadth'].append(statistics.mean(len(v) for v in where.values()))
        real['single_page_type_share'].append(sum(1 for v in where.values() if len(v) == 1) / len(where))
        real['per_page_ttr'].append(statistics.mean(len(set(v)) / len(v) for v in blocks.values()))
        real['top10_share'].append(W.mi_concentration(f, bid)['top10_share'])
    out['real'] = {k: dict(median=statistics.median(v), lo=min(v), hi=max(v)) for k, v in real.items()}
    # power: how much page-local naming would this instrument have detected?
    P = W.manu('ZL')
    f0 = W.flat(P)
    pid0 = W.page_ids(P)
    base = W.mi_excess(f0, pid0, reps=5)
    power = {}
    rng = random.Random(3)
    for k in (1, 2, 3, 5, 10):
        reps = []
        for r in range(5):
            f = f0[:]
            for pg in range(len(P)):
                pos = [i for i, b in enumerate(pid0) if b == pg]
                nm = 'name%d_%d' % (pg, r)
                for i in rng.sample(pos, k):
                    f[i] = nm
            reps.append(W.mi_excess(f, pid0, reps=3)['excess'])
        power[k] = dict(excess=statistics.mean(reps), added=statistics.mean(reps) - base['excess'])
    out['power'] = dict(base=base['excess'], null_sd=base['null_sd'], by_k=power)
    print('power: base %.4f; one page-unique name per page used k times adds %s' %
          (base['excess'], {k: round(v['added'], 4) for k, v in power.items()}))
    for tag in ('ZL', 'IT'):
        o = out[tag]
        print('%s: top10 of positive page-MI %.3f, top25 %.3f, top50 %.3f, top100 %.3f (%d positive types)' %
              (tag, o['concentration']['top10_share'], o['concentration']['top25_share'],
               o['concentration']['top50_share'], o['concentration']['top100_share'],
               o['concentration']['positive_types']))
        print('   effective vocab 90%% %d (%.2f of types); per-page TTR %.3f; breadth %.2f; single-page %.3f' %
              (o['effective_vocab90'], o['effective_vocab90_share'], o['per_page_ttr'],
               o['type_page_breadth'], o['single_page_type_share']))
    print('real: ', {k: round(v['median'], 3) for k, v in out['real'].items()})
    W.save('e06_lexical.json', out)
    return out


# ---------------------------------------------------------------------------

def e07():
    """The label layer: is the page-local content in the labels?"""
    path = os.path.join(W.LAB, 'data', 'labels_all.csv')
    rows = list(csv.DictReader(open(path)))
    lab = defaultdict(list)          # page -> [word]
    for r in rows:
        for w in (r.get('tokens') or r.get('raw_text') or '').split():
            lab[r['page']].append(w)
    ntok = sum(len(v) for v in lab.values())
    types = Counter(w for v in lab.values() for w in v)
    pages_of = defaultdict(set)
    for pg, ws in lab.items():
        for w in set(ws):
            pages_of[w].add(pg)
    # prose control, same page set, frequency-matched types
    P = W.manu('ZL')
    prose = Counter(w for p in P for L in p['lines'] for w in L)
    ppages = defaultdict(set)
    for p in P:
        for w in set(w for L in p['lines'] for w in L):
            ppages[w].add(p['page'])
    rng = random.Random(11)
    # matched control: for every label type draw a prose type of the same count
    by_count = defaultdict(list)
    for w, c in prose.items():
        by_count[min(c, 20)].append(w)
    ctrl_breadth, ctrl_single = [], []
    for _ in range(300):
        tot_b, tot_s = [], []
        for w, c in types.items():
            pool = by_count[min(c, 20)]
            if not pool:
                continue
            x = rng.choice(pool)
            tot_b.append(len(ppages[x]))
        ctrl_breadth.append(statistics.mean(tot_b))
    obs_breadth = statistics.mean(len(pages_of[w]) for w in types)
    # jar labels vs prose
    jar = [r for r in rows if (r.get('subtype') or '').startswith('Lc')]
    jarw = [w for r in jar for w in (r.get('tokens') or '').split()]
    jar_in_prose = sum(1 for w in jarw if w in prose) / len(jarw) if jarw else 0.0
    out = dict(label_tokens=ntok, label_types=len(types), label_pages=len(lab),
               pages_per_label_type=obs_breadth,
               pages_per_label_type_control=statistics.mean(ctrl_breadth),
               control_sd=statistics.stdev(ctrl_breadth),
               single_page_label_share=sum(1 for w in types if len(pages_of[w]) == 1) / len(types),
               label_tokens_in_prose=sum(1 for v in lab.values() for w in v if w in prose) / ntok,
               jar_loci=len(jar), jar_tokens=len(jarw), jar_in_prose=jar_in_prose)
    W.save('e07_labels.json', out)
    print(out)
    return out


# ---------------------------------------------------------------------------

def e08():
    """Cross-transcription and Currier A for every headline number."""
    out = {}
    C = W9.corpora()
    for tag in ('ZL', 'IT', 'A'):
        P = W.manu(tag)
        f = W.flat(P)
        pid = W.page_ids(P)
        sid, secs = W.bid_section_real(P)
        both = [a * 100 + b for a, b in zip(sid, pid)]
        pg = W.mi_excess(f, pid, reps=5)
        sc = W.mi_excess(f, sid, reps=5)
        jt = W.mi_excess(f, both, reps=5)
        pf = [p['lines'][0][0] for p in P]
        pl = [p['lines'][-1][-1] for p in P]
        pr = W.pairs_by_position(P)
        out[tag] = dict(pages=len(P), tokens=len(f), types=len(set(f)),
                        page_excess=pg['excess'], section_excess=sc['excess'], joint_excess=jt['excess'],
                        page_within_section=jt['excess'] - sc['excess'],
                        gallows_page_first=sum(1 for w in pf if w[0] in W.GAL) / len(pf),
                        y_page_last=sum(1 for w in pl if w.endswith('y')) / len(pl),
                        m_page_last=sum(1 for w in pl if w.endswith('m')) / len(pl),
                        last_line_ratio=statistics.mean(
                            len(p['lines'][-1]) / statistics.median(len(x) for x in p['lines'][:-1])
                            for p in P if len(p['lines']) > 2),
                        pagebrk_boundary_mi=W.boundary_mi(pr['pagebrk'])['excess'],
                        linebrk_boundary_mi=W.boundary_mi(pr['linebrk'])['excess'],
                        sandhi_pagebrk=W.sandhi(pr['pagebrk'])['p_qo_given_y'],
                        sandhi_linebrk=W.sandhi(pr['linebrk'])['p_qo_given_y'])
    # Currier A against the real corpora at A's own size: 10 contiguous windows
    # of A's token count from each full source, the same construction wave 9 used
    A = out['A']
    full = W9.full_texts()
    vals = {'page_excess': [], 'section_excess': []}
    for t, f in full.items():
        n = A['tokens']
        if len(f) < n:
            continue
        starts = [int(x) for x in np.linspace(0, len(f) - n, 10)]
        for st in starts:
            w = f[st:st + n]
            vals['page_excess'].append(W.mi_excess(w, W.bid_arith(n, 82), reps=2)['excess'])
            vals['section_excess'].append(W.mi_excess(w, W.bid_arith(n, 5), reps=2)['excess'])
    ranks = {}
    for key, v in vals.items():
        ranks[key] = dict(rank=sum(1 for x in v if x < A[key]) + 1, of=len(v),
                          lo=min(v), hi=max(v), median=statistics.median(v))
    out['A_ranks'] = ranks
    W.save('e08_cross.json', out)
    for tag in ('ZL', 'IT', 'A'):
        o = out[tag]
        print('%-3s pages %3d tokens %5d  page %.4f section %.4f within %.4f  gal-first %.3f  y-last %.3f  lastline %.2f  pgbrk MI %.4f' %
              (tag, o['pages'], o['tokens'], o['page_excess'], o['section_excess'], o['page_within_section'],
               o['gallows_page_first'], o['y_page_last'], o['last_line_ratio'], o['pagebrk_boundary_mi']))
    print('A ranks', ranks)
    return out


# ---------------------------------------------------------------------------

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    fns = dict(e01=e01, e02=e02, e03=e03, e04=e04, e05=e05, e06=e06, e07=e07, e08=e08)
    if which == 'all':
        for k in sorted(fns):
            print('### %s' % k)
            fns[k]()
    else:
        fns[which]()
