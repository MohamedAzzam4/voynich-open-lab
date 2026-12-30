#!/usr/bin/env python3
"""Wave 7 lane: stateful production models against the whole law set.

  python3 w7run.py cache    # the instrument's setup, cached (band, groups, IT2a)
  python3 w7run.py laws     # e01: the law table - real, IT2a, baseline, carry
  python3 w7run.py nulls    # e02: the repetition window between the two nulls
  python3 w7run.py models   # e03: the model grid, 13 features + every law
  python3 w7run.py dose     # e04: how much state, and what it costs
  python3 w7run.py langs    # e05: a stateful cipher of seven real languages
  python3 w7run.py latin    # e06: the key models on the Latin control
  python3 w7run.py all
"""
import csv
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
import w7lib as S                       # noqa: E402
import corpus_disc as CD                # noqa: E402
import vmetrics as VM                   # noqa: E402
import fingerprint as FP                # noqa: E402

OUT = os.path.abspath(os.path.join(HERE, '..', 'data'))
TAB = os.path.abspath(os.path.join(HERE, '..', 'tables'))
os.makedirs(OUT, exist_ok=True)
os.makedirs(TAB, exist_ok=True)
CACHE = os.path.join(OUT, 'cache_setup.json')

FEATS = CD.CORPUS_LEVEL
FAMILY = {f: CD.FAMILY_OF[f] for f in FEATS}


# ---------------------------------------------------------------------------
# plumbing
# ---------------------------------------------------------------------------

def jnum(x):
    if isinstance(x, (np.floating, np.integer)):
        x = float(x)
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
    with open(os.path.join(TAB, name), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow([jnum(x) for x in r])
    print('  wrote tables/%s' % name)


class Ctx:
    pass


def setup(recompute=False):
    x = Ctx()
    if os.path.exists(CACHE) and not recompute:
        d = json.load(open(CACHE))
        x.band = d['band']
        x.real_feat = d['real_feat']
        x.ctrl_gap = d['ctrl_gap']
        x.it_feat = d['it_feat']
        x.ctrl_sd = d['ctrl_sd']
        c = CD.corpora()
        x.c = c
        x.real, x.order, x.B = c['real'], c['order'], c['B']
        x.groups = CD.make_groups(x.order, x.real, 16)
        x.real_g = CD.group_features(x.real, x.groups)
        x.quire = {k: str(x.B[k]['quire']) for k in x.order}
        x.real_flat = CD.flat(x.real, x.order)
        x.layout = [(k, x.B[k]['section'], x.B[k]['tokens']) for k in x.order]
        x.sigma, _ = S.RE.sigma_for(x.B, S.W.metrics_block(x.B))
        x.lines_real = S.L6.lines_of(x.real, x.order)
        return x
    t0 = time.time()
    c = CD.corpora()
    x.c = c
    x.real, x.order, x.B = c['real'], c['order'], c['B']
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
    x.sigma, _ = S.RE.sigma_for(x.B, S.W.metrics_block(x.B))
    x.lines_real = S.L6.lines_of(x.real, x.order)
    save('cache_setup.json', dict(band=x.band, real_feat=x.real_feat,
                                  ctrl_gap=x.ctrl_gap, it_feat=x.it_feat,
                                  ctrl_sd=x.ctrl_sd))
    print('  setup %.1fs' % (time.time() - t0))
    return x


def growth_random(pages, order, n=5, seed=5):
    rng = random.Random(seed)
    vals = []
    for _ in range(n):
        keys = order[:]
        rng.shuffle(keys)
        vals.append(CD.features(pages, keys)['growth'])
    return float(np.mean(vals)), float(np.min(vals)), float(np.max(vals))


def score_corpus(x, pages, order=None, name='', laws=True, pauc=True):
    order = [p for p in (order or x.order) if p in pages]
    r = CD.score_candidate(x.real_feat, x.real_g, x.groups, pages, order, x.band,
                           ctrl_sd=x.ctrl_sd, ctrl_gap=x.ctrl_gap,
                           real_order=x.order)
    lines = S.L6.lines_of(pages, order)
    if laws:
        r['laws'] = S.laws(lines)
    r['rep'] = S.rep3_of(pages, order)
    # order-information null: shuffle this corpus's own tokens, re-cut to its
    # own line lengths, and count the repeated trigrams that survive
    ch = S.rep3_of(S.shuffle_global(pages, order, seed=11), order)
    r['rep_chance'] = ch
    r['order_ratio'] = (r['rep']['rep3'] / ch['rep3']) if ch['rep3'] else None
    r['growth_random'] = growth_random(pages, order)
    if pauc:
        r['page_auc'] = CD.page_auc(x.real_flat, CD.flat(pages, order), x.quire,
                                    merge=True, n_splits=5)['mean']
    r['name'] = name
    if name:
        print('  %-24s types %5d  sep %2d/13  rep3 %4d  pauc %.3f  MI %.3f  sandhi %.2f/%.2f cross %.2f'
              % (name, r['full']['types'], r['n_separated'], r['rep']['rep3'],
                 r.get('page_auc', float('nan')), r['laws']['boundary_MI'],
                 r['laws']['sandhi_qo'] or 0, r['laws']['sandhi_o'] or 0,
                 r['laws']['cross_gap'] or 0))
    return r


def feat_rows(r, name):
    out = dict(model=name, separated=r['n_separated'],
               which=','.join(sorted(r['separated'])))
    for f in FEATS:
        out[f] = r['rows'][f]['cand']
        out[f + '_ratio'] = r['rows'][f]['ratio']
    out['growth_random'] = r['growth_random'][0]
    out['rep3'] = r['rep']['rep3']
    out['rep3_chance'] = r['rep_chance']['rep3']
    out['order_ratio'] = r['order_ratio']
    out['page_auc'] = r.get('page_auc')
    return out


def law_rows(r, name):
    d = r['laws']
    out = dict(model=name)
    out.update(S.law_row(d))
    for e in S.ENDINGS:
        out['lf_' + e] = d['line_final'][e]
    out['rep3'] = r['rep']['rep3']
    out['types'] = r['full']['types']
    return out


# ---------------------------------------------------------------------------
# the model registry
# ---------------------------------------------------------------------------

MODELS = [
    dict(name='base', pol='inventory'),
    dict(name='carry08', pol='inventory', carry=0.08),
    dict(name='carry13', pol='inventory', carry=0.13),
    dict(name='carry50', pol='inventory', carry=0.50),
    dict(name='cipher_line_int', ciph=dict(scope='line', K=8, touch='interior')),
    dict(name='cipher_line_onset', ciph=dict(scope='line', K=8, touch='onset')),
    dict(name='cipher_line_all', ciph=dict(scope='line', K=8, touch='all')),
    dict(name='cipher_slot_int', ciph=dict(scope='slot', K=8, touch='interior')),
    dict(name='cipher_slot_all', ciph=dict(scope='slot', K=8, touch='all')),
    dict(name='cipher_global_int', ciph=dict(scope='global', K=8, touch='interior')),
    dict(name='cipher_line_int_K2', ciph=dict(scope='line', K=2, touch='interior')),
    dict(name='cipher_block_int', ciph=dict(scope='block', K=8, touch='interior', block=4)),
    dict(name='lookup_free', pol='lookup'),
    dict(name='lookup_b', pol='lookup_b'),
    dict(name='lookup_b_carry', pol='lookup_b', cursor_carry=0.5),
    dict(name='avoid_line', pol='avoid_line'),
    dict(name='avoid_win', pol='avoid_win'),
    dict(name='avoid_line_carry13', pol='avoid_line', carry=0.13),
]


def build(x, spec, seed=1):
    g = S.StateGen(x.B, seed=seed, policy=spec.get('pol', 'inventory'),
                   sigma_letter=x.sigma, carry=spec.get('carry', 0.0),
                   cursor_carry=spec.get('cursor_carry', 0.0))
    pages = g.gen_corpus(x.layout)
    if spec.get('ciph'):
        pages = S.apply_state_cipher(pages, x.order, **spec['ciph'])
    return pages


# ---------------------------------------------------------------------------
# e01: the law table
# ---------------------------------------------------------------------------

def exp_laws(x):
    print('e01 law table')
    out = {}
    rows = []
    # the real corpus, its second transcription, and the reference languages
    for tag, pages, order in [('voynich_ZL3b', x.real, x.order),
                              ('voynich_IT2a', x.c['it'], [p for p in x.order if p in x.c['it']])]:
        d = S.laws(S.L6.lines_of(pages, order))
        f = CD.features(pages, order)
        d['types'] = f['types']
        d['rep3'] = S.rep3_of(pages, order)['rep3']
        out[tag] = d
        rows.append(law_rows(dict(laws=d, full=f, rep=dict(rep3=d['rep3'])), tag))
    # H2 for the real-language reference at matched size
    h2ref = {}
    for tag in ('latin_caesar', 'latin_conf', 'italian', 'german_effi', 'english_pp',
                'spanish', 'arabic', 'hebrew'):
        try:
            f = FP.feats_of(tag)
            h2ref[tag] = dict(H1=f['H1'], H2=f['H2'], types=f['types'], rep3=f['rep3'])
        except Exception as e:                      # pragma: no cover
            h2ref[tag] = dict(error=str(e))
    out['h2_reference'] = h2ref
    # the baseline and the two carry models
    # the comma law needs a parse that keeps the comma; only the real corpus
    # has one, because no generator here emits punctuation
    cl = S.comma_lines(os.path.join(S.LAB, '..', '..', 'data', 'ZL3b-n.txt'))
    cd = S.comma_lift(cl)
    out['voynich_ZL3b'].update({k: v for k, v in cd.items()})
    out['voynich_ZL3b']['comma_note'] = ('comma kept as its own token, Currier B, '
                                         'locus type P, ZL3b')
    for spec in [MODELS[0], MODELS[1], MODELS[2], MODELS[3]]:
        pages = build(x, spec, seed=1)
        r = score_corpus(x, pages, name=spec['name'])
        out[spec['name']] = dict(laws=r['laws'], features=r['full'], rep=r['rep'],
                                 separated=r['separated'], page_auc=r.get('page_auc'))
        rows.append(law_rows(r, spec['name']))
    save('e01_laws.json', out)
    hdr = ['model'] + S.LAW_KEYS + ['lf_' + e for e in S.ENDINGS] + ['rep3', 'types']
    write_csv('laws.csv', hdr, [[r.get(h) for h in hdr] for r in rows])


# ---------------------------------------------------------------------------
# e02: the repetition window
# ---------------------------------------------------------------------------

def exp_nulls(x):
    print('e02 the repetition window')
    out = {}
    real = x.real
    variants = {
        'real_ZL3b': real,
        'real_IT2a': x.c['it'],
        'unigram_draw': S.unigram_draw(real, x.order, seed=11),
        'shuffle_within_lines': S.shuffle_within_lines(real, x.order, seed=11),
        'shuffle_global': S.shuffle_global(real, x.order, seed=11),
    }
    # the degree-preserving arrangement: the generator forced to the corpus's
    # own count multiset (wave 6's M1)
    g = S.StateGen(x.B, seed=1, policy='multiset', sigma_letter=x.sigma)
    variants['counts_forced_M1'] = g.gen_corpus(x.layout)
    for k, pages in variants.items():
        order = [p for p in x.order if p in pages] or list(pages)
        r = S.rep3_of(pages, order)
        f = CD.features(pages, order)
        out[k] = dict(rep3=r['rep3'], rep3_token_share=r['rep3_token_share'],
                      distinct3_per_token=r['distinct3_per_token'],
                      types=f['types'], hapax_share=f['hapax_share'],
                      top10_share=f['top10_share'])
        print('  %-22s rep3 %5d  share %.4f  types %5d  hapax %.3f'
              % (k, r['rep3'], r['rep3_token_share'] or 0, f['types'], f['hapax_share']))
    save('e02_nulls.json', out)
    write_csv('nulls.csv', ['variant', 'rep3', 'rep3_token_share', 'distinct3_per_token',
                            'types', 'hapax_share', 'top10_share'],
              [[k, v['rep3'], v['rep3_token_share'], v['distinct3_per_token'], v['types'],
                v['hapax_share'], v['top10_share']] for k, v in out.items()])


# ---------------------------------------------------------------------------
# e03: the model grid
# ---------------------------------------------------------------------------

def exp_models(x, seeds=(1, 2)):
    print('e03 model grid  seeds %s' % (seeds,))
    tag = '-'.join(str(s_) for s_ in seeds)
    out = {}
    frows, lrows = [], []
    for spec in MODELS:
        for sd in seeds:
            nm = spec['name'] if len(seeds) == 1 else '%s_s%d' % (spec['name'], sd)
            pages = build(x, spec, seed=sd)
            r = score_corpus(x, pages, name=nm)
            out[nm] = dict(spec={k: v for k, v in spec.items() if k != 'name'},
                           separated=r['separated'], n_separated=r['n_separated'],
                           families=r['families'], features=r['full'],
                           rows={f: dict(real=r['rows'][f]['real'], cand=r['rows'][f]['cand'],
                                         gap=r['rows'][f]['gap'], ratio=r['rows'][f]['ratio'],
                                         tol=r['rows'][f]['tol'],
                                         separated=r['rows'][f]['separated'])
                                 for f in FEATS},
                           laws=r['laws'], rep=r['rep'], rep_chance=r['rep_chance'],
                           order_ratio=r['order_ratio'],
                           growth_random=r['growth_random'], page_auc=r.get('page_auc'))
            frows.append(feat_rows(r, nm))
            lrows.append(law_rows(r, nm))
    save('e03_models_s%s.json' % tag, out)
    hdr = (['model', 'separated', 'which'] + FEATS + ['growth_random', 'rep3',
                                                      'rep3_chance', 'order_ratio', 'page_auc'])
    write_csv('models_s%s.csv' % tag, hdr, [[r.get(h) for h in hdr] for r in frows])
    hdr2 = (['model'] + S.LAW_KEYS + ['lf_' + e for e in S.ENDINGS] + ['rep3', 'types'])
    write_csv('model_laws_s%s.csv' % tag, hdr2, [[r.get(h) for h in hdr2] for r in lrows])


def exp_merge(x):
    print('e03 merge seeds')
    out, frows, lrows = {}, [], []
    for fn in sorted(os.listdir(OUT)):
        if not fn.startswith('e03_models_s'):
            continue
        d = json.load(open(os.path.join(OUT, fn)))
        for k, v in d.items():
            out[k] = v
            row = dict(model=k, separated=v['n_separated'],
                       which=','.join(sorted(v['separated'])),
                       growth_random=v['growth_random'][0],
                       rep3=v['rep']['rep3'], page_auc=v['page_auc'],
                       rep3_chance=v.get('rep_chance', {}).get('rep3'),
                       order_ratio=v.get('order_ratio'))
            for f in FEATS:
                row[f] = v['features'][f]
            frows.append(row)
            lrows.append(law_rows(dict(laws=v['laws'], rep=v['rep'],
                                       full=v['features']), k))
    save('e03_models.json', out)
    hdr = (['model', 'separated', 'which'] + FEATS + ['growth_random', 'rep3',
                                                      'rep3_chance', 'order_ratio', 'page_auc'])
    write_csv('models.csv', hdr, [[r.get(h) for h in hdr] for r in frows])
    hdr2 = (['model'] + S.LAW_KEYS + ['lf_' + e for e in S.ENDINGS] + ['rep3', 'types'])
    write_csv('model_laws.csv', hdr2, [[r.get(h) for h in hdr2] for r in lrows])


# ---------------------------------------------------------------------------
# e04: how much state, and what it costs
# ---------------------------------------------------------------------------

def exp_dose(x):
    print('e04 state dose on the real corpus')
    out = {}
    rows = []
    base_feat = CD.features(x.real, x.order)
    base_law = S.laws(x.lines_real)
    base_rep = S.rep3_of(x.real, x.order)
    out['real'] = dict(features=base_feat, laws=base_law, rep=base_rep)
    rows.append(['real', 0, 'none', 0, base_feat['types'], base_feat['hapax_share'],
                 base_rep['rep3'], base_law['sandhi_qo'], base_law['sandhi_o'],
                 base_law['boundary_MI'], None])
    for scope in ('line', 'slot', 'block', 'global'):
        for touch in ('interior', 'onset', 'all'):
            for K in (2, 4, 8, 16):
                nm = '%s_%s_K%d' % (scope, touch, K)
                pages = S.apply_state_cipher(x.real, x.order, scope=scope, K=K,
                                             touch=touch, block=4)
                f = CD.features(pages, x.order)
                lines = S.L6.lines_of(pages, x.order)
                d = S.laws(lines)
                rep = S.rep3_of(pages, x.order)
                st = S.transform_stats(x.real, x.order, pages)
                sep = [k for k in FEATS
                       if abs(f[k] - base_feat[k]) > 3 * max(x.band[k]['median'],
                                                             abs(x.ctrl_gap[k]))]
                out[nm] = dict(scope=scope, touch=touch, K=K, features=f, laws=d,
                               rep=rep, transform=st, separated_vs_real=sep)
                rows.append([scope, K, touch, st['types_added_pct'], f['types'],
                             f['hapax_share'], rep['rep3'], d['sandhi_qo'], d['sandhi_o'],
                             d['boundary_MI'], len(sep)])
                print('  %-18s types %5d (%+5.1f%%) rep3 %4d sandhi %s/%s MI %.3f sep %d'
                      % (nm, f['types'], st['types_added_pct'], rep['rep3'],
                         ('%.2f' % d['sandhi_qo']) if d['sandhi_qo'] == d['sandhi_qo'] else '-',
                         ('%.2f' % d['sandhi_o']) if d['sandhi_o'] == d['sandhi_o'] else '-',
                         d['boundary_MI'], len(sep)))
    save('e04_dose.json', out)
    write_csv('dose.csv', ['scope', 'K', 'touch', 'types_added_pct', 'types', 'hapax_share',
                           'rep3', 'sandhi_qo', 'sandhi_o', 'boundary_MI', 'features_moved'],
              rows)


# ---------------------------------------------------------------------------
# e04b: the partial state - what is the minimum dose that closes rep3, and what
# does it cost?  Applied to the count-preserving corpus (wave 6's M1), which is
# the only corpus in this family that starts from the right spectrum.
# ---------------------------------------------------------------------------

def exp_partial(x):
    print('e04b partial state on the count-preserving corpus')
    g = S.StateGen(x.B, seed=1, policy='multiset', sigma_letter=x.sigma)
    m1 = g.gen_corpus(x.layout)
    out = {}
    r0 = score_corpus(x, m1, name='M1_counts_forced', pauc=False)
    out['M1'] = dict(features=r0['full'], rep=r0['rep'], separated=r0['separated'],
                     laws=r0['laws'])
    rows = [['M1', 'none', 1, 0.0, r0['full']['types'], r0['full']['hapax_share'],
             r0['rep']['rep3'], r0['n_separated'], ','.join(sorted(r0['separated']))]]
    grid = [('line', 2, q) for q in (0.1, 0.2, 0.3, 0.5, 0.75, 1.0)] + \
           [('line', 4, q) for q in (0.25, 0.5)] + [('slot', 2, 0.5)]
    for scope, K, q in grid:
        nm = '%s_K%d_q%.2f' % (scope, K, q)
        pages = S.apply_state_cipher(m1, x.order, scope=scope, K=K, touch='interior',
                                     frac=q, seed=1)
        r = score_corpus(x, pages, name=nm, pauc=False)
        out[nm] = dict(features=r['full'], rep=r['rep'], separated=r['separated'],
                       laws=r['laws'], scope=scope, K=K, frac=q,
                       types_added_pct=100 * (r['full']['types'] - r0['full']['types']) /
                       r0['full']['types'])
        rows.append([scope, K, q, out[nm]['types_added_pct'], r['full']['types'],
                     r['full']['hapax_share'], r['rep']['rep3'], r['n_separated'],
                     ','.join(sorted(r['separated']))])
    save('e04b_partial.json', out)
    write_csv('partial.csv', ['scope', 'K', 'frac', 'types_added_pct', 'types',
                              'hapax_share', 'rep3', 'separated', 'which'], rows)


# ---------------------------------------------------------------------------
# e04c: the carry parameter, fitted on the cross-line gap only and checked on
# everything else.  Three seeds, because a single seed is not a measurement.
# ---------------------------------------------------------------------------

def exp_carry(x):
    print('e04c partial state (carry), fitted on cross_gap')
    out = {}
    rows = []
    grid = [0.0, 0.04, 0.08, 0.10, 0.12, 0.15, 0.20, 0.30, 0.50]
    for p_ in grid:
        vals = []
        for sd in (1, 2, 3):
            g = S.StateGen(x.B, seed=sd, policy='inventory', sigma_letter=x.sigma,
                           carry=p_)
            pages = g.gen_corpus(x.layout)
            d = S.laws(S.L6.lines_of(pages, x.order))
            vals.append(d)
        agg = {}
        for k in S.LAW_KEYS:
            v = [d[k] for d in vals if isinstance(d.get(k), (int, float)) and d[k] == d[k]]
            agg[k] = dict(mean=float(np.mean(v)) if v else None,
                          sd=float(np.std(v, ddof=1)) if len(v) > 1 else None,
                          values=[float(z) for z in v])
        for e in S.ENDINGS:
            v = [d['line_final'][e] for d in vals if d['line_final'][e] is not None]
            agg['lf_' + e] = dict(mean=float(np.mean(v)), sd=float(np.std(v, ddof=1)))
        out['carry_%.2f' % p_] = agg
        rows.append([p_, agg['cross_gap']['mean'], agg['cross_gap']['sd'],
                     agg['cross_lift4']['mean'], agg['sandhi_lift4']['mean'],
                     agg['boundary_MI']['mean'], agg['gallows_start']['mean'],
                     agg['lag1_repeat_pct']['mean'], agg['line_fill']['mean'],
                     agg['lf_am']['mean'], agg['lf_ry']['mean'], agg['lf_ly']['mean']])
        print('  p=%.2f cross_gap %+6.2f (sd %.2f) cross_l4 %.3f sandhi_l4 %.3f MI %.3f '
              'gal %.1f lag1 %.2f fill %.3f' % (p_, agg['cross_gap']['mean'],
              agg['cross_gap']['sd'] or 0, agg['cross_lift4']['mean'],
              agg['sandhi_lift4']['mean'], agg['boundary_MI']['mean'],
              agg['gallows_start']['mean'], agg['lag1_repeat_pct']['mean'],
              agg['line_fill']['mean']))
    save('e04c_carry.json', out)
    write_csv('carry.csv', ['carry', 'cross_gap', 'cross_gap_sd', 'cross_lift4',
                            'sandhi_lift4', 'boundary_MI', 'gallows_start',
                            'lag1_repeat_pct', 'line_fill', 'lf_am', 'lf_ry', 'lf_ly'],
              rows)


# ---------------------------------------------------------------------------
# e05: a stateful cipher of real languages
# ---------------------------------------------------------------------------

LANGS = ['latin_caesar', 'latin_conf', 'italian', 'german_effi', 'german_prozess',
         'spanish', 'english_pp', 'arabic', 'hebrew', 'wordlist']


def exp_langs(x):
    print('e05 a stateful cipher of real languages')
    out = {}
    rows = []
    for tag in LANGS:
        pages, order = FP.make_corpus(tag)
        order = order or list(pages)
        f0 = CD.features(pages, order)
        out[tag] = {'raw': dict(features=f0)}
        rows.append([tag, 'raw', 0, 0] + [f0[f] for f in FEATS] +
                    [sum(1 for f in FEATS
                         if abs(f0[f] - x.real_feat[f]) > 3 * max(x.band[f]['median'],
                                                                   abs(x.ctrl_gap[f])))])
        for K in (2, 4, 8):
            cp = S.apply_state_cipher(pages, order, scope='line', K=K, touch='interior')
            f = CD.features(cp, order)
            sep = [k for k in FEATS
                   if abs(f[k] - x.real_feat[k]) > 3 * max(x.band[k]['median'],
                                                           abs(x.ctrl_gap[k]))]
            out[tag]['line_int_K%d' % K] = dict(features=f, separated=sep,
                                                rep=S.rep3_of(cp, order))
            rows.append([tag, 'line_int', K, 0] + [f[k] for k in FEATS] + [len(sep)])
            print('  %-16s K=%d types %5d hapax %.3f rep3 %5d sep %2d'
                  % (tag, K, f['types'], f['hapax_share'], f['rep3'], len(sep)))
    out['_voynich'] = {f: x.real_feat[f] for f in FEATS}
    out['_voynich']['rep3'] = S.rep3_of(x.real, x.order)['rep3']
    save('e05_langs.json', out)
    write_csv('langs.csv', ['corpus', 'transform', 'K', 'unused'] + FEATS + ['separated'],
              rows)


# ---------------------------------------------------------------------------
# e06: Latin control
# ---------------------------------------------------------------------------

def exp_latin(x):
    print('e06 Latin control')
    c = x.c
    lat = {k: c['L'][k] for k in c['lat_order']}
    lat_order = c['lat_order']
    sigma, _ = S.RE.sigma_for(lat, S.W.metrics_block(lat))
    layout = [(k, lat[k]['section'], lat[k]['tokens']) for k in lat_order]
    out = {}
    for spec in [MODELS[0], MODELS[1], MODELS[3], MODELS[4], MODELS[5], MODELS[12]]:
        g = S.StateGen(lat, seed=1, policy=spec.get('pol', 'inventory'),
                       sigma_letter=sigma, carry=spec.get('carry', 0.0))
        pages = g.gen_corpus(layout)
        if spec.get('ciph'):
            pages = S.apply_state_cipher(pages, lat_order, **spec['ciph'])
        lines = S.L6.lines_of(pages, lat_order)
        pages = {k: pages[k] for k in lat_order}
        d = S.laws(lines)
        f = CD.features(pages, lat_order)
        out[spec['name']] = dict(laws=d, features=f, rep=S.rep3_of(pages, lat_order))
        print('  %-18s types %5d rep3 %4d MI %.3f' % (spec['name'], f['types'],
                                                      out[spec['name']]['rep']['rep3'],
                                                      d['boundary_MI']))
    fl = CD.features({k: lat[k]['lines'] for k in lat_order}, lat_order)
    out['real_latin'] = dict(features=fl, laws=S.laws(S.L6.lines_of({k: lat[k]['lines'] for k in lat_order}, lat_order)),
                             rep=S.rep3_of(lat, lat_order))
    save('e06_latin.json', out)


# ---------------------------------------------------------------------------

STAGES = dict(cache=lambda x: None, laws=exp_laws, nulls=exp_nulls, models=exp_models,
              merge=exp_merge, dose=exp_dose, partial=exp_partial, carry=exp_carry, langs=exp_langs,
              latin=exp_latin)

if __name__ == '__main__':
    args = sys.argv[1:] or ['laws']
    if 'cache' in args:
        setup(recompute=True)
        args = [a for a in args if a != 'cache']
        if not args:
            sys.exit(0)
    x = setup()
    for a in [v for v in args if not v.isdigit()]:
        print('\n=== %s ===' % a)
        t0 = time.time()
        if a == 'models':
            rest = [int(v) for v in args[args.index(a) + 1:] if v.isdigit()]
            STAGES[a](x, tuple(rest) if rest else (1, 2))
        else:
            STAGES[a](x)
        print('  %.1fs' % (time.time() - t0))
