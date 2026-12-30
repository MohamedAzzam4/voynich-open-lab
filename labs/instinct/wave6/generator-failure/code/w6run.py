#!/usr/bin/env python3
"""Wave 6 lane A runner: the generator's corpus-level failure, one feature at a time.

  python3 w6run.py map      # e01: which features fail, by how many bands, and how
                            #      many independent defects that really is
  python3 w6run.py fix      # e02: minimal changes that close each of the top failures
  python3 w6run.py models   # e03: candidate production processes, scored on the 13
  python3 w6run.py all
"""
import json
import math
import os
import random
import sys
import time
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w6lib as L                      # noqa: E402
import corpus_disc as CD               # noqa: E402

OUT = os.path.abspath(os.path.join(HERE, '..', 'data'))
TAB = os.path.abspath(os.path.join(HERE, '..', 'tables'))
os.makedirs(OUT, exist_ok=True)
os.makedirs(TAB, exist_ok=True)

FAMILY = {}
for f in L.INV:
    FAMILY[f] = 'inventory'
for f in L.CONC:
    FAMILY[f] = 'concentration'
for f in L.REP:
    FAMILY[f] = 'repetition'
for f in L.BR:
    FAMILY[f] = 'breadth'


def jnum(x):
    if isinstance(x, float) and (x != x or x in (float('inf'), float('-inf'))):
        return None
    if isinstance(x, float):
        return round(x, 6)
    return x


def jsonable(o):
    if isinstance(o, dict):
        return {str(k): jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [jsonable(v) for v in o]
    if isinstance(o, (np.floating, np.integer)):
        return jnum(float(o))
    return jnum(o)


def save(name, obj):
    with open(os.path.join(OUT, name), 'w') as fh:
        json.dump(jsonable(obj), fh, indent=1)
    print('  wrote data/%s' % name)


def write_csv(name, header, rows):
    import csv
    with open(os.path.join(TAB, name), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
    print('  wrote tables/%s' % name)


# ---------------------------------------------------------------------------
# shared setup
# ---------------------------------------------------------------------------

class Ctx:
    pass


def setup():
    t0 = time.time()
    c = CD.corpora()
    x = Ctx()
    x.c = c
    x.real = c['real']
    x.order = c['order']
    x.B = c['B']
    x.groups = CD.make_groups(x.order, x.real, 16)
    x.real_g = CD.group_features(x.real, x.groups)
    x.real_feat = CD.features(x.real, x.order)
    x.band = CD.split_half_band(x.real, x.order, n_splits=40)
    x.it_feat = CD.features(c['it'], [p for p in x.order if p in c['it']])
    x.ctrl_gap = {f: x.it_feat[f] - x.real_feat[f] for f in CD.ALL_FEATURES}
    it_pt = CD.paired_table(x.real_g, CD.group_features(c['it'], x.groups))
    x.ctrl_sd = {f: it_pt[f]['gap_sd'] for f in CD.ALL_FEATURES}
    x.quire = {k: str(x.B[k]['quire']) for k in x.order}
    x.real_flat = CD.flat(x.real, x.order)
    x.layout = [(k, x.B[k]['section'], x.B[k]['tokens']) for k in x.order]
    x.sigma, _ = L.RE.sigma_for(x.B, L.W.metrics_block(x.B))
    x.lines_real = L.lines_of(x.real, x.order)
    x.arr_real = L.arrangement(x.lines_real)
    x.phrase = L.measured_phrase_stock(x.lines_real, 3, 2)
    print('  setup %.1fs  sigma_letter %.3f  stock types %d occ %d'
          % (time.time() - t0, x.sigma, len(x.phrase), sum(x.phrase.values())))
    return x


def score_gen(x, pages, order=None, name=''):
    r = CD.score_candidate(x.real_feat, x.real_g, x.groups, pages,
                           order or [p for p in x.order if p in pages], x.band,
                           ctrl_sd=x.ctrl_sd, ctrl_gap=x.ctrl_gap,
                           real_order=x.order)
    r['arrangement'] = L.arrangement(L.lines_of(pages, [p for p in x.order if p in pages]))
    r['spectrum'] = L.spectrum(pages, [p for p in x.order if p in pages])
    gp = CD.flat(pages, [p for p in x.order if p in pages])
    r['page_auc'] = CD.page_auc(x.real_flat, gp, x.quire, merge=True, n_splits=5)
    if name:
        print('  %-34s types %5d (%+5.1f%%)  sep %2d/13  pageAUC %.3f  %s'
              % (name, r['full']['types'], r['types_gap_pct'], r['n_separated'],
                 r['page_auc']['mean'], ','.join(r['families'])))
    return r


def rank_rows(r):
    out = []
    for f in L.CORE:
        p = r['rows'][f]
        out.append(dict(feature=f, family=FAMILY[f], real=p['real'], cand=p['cand'],
                        gap=p['gap'], gap_pct=p['gap_pct'], band=p['band'],
                        tol=p['tol'], ratio=p['ratio'], separated=p['separated'],
                        sign_consistent=p['paired']['sign_consistent'],
                        group_auc=p['paired']['auc']))
    out.sort(key=lambda d: -abs(d['ratio'] or 0))
    return out


# ---------------------------------------------------------------------------
# e01: the failure map
# ---------------------------------------------------------------------------

def exp_map(x):
    print('e01 feature map')
    d = json.load(open(os.path.join(L.W5D, 'data', 'c01_voynich.json')))
    C = d['candidates']
    names = ['R11 SYNTH11, tuned arc best',
             'R13 SYNTH13, tuned last round',
             'wave4 G1 in sample, seed 1',
             'wave4 G0 in sample, seed 1',
             'wave4 G1 quire-held-out',
             'IT2a, second transcription (real vs real)']
    out = dict(source='wave5/discriminator/data/c01_voynich.json (the instrument as shipped)',
               candidates={})
    for nm in names:
        r = C[nm]
        rows = []
        for f in L.CORE:
            p = r['rows'][f]
            rows.append(dict(feature=f, family=FAMILY[f], real=p['real'], cand=p['cand'],
                             gap=p['gap'], gap_pct=p['gap_pct'], band=p['band'],
                             tol=p['tol'], ratio=p['ratio'], separated=p['separated'],
                             sign_consistent=p['paired']['sign_consistent'],
                             of_groups=p['paired']['of'], group_auc=p['paired']['auc'],
                             per_group=p['paired']['per_group']))
        rows.sort(key=lambda z: -abs(z['ratio'] or 0))
        out['candidates'][nm] = dict(page_auc=r['page_auc'], n_separated=r['n_separated'],
                                     verdict=r['verdict'], rows=rows)

    # how many independent defects?  correlation of the per-group gap vectors,
    # pooled over the generators (16 groups x 5 generator corpora = 80 observations)
    gens = [n for n in names if not n.startswith('IT2a')]
    rowsX = []
    for gi in range(16):
        for n in gens:
            rowsX.append([C[n]['rows'][f]['paired']['per_group'][gi] for f in L.CORE])
    X = np.array(rowsX, float)
    sd = X.std(0)
    keep = sd > 0
    Z = (X[:, keep] - X[:, keep].mean(0)) / sd[keep]
    corr = np.corrcoef(Z.T)
    feats = [f for f, k in zip(L.CORE, keep) if k]
    # PCA
    u, s, vt = np.linalg.svd(Z - Z.mean(0), full_matrices=False)
    var = (s ** 2) / (s ** 2).sum()
    pcs = []
    for i in range(min(4, len(var))):
        load = dict(zip(feats, [float(v) for v in vt[i]]))
        pcs.append(dict(pc=i + 1, var_explained=float(var[i]), loadings=load))
    out['dimensionality'] = dict(
        n_observations=int(Z.shape[0]), n_features=int(Z.shape[1]),
        corr=dict(zip(feats, [[float(v) for v in row] for row in corr])),
        pcs=pcs,
        cum_var=[float(v) for v in np.cumsum(var)])
    save('e01_map.json', out)
    rows = []
    for nm in names:
        for r in out['candidates'][nm]['rows']:
            rows.append([nm, r['family'], r['feature'], round(r['real'], 6),
                         round(r['cand'], 6), round(r['gap_pct'] or 0, 2),
                         round(r['band'], 6), round(r['tol'], 6),
                         round(r['ratio'] or 0, 2), r['sign_consistent'], r['of_groups'],
                         round(r['group_auc'], 3), 'yes' if r['separated'] else ''])
    write_csv('e01_feature_map.csv',
              ['candidate', 'family', 'feature', 'real', 'candidate', 'gap_pct', 'band',
               'tolerance', 'gap_over_band', 'groups_same_sign', 'of_groups',
               'group_auc', 'separated'], rows)
    for p in pcs:
        print('  PC%d var %.2f  top loadings %s' % (
            p['pc'], p['var_explained'],
            ', '.join('%s %+.2f' % (k, v) for k, v in
                      sorted(p['loadings'].items(), key=lambda z: -abs(z[1]))[:5])))
    return out


# ---------------------------------------------------------------------------
# e02: minimal changes
# ---------------------------------------------------------------------------

def gen(x, **kw):
    kw.setdefault('sigma_letter', x.sigma)
    g = L.ArrGen(x.B, **kw)
    return g.gen_corpus(x.layout)


def exp_fix(x):
    print('e02 minimal changes')
    alpha = L.measure_alpha_sec(x.B)
    print('  alpha_sec held-out best', alpha['best'], 'grid',
          {k: round(v, 4) for k, v in alpha['grid'].items()})
    alpha_lat = L.measure_alpha_sec({k: x.c['L'][k] for k in x.c['lat_order']})
    print('  alpha_sec latin best', alpha_lat['best'])

    out = dict(alpha_sec=alpha, alpha_sec_latin=alpha_lat,
               stock_types=len(x.phrase), stock_occurrences=sum(x.phrase.values()))

    base = gen(x, seed=1, policy='inventory')
    out['candidates'] = {}
    out['candidates']['B0 baseline (wave-4 rules, rare band spent once)'] = \
        score_gen(x, base, name='B0 baseline')
    variants = {
        'M1 exact count multiset': dict(policy='multiset'),
        'M1b counts + page-local rare band': dict(policy='multiset', localise=True),
        'M2 phrase stock only (x1.00)': dict(policy='phrase', stock_scale=1.0),
        'M2x counts + locality + stock': dict(policy='multiset', localise=True,
                                             stock_scale=1.0),
        'M3 section vocabulary (alpha_sec=%g, measured)' % alpha['best']:
            dict(policy='inventory', alpha_sec=float(alpha['best'])),
        'M3b section vocabulary (alpha_sec=0)': dict(policy='inventory', alpha_sec=0.0),
    }
    for nm, kw in variants.items():
        kw = dict(kw)
        g = L.ArrGen(x.B, seed=1, sigma_letter=x.sigma,
                     phrase_stock=(x.phrase if 'stock_scale' in kw else None), **kw)
        out['candidates'][nm] = score_gen(x, g.gen_corpus(x.layout), name=nm)

    # seed spread for the two headline variants
    for nm, kw in (('M1 exact count multiset', dict(policy='multiset')),
                   ('M1b counts + page-local rare band',
                    dict(policy='multiset', localise=True))):
        sp = []
        for sd in (2, 3, 4):
            pages = gen(x, seed=sd, **kw)
            r = score_gen(x, pages)
            sp.append(dict(seed=sd, types=r['full']['types'], n_separated=r['n_separated'],
                           separated=r['separated'], page_auc=r['page_auc']['mean']))
        out['candidates'][nm]['seed_spread'] = sp
        print('  %-34s seeds %s' % (nm, [s['n_separated'] for s in sp]))

    save('e02_fix.json', out)
    rows = []
    for nm, r in out['candidates'].items():
        for f in L.CORE:
            p = r['rows'][f]
            rows.append([nm, FAMILY[f], f, round(p['real'], 6), round(p['cand'], 6),
                         round(p['gap_pct'] or 0, 2), round(p['ratio'] or 0, 2),
                         'yes' if p['separated'] else ''])
    write_csv('e02_fix_features.csv',
              ['variant', 'family', 'feature', 'real', 'candidate', 'gap_pct',
               'gap_over_band', 'separated'], rows)
    rows = []
    for nm, r in out['candidates'].items():
        a = r['arrangement']
        rows.append([nm, r['full']['types'], round(r['types_gap_pct'], 2), r['n_separated'],
                     round(r['page_auc']['mean'], 3), round(r['page_auc']['sd'], 3),
                     round(a['boundary_MI'], 4), round(a['sandhi_qo'], 4),
                     round(a['sandhi_o'], 4), round(a['sandhi_gap'], 2),
                     round(a['cross_qo'], 4), round(a['cross_o'], 4),
                     round(a['lag1_repeat_pct'], 3), round(a['line_fill'], 4),
                     round(a['H1'], 4), round(a['H2'], 4), round(a['IoC'], 5),
                     ','.join(r['families'])])
    write_csv('e02_fix_arrangement.csv',
              ['variant', 'types', 'types_gap_pct', 'features_separated', 'page_auc',
               'page_auc_sd', 'boundary_MI', 'sandhi_qo', 'sandhi_o', 'sandhi_gap',
               'cross_qo', 'cross_o', 'lag1_pct', 'line_fill', 'H1', 'H2', 'IoC',
               'families_separated'], rows)
    a = x.arr_real
    print('  REAL arrangement: MI %.4f sandhi %.4f/%.4f lag1 %.3f fill %.4f H1 %.4f H2 %.4f'
          % (a['boundary_MI'], a['sandhi_qo'], a['sandhi_o'], a['lag1_repeat_pct'],
             a['line_fill'], a['H1'], a['H2']))
    return out


# ---------------------------------------------------------------------------
# e03: candidate production processes
# ---------------------------------------------------------------------------

def cipher_state(pages, order, seed=0, variants=2, noise=0.0):
    """A cipher with a state: each plaintext type is written as one of `variants`
    ciphertext forms, chosen by the last symbol of the previous ciphertext word.
    Homophonic expansion, state-dependent, no other change to the stream."""
    rng = random.Random(seed)
    out = {}
    forms = {}
    for k in order:
        lines = []
        for L in pages[k]:
            new = []
            for w in L:
                if w not in forms:
                    forms[w] = ['%s%d' % (w, i) if i else w for i in range(variants)]
                prev = new[-1] if new else ''
                st = prev[-1] if prev else '^'
                f = forms[w]
                idx = (ord(st) if st != '^' else 0) % len(f)
                new.append(f[idx])
            lines.append(new)
        out[k] = lines
    return out


def table_lookup(pages, order, seed=0):
    """A table-lookup procedure: the writer reads the word table off in order, one
    entry per token, wrapping around; the arrangement is unchanged."""
    ws = [w for k in order for L in pages[k] for w in L]
    cnt = Counter(ws)
    table = [w for w, c in sorted(cnt.items(), key=lambda z: (-z[1], z[0])) for _ in range(c)]
    step = 7919                      # coprime with the table length in practice
    n = len(table)
    i = 0
    out = {}
    for k in order:
        lines = []
        for L in pages[k]:
            new = []
            for _ in L:
                new.append(table[i % n])
                i = (i + step) % n
            lines.append(new)
        out[k] = lines
    return out


def copy_noise(pages, order, rate, seed=0):
    """A copyist: the source is copied token by token; with probability `rate` a
    token is misread as another token sharing its first two letters."""
    rng = random.Random(seed)
    by2 = defaultdict(list)
    ws = [w for k in order for L in pages[k] for w in L]
    for w in set(ws):
        by2[w[:2]].append(w)
    out = {}
    for k in order:
        lines = []
        for L in pages[k]:
            new = []
            for w in L:
                if rng.random() < rate:
                    alt = by2[w[:2]]
                    if len(alt) > 1:
                        w = rng.choice(alt)
                new.append(w)
            lines.append(new)
        out[k] = lines
    return out


def exp_models(x):
    print('e03 candidate production processes')
    alpha = L.measure_topic_alpha(x.B, None)
    print('  topic alpha measured from between-page variance: %s' % alpha)
    out = dict(topic_alpha=alpha)

    # the copy-noise rate is measured: how far a second reading of the same text
    # moves the corpus-level features, and what token-level rate that implies.
    d = json.load(open(os.path.join(L.W5D, 'data', 'c01_voynich.json')))
    it = d['candidates']['IT2a, second transcription (real vs real)']
    out['copy_reference'] = dict(types_gap_pct=it['rows']['types']['gap_pct'],
                                 rep3=it['rows']['rep3']['cand'],
                                 n_separated=it['n_separated'],
                                 note='IT2a is a real copy of the same source')
    # measure a token-level disagreement rate by aligning the two transcriptions
    # page by page on the flat stream (crude but measured, not assumed)
    zl = [w for k in x.order for L in x.real[k] for w in L]
    itw = [w for k in x.order if k in x.c['it'] for L in x.c['it'][k] for w in L]
    n = min(len(zl), len(itw))
    same = sum(1 for a, b in zip(zl[:n], itw[:n]) if a == b)
    out['copy_reference']['aligned_token_agreement'] = same / n
    print('  crude aligned agreement ZL3b/IT2a %.3f' % (same / n))

    base = gen(x, seed=1, policy='inventory')
    out['candidates'] = {}
    out['candidates']['A0 baseline (stationary table, rare band once)'] = \
        score_gen(x, base, name='A0 baseline')

    cands = {}
    a_t = alpha['alpha'] if alpha['alpha'] else 1e6
    cands['P1 writer with a topic and a lexicon (alpha=%.2f)' % a_t] = \
        gen(x, seed=1, policy='topic', topic_alpha=a_t)
    for boost in (1.0, 2.0):
        cands['P1b topic + within-page reuse (boost %g)' % boost] = \
            gen(x, seed=1, policy='topic', topic_alpha=a_t, reuse_boost=boost)
    for rate in (0.02, 0.05):
        cands['P2 copyist with a source (source counts + copy noise %g)' % rate] = \
            copy_noise(gen(x, seed=1, policy='multiset'), x.order, rate, seed=3)
    cands['P2b copyist, no noise (the source itself)'] = gen(x, seed=1, policy='multiset')
    cands['P3 cipher with a state (homophonic x2, state = previous last symbol)'] = \
        cipher_state(base, x.order, variants=2)
    cands['P4 table-lookup procedure (deterministic cycle)'] = \
        table_lookup(base, x.order)
    for nm, pages in cands.items():
        out['candidates'][nm] = score_gen(x, pages, name=nm)

    # Latin control: the two models that matter, on Caesar
    lat = {k: x.c['L'][k] for k in x.c['lat_order']}
    lat_pages = {k: lat[k]['lines'] for k in x.c['lat_order']}
    lat_order = x.c['lat_order']
    lat_groups = CD.make_groups(lat_order, lat_pages, 16)
    lat_real_g = CD.group_features(lat_pages, lat_groups)
    lat_feat = CD.features(lat_pages, lat_order)
    lat_band = CD.split_half_band(lat_pages, lat_order, n_splits=40)
    lat_sigma, _ = L.RE.sigma_for(lat, L.W.metrics_block(lat))
    lat_layout = [(k, lat[k]['section'], lat[k]['tokens']) for k in lat_order]
    lat_alpha = L.measure_alpha_sec(lat)
    lat_topic = L.measure_topic_alpha(lat, None)
    print('  latin alpha_sec %s topic %s' % (lat_alpha['best'], lat_topic['alpha']))
    out['latin'] = dict(alpha_sec=lat_alpha, topic_alpha=lat_topic, candidates={})

    def score_lat(pages, name):
        r = CD.score_candidate(lat_feat, lat_real_g, lat_groups, pages,
                               [p for p in lat_order if p in pages], lat_band,
                               real_order=lat_order)
        r['arrangement'] = L.arrangement(L.lines_of(pages, [p for p in lat_order if p in pages]))
        out['latin']['candidates'][name] = r
        print('  latin %-42s types %5d (%+5.1f%%) sep %2d/13  %s'
              % (name, r['full']['types'], r['types_gap_pct'], r['n_separated'],
                 ','.join(r['families'])))
        return r

    for nm, kw in (('L0 baseline', dict(policy='inventory')),
                   ('L1 exact count multiset', dict(policy='multiset')),
                   ('L2 topic writer (alpha=%.2f)' % (lat_topic['alpha'] or 1e6),
                    dict(policy='topic', topic_alpha=(lat_topic['alpha'] or 1e6)))):
        g = L.ArrGen(lat, seed=1, sigma_letter=lat_sigma, **kw)
        score_lat(g.gen_corpus(lat_layout), nm)

    save('e03_models.json', out)
    rows = []
    for nm, r in out['candidates'].items():
        a = r['arrangement']
        rows.append([nm, r['full']['types'], round(r['types_gap_pct'], 2), r['n_separated'],
                     round(r['page_auc']['mean'], 3),
                     round(a['boundary_MI'], 4), round(a['sandhi_qo'], 4),
                     round(a['sandhi_o'], 4), round(a['lag1_repeat_pct'], 3),
                     round(a['line_fill'], 4), ','.join(r['families'])])
    for nm, r in out['latin']['candidates'].items():
        a = r['arrangement']
        rows.append(['LATIN ' + nm, r['full']['types'], round(r['types_gap_pct'], 2),
                     r['n_separated'], '', round(a['boundary_MI'], 4),
                     round(a['sandhi_qo'], 4), round(a['sandhi_o'], 4),
                     round(a['lag1_repeat_pct'], 3), round(a['line_fill'], 4),
                     ','.join(r['families'])])
    write_csv('e03_models.csv',
              ['model', 'types', 'types_gap_pct', 'features_separated', 'page_auc',
               'boundary_MI', 'sandhi_qo', 'sandhi_o', 'lag1_pct', 'line_fill',
               'families_separated'], rows)
    return out


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    x = setup()
    if which in ('map', 'all'):
        exp_map(x)
    if which in ('fix', 'all'):
        exp_fix(x)
    if which in ('models', 'all'):
        exp_models(x)
