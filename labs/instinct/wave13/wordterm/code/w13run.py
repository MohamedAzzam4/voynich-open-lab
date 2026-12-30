#!/usr/bin/env python3
"""Wave 13 lane B driver: the word-to-word term inside the line.

    python3 w13run.py anatomy     # what the stock is made of, and the second-order excess
    python3 w13run.py growth      # the growth curve and the locality of the stock
    python3 w13run.py mechanisms  # M1, M2, M3 scored on the phrase term
    python3 w13run.py close       # the phrase term + the onset table, on wave 12's machine
    python3 w13run.py it2a        # the second transcription
    python3 w13run.py params      # the parameter accounting and the 13-feature verdict

Every experiment writes its raw JSON to ../data/ and its table to ../tables/.
"""
import json
import math
import os
import random
import statistics
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w13lib as X                                                   # noqa: E402
import w12lib as W12                                                  # noqa: E402
import w10lib as L                                                    # noqa: E402

DATA = os.path.join(HERE, '..', 'data')
TAB = os.path.join(HERE, '..', 'tables')
os.makedirs(DATA, exist_ok=True)
os.makedirs(TAB, exist_ok=True)


def save(name, obj):
    p = os.path.join(DATA, name + '.json')
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=1, sort_keys=True, default=str)
    print('wrote', p)


def csv(name, header, rows):
    p = os.path.join(TAB, name + '.csv')
    with open(p, 'w', encoding='utf-8') as f:
        f.write(','.join(header) + '\n')
        for r in rows:
            f.write(','.join('' if v is None else str(v) for v in r) + '\n')
    print('wrote', p)


# ---------------------------------------------------------------------------

def cmd_anatomy():
    c = X.corpus('ZL')
    ref = X.real_refs(c)
    an = ref['anatomy']
    chain = ref['chain']
    obs = {t: ref['cnt'][t] for t in ref['rep']}
    ratios = [obs[t] / chain[t] for t in ref['rep'] if chain[t] > 0]
    exp2 = sum(1 - math.exp(-chain[t]) * (1 + chain[t]) for t in ref['rep'])
    out = dict(anatomy=an,
               chain=dict(sum_obs=sum(obs.values()),
                          sum_expected=sum(chain.values()),
                          median_ratio=statistics.median(ratios),
                          expected_rep_types=exp2,
                          types_above_2x=sum(1 for t in ref['rep'] if chain[t] and obs[t] / chain[t] >= 2)),
               per_type=[dict(t=list(t), obs=obs[t], chain_exp=round(chain[t], 3))
                         for t in sorted(ref['rep'], key=lambda k: -obs[k])])
    save('e01_anatomy', out)
    print('stock', an)
    print('chain sum obs %d expected %.1f median ratio %.2f expected rep types %.1f'
          % (sum(obs.values()), sum(chain.values()), statistics.median(ratios), exp2))
    rows = [(t[0], t[1], t[2], obs[t], round(chain[t], 3)) for t in
            sorted(ref['rep'], key=lambda k: -obs[k])]
    csv('e01_stock', ['w1', 'w2', 'w3', 'count', 'chain_expected'], rows)
    return out


def cmd_growth():
    c = X.corpus('ZL')
    ref = X.real_refs(c)
    slots = ref['slots']
    rep = ref['rep']
    g = ref['growth']
    null_all = X.growth_null(slots, rep, 5, reps=200)
    groups = ref['slot_sec']
    null_sec = X.growth_null(slots, rep, 5, reps=200, groups=groups)
    gq = ref['loc_quire']
    nq = X.locality_null(slots, ref['slot_quire'], reps=200)
    gp = ref['loc_page']
    np_ = X.locality_null(slots, ref['slot_page'], reps=200)
    out = dict(growth_real=g,
               growth_null_exchangeable=[dict(rate=statistics.mean(n[d]['rate'] for n in null_all),
                                              new=statistics.mean(n[d]['new'] for n in null_all),
                                              rate_sd=statistics.pstdev(n[d]['rate'] for n in null_all))
                                         for d in range(5)],
               growth_null_within_section=[dict(rate=statistics.mean(n[d]['rate'] for n in null_sec),
                                                new=statistics.mean(n[d]['new'] for n in null_sec),
                                                rate_sd=statistics.pstdev(n[d]['rate'] for n in null_sec))
                                           for d in range(5)],
               loc_quire=gq, loc_quire_null=nq,
               loc_page=gp, loc_page_null=np_,
               split_pages=ref['split_pages'], split_alt=ref['split_alt'],
               split_B=ref['split_B'], split_S=ref['split_S'])
    save('e02_growth', out)
    print('real growth', [(round(r['rate'], 4), r['new']) for r in g])
    print('null growth', [(round(r['rate'], 4), round(r['new'], 1)) for r in out['growth_null_exchangeable']])
    print('null within section', [(round(r['rate'], 4), round(r['new'], 1)) for r in out['growth_null_within_section']])
    print('loc quire', gq, 'null', nq)
    print('loc page', gp, 'null', np_)
    print('split pages', ref['split_pages'])
    print('split alt', ref['split_alt'])
    print('split B', ref['split_B'])
    print('split S', ref['split_S'])
    return out


# ---------------------------------------------------------------------------
# the mechanisms
# ---------------------------------------------------------------------------

def _fit_pret(c, hz, tab, tab_kind, target, grid, seeds=(1, 2), **kw):
    """One parameter, fitted to the corpus's repeated-trigram count: the same
    two-probe style the branch uses elsewhere, but checked at every grid point
    because wave 5 found a cliff where a linear solve assumed a line."""
    rows = []
    for p in grid:
        vals = []
        for s in seeds:
            rng = random.Random(s)
            lines, _ = X.gen_base(c, hz, rng, tab, memory=dict(p_ret=p, **kw))
            cnt = X.tri_counts(lines)
            vals.append(len(X.rep_types(cnt)))
        rows.append(dict(p=p, rep=statistics.mean(vals), rep_each=vals))
        print('   p_ret %.3f -> rep3 %.1f %s' % (p, statistics.mean(vals), vals))
    best = min(rows, key=lambda r: abs(r['rep'] - target))
    return best, rows


def _one_run(c, ref, hz, tab, mem, stock=None, seed=1, q=None):
    rng = random.Random(seed)
    if stock is not None:
        lines, page_of = X.gen_stock(c, hz, rng, tab, stock, p_stock=q)
    else:
        lines, page_of = X.gen_base(c, hz, rng, tab, memory=mem)
    sc = X.score_model(lines, ref)
    q_of = {p: q for p, q in zip(c['page_of'], c['quire_of'])}
    blocks = X.slot_labels(lines, [q_of.get(p) for p in page_of])
    ph = X.score_phrase(lines, blocks)
    lp = page_of
    pages_l = list(dict.fromkeys(lp))
    half = len(pages_l) // 2
    hA = set(pages_l[:half])
    selA = [i for i, p in enumerate(lp) if p in hA]
    selB = [i for i, p in enumerate(lp) if p not in hA]
    sp = X.split_share(lines, selA, selB)
    return dict(rep3=sc['rep3'], stock_hit=sc['stock_hit'],
                stock_occ=round(sc['stock_occ'], 2), stock_any=round(sc['stock_any'], 3),
                mi_in=round(sc['mi_in_raw'], 3), mi_cross=round(sc['mi_cross_raw'], 3),
                sandhi=round(sc['sandhi']['inline']['gap'], 3),
                types=sc['types'], hapax=round(sc['hapax'], 3),
                doubleton=round(sc['doubleton'], 3), kink=round(sc['kink'], 3),
                lf_m=round(sc['lf_m'], 3), li_gallows=round(sc['li_gallows'], 3),
                coverage=round(sc['coverage'], 3), tok_sd=round(sc['tok_sd'], 2),
                growth=[round(r['rate'], 4) for r in ph['growth']],
                growth_null=[round(r['rate'], 4) for r in ph['growth_null']],
                growth_z=[round(z, 1) for z in ph['growth_z']],
                new=[r['new'] for r in ph['growth']],
                quire_share=round(ph['loc']['share'], 3),
                median_gap=ph['loc']['median_gap'],
                split=sp['share'], split_base=round(sp['baseline'], 3))


def cmd_mechanisms():
    """The three candidate mechanisms, each fitted on one parameter to the
    corpus's repeated-trigram count, then compared on everything that was not
    fitted: the material, the growth curve, the locality and the branch's
    battery."""
    c = X.corpus('ZL')
    ref = X.real_refs(c)
    theta = W12.fit_width_hazard(c['lines'])['theta']
    hz = W12.hazard_fn(theta)
    tab = X.tables(c)
    target = len(ref['rep'])
    out = dict(target_rep3=target, models={}, fits={})

    variants = [
        ('P0', None, None),
        ('M1a_bigram_recency', dict(p_ret=0.5, order=1, mode='recency', tau=3000, cap=20, reset=None), None),
        ('M1b_phrase_recency', dict(p_ret=0.5, order=2, mode='recency', tau=3000, cap=20, reset=None), None),
        ('M2_phrase_polya', dict(p_ret=0.5, order=2, mode='polya', cap=10 ** 9, reset=None), None),
        ('M4_phrase_polya_quire', dict(p_ret=0.5, order=2, mode='polya', cap=10 ** 9, reset='quire'), None),
    ]
    for tag, mem, stock in variants:
        if mem is None:
            rows = [_one_run(c, ref, hz, tab, None, seed=s) for s in (1, 2)]
            out['models'][tag] = dict(rows=rows,
                                      **{k: statistics.mean(r[k] for r in rows)
                                         for k in ('rep3', 'stock_hit', 'mi_in', 'sandhi', 'types',
                                                   'hapax', 'quire_share', 'split')})
            print(tag, out['models'][tag]['rep3'], out['models'][tag]['mi_in'])
            continue
        grid = [0.0, 0.02, 0.05, 0.1, 0.2, 0.3, 0.45, 0.6, 0.8, 1.0]
        probe = []
        for p in grid:
            m = dict(mem)
            m['p_ret'] = p
            vals = [_one_run(c, ref, hz, tab, m, seed=s)['rep3'] for s in (1, 2)]
            probe.append(dict(p=p, rep3=statistics.mean(vals), each=vals))
            print('   %s p=%.2f -> rep3 %.1f' % (tag, p, statistics.mean(vals)))
        best = min(probe, key=lambda r: abs(r['rep3'] - target))
        m = dict(mem)
        m['p_ret'] = best['p']
        rows = [_one_run(c, ref, hz, tab, m, seed=s) for s in (1, 2, 3)]
        out['fits'][tag] = dict(probe=probe, best=best, memory=m)
        out['models'][tag] = dict(rows=rows, memory=m,
                                  **{k: statistics.mean(r[k] for r in rows)
                                     for k in ('rep3', 'stock_hit', 'stock_occ', 'mi_in', 'sandhi',
                                               'types', 'hapax', 'doubleton', 'quire_share',
                                               'split', 'coverage', 'lf_m')})
        print(tag, 'p_ret %.2f' % best['p'], {k: round(v, 3) for k, v in out['models'][tag].items()
                                              if isinstance(v, float)})
        print('   growth', [round(r, 4) for r in rows[0]['growth']], 'new', rows[0]['new'])

    # M3: the fixed stock, fitted on its spending rate; global and regional
    pool = [t for t in ref['rep'] for _ in range(ref['cnt'][t])]
    for tag, regional in (('M3_stock_global', False), ('M4_stock_regional', True)):
        probe = []
        for q in (0.5, 0.75, 1.0, 1.25, 1.5):
            vals = []
            for s in (1, 2):
                rng = random.Random(s)
                lines, page_of = X.gen_stock(c, hz, rng, tab, pool, p_stock=q, regional=regional)
                sc = X.score_model(lines, ref)
                vals.append(sc['rep3'])
            probe.append(dict(q=q, rep3=statistics.mean(vals), each=vals))
            print('   %s q=%.2f -> rep3 %.1f' % (tag, q, statistics.mean(vals)))
        best = min(probe, key=lambda r: abs(r['rep3'] - target))
        rows = []
        for s in (1, 2, 3):
            rng = random.Random(s)
            lines, page_of = X.gen_stock(c, hz, rng, tab, pool, p_stock=best['q'], regional=regional)
            sc = X.score_model(lines, ref)
            q_of = {p: q for p, q in zip(c['page_of'], c['quire_of'])}
            blocks = X.slot_labels(lines, [q_of.get(p) for p in page_of])
            ph = X.score_phrase(lines, blocks)
            lp = page_of
            pages_l = list(dict.fromkeys(lp))
            half = len(pages_l) // 2
            hA = set(pages_l[:half])
            selA = [i for i, p in enumerate(lp) if p in hA]
            selB = [i for i, p in enumerate(lp) if p not in hA]
            sp = X.split_share(lines, selA, selB)
            rows.append(dict(seed=s, rep3=sc['rep3'], stock_hit=sc['stock_hit'],
                             stock_occ=round(sc['stock_occ'], 2), mi_in=round(sc['mi_in_raw'], 3),
                             sandhi=round(sc['sandhi']['inline']['gap'], 3),
                             types=sc['types'], hapax=round(sc['hapax'], 3),
                             doubleton=round(sc['doubleton'], 3),
                             quire_share=round(ph['loc']['share'], 3),
                             median_gap=ph['loc']['median_gap'],
                             growth=[round(r['rate'], 4) for r in ph['growth']],
                             growth_null=[round(r['rate'], 4) for r in ph['growth_null']],
                             growth_z=[round(z, 1) for z in ph['growth_z']],
                             new=[r['new'] for r in ph['growth']],
                             split=sp['share'], coverage=round(sc['coverage'], 3),
                             lf_m=round(sc['lf_m'], 3)))
        out['fits'][tag] = dict(probe=probe, best=best, regional=regional)
        out['models'][tag] = dict(rows=rows, q=best['q'],
                                  **{k: statistics.mean(r[k] for r in rows)
                                     for k in ('rep3', 'stock_hit', 'stock_occ', 'mi_in',
                                               'sandhi', 'types', 'hapax', 'doubleton',
                                               'quire_share', 'split', 'coverage', 'lf_m')})
        print(tag, 'q=%.2f' % best['q'],
              {k: round(v, 3) for k, v in out['models'][tag].items() if isinstance(v, float)})
        print('   growth', [round(r, 4) for r in rows[0]['growth']], 'new', rows[0]['new'],
              'gap', rows[0]['median_gap'])
    save('e03_mechanisms', out)
    return out


def cmd_close():
    """The phrase term and the onset table together, on wave 12's character
    machine, so the comparison with S2 and S4 is like for like."""
    c = X.corpus('ZL')
    ref = X.real_refs(c)
    theta = W12.fit_width_hazard(c['lines'])['theta']
    hz = W12.hazard_fn(theta)
    wms = X.char_models(c)
    onset = W12.onset_table(c['lines'])
    out = dict(models={}, sweep={})

    def run(tag, kw, seeds):
        rows = []
        for s in seeds:
            rng = random.Random(s)
            lines, page_of = X.gen_char(c, hz, rng, wms, **kw)
            sc = X.score_model(lines, ref)
            q_of = {p: q for p, q in zip(c['page_of'], c['quire_of'])}
            blocks = X.slot_labels(lines, [q_of.get(p) for p in page_of])
            ph = X.score_phrase(lines, blocks)
            rows.append(dict(seed=s, rep3=sc['rep3'], stock_hit=sc['stock_hit'],
                             stock_occ=round(sc['stock_occ'], 2),
                             mi_in=round(sc['mi_in_raw'], 3), mi_cross=round(sc['mi_cross_raw'], 3),
                             sandhi=round(sc['sandhi']['inline']['gap'], 3),
                             types=sc['types'], hapax=round(sc['hapax'], 3),
                             doubleton=round(sc['doubleton'], 3), kink=round(sc['kink'], 3),
                             lf_m=round(sc['lf_m'], 3), li_gallows=round(sc['li_gallows'], 3),
                             coverage=round(sc['coverage'], 3), tok_sd=round(sc['tok_sd'], 2),
                             quire_share=round(ph['loc']['share'], 3),
                             growth=[round(r['rate'], 4) for r in ph['growth']]))
            print(tag, rows[-1])
        out['models'][tag] = dict(rows=rows,
                                  **{k: statistics.mean(r[k] for r in rows)
                                     for k in ('rep3', 'stock_hit', 'mi_in', 'sandhi', 'types',
                                               'hapax', 'doubleton', 'quire_share', 'coverage',
                                               'lf_m', 'tok_sd')})
        return out['models'][tag]

    run('S2_char', dict(sandhi=None, memory=None), (1, 2))
    run('S4_char', dict(sandhi=onset, memory=None), (1, 2))
    target = len(ref['rep'])
    probe = []
    for p_ret in (0.05, 0.1, 0.2, 0.35):
        m = dict(p_ret=p_ret, order=2, mode='recency', tau=3000, cap=20, reset=None)
        r = run('probe_M1_%.2f' % p_ret, dict(sandhi=onset, memory=m), (1,))
        probe.append(dict(p_ret=p_ret, rep3=r['rep3'], mi_in=r['mi_in'], sandhi=r['sandhi']))
        print('   probe p_ret %.2f -> rep3 %.0f MI %.3f sandhi %.3f'
              % (p_ret, r['rep3'], r['mi_in'], r['sandhi']))
        out['models'].pop('probe_M1_%.2f' % p_ret)
    out['sweep']['M1'] = probe
    best = min(probe, key=lambda r: abs(r['rep3'] - target))
    out['sweep']['best_p_ret'] = best['p_ret']
    m1 = dict(p_ret=best['p_ret'], order=2, mode='recency', tau=3000, cap=20, reset=None)
    m2 = dict(p_ret=best['p_ret'], order=2, mode='polya', cap=10 ** 9, reset=None)
    run('S4_char_M1', dict(sandhi=onset, memory=m1), (1, 2))
    run('S4_char_M2', dict(sandhi=onset, memory=m2), (1, 2))
    save('e04_close', out)
    return out


def cmd_it2a():
    """The second transcription: the stock's anatomy, its locality and its
    growth on IT2a, and the mechanism at IT2a's own parameters."""
    c = X.corpus('IT')
    ref = X.real_refs(c)
    theta = W12.fit_width_hazard(c['lines'])['theta']
    hz = W12.hazard_fn(theta)
    tab = X.tables(c)
    out = dict(anatomy=ref['anatomy'], loc_quire=ref['loc_quire'],
               loc_page=ref['loc_page'], growth=ref['growth'],
               split_pages=ref['split_pages'], split_alt=ref['split_alt'])
    out['loc_quire_null'] = X.locality_null(ref['slots'], ref['slot_quire'], reps=200)
    gn = X.growth_null(ref['slots'], ref['rep'], 5, reps=100)
    out['growth_null'] = [dict(rate=statistics.mean(n[d]['rate'] for n in gn),
                               new=statistics.mean(n[d]['new'] for n in gn),
                               rate_sd=statistics.pstdev(n[d]['rate'] for n in gn))
                          for d in range(5)]
    out['growth_z'] = [(ref['growth'][d]['rate'] - out['growth_null'][d]['rate'])
                       / (out['growth_null'][d]['rate_sd'] or 1e-9) for d in range(5)]
    obs = {t: ref['cnt'][t] for t in ref['rep']}
    out['chain'] = dict(sum_obs=sum(obs.values()),
                        sum_expected=round(sum(ref['chain'].values()), 1),
                        median_ratio=statistics.median([obs[t] / ref['chain'][t]
                                                        for t in ref['rep'] if ref['chain'][t] > 0]))
    rows = []
    for tag, kw in (('P0', None),
                    ('M1b', dict(p_ret=0.05, order=2, mode='recency', tau=3000, cap=20, reset=None)),
                    ('M3_stock', 'stock')):
        for s in (1, 2):
            rng = random.Random(s)
            if kw == 'stock':
                pool = [t for t in ref['rep'] for _ in range(ref['cnt'][t])]
                lines, page_of = X.gen_stock(c, hz, rng, tab, pool, p_stock=1.0)
            else:
                lines, page_of = X.gen_base(c, hz, rng, tab, memory=kw)
            sc = X.score_model(lines, ref)
            rows.append(dict(model=tag, seed=s, rep3=sc['rep3'], stock_hit=sc['stock_hit'],
                             stock_occ=round(sc['stock_occ'], 2),
                             mi_in=round(sc['mi_in_raw'], 3), sandhi=round(sc['sandhi']['inline']['gap'], 3),
                             types=sc['types'], hapax=round(sc['hapax'], 3)))
            print(tag, rows[-1])
    out['models'] = rows
    save('e05_it2a', out)
    print('IT2a anatomy', ref['anatomy'])
    print('IT2a quire', ref['loc_quire'], 'null', out['loc_quire_null'])
    print('IT2a split', ref['split_pages'])
    return out


def cmd_extras():
    """The stock's internal structure, the form-class control, the pair-level
    agreement and the locality ladder, on both transcriptions."""
    out = {}
    for which, tag in (('ZL', 'ZL3b'), ('IT', 'IT2a')):
        c = X.corpus(which)
        lines = c['lines']
        st = X.stock_structure(lines)
        cm = X.class_model_expectation(lines)
        pa = X.pair_agreement(lines, c['page_of'])
        lk = X.locality_by_k(lines, c['page_of'], c['quire_of'])
        cnt = X.tri_counts(lines)
        rep = X.rep_types(cnt)
        obs = sum(cnt[t] for t in rep)
        out[tag] = dict(stock=dict(n=st['n'], modal=st['modal'],
                                   share_mean=st['share_mean'], share_median=st['share_median'],
                                   share_ge_half=st['share_ge_half'],
                                   pair_count_ge5=st['pair_count_ge5']),
                        class_model=dict(observed=obs, expected=round(sum(cm.values()), 2)),
                        pair_agreement=pa, locality=lk,
                        top=st['rows'][:25])
        print(tag, 'stock', out[tag]['stock'])
        print(tag, 'class model', out[tag]['class_model'])
        print(tag, 'pair agreement', pa)
        print(tag, 'locality', {k: (round(v['page'], 3), round(v['page_null'], 3),
                                    round(v['quire'], 3), round(v['quire_null'], 3))
                                for k, v in lk.items()})
    save('e07_extras', out)
    return out


def cmd_params():
    """The parameter accounting and the 13-feature verdict for the mechanism."""
    c = X.corpus('ZL')
    ref = X.real_refs(c)
    theta = W12.fit_width_hazard(c['lines'])['theta']
    hz = W12.hazard_fn(theta)
    tab = X.tables(c)
    band, _ = W12.real_band()
    out = dict(models={})
    pool = [t for t in ref['rep'] for _ in range(ref['cnt'][t])]
    for tag, kw in (('P0', None),
                    ('M3_stock', None),
                    ('M1b_recency', dict(p_ret=0.05, order=2, mode='recency', tau=3000, cap=20, reset=None)),
                    ('M2_polya', dict(p_ret=0.05, order=2, mode='polya', cap=10 ** 9, reset=None))):
        rng = random.Random(1)
        if tag == 'M3_stock':
            lines, page_of = X.gen_stock(c, hz, rng, tab, pool, p_stock=1.25)
        else:
            lines, page_of = X.gen_base(c, hz, rng, tab, memory=kw)
        feat = W12.features13(lines, page_of)
        v = W12.verdict13(feat, band)
        out['models'][tag] = dict(features=feat, verdict=v)
        print(tag, 'outside', v['n_separated'], v['separated'])
    save('e06_params', out)
    return out


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'anatomy'
    globals()['cmd_' + cmd]()
