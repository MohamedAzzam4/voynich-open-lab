#!/usr/bin/env python3
"""Wave 8 lane B: can a homophonic word-level cipher be falsified?

Wave 7 left one cipher standing: a smaller underlying vocabulary, a few extra
written forms for the frequent types, and a line-local rule choosing among the
forms.  It also said nothing in the repository can see it.  This script builds
the instrument that tries, and reports whichever of the two honest outcomes the
numbers support: a measurement that excludes it, or a demonstration that its
parameters can always be tuned to fit.

Stages
  e01  the real corpora: every statistic this lane introduces, on ZL3b, IT2a
       and 23 real texts, so each statistic has an empirical null
  e02  the complementarity detail: per-type capacity at the top of the corpus
  e03  the cipher grid: forward simulation at several parameter settings
  e04  the onset families: the one homophone-like structure the corpus has
  e05  the spectrum handles: equal-rate pairs, and whether they have any power
  e06  free variation: context exchangeability, with the same null
  e07  the fit: does a tuned cipher land inside the cloud of real texts?

    python3 w8run.py e01 e02 e03 e04 e05 e06 e07
"""
import itertools
import json
import math
import os
import sys
sys.setrecursionlimit(50000)
from collections import Counter

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w8lib as L

TOPS = (10, 20, 30, 40, 60, 100, 200)


# ---------------------------------------------------------------------------

def top_shares(lines):
    cnt = Counter(w for x in lines for w in x)
    N = sum(cnt.values())
    mc = cnt.most_common()
    return {k: round(100 * sum(v for _, v in mc[:k]) / N, 2) for k in TOPS}


def pairing_residual(lines, ntop=40):
    """Mean |log(c_2i / c_2i+1)| over adjacent pairs of the sorted top counts.

    Adjacent pairing is the exact minimiser of the summed log gap in one
    dimension, so this is the best a homophonic cipher's equal-rate structure
    could ever look on this corpus.
    """
    cnt = Counter(w for x in lines for w in x)
    c = [v for _, v in cnt.most_common(ntop)]
    g = [abs(math.log(c[i] / c[i + 1])) for i in range(0, len(c) - 1, 2)]
    return round(float(np.mean(g)), 4)


def corpus_stats(lines, tag):
    cnt = Counter(w for x in lines for w in x)
    top1 = cnt.most_common(1)[0][0]
    md, mdw = L.max_disjoint_count(lines, top1)
    cap, c1, picked = L.capacity(lines, top1, max(2, int(round(c1_half(cnt, top1)))))
    st = dict(tag=tag, tokens=sum(len(x) for x in lines), lines=len(lines),
              types=len(cnt),
              top1=top1, top1_count=cnt[top1], top1_maxdisjoint=md, top1_disjoint_of=mdw,
              top1_capacity_half=cap,
              zero_pairs_top20=L.cooc_top(lines, 20)['zero'],
              matching40=L.disjoint_matching(lines, 40)['matching'],
              matching100=L.disjoint_matching(lines, 100)['matching'],
              pairing_residual=pairing_residual(lines, 40))
    st.update({('top%d' % k): v for k, v in top_shares(lines).items()})
    f = L.features(lines)
    for k in ('hapax_share', 'doubleton_share', 'tripleton_share', 'rep3',
              'zipf_slope', 'count_dispersion', 'top10_share', 'top100_share'):
        st[k] = round(f[k], 4) if isinstance(f[k], float) else f[k]
    return st


def c1_half(cnt, top1):
    return cnt[top1] / 2.0


# ---------------------------------------------------------------------------

def e01():
    rows = []
    for tag in ['ZL'] + L.all_real():
        lines = L.load_voynich('ZL') if tag == 'ZL' else L.load_real(tag)
        rows.append(corpus_stats(lines, tag))
    rows.insert(1, corpus_stats(L.load_voynich('IT'), 'IT'))
    L.save('e01_real.json', rows)
    hdr = ['tag', 'tokens', 'lines', 'types', 'top1', 'top1_count', 'top1_maxdisjoint',
           'top1_disjoint_of', 'top1_capacity_half', 'zero_pairs_top20', 'matching40',
           'matching100', 'pairing_residual', 'top10', 'top20', 'top40', 'top100',
           'hapax_share', 'doubleton_share', 'tripleton_share', 'rep3', 'zipf_slope']
    L.write_csv('e01_real.csv', hdr, [[r.get(h) for h in hdr] for r in rows])
    print('e01 real corpora: %d rows' % len(rows))


def e02():
    out = {}
    for tag, lines in (('ZL', L.load_voynich('ZL')), ('IT', L.load_voynich('IT'))):
        cnt = Counter(w for x in lines for w in x)
        top = [w for w, _ in cnt.most_common(20)]
        rows = []
        for w in top:
            md, mdw = L.max_disjoint_count(lines, w)
            cap_half, _, picked = L.capacity(lines, w, max(2, int(round(cnt[w] / 2.0))))
            cap_10, _, picked10 = L.capacity(lines, w, 10)
            rows.append(dict(word=w, count=cnt[w], max_disjoint=md,
                             max_disjoint_of=mdw,
                             capacity_halffreq=cap_half,
                             capacity_count10=cap_10,
                             n_picked_10=len(picked10)))
        out[tag] = rows
    # robustness: the same test under the 7-token and 20-token line definitions
    recut = {}
    for tag, lines in (('ZL', L.load_voynich('ZL')), ('IT', L.load_voynich('IT'))):
        for kk in (7, 20):
            toks = [w for x in lines for w in x]
            cl = [toks[i:i + kk] for i in range(0, len(toks), kk)]
            cnt = Counter(w for x in cl for w in x)
            t1 = cnt.most_common(1)[0][0]
            md, _ = L.max_disjoint_count(cl, t1)
            recut['%s_%d' % (tag, kk)] = dict(
                zero_pairs_top20=L.cooc_top(cl, 20)['zero'],
                matching40=L.disjoint_matching(cl, 40)['matching'],
                top1=t1, top1_count=cnt[t1], top1_maxdisjoint=md)
    out['recut'] = recut
    L.save('e02_capacity.json', out)
    hdr = ['corpus', 'word', 'count', 'max_disjoint', 'max_disjoint_of',
           'capacity_halffreq', 'capacity_count10', 'n_picked_10']
    rows = [[t] + [r[h] for h in hdr[1:]] for t in ('ZL', 'IT') for r in out[t]]
    L.write_csv('e02_capacity.csv', hdr, rows)
    print('e02 capacity: ZL top1 max disjoint %d / %d' % (out['ZL'][0]['max_disjoint'], out['ZL'][0]['count']))


def e03():
    grid = []
    for base in L.BASES:
        lines = L.load_real(base)
        f0 = L.features(lines)
        for M in (10, 20, 50, 100, 300):
            for k in (2, 3):
                for rule in ('line', 'token'):
                    for form in ('variant',):
                        c = L.expand(lines, M=M, k=k, rule=rule, form=form, seed=11)
                        f = L.features(c)
                        cnt_c = Counter(w for x in c for w in x)
                        t1 = cnt_c.most_common(1)[0][0]
                        md, _mdw = L.max_disjoint_count(c, t1)
                        cap_half, _c1, _pk = L.capacity(c, t1, max(2, int(round(cnt_c[t1] / 2.0))))
                        st = dict(base=base, M=M, k=k, rule=rule, form=form,
                                  types=f['types'],
                                  top1=t1, top1_count=cnt_c[t1],
                                  top1_maxdisjoint=md, top1_capacity_half=cap_half,
                                  E=f['types'] - f0['types'], hapax_share=round(f['hapax_share'], 4),
                                  doubleton_share=round(f['doubleton_share'], 4),
                                  rep3=f['rep3'], top10=round(f['top10_share'], 2),
                                  top100=round(f['top100_share'], 2),
                                  zipf=round(f['zipf_slope'], 4),
                                  H2=round(f['H2'], 4),
                                  boundary_MI=round(f['boundary_MI'], 4),
                                  zero_pairs_top20=L.cooc_top(c, 20)['zero'],
                                  matching40=L.disjoint_matching(c, 40)['matching'],
                                  pairing_residual=pairing_residual(c, 40),
                                  base_types=f0['types'],
                                  base_doubleton=round(f0['doubleton_share'], 4),
                                  base_rep3=f0['rep3'],
                                  base_boundary_MI=round(f0['boundary_MI'], 4))
                        grid.append(st)
    L.save('e03_grid.json', grid)
    hdr = list(grid[0])
    L.write_csv('e03_grid.csv', hdr, [[g[h] for h in hdr] for g in grid])
    print('e03 cipher grid: %d cells' % len(grid))


def e04():
    lines = L.load_voynich('ZL')
    cnt = Counter(w for x in lines for w in x)
    ls = L.line_sets(lines)
    fams = [['qokain', 'okain', 'kain'], ['qokeedy', 'okeedy', 'keedy'],
            ['qokaiin', 'okaiin', 'kaiin'], ['qokedy', 'okedy', 'kedy'],
            ['qokeey', 'okeey', 'keey'], ['ol', 'qol', 'l'],
            ['qokar', 'okar', 'kar'], ['daiin', 'odaiin', 'qodaiin'],
            ['aiin', 'oaiin', 'qoaiin'], ['or', 'qor', 'r']]
    out = []
    for f in fams:
        f = [w for w in f if cnt[w] > 0]
        co = {}
        for a, b in itertools.combinations(f, 2):
            co['%s|%s' % (a, b)] = len(ls[a] & ls[b])
        out.append(dict(family=f, counts=[cnt[w] for w in f],
                        cooccur=co, min_cooccur=min(co.values()) if co else None,
                        total_tokens=sum(cnt[w] for w in f)))
    L.save('e04_onset.json', out)
    L.write_csv('e04_onset.csv', ['family', 'counts', 'min_cooccur', 'total_tokens'],
                [[r['family'], r['counts'], r['min_cooccur'], r['total_tokens']] for r in out])
    print('e04 onset families: %d, min co-occurrence %d'
          % (len(out), min(r['min_cooccur'] for r in out if r['min_cooccur'] is not None)))


def e05():
    rows = []
    for tag in ['ZL'] + L.all_real():
        lines = L.load_voynich('ZL') if tag == 'ZL' else L.load_real(tag)
        cnt = Counter(w for x in lines for w in x)
        rows.append(dict(tag=tag, residual40=pairing_residual(lines, 40),
                         residual100=pairing_residual(lines, 100),
                         doubleton_share=round(sum(1 for v in cnt.values() if v == 2) / len(cnt), 4)))
    rows.insert(1, dict(tag='IT',
                        residual40=pairing_residual(L.load_voynich('IT'), 40),
                        residual100=pairing_residual(L.load_voynich('IT'), 100),
                        doubleton_share=round(sum(1 for v in Counter(
                            w for x in L.load_voynich('IT') for w in x).values() if v == 2)
                            / len(Counter(w for x in L.load_voynich('IT') for w in x)), 4)))
    ctrl = []
    for base in ('latin_nat', 'german_effi'):
        for M, k, rule in ((20, 2, 'line'), (20, 2, 'token'), (50, 2, 'line'), (100, 2, 'line')):
            c = L.expand(L.load_real(base), M=M, k=k, rule=rule, seed=11)
            ctrl.append(dict(tag='%s:M%d:k%d:%s' % (base, M, k, rule),
                             residual40=pairing_residual(c, 40),
                             residual100=pairing_residual(c, 100),
                             doubleton_share=round(sum(1 for v in Counter(
                                 w for x in c for w in x).values() if v == 2)
                                 / len(Counter(w for x in c for w in x)), 4)))
    L.save('e05_spectrum.json', dict(real=rows, cipher=ctrl))
    L.write_csv('e05_spectrum.csv', ['tag', 'residual40', 'residual100', 'doubleton_share'],
                [[r['tag'], r['residual40'], r['residual100'], r['doubleton_share']]
                 for r in rows + ctrl])
    print('e05 spectrum handles: %d real, %d cipher' % (len(rows), len(ctrl)))


def e06():
    rows = []
    for tag in ['ZL'] + L.all_real():
        lines = L.load_voynich('ZL') if tag == 'ZL' else L.load_real(tag)
        e = L.exchangeability(lines, 30)
        e['tag'] = tag
        rows.append(e)
    ctrl = []
    for base in ('latin_nat', 'german_effi'):
        for M, k, rule in ((20, 2, 'line'), (20, 2, 'token'), (50, 2, 'token')):
            c = L.expand(L.load_real(base), M=M, k=k, rule=rule, seed=11)
            e = L.exchangeability(c, 30)
            e['tag'] = '%s:M%d:k%d:%s' % (base, M, k, rule)
            ctrl.append(e)
    L.save('e06_exchange.json', dict(real=rows, cipher=ctrl))
    L.write_csv('e06_exchange.csv', ['tag', 'min_js', 'min_pair', 'pairs_below_0_01', 'median_js'],
                [[r['tag'], r['min_js'], r['min_pair'], r['pairs_below_0_01'], r['median_js']]
                 for r in rows + ctrl])
    print('e06 exchangeability: %d real, %d cipher' % (len(rows), len(ctrl)))


def e07():
    """Does a tuned cipher land inside the cloud of real texts?"""
    target = L.features(L.load_voynich('ZL'))
    keys = ['doubleton_share', 'top10_share', 'top100_share', 'hapax_share', 'rep3',
            'zipf_slope', 'count_dispersion']
    real = []
    for tag in L.all_real():
        f = L.features(L.load_real(tag))
        real.append(dict(tag=tag, **{k: f[k] for k in keys}))
    band = {}
    for k in keys:
        vals = np.array([r[k] for r in real], dtype=float)
        # median absolute gap between two real corpora, in feature units
        d = [abs(a - b) for a in vals for b in vals if a != b]
        band[k] = float(np.median(d)) or 1.0
    fits = []
    for base in L.BASES:
        lines = L.load_real(base)
        for M in (10, 20, 50, 100, 300):
            for k in (2, 3):
                for rule in ('line', 'token'):
                    c = L.expand(lines, M=M, k=k, rule=rule, seed=11)
                    f = L.features(c)
                    dist = math.sqrt(np.mean([((f[x] - target[x]) / band[x]) ** 2 for x in keys]))
                    fits.append(dict(base=base, M=M, k=k, rule=rule,
                                     rms_bands=round(float(dist), 3),
                                     **{x: round(f[x], 4) if isinstance(f[x], float) else f[x]
                                        for x in keys}))
    fits.sort(key=lambda r: r['rms_bands'])
    reald = []
    for i in range(len(real)):
        for j in range(i + 1, len(real)):
            d = math.sqrt(np.mean([((real[i][x] - real[j][x]) / band[x]) ** 2 for x in keys]))
            reald.append(d)
    L.save('e07_fit.json', dict(target={k: target[k] for k in keys}, band=band,
                                fits=fits[:20], real_pairs=sorted(round(float(x), 3) for x in reald)))
    L.write_csv('e07_fit.csv', ['base', 'M', 'k', 'rule', 'rms_bands'] + keys,
                [[r['base'], r['M'], r['k'], r['rule'], r['rms_bands']] + [r[x] for x in keys]
                 for r in fits])
    print('e07 fit: best %.3f bands (%s M=%d k=%d %s); real pair median %.3f, min %.3f'
          % (fits[0]['rms_bands'], fits[0]['base'], fits[0]['M'], fits[0]['k'], fits[0]['rule'],
             float(np.median(reald)), min(reald)))


def e08():
    """The doubleton bound: the one anomaly the genre control left standing.

    Expanding a type raises the type count and leaves the doubleton count alone,
    so the observed doubleton share falls by exactly the ratio of the two type
    counts.  Inverting that gives how many extra forms a cipher needs to lift the
    *underlying* text back into the real range, and the line structure gives the
    ceiling on how many extra forms it can have.
    """
    share_obs = 0.1091
    T_obs = 4823
    D_obs = share_obs * T_obs
    rows = []
    for tag in L.all_real():
        lines = L.load_real(tag)
        cnt = Counter(w for x in lines for w in x)
        T = len(cnt)
        share_und = sum(1 for v in cnt.values() if v == 2) / T
        E_need = T_obs * (share_und / share_obs - 1.0)
        rows.append(dict(tag=tag, types=T, share_und=round(share_und, 4),
                         E_needed=round(E_need, 0)))
    zl = L.load_voynich('ZL')
    cnt = Counter(w for x in zl for w in x)
    ls = L.line_sets(zl)
    def matching(mincount, factor):
        big = [w for w, c in cnt.items() if c >= mincount]
        adj = {a: set() for a in big}
        for a, b in itertools.combinations(big, 2):
            r = cnt[a] / cnt[b]
            if 1 / factor <= r <= factor and not (ls[a] & ls[b]):
                adj[a].add(b); adj[b].add(a)
        match = {}
        def aug(u, seen):
            for v in adj[u]:
                if v in seen:
                    continue
                seen.add(v)
                if v not in match or aug(match[v], seen):
                    match[v] = u; match[u] = v; return True
            return False
        size = 0
        for u in big:
            if u not in match and aug(u, set()):
                size += 1
        return size
    cap = {}
    for mc in (2, 4, 7, 10, 20):
        cap['mincount%d' % mc] = matching(mc, 2.0)
    E_max = cap['mincount4']
    share_und_max = D_obs / (T_obs - E_max)
    out = dict(share_obs=share_obs, T_obs=T_obs, D_obs=round(D_obs, 1),
               per_base=rows, v1_capacity=cap, E_max_v1=E_max,
               share_und_at_E_max=round(share_und_max, 4),
               real_min=min(r['share_und'] for r in rows),
               n_types_count_ge2=sum(1 for v in cnt.values() if v >= 2))
    L.save('e08_doubleton.json', out)
    L.write_csv('e08_doubleton.csv', ['tag', 'types', 'share_und', 'E_needed'],
                [[r['tag'], r['types'], r['share_und'], r['E_needed']] for r in rows])
    print('e08 doubleton: E needed %d-%d, V1 capacity %d, share at capacity %.4f, real min %.4f'
          % (min(r['E_needed'] for r in rows), max(r['E_needed'] for r in rows),
             E_max, share_und_max, out['real_min']))


def _ed(a, b):
    if abs(len(a) - len(b)) > 2:
        return 3
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def e09():
    """The form-property handle: are frequent types near-neighbours that never
    share a line?  A cipher that hides a word behind spelling variants must put
    the variants somewhere, and the variants are the one kind of homophone that
    would be visible: near-identical strings."""
    out = {}
    for tag, lines in (('ZL', L.load_voynich('ZL')), ('IT', L.load_voynich('IT'))):
        cnt = Counter(w for x in lines for w in x)
        ls = L.line_sets(lines)
        top = [w for w, _ in cnt.most_common(100)]
        near = 0
        near_disjoint = 0
        exp_disjoint = 0.0
        ex = []
        for a, b in itertools.combinations(top, 2):
            if _ed(a, b) > 2:
                continue
            near += 1
            E = len(ls[a]) * len(ls[b]) / len(lines)
            exp_disjoint += math.exp(-E) if E < 30 else 0.0
            if not (ls[a] & ls[b]):
                near_disjoint += 1
                ex.append([a, b, cnt[a], cnt[b]])
        out[tag] = dict(near_pairs=near, near_disjoint=near_disjoint,
                        expected_disjoint=round(exp_disjoint, 2), examples=ex[:10])
    ctrl = {}
    for base in ('german_effi', 'latin_nat'):
        for M, k, rule in ((20, 2, 'line'), (20, 2, 'token')):
            c = L.expand(L.load_real(base), M=M, k=k, rule=rule, seed=11)
            cnt = Counter(w for x in c for w in x)
            ls = L.line_sets(c)
            top = [w for w, _ in cnt.most_common(100)]
            near = nd = 0
            exd = 0.0
            for a, b in itertools.combinations(top, 2):
                if _ed(a, b) > 2:
                    continue
                near += 1
                E = len(ls[a]) * len(ls[b]) / len(c)
                exd += math.exp(-E) if E < 30 else 0.0
                if not (ls[a] & ls[b]):
                    nd += 1
            ctrl['%s:M%d:k%d:%s' % (base, M, k, rule)] = dict(
                near_pairs=near, near_disjoint=nd, expected_disjoint=round(exd, 2))
    L.save('e09_formprop.json', dict(real=out, cipher=ctrl))
    L.write_csv('e09_formprop.csv', ['tag', 'near_pairs', 'near_disjoint', 'expected_disjoint'],
                [[t, out[t]['near_pairs'], out[t]['near_disjoint'], out[t]['expected_disjoint']]
                 for t in out] + [[t, v['near_pairs'], v['near_disjoint'], v['expected_disjoint']]
                                  for t, v in ctrl.items()])
    print('e09 form property: ZL near %d disjoint %d (exp %.1f)'
          % (out['ZL']['near_pairs'], out['ZL']['near_disjoint'], out['ZL']['expected_disjoint']))


STAGES = dict(e01=e01, e02=e02, e03=e03, e04=e04, e05=e05, e06=e06, e07=e07, e08=e08, e09=e09)

if __name__ == '__main__':
    for a in (sys.argv[1:] or ['e01']):
        print('== %s ==' % a)
        STAGES[a]()
