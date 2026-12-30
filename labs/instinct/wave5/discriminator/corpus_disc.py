#!/usr/bin/env python3
"""Wave 5 lane B: a corpus-level discriminator, and the stale pinned reference.

Every round of this branch was scored by a per-page classifier.  Wave 4 showed
the blind spot: a generator 18 per cent short of the global type inventory
scored 0.543 against a 0.493 floor, because a single page carries about 190 of
the corpus's 4,823 types and per-page richness survives even when the inventory
does not.

This file builds the instrument the branch was missing, and calibrates it
against real corpora rather than against itself.

WHAT IS MEASURED
  Features that only exist once you have the whole token stream: absolute type
  count, hapax share and hapax token share, vocabulary growth, Zipf slope,
  top-10 and top-100 concentration, count dispersion, phrase repetition at 3
  and 4 words, distinct-trigram rate, and how many pages a type lives on.  The
  per-page test's own features are carried alongside as a control set.

WHAT THE NULL IS
  A real corpus pair of the same text.  Two of them:
    (i)  the second transcription (IT2a against ZL3b) - a real corpus that
         differs from the real one only in how it was read, measured at full
         size, so no scaling is needed;
    (ii) random split-halves of the real corpus, scaled from half size to full
         size by 1/sqrt(2).  This one is available for the Latin control too,
         which has no second transcription.
  The tolerance for a feature is three times whichever band is wider.  A
  candidate is rejected on a feature when its gap exceeds that tolerance.  The
  thresholds are stated so a reader can apply a different one; the raw gaps,
  bands and ratios are all in the tables.

WHAT IS ALSO MEASURED
  Heterogeneity.  The corpus is cut into sixteen page groups of about 1,450
  tokens, and each feature is recomputed on every group for the real corpus and
  for the candidate.  A gap that is uniform across groups and a gap that is a
  redistribution across groups are different findings, and the per-group table
  says which one a candidate has.

Usage:
  python3 corpus_disc.py probe    # static corpora only, no generation
  python3 corpus_disc.py voy      # Voynich arm  -> data/c01_voynich.json
  python3 corpus_disc.py lat      # Latin control -> data/c02_latin.json
  python3 corpus_disc.py rounds   # re-score the shipped METRICS files
  python3 corpus_disc.py all      # everything
"""
import csv
import glob
import json
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..'))          # labs/instinct
W4 = os.path.join(LAB, 'wave4', 'generator', 'code')
sys.path.insert(0, W4)
import vparse                       # noqa: E402
import vmetrics as VM               # noqa: E402
import wave4 as W                   # noqa: E402
import run_experiments as RE        # noqa: E402


def find_root(start):
    d = start
    for _ in range(8):
        if os.path.exists(os.path.join(d, 'data', 'ZL3b-n.txt')):
            return d
        d = os.path.dirname(d)
    raise RuntimeError('transcriptions not found above %s' % start)


ROOT = find_root(HERE)
ZL = os.path.join(ROOT, 'data', 'ZL3b-n.txt')
IT = os.path.join(ROOT, 'data', 'IT2a-n.txt')
SYNTH11 = os.path.join(LAB, 'generator', 'corpus', 'SYNTH11_B_ZL3b-n.txt')
SYNTH13 = os.path.join(LAB, 'generator', 'corpus', 'SYNTH13.txt')
METRICS_DIR = os.path.join(LAB, 'generator', 'metrics')

LAT_DIR = os.path.join(HERE, 'latin')
if not os.path.exists(os.path.join(LAT_DIR, 'gall1.html')):
    LAT_DIR = W4                      # wave 4 expected them next to its code
LAT_HTML = os.path.join(LAT_DIR, 'gall%d.html')


# ---------------------------------------------------------------------------
# corpora
# ---------------------------------------------------------------------------

def b_pages(path, meta=None):
    """Currier B prose, keyed by page, in transcription order.

    IT2a carries no Currier comment lines, so its pages take their language
    from ZL3b by page id (the wave-4 convention).
    """
    pages, order = vparse.parse(path)
    out = {}
    for k in order:
        p = pages[k]
        m = (meta or {}).get(k)
        m = m.get('lang') if isinstance(m, dict) else m
        lang = p['lang'] or m
        if lang != 'B':
            continue
        lines = [l['words'] for l in p['lines'] if l['typ'] == 'P' and l['words']]
        if lines:
            out[k] = lines
    return out


def zl_meta():
    pages, order = vparse.parse(ZL)
    return {k: dict(lang=pages[k]['lang']) for k in order}


def header_lang(path):
    """$L=A/$L=B from each page header.  vparse only reads Currier language from
    '#' comment lines, which ZL3b and IT2a have and generated corpora do not."""
    import re
    out = {}
    for raw in open(path, encoding='utf-8', errors='replace'):
        if not raw.startswith('<') or raw.startswith('<!'):
            continue
        m = re.match(r'<([^>,]+)[^>]*>', raw)
        if not m:
            continue
        q = re.search(r'\$L=([AB])', raw)
        if q:
            out[m.group(1)] = q.group(1)
    return out


def latin_pages(html_paths, target=23500):
    """Caesar, The Latin Library: paragraph = page, sentence = line.
    Subsample exactly as wave 4 does, so the control is the same corpus."""
    L = W.latin_corpus(html_paths)
    keys = sorted(L)
    random.Random(7).shuffle(keys)
    tot, keep = 0, set()
    for k in keys:
        if tot >= target:
            break
        keep.add(k)
        tot += L[k]['tokens']
    return {k: L[k]['lines'] for k in L if k in keep}


def tokens_of(pages, order):
    return [w for p in order for L in pages[p] for w in L]


def lines_of(pages, order):
    return [L for p in order for L in pages[p] if L]


# ---------------------------------------------------------------------------
# corpus-level features
# ---------------------------------------------------------------------------

INVENTORY = ['types', 'hapax_share', 'hapax_token_share', 'growth', 'zipf_slope']
CONCENTRATION = ['top10_share', 'top100_share', 'count_dispersion']
REPETITION = ['rep3', 'rep3_token_share', 'distinct3_per_token']
# counted and reported, but not used in a verdict: the real corpus holds one
# repeated 4-gram, so the statistic has a null band of zero and no resolution
DESCRIPTIVE = ['rep4']
BREADTH = ['type_page_breadth', 'single_page_type_share']
STRUCTURE = ['H1', 'H2', 'IoC', 'MPD_corpus', 'boundary_MI', 'lag1_repeat_pct']

CORPUS_LEVEL = INVENTORY + CONCENTRATION + REPETITION + BREADTH
ALL_FEATURES = CORPUS_LEVEL + BREADTH + DESCRIPTIVE + STRUCTURE
ALL_FEATURES = list(dict.fromkeys(ALL_FEATURES))

FAMILY_OF = {}
for _f in INVENTORY:
    FAMILY_OF[_f] = 'inventory'
for _f in CONCENTRATION:
    FAMILY_OF[_f] = 'concentration'
for _f in REPETITION:
    FAMILY_OF[_f] = 'repetition'
for _f in BREADTH:
    FAMILY_OF[_f] = 'breadth'
for _f in STRUCTURE:
    FAMILY_OF[_f] = 'structure'
for _f in DESCRIPTIVE:
    FAMILY_OF[_f] = 'descriptive'


def zipf_slope(cnt, kmax=1000):
    fr = [v for _, v in cnt.most_common(kmax)]
    if len(fr) < 10:
        return float('nan')
    x = [math.log10(i + 1) for i in range(len(fr))]
    y = [math.log10(v) for v in fr]
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return sxy / sxx if sxx else float('nan')


def features(pages, order):
    """Every feature, computed on one corpus given as {page: [line, ...]}."""
    words = tokens_of(pages, order)
    n = len(words)
    cnt = Counter(words)
    types = len(cnt)
    lines = lines_of(pages, order)
    out = {}
    out['tokens'] = n
    out['types'] = types
    out['hapax_share'] = sum(1 for v in cnt.values() if v == 1) / types
    out['hapax_token_share'] = sum(v for v in cnt.values() if v == 1) / n
    half = n // 2
    first = set(words[:half])
    second = set(words[half:])
    out['growth'] = len(second) / len(first)
    out['zipf_slope'] = zipf_slope(cnt)
    out['top10_share'] = 100 * sum(v for _, v in cnt.most_common(10)) / n
    out['top100_share'] = 100 * sum(v for _, v in cnt.most_common(100)) / n
    mc = sum(cnt.values()) / types
    out['count_dispersion'] = math.sqrt(sum((v - mc) ** 2 for v in cnt.values()) / types) / mc
    tri = VM.ngrams(lines, 3)
    rep = {k for k, v in tri.items() if v >= 2}
    out['rep3'] = len(rep)
    starts = sum(1 for L in lines for i in range(len(L) - 2) if tuple(L[i:i + 3]) in rep)
    tot3 = sum(max(0, len(L) - 2) for L in lines)
    out['rep3_token_share'] = starts / tot3 if tot3 else float('nan')
    out['distinct3_per_token'] = len(tri) / n
    out['rep4'] = sum(1 for v in VM.ngrams(lines, 4).values() if v >= 2)
    where = defaultdict(set)
    for pi, p in enumerate(order):
        for w in set(tokens_of(pages, [p])):
            where[w].add(pi)
    out['type_page_breadth'] = sum(len(v) for v in where.values()) / types
    out['single_page_type_share'] = sum(1 for v in where.values() if len(v) == 1) / types
    out['H1'] = VM.H1(''.join(words))
    out['H2'] = VM.H2_wordinternal(words)
    out['IoC'] = VM.ioc(words, merge=False)
    alpha = sorted(set(''.join(VM.mrg(t) for t in cnt)))
    out['MPD_corpus'] = VM.mpd([VM.mrg(t) for t in cnt], alpha)
    out['boundary_MI'] = VM.boundary_mi(lines)
    out['lag1_repeat_pct'] = 100 * VM.lag1(lines)
    return out


# ---------------------------------------------------------------------------
# page groups, paired gaps, and the real-corpus-pair band
# ---------------------------------------------------------------------------

def make_groups(order, pages, G):
    """G contiguous groups of pages, balanced by token count."""
    tot = sum(len(L) for p in order for L in pages[p])
    target = tot / G
    groups, cur, acc = [], [], 0
    for p in order:
        cur.append(p)
        acc += sum(len(L) for L in pages[p])
        if acc >= target * (len(groups) + 1) and len(groups) < G - 1:
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    return groups


def group_features(pages, groups):
    return [features(pages, g) for g in groups]


def auc_pair(a, b):
    """P(a > b), ties at 0.5."""
    a = np.asarray(a, float)
    b = np.asarray(b, float)
    return float(np.mean((a[:, None] > b[None, :]) + 0.5 * (a[:, None] == b[None, :])))


def paired_table(real_g, cand_g):
    """Per feature: the paired gap on each page group and its spread."""
    G = len(real_g)
    out = {}
    for f in ALL_FEATURES:
        r = np.array([g[f] for g in real_g], float)
        c = np.array([g[f] for g in cand_g], float)
        d = c - r
        m = float(np.mean(d))
        sd = float(np.std(d, ddof=1)) if G > 1 else float('nan')
        same = int(np.sum(np.sign(d) == np.sign(m))) if m else 0
        out[f] = dict(real_mean=float(np.mean(r)), cand_mean=float(np.mean(c)),
                      gap=m, gap_sd=sd, sign_consistent=same, of=G,
                      auc=auc_pair(r, c), per_group=[float(x) for x in d])
    return out


def split_half_band(pages, order, n_splits=40, seed=5):
    """The gap between two real corpora of half this size, scaled to full size
    by 1/sqrt(2).  A real-vs-real gap is the null this lane needs."""
    rng = random.Random(seed)
    tot = sum(len(L) for p in order for L in pages[p])
    vals = defaultdict(list)
    for _ in range(n_splits):
        perm = order[:]
        rng.shuffle(perm)
        A, B, acc = [], [], 0
        for p in perm:
            (A if acc < tot / 2 else B).append(p)
            acc += sum(len(L) for L in pages[p])
        if not A or not B:
            continue
        fa, fb = features(pages, A), features(pages, B)
        for f in ALL_FEATURES:
            vals[f].append(abs(fa[f] - fb[f]))
    return {f: dict(median=float(np.median(v)) / math.sqrt(2),
                    p90=float(np.percentile(v, 90)) / math.sqrt(2),
                    half_size_median=float(np.median(v)))
            for f, v in vals.items()}


def score_candidate(real_feat, real_g, groups, cand, cand_order,
                    band, ctrl_sd=None, ctrl_gap=None, tol_factor=3.0,
                    real_order=None):
    """Gap against the real corpus, tolerance against a real-corpus-pair band.

    The candidate's token stream is read in the real corpus's page order, so the
    order-dependent features (vocabulary growth) mean the same thing in both.
    """
    keep = set(real_order) if real_order else set(cand_order)
    cand_order = [p for p in cand_order if p in cand and p in keep]
    cf = features(cand, cand_order)
    pt = paired_table(real_g, group_features(cand, groups))
    rows = {}
    for f in ALL_FEATURES:
        gap = cf[f] - real_feat[f]
        tol = tol_factor * max(band[f]['median'],
                              abs(ctrl_gap[f]) if ctrl_gap else 0.0)
        rows[f] = dict(real=real_feat[f], cand=cf[f], gap=gap,
                       gap_pct=(100 * gap / real_feat[f]) if real_feat[f] else None,
                       band=band[f]['median'], band_p90=band[f]['p90'],
                       ctrl_sd=ctrl_sd[f] if ctrl_sd else None,
                       ctrl_gap=ctrl_gap[f] if ctrl_gap else None,
                       tol=tol,
                       ratio=(gap / band[f]['median']) if band[f]['median'] else None,
                       separated=bool(abs(gap) > tol),
                       paired=pt[f])
    sep = [f for f in CORPUS_LEVEL if rows[f]['separated']]
    out = dict(full=cf, rows=rows, separated=sep,
               families=sorted({FAMILY_OF[f] for f in sep}),
               n_separated=len(sep), of=len(CORPUS_LEVEL),
               verdict='rejected' if sep else 'not rejected',
               inventory_ratio=rows['types']['ratio'],
               types_gap_pct=rows['types']['gap_pct'])
    return out


def flat(pages, order):
    return {p: [w for L in pages[p] for w in L] for p in order}


def page_auc(real_flat, cand_flat, quire, merge=True, n_splits=10, match_len=False):
    keys = [k for k in real_flat if k in cand_flat]
    r = {k: real_flat[k] for k in keys}
    c = {k: cand_flat[k] for k in keys}
    if match_len:
        for k in keys:
            m = min(len(r[k]), len(c[k]))
            r[k] = r[k][:m]
            c[k] = c[k][:m]
    return W.auc_test_multi(r, c, {k: quire.get(k, k) for k in keys},
                            merge=merge, n_splits=n_splits)


# ---------------------------------------------------------------------------
# reporting helpers
# ---------------------------------------------------------------------------

def jnum(x):
    if isinstance(x, float) and (x != x or x in (float('inf'), float('-inf'))):
        return None
    if isinstance(x, float):
        return round(x, 6)
    return x


def jsonable(o):
    if isinstance(o, dict):
        return {k: jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [jsonable(v) for v in o]
    return jnum(o)


def save(name, obj):
    path = os.path.join(HERE, 'data', name)
    with open(path, 'w') as fh:
        json.dump(jsonable(obj), fh, indent=1)
    print('  wrote data/%s' % name)
    return path


def write_csv(name, header, rows):
    path = os.path.join(HERE, 'tables', name)
    with open(path, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
    print('  wrote tables/%s' % name)


# ---------------------------------------------------------------------------
# corpora and generation
# ---------------------------------------------------------------------------

def corpora():
    B, I = W.voynich_corpora(ZL, IT)
    real = {k: B[k]['lines'] for k in B}
    order = list(real)
    it = {k: I[k]['lines'] for k in I if k in real}
    it_order = [k for k in order if k in it]
    L = W.latin_corpus([LAT_HTML % i for i in range(1, 9)])
    keys = sorted(L)
    random.Random(7).shuffle(keys)
    tot, keep = 0, set()
    for k in keys:
        if tot >= 23500:
            break
        keep.add(k)
        tot += L[k]['tokens']
    lat = {k: L[k]['lines'] for k in L if k in keep}
    return dict(B=B, I=I, real=real, order=order, it=it, it_order=it_order,
                L=L, lat=lat, lat_order=list(lat))


def quire_groups(B):
    g = {k: str(B[k]['quire']) for k in B}
    quires = sorted(set(g.values()))
    random.Random(2024).shuffle(quires)
    return [quires[i::5] for i in range(5)], g


def gen_insample(B, inventory, seeds):
    real_m = W.metrics_block(B)
    sig, _ = RE.sigma_for(B, real_m)
    layout = W.layout_of(B)
    out = {}
    for sd in seeds:
        g = W.RuleGen(B, seed=sd, inventory=inventory, sigma_letter=sig)
        out[sd] = g.gen_corpus(layout)
    return out, sig


def gen_heldout(B, inventory):
    folds, gq = quire_groups(B)
    real_m = W.metrics_block(B)
    sig, _ = RE.sigma_for(B, real_m)
    pooled = {}
    for fi, fold in enumerate(folds):
        test = {k: v for k, v in B.items() if gq[k] in fold}
        train = {k: v for k, v in B.items() if gq[k] not in fold}
        g = W.RuleGen(train, seed=100 + fi, inventory=inventory, sigma_letter=sig)
        pooled.update(g.gen_corpus(W.layout_of(test)))
    return pooled, sig, folds


def gen_latin(L, inventory, seeds):
    real_m = W.metrics_block(L)
    sig, _ = RE.sigma_for(L, real_m)
    layout = W.layout_of(L)
    out = {}
    for sd in seeds:
        g = W.RuleGen(L, seed=sd, inventory=inventory, sigma_letter=sig)
        out[sd] = g.gen_corpus(layout)
    return out, sig


# ---------------------------------------------------------------------------
# experiment: the Voynich arm
# ---------------------------------------------------------------------------

def exp_voy(n_splits=10, band_splits=40):
    c = corpora()
    real, order = c['real'], c['order']
    G = 16
    groups = make_groups(order, real, G)
    real_g = group_features(real, groups)
    real_feat = features(real, order)
    Q = {k: str(c['B'][k]['quire']) for k in order}
    out = dict(G=G, n_pages=len(order), real=real_feat,
               group_tokens=[sum(len(L) for p in g for L in real[p]) for g in groups],
               candidates={})

    print('bands ...')
    band = split_half_band(real, order, n_splits=band_splits)
    it_pt = paired_table(real_g, group_features(c['it'], groups))
    ctrl_sd = {f: it_pt[f]['gap_sd'] for f in ALL_FEATURES}
    it_feat = features(c['it'], [p for p in order if p in c['it']])
    # the control's own corpus-level gap, not its group mean: the union type
    # count is not the sum of the groups' type counts
    ctrl_gap = {f: it_feat[f] - real_feat[f] for f in ALL_FEATURES}
    out['bands'] = dict(split_half=band,
                        it2a=dict(full=it_feat,
                                  gap={f: it_feat[f] - real_feat[f] for f in ALL_FEATURES},
                                  group_gap_sd=ctrl_sd))

    print('generating wave-4 corpora ...')
    g1_in, sig_in = gen_insample(c['B'], True, (1, 2, 3, 4, 5))
    g0_in, _ = gen_insample(c['B'], False, (1, 2, 3))
    g1_ho, sig_ho, folds = gen_heldout(c['B'], True)
    g0_ho, _, _ = gen_heldout(c['B'], False)
    out['sigma'] = dict(insample=sig_in, heldout=sig_ho)
    out['folds'] = [sorted(f) for f in folds]

    rp = flat(real, order)
    out['page_floor'] = W.halfsplit_sanity_multi(rp, Q, n=10)
    cand = [
        ('IT2a, second transcription (real vs real)', c['it'], c['it_order'], True),
        ('R11 SYNTH11, tuned arc best', b_pages(SYNTH11, header_lang(SYNTH11)), None, True),
        ('R13 SYNTH13, tuned last round', b_pages(SYNTH13, header_lang(SYNTH13)), None, True),
        ('wave4 G1 in sample, seed 1', g1_in[1], None, True),
        ('wave4 G0 in sample, seed 1', g0_in[1], None, True),
        ('wave4 G1 quire-held-out', g1_ho, None, True),
        ('wave4 G0 quire-held-out', g0_ho, None, True),
    ]
    for name, pages, od, merge in cand:
        od = od or list(pages)
        r = score_candidate(real_feat, real_g, groups, pages, od, band,
                            ctrl_sd=ctrl_sd, ctrl_gap=ctrl_gap, real_order=order)
        gp = flat(pages, [p for p in od if p in rp])
        r['page_auc'] = page_auc(rp, gp, Q, merge=merge, n_splits=n_splits)
        if name.startswith('IT2a'):
            r['page_auc_lenmatched'] = page_auc(rp, gp, Q, merge=merge,
                                               n_splits=n_splits, match_len=True)
        out['candidates'][name] = r
        print('%-42s pageAUC %.3f | corpus reject %2d/%d | types %+.1f%% '
              '= %.1f bands | %s %s'
              % (name, r['page_auc']['mean'], r['n_separated'], r['of'],
                 r['types_gap_pct'], r['inventory_ratio'] or 0,
                 r['verdict'], ','.join(r['families'])))

    out['seed_spread'] = {}
    for tag, gens in (('G1_in', g1_in), ('G0_in', g0_in)):
        for sd, pages in gens.items():
            rr = score_candidate(real_feat, real_g, groups, pages, list(pages), band,
                                 ctrl_sd=ctrl_sd, ctrl_gap=ctrl_gap, real_order=order)
            out['seed_spread']['%s_seed%d' % (tag, sd)] = dict(
                types=rr['full']['types'], types_gap_pct=rr['types_gap_pct'],
                inventory_ratio=rr['inventory_ratio'], n_separated=rr['n_separated'],
                separated=rr['separated'])

    save('c01_voynich.json', out)
    write_voy_tables(out)
    return out


def write_voy_tables(out):
    rows, srows = [], []
    for name, r in out['candidates'].items():
        for f in ALL_FEATURES:
            p = r['rows'][f]
            rows.append([name, FAMILY_OF[f], f, round(p['real'], 6), round(p['cand'], 6),
                         round(p['gap'], 6), round(p['gap_pct'], 3) if p['gap_pct'] is not None else '',
                         round(p['band'], 6), round(p['tol'], 6),
                         round(p['ratio'], 2) if p['ratio'] is not None else '',
                         p['paired']['sign_consistent'], p['paired']['of'],
                         round(p['paired']['auc'], 3), 'yes' if p['separated'] else ''])
        srows.append([name, r['page_auc']['mean'], r['page_auc']['sd'],
                      r['n_separated'], r['of'], round(r['types_gap_pct'], 2),
                      round(r['inventory_ratio'], 1) if r['inventory_ratio'] is not None else '',
                      r['verdict'], ','.join(r['families'])])
    write_csv('corpus_level_paired.csv',
              ['candidate', 'family', 'feature', 'real', 'candidate', 'gap', 'gap_pct',
               'real_pair_band', 'tolerance', 'gap_over_band', 'groups_same_sign',
               'of_groups', 'group_auc', 'separated'], rows)
    write_csv('corpus_level_summary.csv',
              ['candidate', 'per_page_auc', 'per_page_auc_sd', 'features_separated',
               'of', 'types_gap_pct', 'types_gap_over_band', 'verdict',
               'families_separated'], srows)


# ---------------------------------------------------------------------------
# experiment: the Latin control
# ---------------------------------------------------------------------------

def exp_lat(n_splits=10, band_splits=40):
    c = corpora()
    G = 16
    lat_real, lat_order = c['lat'], c['lat_order']
    lat_groups = make_groups(lat_order, lat_real, G)
    lat_real_g = group_features(lat_real, lat_groups)
    lat_feat = features(lat_real, lat_order)
    out = dict(G=G, n_pages=len(lat_order), real=lat_feat,
               group_tokens=[sum(len(L) for p in g for L in lat_real[p]) for g in lat_groups],
               candidates={})
    print('latin bands ...')
    band = split_half_band(lat_real, lat_order, n_splits=band_splits)
    out['bands'] = dict(split_half=band)
    print('generating latin corpora ...')
    L_sub = {k: c['L'][k] for k in lat_order}      # the same corpus wave 4 uses
    lg1, sig_l = gen_latin(L_sub, True, (1, 2, 3))
    lg0, _ = gen_latin(L_sub, False, (1, 2))
    out['sigma'] = sig_l
    rp = flat(lat_real, lat_order)
    out['page_floor'] = W.halfsplit_sanity_multi(
        rp, {k: k.split('.')[0] for k in lat_order}, n=10)
    for name, pages in (('latin G1, seed 1', lg1[1]), ('latin G0, seed 1', lg0[1])):
        od = list(pages)
        r = score_candidate(lat_feat, lat_real_g, lat_groups, pages, od, band,
                            real_order=lat_order)
        gp = flat(pages, [p for p in od if p in rp])
        r['page_auc'] = page_auc(rp, gp, {k: k.split('.')[0] for k in lat_order},
                                 merge=False, n_splits=n_splits)
        out['candidates'][name] = r
        print('%-42s pageAUC %.3f | corpus reject %2d/%d | types %+.1f%% '
              '= %.1f bands | %s %s'
              % (name, r['page_auc']['mean'], r['n_separated'], r['of'],
                 r['types_gap_pct'], r['inventory_ratio'] or 0,
                 r['verdict'], ','.join(r['families'])))
    out['seed_spread'] = {}
    for tag, gens in (('G1', lg1), ('G0', lg0)):
        for sd, pages in gens.items():
            rr = score_candidate(lat_feat, lat_real_g, lat_groups, pages, list(pages), band,
                                 real_order=lat_order)
            out['seed_spread']['%s_seed%d' % (tag, sd)] = dict(
                types=rr['full']['types'], types_gap_pct=rr['types_gap_pct'],
                inventory_ratio=rr['inventory_ratio'], n_separated=rr['n_separated'],
                separated=rr['separated'])
    save('c02_latin.json', out)
    return out


# ---------------------------------------------------------------------------
# experiment: re-score the shipped METRICS files
# ---------------------------------------------------------------------------

# only the fields whose definition this file also implements
METRIC_SPACE = {
    'types': 'types',
    'hapax_share': 'hapax_share',
    'top10_share': 'top10_share',
    'rep3': 'rep3',
    'rep4': 'rep4',
    'distinct3_per_token': None,      # derived from distinct3 and tokens
    'H1': 'H1',
    'H2': 'H2',
    'IoC': 'IoC',
    'MPD_corpus': 'MPD_corpus',
    'boundary_MI': 'boundary_MI',
    'lag1_repeat_pct': 'lag1_repeat_pct',
}


def exp_rounds(band_splits=40):
    c = corpora()
    real, order = c['real'], c['order']
    band = split_half_band(real, order, n_splits=band_splits)
    real_feat = features(real, order)
    G = 16
    groups = make_groups(order, real, G)
    real_g = group_features(real, groups)
    it_feat = features(c['it'], [p for p in order if p in c['it']])
    pinned = json.load(open(os.path.join(METRICS_DIR, 'REAL_PINNED.json')))

    rounds = {}
    files = sorted(glob.glob(os.path.join(METRICS_DIR, 'METRICS_*.json')))
    for path in files:
        d = json.load(open(path))
        m = d.get('metrics', {})
        if not m:
            continue
        name = os.path.basename(path).split('-')[0].replace('METRICS_', '')
        rows = {}
        for f, key in METRIC_SPACE.items():
            if key is None:
                if 'distinct3' in m and m.get('tokens'):
                    cand = m['distinct3'] / m['tokens']
                else:
                    continue
                ref = real_feat['distinct3_per_token']
            else:
                if key not in m:
                    continue
                cand = m[key]
                ref = pinned.get(key, real_feat.get(f))
            gap = cand - ref
            ctrl = abs(it_feat[f] - real_feat[f]) if f in it_feat else 0.0
            tol = 3 * max(band[f]['median'], ctrl)
            rows[f] = dict(real=ref, cand=cand, gap=gap,
                           gap_pct=100 * gap / ref if ref else None,
                           band=band[f]['median'], tol=tol,
                           ratio=gap / band[f]['median'] if band[f]['median'] else None,
                           separated=bool(abs(gap) > tol))
        sep = [f for f in rows
               if rows[f]['separated'] and FAMILY_OF[f] not in ('structure', 'descriptive')]
        rounds[name] = dict(rows=rows, separated=sep,
                            families=sorted({FAMILY_OF[f] for f in sep}),
                            verdict='rejected' if sep else 'not rejected',
                            inventory_ratio=rows['types']['ratio'] if 'types' in rows else None,
                            types_gap_pct=rows['types']['gap_pct'] if 'types' in rows else None)
    out = dict(bands=band, real=real_feat, pinned=pinned, rounds=rounds)
    save('c03_rounds_rescored.json', out)
    rows = []
    for name in sorted(rounds, key=lambda s: int(''.join(ch for ch in s if ch.isdigit()) or 0)):
        r = rounds[name]
        rows.append([name, round(r['types_gap_pct'], 2) if r['types_gap_pct'] is not None else '',
                     round(r['inventory_ratio'], 1) if r['inventory_ratio'] is not None else '',
                     len(r['separated']), r['verdict'], ','.join(r['families'])])
    write_csv('rounds_rescored.csv',
              ['round', 'types_gap_pct', 'types_gap_over_band', 'features_separated',
               'verdict', 'families_separated'], rows)
    for row in rows:
        print('%-6s types %+6.2f%% = %5.1f bands  separated %d  %s %s'
              % (row[0], row[1] or 0, row[2] or 0, row[3], row[4], row[5]))
    return out


# ---------------------------------------------------------------------------
# probe
# ---------------------------------------------------------------------------

def probe():
    meta = zl_meta()
    real = b_pages(ZL)
    it = b_pages(IT, meta)
    corpora_ = {
        'ZL3b': (real, list(real)),
        'IT2a': (it, [k for k in real if k in it]),
        'SYNTH11': (b_pages(SYNTH11, header_lang(SYNTH11)), None),
        'SYNTH13': (b_pages(SYNTH13, header_lang(SYNTH13)), None),
        'latin': (latin_pages([LAT_HTML % i for i in range(1, 9)]), None),
    }
    feats = {}
    for name, (pg, od) in corpora_.items():
        od = od or list(pg)
        feats[name] = features(pg, od)
        f = feats[name]
        print('%-8s tok %6d types %5d hapax %.3f breadth %.2f rep3 %4d top10 %.2f'
              % (name, f['tokens'], f['types'], f['hapax_share'],
                 f['type_page_breadth'], f['rep3'], f['top10_share']))
    save('p00_probe.json', feats)
    return feats


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'probe'
    if which == 'all':
        exp_voy()
        exp_lat()
        exp_rounds()
    else:
        {'probe': probe, 'voy': exp_voy, 'lat': exp_lat,
         'rounds': exp_rounds}[which]()
