#!/usr/bin/env python3
"""Wave 12 lane B: is there meaning in this text?  The experiments.

  e01  the distributional space and its neighbourhood structure, 26 corpora,
       five surrogates, three window widths
  e02  collocation by distance and by form class, 26 corpora, with the
       rule-built generator as the nonsense control
  e03  how much of the distributional similarity is form similarity
  e04  the function-word instruments: form classes, frequency bands, the top
       fifty, and the swap test on each
  e05  do the clusters carry the section and the line position
  e06  the half-split prediction test, and the control that kills it
  e07  every headline number on IT2a
  e08  tables

Usage: python3 w12run.py e01 [n_from] [n_to]
Each experiment writes one JSON per section and can be resumed: a corpus already
in the file is skipped.
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

import w12lib as W

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, '..', 'data'))
TAB = os.path.abspath(os.path.join(HERE, '..', 'tables'))
os.makedirs(OUT, exist_ok=True)
os.makedirs(TAB, exist_ok=True)

CACHE = os.path.join(OUT, 'cache')


def jnum(x):
    if isinstance(x, float):
        if math.isnan(x) or math.isinf(x):
            return None
        return round(x, 6)
    if isinstance(x, dict):
        return {k: jnum(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jnum(v) for v in x]
    if isinstance(x, (np.floating,)):
        return round(float(x), 6)
    if isinstance(x, (np.integer,)):
        return int(x)
    return x


def save(name, obj):
    path = os.path.join(OUT, name + '.json')
    with open(path, 'w') as f:
        json.dump(jnum(obj), f, indent=1, sort_keys=True)
    print('wrote', path)


def load(name):
    path = os.path.join(OUT, name + '.json')
    if os.path.exists(path):
        return json.load(open(path))
    return {}


def order():
    real = sorted(W.real_tags())
    return ['voynich', 'it2a'] + real


# ---------------------------------------------------------------------------
# surrogates, cached
# ---------------------------------------------------------------------------

def surrogate(kind, tag, lines):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, '%s_%s.json' % (kind, tag))
    if os.path.exists(path):
        return json.load(open(path))
    if kind == 'iid':
        out = W.shuffle_uni(lines, 7)
    elif kind == 'within':
        out = W.shuffle_within(lines, 7)
    elif kind == 'markov1':
        out = W.markov(lines, 7)
    elif kind == 'rulegen':
        out = W.rulegen(1) if tag == 'voynich' else W.rulegen_for(lines, seed=1)
    elif kind == 'rulegen2':
        out = W.rulegen(2) if tag == 'voynich' else W.rulegen_for(lines, seed=2)
    elif kind == 'rulegenIT':
        out = W.rulegen(1, 'IT')
    else:
        raise ValueError(kind)
    json.dump(out, open(path, 'w'))
    return out


SUR = ['iid', 'within', 'markov1', 'rulegen']


# ---------------------------------------------------------------------------
# e01  the distributional space
# ---------------------------------------------------------------------------

def exp_e01(lo=0, hi=99):
    res = load('e01_space')
    C = W.corpora()
    for tag in order()[lo:hi]:
        lines = C[tag]
        res.setdefault(tag, {})
        for win in (2, 4, 8):
            variants = ['real', 'rulegen'] if win != 4 else ['real'] + SUR
            for v in variants:
                key = '%s_win%d' % (v, win)
                if key in res[tag]:
                    continue
                ls = lines if v == 'real' else surrogate(v, tag, lines)
                S = W.space(ls, win=win, cmin=5)
                ns = W.neigh(S, k=10)
                res[tag][key] = ns
                print(tag, key, round(ns['gap_bandmean'], 4))
        save('e01_space', res)


# ---------------------------------------------------------------------------
# e02  collocation by distance, and by form
# ---------------------------------------------------------------------------

def exp_e02(lo=0, hi=99):
    res = load('e02_dist')
    C = W.corpora()
    for tag in order()[lo:hi]:
        lines = C[tag]
        res.setdefault(tag, {})
        for v in ('real', 'rulegen'):
            if v in res[tag]:
                continue
            ls = lines if v == 'real' else surrogate('rulegen', tag, lines)
            dp = W.dist_profile(ls, dists=(1, 2, 3, 4, 6, 8, 12), cmin=5,
                                reps=5, thr=5)
            res[tag][v] = dp
            r1 = dp['rows'][0]
            print(tag, v, 'd1 all %.3f unrel %.3f rel %.3f' %
                  (r1['all']['excess'], r1['unrel']['excess'], r1['rel']['excess']))
        save('e02_dist', res)


# ---------------------------------------------------------------------------
# e03  form similarity and distributional similarity
# ---------------------------------------------------------------------------

def exp_e03(lo=0, hi=99):
    res = load('e03_form')
    C = W.corpora()
    for tag in order()[lo:hi]:
        if tag in res:
            continue
        lines = C[tag]
        S = W.space(lines, win=4, cmin=5)
        d = W.dsim_fsim(S)
        r = W.residual_structure(S, k=10)
        res[tag] = dict(dsim=d, residual=r)
        print(tag, 'rho %.3f slope %.4f r2 %.4f residgap %.4f' %
              (d['spearman'], r['slope'], r['r2'], r['gap_bandmean']))
        save('e03_form', res)


# ---------------------------------------------------------------------------
# e04  the function-word instruments
# ---------------------------------------------------------------------------

FORM_CLASSES = [
    ('m_final', lambda w: w.endswith('m')),
    ('y_final', lambda w: w.endswith('y')),
    ('dy_final', lambda w: w.endswith('dy')),
    ('in_final', lambda w: w.endswith('in')),
    ('ol_final', lambda w: w.endswith('ol')),
    ('ar_final', lambda w: w.endswith('ar')),
    ('al_final', lambda w: w.endswith('al')),
    ('or_final', lambda w: w.endswith('or')),
    ('qo_start', lambda w: w.startswith('qo')),
    ('ch_start', lambda w: w.startswith('ch')),
    ('o_start', lambda w: w.startswith('o')),
    ('a_start', lambda w: w.startswith('a')),
    ('d_start', lambda w: w.startswith('d')),
    ('gallows_start', lambda w: w[:1] in 'ptkf'),
]


def exp_e04(lo=0, hi=99):
    res = load('e04_function')
    C = W.corpora()
    for tag in order()[lo:hi]:
        if tag in res:
            continue
        lines = C[tag]
        prof = W.positional_profile(lines)
        S = W.space(lines, win=4, cmin=5)
        types, cnt = S['types'], S['cnt']
        Sim = W.cosmat(S['V'])
        np.fill_diagonal(Sim, -1.0)
        gen = {w: float(Sim[i].mean()) for i, w in enumerate(types)}
        top = [w for w in sorted(prof, key=lambda x: -prof[x]['n'])][:50]
        mid = [w for w in sorted(prof, key=lambda x: -prof[x]['n'])][200:250]

        def block(ws):
            ws = [w for w in ws if w in prof]
            if len(ws) < 5:
                return None
            return dict(n_types=len(ws),
                        tokens=sum(prof[w]['n'] for w in ws),
                        nbr_entropy=statistics.mean(prof[w]['nbr_entropy'] for w in ws),
                        pos_entropy_norm=statistics.mean(prof[w]['pos_entropy_norm'] for w in ws),
                        first=statistics.mean(prof[w]['first'] for w in ws),
                        last=statistics.mean(prof[w]['last'] for w in ws),
                        cdiv=statistics.mean(prof[w]['cdiv'] for w in ws),
                        generality=statistics.mean(gen[w] for w in ws if w in gen)
                        if any(w in gen for w in ws) else None)

        out = dict(top50=block(top), mid50=block(mid),
                   n_types=len(prof), tokens=sum(v['n'] for v in prof.values()),
                   swap_top50=W.swap_test(lines, top),
                   swap_mid50=W.swap_test(lines, mid),
                   classes={})
        for name, fn in FORM_CLASSES:
            ws = [w for w in prof if fn(w) and prof[w]['n'] >= 20]
            if len(ws) < 5:
                continue
            b = block(ws)
            b['swap'] = W.swap_test(lines, ws)
            b['examples'] = sorted(ws, key=lambda w: -prof[w]['n'])[:8]
            out['classes'][name] = b
        # frequency bands
        out['bands'] = {}
        for i, (a, b) in enumerate(W.BANDS):
            ws = [w for w in prof if a <= prof[w]['n'] <= b]
            if len(ws) < 20:
                continue
            out['bands'][W.BAND_NAMES[i]] = block(ws)
        res[tag] = out
        print(tag, 'top50 nbrH %.2f gen %.3f' % (out['top50']['nbr_entropy'],
                                                 out['top50']['generality']),
              'swap top %.3f mid %.3f' % (out['swap_top50']['loss'],
                                          out['swap_mid50']['loss']))
        save('e04_function', res)


# ---------------------------------------------------------------------------
# e05  clusters, sections, positions
# ---------------------------------------------------------------------------

def section_labels(tag, lines, nsec=5):
    """Token-level section id.  For the manuscript, its own five sections; for a
    real corpus, five contiguous blocks (wave 10's construction)."""
    n = sum(len(Ln) for Ln in lines)
    if tag in ('voynich', 'it2a'):
        pages = W.manu_pages('ZL' if tag == 'voynich' else 'IT')
        lab = [p['section'] for p in pages for Ln in p['lines'] for _ in Ln]
        if len(lab) == n:
            return lab
    return [i * nsec // n for i in range(n)]


def exp_e05(lo=0, hi=99):
    res = load('e05_clusters')
    C = W.corpora()
    for tag in order()[lo:hi]:
        if tag in res:
            continue
        lines = C[tag]
        S = W.space(lines, win=4, cmin=5)
        types = S['types']
        ix = {w: i for i, w in enumerate(types)}
        X = W.svd_space(S, dims=50)
        k = max(8, min(20, len(types) // 30))
        lab = W.kmeans(X, k=k, seed=3)
        cl_of = {types[i]: int(lab[i]) for i in range(len(types))}
        word_ids, cl_ids, pos_ids = [], [], []
        for Ln in lines:
            m = len(Ln)
            for j, w in enumerate(Ln):
                if w in cl_of:
                    word_ids.append(ix[w])
                    cl_ids.append(cl_of[w])
                    pos_ids.append(0 if j == 0 else (2 if j == m - 1 else 1))
        sec = section_labels(tag, lines, 5)
        sec_kept = []
        t = 0
        for Ln in lines:
            for w in Ln:
                if w in cl_of:
                    sec_kept.append(sec[t])
                t += 1
        out = dict(k=k, n=len(types), clusters=int(len(set(lab))))
        out['mi_cluster_section'] = W.mi_excess(cl_ids, sec_kept, reps=20)
        out['mi_word_section'] = W.mi_excess(word_ids, sec_kept, reps=20)
        out['mi_cluster_pos'] = W.mi_excess(cl_ids, pos_ids, reps=20)
        out['mi_word_pos'] = W.mi_excess(word_ids, pos_ids, reps=20)
        a = out['mi_cluster_section']['excess']
        b = out['mi_word_section']['excess']
        out['cluster_share_section'] = a / b if b > 0 else None
        a = out['mi_cluster_pos']['excess']
        b = out['mi_word_pos']['excess']
        out['cluster_share_pos'] = a / b if b > 0 else None
        # cluster sizes and the largest clusters' most frequent members
        big = Counter(lab).most_common(5)
        out['big_clusters'] = [dict(cluster=int(c), size=int(s),
                                    members=[types[i] for i in range(len(types))
                                             if lab[i] == c][:10]) for c, s in big]
        res[tag] = out
        print(tag, 'k %d  cluster/sec %.3f  cluster/pos %.3f' %
              (k, out['cluster_share_section'] or -1, out['cluster_share_pos'] or -1))
        save('e05_clusters', res)


# ---------------------------------------------------------------------------
# e06  the half-split prediction test
# ---------------------------------------------------------------------------

def exp_e06(lo=0, hi=99):
    res = load('e06_halves')
    C = W.corpora()
    for tag in order()[lo:hi]:
        lines = C[tag]
        res.setdefault(tag, {})
        vs = ['real', 'rulegen']
        if tag in ('voynich', 'it2a', 'english_herbal', 'latin_agri'):
            vs = ['real'] + SUR
        for v in vs:
            if v in res[tag]:
                continue
            ls = lines if v == 'real' else surrogate(v, tag, lines)
            out = {}
            for pool in ('unrel', 'rel'):
                r = W.half_split_predict(ls, pool=pool, reps=30)
                out[pool] = r
            res[tag][v] = out
            print(tag, v, 'unrel %+.4f (z %+.1f)' %
                  (out['unrel']['gap'], out['unrel']['z'] or 0))
        save('e06_halves', res)


# ---------------------------------------------------------------------------
# e07  IT2a
# ---------------------------------------------------------------------------

def exp_e07():
    """The headline numbers on the second transcription, on its own sections."""
    C = W.corpora()
    out = {}
    for tag in ('voynich', 'it2a'):
        lines = C[tag]
        S = W.space(lines, win=4, cmin=5)
        ns = W.neigh(S, k=10)
        dp = W.dist_profile(lines, dists=(1, 2, 4, 8), reps=5, thr=5)
        prof = W.positional_profile(lines)
        mcls = [w for w in prof if w.endswith('m') and prof[w]['n'] >= 20]
        out[tag] = dict(neigh=ns, dist=dp, n_types=len(prof),
                        m_class=dict(n_types=len(mcls),
                                     tokens=sum(prof[w]['n'] for w in mcls),
                                     swap=W.swap_test(lines, mcls)),
                        top50_swap=W.swap_test(
                            lines, sorted(prof, key=lambda x: -prof[x]['n'])[:50]))
        print(tag, 'bandgap %.4f  d1unrel %.3f  mswap %.3f' %
              (ns['gap_bandmean'], dp['rows'][0]['unrel']['excess'],
               out[tag]['m_class']['swap']['loss']))
    save('e07_it2a', out)


# ---------------------------------------------------------------------------
# e08  tables
# ---------------------------------------------------------------------------

def exp_e08():
    import csv
    e01 = load('e01_space')
    e02 = load('e02_dist')
    e03 = load('e03_form')
    e04 = load('e04_function')
    e05 = load('e05_clusters')
    e06 = load('e06_halves')

    def w(name, header, rows):
        path = os.path.join(TAB, name)
        with open(path, 'w', newline='') as f:
            cw = csv.writer(f)
            cw.writerow(header)
            for r in rows:
                cw.writerow(r)
        print('wrote', path)

    rows = []
    for tag in order():
        d = e01.get(tag, {})
        if not d:
            continue
        rows.append([tag,
                     d.get('real_win4', {}).get('gap_bandmean'),
                     d.get('iid_win4', {}).get('gap_bandmean'),
                     d.get('within_win4', {}).get('gap_bandmean'),
                     d.get('markov1_win4', {}).get('gap_bandmean'),
                     d.get('rulegen_win4', {}).get('gap_bandmean'),
                     d.get('real_win2', {}).get('gap_bandmean'),
                     d.get('rulegen_win2', {}).get('gap_bandmean'),
                     d.get('real_win8', {}).get('gap_bandmean'),
                     d.get('rulegen_win8', {}).get('gap_bandmean')])
    w('e01_space.csv',
      ['corpus', 'real_w4', 'iid_w4', 'within_w4', 'markov1_w4', 'rulegen_w4',
       'real_w2', 'rulegen_w2', 'real_w8', 'rulegen_w8'], rows)

    rows = []
    for tag in order():
        d = e02.get(tag, {})
        if not d:
            continue
        for v in ('real', 'rulegen'):
            for r in d.get(v, {}).get('rows', []):
                rows.append([tag, v, r['d'],
                             r['all']['excess'], r['unrel']['excess'],
                             r['rel']['excess'],
                             r['unrel']['attested'], r['unrel']['oe_ratio'],
                             r['all']['mass_share']])
    w('e02_dist.csv', ['corpus', 'variant', 'distance', 'excess_all',
                       'excess_unrel', 'excess_rel', 'unrel_attested_pairs',
                       'unrel_oe', 'attested_mass_share'], rows)

    rows = []
    for tag in order():
        d = e03.get(tag)
        if not d:
            continue
        rows.append([tag, d['dsim']['spearman'], d['dsim']['diff_bandmean'],
                     d['residual']['slope'], d['residual']['r2'],
                     d['residual']['gap_bandmean']])
    w('e03_form.csv', ['corpus', 'rho_dsim_fsim', 'rel_minus_unrel_cos',
                       'slope', 'r2', 'resid_gap'], rows)

    rows = []
    for tag in order():
        d = e04.get(tag)
        if not d:
            continue
        for name, b in d.get('classes', {}).items():
            rows.append([tag, name, b['n_types'], b['tokens'],
                         b['nbr_entropy'], b['pos_entropy_norm'], b['last'],
                         b['generality'], b['swap']['loss'] if b.get('swap') else None])
    w('e04_classes.csv', ['corpus', 'class', 'types', 'tokens', 'nbr_entropy',
                          'pos_entropy_norm', 'last_rate', 'generality',
                          'swap_loss'], rows)

    rows = []
    for tag in order():
        d = e05.get(tag)
        if not d:
            continue
        rows.append([tag, d['k'], d['mi_word_section']['excess'],
                     d['mi_cluster_section']['excess'], d['cluster_share_section'],
                     d['mi_word_pos']['excess'], d['mi_cluster_pos']['excess'],
                     d['cluster_share_pos']])
    w('e05_clusters.csv', ['corpus', 'k', 'mi_word_section', 'mi_cluster_section',
                           'share_section', 'mi_word_pos', 'mi_cluster_pos',
                           'share_pos'], rows)

    rows = []
    for tag in order():
        d = e06.get(tag)
        if not d:
            continue
        rows.append([tag] + [d.get(v, {}).get('unrel', {}).get('gap')
                             for v in ['real'] + SUR])
    w('e06_halves.csv', ['corpus', 'real', 'iid', 'within', 'markov1', 'rulegen'],
      rows)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    lo = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    hi = int(sys.argv[3]) if len(sys.argv) > 3 else 99
    fn = dict(e01=exp_e01, e02=exp_e02, e03=exp_e03, e04=exp_e04,
              e05=exp_e05, e06=exp_e06, e07=exp_e07, e08=exp_e08)[cmd]
    if cmd in ('e01', 'e02', 'e03', 'e04', 'e05', 'e06'):
        fn(lo, hi)
    else:
        fn()
