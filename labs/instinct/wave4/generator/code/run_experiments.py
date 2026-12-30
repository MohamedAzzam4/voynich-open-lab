#!/usr/bin/env python3
"""Wave 4 experiments: run the rule-built generator and score the honest gap.

  python3 run_experiments.py all
"""
import json
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wave4 as W
import vmetrics as VM

ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..', '..'))
ZL = os.path.join(ROOT, 'data', 'ZL3b-n.txt')
IT = os.path.join(ROOT, 'data', 'IT2a-n.txt')
LAT = [os.path.join(HERE, 'gall%d.html' % i) for i in range(1, 9)]

METRIC_KEYS = ['tokens', 'types', 'hapax_share', 'ttr', 'mean_word_len', 'len_sd',
               'q_share', 'top10_share', 'H1', 'H2', 'H2_boundary', 'IoC',
               'MPD_corpus', 'MPD_page', 'boundary_MI', 'y_before_qo_pct',
               'y_before_o_pct', 'crossline_y_before_qo_pct',
               'crossline_y_before_o_pct', 'lag1_repeat_pct', 'linefill_corr',
               'daiin', 'rep3', 'rep4', 'glyph_variety', 'page_H2_mean',
               'page_H2_sd', 'page_max_count', 'page_top3_share',
               'page_letter_tvd', 'h1_gap', 'line_final_baseline']


def sel(m):
    out = {k: m.get(k) for k in METRIC_KEYS}
    out['line_final_endings'] = {k: v['rate'] for k, v in m['line_final_endings'].items()}
    out['line_final_endings_n'] = {k: v['n'] for k, v in m['line_final_endings'].items()}
    return out


def sigma_for(train, real_m):
    """Moment fit on the two direct measures of the page letter-mix spread."""
    layout = W.layout_of(train)[:10]
    probes = []
    for sig in (0.0, 0.6):
        g = W.RuleGen(train, seed=0, sigma_letter=sig)
        gen = {p: g.gen_page(s, nt) for p, s, nt in layout}
        m = W.gen_metrics(gen)
        probes.append((sig, m['page_letter_tvd'], m['h1_gap']))
    (s0, t0, h0), (s1, t1, h1) = probes
    imp = []
    for tgt, a, b in ((real_m['page_letter_tvd'], t0, t1), (real_m['h1_gap'], h0, h1)):
        if abs(b - a) > 1e-9:
            imp.append(s0 + (tgt - a) * (s1 - s0) / (b - a))
    sig = max(0.0, min(1.5, sum(imp) / len(imp) if imp else 0.3))
    return sig, probes


def quire_of(pages):
    return {k: str(v.get('quire')) for k, v in pages.items()}


def run_generator(train, layout, real_m, seeds=(1, 2, 3, 4, 5), inventory=True):
    sig, probes = sigma_for(train, real_m)
    runs = []
    for sd in seeds:
        g = W.RuleGen(train, seed=sd, inventory=inventory, sigma_letter=sig)
        gen = g.gen_corpus(layout)
        m = W.gen_metrics(gen)
        runs.append(dict(seed=sd, metrics=sel(m), gen=gen, sigma=sig))
    return dict(sigma=sig, probes=probes, runs=runs)


def mean_sd(runs, key):
    vals = []
    for r in runs:
        v = r['metrics'].get(key)
        if isinstance(v, (int, float)) and v == v:
            vals.append(v)
    if not vals:
        return None, None
    return statistics.mean(vals), (statistics.pstdev(vals) if len(vals) > 1 else 0.0)


def table(runs, real_m):
    out = {}
    for k in METRIC_KEYS:
        m, s = mean_sd(runs, k)
        out[k] = dict(real=real_m.get(k), gen=m, sd=s)
    out['line_final_endings'] = {}
    for e in real_m['line_final_endings']:
        vals = [r['metrics']['line_final_endings'][e] for r in runs
                if r['metrics']['line_final_endings'][e] == r['metrics']['line_final_endings'][e]]
        if not vals:
            continue
        rv = real_m['line_final_endings'][e]
        out['line_final_endings'][e] = dict(real=rv['rate'] if isinstance(rv, dict) else rv,
                                            gen=statistics.mean(vals),
                                            sd=statistics.pstdev(vals) if len(vals) > 1 else 0.0)
    return out


# --------------------------------------------------------------------------

def exp_real(ctx):
    B, I = ctx['B'], ctx['I']
    mB = W.metrics_block(B)
    mI = W.metrics_block(I)
    rows = {}
    for k in METRIC_KEYS:
        rows[k] = dict(ZL3b=mB.get(k), IT2a=mI.get(k))
    out = dict(zl3b=sel(mB), it2a=sel(mI), compare=rows,
               it2a_tokens=sum(p['tokens'] for p in I.values()),
               it2a_pages=len(I))
    return W.save('e01_real_metrics.json', out)


def exp_nulls(ctx):
    B = ctx['B']
    mB = W.metrics_block(B)
    iid = W.iid_null(B)
    mI = W.gen_metrics(iid)
    # sandhi permutation null: shuffle words inside each line
    rng = random.Random(99)
    lines = W.lines_of(B)
    perm = []
    for _ in range(30):
        sh = []
        for L in lines:
            x = L[:]
            rng.shuffle(x)
            sh.append(x)
        yq, nq, yo, no = VM.sandhi(sh)
        perm.append((100 * yq, 100 * yo))
    permq = [a for a, b in perm]; permo = [b for a, b in perm]
    # MPD as a function of type count: random subsets of the real type set
    types = sorted(set(w for L in lines for w in L))
    alpha = sorted(set(''.join(VM.mrg(t) for t in types)))
    curve = {}
    for n in (1000, 2000, 3000, 4000, 4823):
        vals = []
        for _ in range(3):
            sub = random.Random(n).sample(types, min(n, len(types)))
            vals.append(VM.mpd([VM.mrg(t) for t in sub], alpha))
        curve[n] = statistics.mean(vals)
    out = dict(iid_metrics=sel(mI),
               boundary_MI_shuffle_null=mB['boundary_MI_null'],
               sandhi_perm_null=dict(qo_mean=statistics.mean(permq),
                                     qo_sd=statistics.pstdev(permq),
                                     o_mean=statistics.mean(permo),
                                     o_sd=statistics.pstdev(permo)),
               mpd_vs_typesize=curve,
               real=dict(boundary_MI=mB['boundary_MI'], MPD_corpus=mB['MPD_corpus'],
                         y_before_qo_pct=mB['y_before_qo_pct'],
                         y_before_o_pct=mB['y_before_o_pct']))
    return W.save('e02_nulls.json', out)


def exp_insample(ctx):
    B = ctx['B']
    real_m = W.metrics_block(B)
    layout = W.layout_of(B)
    groups = quire_of(B)
    real_pages = W.pages_of(B)
    out = {}
    for label, inv in (('G0_no_inventory', False), ('G1_full', True)):
        r = run_generator(B, layout, real_m, inventory=inv)
        gen_pages = {k: [w for L in v for w in L] for k, v in r['runs'][0]['gen'].items()}
        a = W.auc_test_multi(real_pages, gen_pages, groups)
        out[label] = dict(sigma=r['sigma'], probes=r['probes'],
                          table=table(r['runs'], real_m), auc=a,
                          seeds=[x['metrics'] for x in r['runs']])
        print(label, 'AUC %.4f +- %.4f' % (a['mean'], a['sd']), 'sigma %.2f' % r['sigma'])
    out['real'] = sel(real_m)
    out['sanity_halfsplit'] = W.halfsplit_sanity_multi(real_pages, groups, n=10)
    return W.save('e03_insample.json', out)


def exp_heldout(ctx):
    B = ctx['B']
    real_m = W.metrics_block(B)
    groups = quire_of(B)
    quires = sorted(set(groups.values()))
    rng = random.Random(2024)
    rng.shuffle(quires)
    folds = [quires[i::5] for i in range(5)]
    out = {'folds': [sorted(f) for f in folds]}
    sig_global, probes_global = sigma_for(B, real_m)
    out['sigma_global'] = sig_global
    out['sigma_probes'] = probes_global
    for label, inv in (('G0_no_inventory', False), ('G1_full', True)):
        pooled_real = {}
        pooled_gen = {}
        pooled_groups = {}
        fold_reports = []
        for fi, fold in enumerate(folds):
            test = {k: v for k, v in B.items() if groups[k] in fold}
            train = {k: v for k, v in B.items() if groups[k] not in fold}
            if not test:
                continue
            sig = sig_global
            g = W.RuleGen(train, seed=100 + fi, inventory=inv, sigma_letter=sig)
            gen = g.gen_corpus(W.layout_of(test))
            m_real = W.metrics_block(test)
            m_gen = W.gen_metrics(gen)
            fr = dict(fold=sorted(fold), n_pages=len(test), sigma=sig,
                      real=sel(m_real), gen=sel(m_gen))
            fold_reports.append(fr)
            for k in test:
                pooled_real[k] = [w for L in test[k]['lines'] for w in L]
                pooled_gen[k] = [w for L in gen[k] for w in L]
                pooled_groups[k] = groups[k]
        a = W.auc_test_multi(pooled_real, pooled_gen, pooled_groups)
        per = []
        for fi, fold in enumerate(folds):
            test = {k: v for k, v in B.items() if groups[k] in fold}
            if not test:
                continue
            g_ = {k: pooled_gen[k] for k in test}
            r_ = {k: pooled_real[k] for k in test}
            gr_ = {k: pooled_groups[k] for k in test}
            aa = W.auc_test_multi(r_, g_, gr_, n_splits=10, seed0=500 + fi)
            per.append(aa['mean'])
        out[label] = dict(folds=fold_reports, auc=a, per_fold_auc=per,
                          per_fold_mean=round(float(np.mean(per)), 4) if per else None,
                          per_fold_sd=round(float(np.std(per)), 4) if per else None)
        print(label, 'held-out AUC pooled %.4f +- %.4f | per-fold %.4f +- %.4f'
              % (a['mean'], a['sd'], out[label]['per_fold_mean'] or 0,
                 out[label]['per_fold_sd'] or 0))
    return W.save('e04_heldout.json', out)


def exp_latin(ctx):
    L = ctx['L']
    real_m = W.metrics_block(L)
    layout = W.layout_of(L)
    groups = quire_of(L)
    real_pages = W.pages_of(L)
    out = dict(real=sel(real_m), n_pages=len(L),
               tokens=sum(p['tokens'] for p in L.values()))
    for label, inv in (('G0_no_inventory', False), ('G1_full', True)):
        r = run_generator(L, layout, real_m, inventory=inv, seeds=(1, 2, 3))
        gen_pages = {k: [w for L2 in v for w in L2] for k, v in r['runs'][0]['gen'].items()}
        a = W.auc_test_multi(real_pages, gen_pages, groups, merge=False)
        out[label] = dict(sigma=r['sigma'], table=table(r['runs'], real_m), auc=a,
                          seeds=[x['metrics'] for x in r['runs']])
        print('latin', label, 'AUC %.4f +- %.4f' % (a['mean'], a['sd']))
    out['sanity_halfsplit'] = W.halfsplit_sanity_multi(real_pages, groups, n=10)
    return W.save('e05_latin.json', out)


def exp_diagnostics(ctx):
    """Which metric gives the generator away."""
    B = ctx['B']
    real_m = W.metrics_block(B)
    groups = quire_of(B)
    quires = sorted(set(groups.values()))
    rng = random.Random(2024)
    rng.shuffle(quires)
    folds = [quires[i::5] for i in range(5)]
    sig_global, _ = sigma_for(B, real_m)
    pooled_real = {}; pooled_gen = {}; pooled_groups = {}
    real_lines = []; gen_lines = []
    for fi, fold in enumerate(folds):
        test = {k: v for k, v in B.items() if groups[k] in fold}
        train = {k: v for k, v in B.items() if groups[k] not in fold}
        sig = sig_global
        g = W.RuleGen(train, seed=100 + fi, inventory=True, sigma_letter=sig)
        gen = g.gen_corpus(W.layout_of(test))
        for k in sorted(test):
            pooled_real[k] = [w for L in test[k]['lines'] for w in L]
            pooled_gen[k] = [w for L in gen[k] for w in L]
            pooled_groups[k] = groups[k]
            real_lines += [L for L in test[k]['lines'] if L]
            gen_lines += [L for L in gen[k] if L]
    a = W.auc_test_multi(pooled_real, pooled_gen, pooled_groups)
    # pooled held-out metric table
    m_real = VM.summarise(real_lines, pages=pooled_real)
    m_gen = VM.summarise(gen_lines, pages=pooled_gen)
    rows = {}
    for k in METRIC_KEYS:
        r = m_real.get(k); g_ = m_gen.get(k)
        if isinstance(r, (int, float)) and isinstance(g_, (int, float)) and r:
            rows[k] = dict(real=r, gen=g_, rel=(g_ - r) / abs(r) if r else None)
    out = dict(auc=a, pooled_real=sel(m_real), pooled_gen=sel(m_gen), gap=rows,
               feature_auc_ranked=sorted(a['single_feature_auc'].items(),
                                         key=lambda kv: -kv[1]))
    return W.save('e06_diagnostics.json', out)


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    B, I = W.voynich_corpora(ZL, IT)
    L = W.latin_corpus(LAT)
    # subsample Latin chapters to the Voynich size, keeping books intact as quires
    keys = sorted(L)
    random.Random(7).shuffle(keys)
    tot = 0; keep = []
    for k in keys:
        if tot >= 23500:
            break
        keep.append(k); tot += L[k]['tokens']
    L = {k: L[k] for k in keep}
    ctx = dict(B=B, I=I, L=L)
    print('voynich B pages %d tokens %d | latin pages %d tokens %d'
          % (len(B), sum(p['tokens'] for p in B.values()), len(L),
             sum(p['tokens'] for p in L.values())))
    todo = ['real', 'nulls', 'insample', 'heldout', 'latin', 'diag', 'r11'] if which == 'all' else [which]
    for t in todo:
        {'real': exp_real, 'nulls': exp_nulls, 'insample': exp_insample,
         'heldout': exp_heldout, 'latin': exp_latin, 'diag': exp_diagnostics,
         'r11': exp_r11}[t](ctx)



def exp_r11(ctx):
    """Score the branch's own packaged corpus (SYNTH11) under this implementation
    of the 15-feature test, so the comparison with wave 4 is apples to apples."""
    import vparse
    path = os.path.abspath(os.path.join(HERE, '..', '..', 'generator', 'corpus',
                                       'SYNTH11_B_ZL3b-n.txt'))
    pages, _ = vparse.parse(path)
    gen = {}
    for k, p in pages.items():
        L = [l['words'] for l in p['lines'] if l['words']]
        if L:
            gen[k] = [w for x in L for w in x]
    B = ctx['B']
    real = W.pages_of(B)
    groups = quire_of(B)
    common = [k for k in real if k in gen]
    print('SYNTH11 pages parsed %d, matched to real %d' % (len(gen), len(common)))
    a = W.auc_test_multi({k: real[k] for k in common}, {k: gen[k] for k in common},
                         {k: groups[k] for k in common})
    m = VM.summarise([l['words'] for k in common for l in pages[k]['lines'] if l['words']],
                     pages={k: gen[k] for k in common})
    print('SYNTH11 under this test: AUC %.4f +- %.4f' % (a['mean'], a['sd']))
    return W.save('e07_r11_reference.json',
                  dict(auc=a, n_pages=len(common), metrics=sel(m)))


if __name__ == '__main__':
    main()
