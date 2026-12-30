#!/usr/bin/env python3
"""Wave 8 lane A driver: the six line-final endings.

  python3 w8run.py cache    # the instrument's bands, cached
  python3 w8run.py law      # e01: the law, characterised (both transcriptions)
  python3 w8run.py ablate   # e02: which part of the machinery produces the failure
  python3 w8run.py proc     # e03: five line-construction procedures, scored
  python3 w8run.py nulls    # e04: what a null with the same words gives
  python3 w8run.py all
"""
import csv
import json
import math
import os
import random
import statistics
import sys
import time
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w8lib as X                        # noqa: E402
import w7lib as S7                       # noqa: E402
import corpus_disc as CD                 # noqa: E402
import vmetrics as VM                    # noqa: E402
import vparse                            # noqa: E402

OUT = os.path.abspath(os.path.join(HERE, '..', 'data'))
TAB = os.path.abspath(os.path.join(HERE, '..', 'tables'))
os.makedirs(OUT, exist_ok=True)
os.makedirs(TAB, exist_ok=True)
CACHE = os.path.join(OUT, 'cache_setup.json')
END = X.ENDINGS
ZL = os.path.join(X.LAB, '..', '..', 'data', 'ZL3b-n.txt')
IT = os.path.join(X.LAB, '..', '..', 'data', 'IT2a-n.txt')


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
    if isinstance(o, (np.bool_,)):
        return bool(o)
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


def meta_of(pages):
    return {k: dict(lang=p['lang'], section=p['illus'], quire=p['quire'],
                    hand=p['hand']) for k, p in pages.items()}


def para_lines(path):
    """Currier B prose lines with their paragraph position, from the IVTFF parse
    (vparse keeps the '@' start marker, which the branch's corpus drops)."""
    zp, zord = vparse.parse(path)
    meta = meta_of(zp)
    out = []
    for k in zord:
        if meta[k]['lang'] != 'B':
            continue
        Ls = [L for L in zp[k]['lines'] if L['typ'] == 'P' and L['words']]
        for j, L in enumerate(Ls):
            nxt = (j + 1 < len(Ls) and Ls[j + 1]['cont'] == '@')
            out.append(dict(page=k, words=L['words'], start=(L['cont'] == '@'),
                            end=(nxt or j == len(Ls) - 1)))
    return out


def comma_lines(path, meta=None):
    if meta is None:
        return S7.comma_lines(path)
    return X.comma_lines_meta(path, meta)


def setup(recompute=False):
    x = Ctx()
    if os.path.exists(CACHE) and not recompute:
        d = json.load(open(CACHE))
        x.band = d['band']
        x.real_feat = d['real_feat']
        x.ctrl_gap = d['ctrl_gap']
        x.ctrl_sd = d['ctrl_sd']
    else:
        c = CD.corpora()
        real, order = c['real'], c['order']
        x.real_feat = CD.features(real, order)
        x.band = CD.split_half_band(real, order, n_splits=40)
        it = c['it']
        it_order = [p for p in order if p in it]
        it_feat = CD.features(it, it_order)
        x.ctrl_gap = {f: it_feat[f] - x.real_feat[f] for f in CD.ALL_FEATURES}
        g = CD.make_groups(order, real, 16)
        pt = CD.paired_table(CD.group_features(real, g),
                             CD.group_features(it, g))
        x.ctrl_sd = {f: pt[f]['gap_sd'] for f in CD.ALL_FEATURES}
        save('cache_setup.json', dict(band=x.band, real_feat=x.real_feat,
                                      ctrl_gap=x.ctrl_gap, ctrl_sd=x.ctrl_sd))
    c = CD.corpora()
    x.c = c
    x.real, x.order, x.B = c['real'], c['order'], c['B']
    x.groups = CD.make_groups(x.order, x.real, 16)
    x.real_g = CD.group_features(x.real, x.groups)
    x.real_flat = CD.flat(x.real, x.order)
    x.layout = [(k, x.B[k]['section'], x.B[k]['tokens']) for k in x.order]
    x.sigma, _ = S7.RE.sigma_for(x.B, S7.W.metrics_block(x.B))
    x.lines_real = S7.L6.lines_of(x.real, x.order)
    x.it = c['it']
    x.it_order = [p for p in x.order if p in x.it]
    x.lines_it = S7.L6.lines_of(x.it, x.it_order)
    return x


def growth_random(pages, order, n=5, seed=5):
    rng = random.Random(seed)
    vals = []
    for _ in range(n):
        keys = order[:]
        rng.shuffle(keys)
        vals.append(CD.features(pages, keys)['growth'])
    return float(np.mean(vals))


def score(x, pages, order=None, name='', nshuffle=60):
    order = [p for p in (order or x.order) if p in pages]
    r = CD.score_candidate(x.real_feat, x.real_g, x.groups, pages, order, x.band,
                           ctrl_sd=x.ctrl_sd, ctrl_gap=x.ctrl_gap,
                           real_order=x.order)
    lines = S7.L6.lines_of(pages, order)
    r['laws'] = X.laws(lines, nshuffle=nshuffle)
    r['rep'] = S7.rep3_of(pages, order)
    ch = S7.rep3_of(S7.shuffle_global(pages, order, seed=11), order)
    r['rep_chance'] = ch
    r['order_ratio'] = (r['rep']['rep3'] / ch['rep3']) if ch['rep3'] else None
    r['growth_random'] = growth_random(pages, order)
    r['name'] = name
    if name:
        e = r['laws']['endings']['per']
        print('  %-18s types %5d sep %2d/13 rep3 %4d MI %.3f lf-am %.3f (real .803) fill %.3f'
              % (name, r['full']['types'], r['n_separated'], r['rep']['rep3'],
                 r['laws']['boundary_MI'], e['am']['rate'] or 0,
                 r['laws']['line_fill']))
    return r


def flat_ending_table(d, prefix=''):
    out = {}
    for e in END:
        p = d['per'][e]
        out[prefix + 'lf_' + e] = p['rate']
        out[prefix + 'lfshare_' + e] = p['lf_share']
        out[prefix + 'inshare_' + e] = p['in_share']
        out[prefix + 'contrast_' + e] = p['contrast']
        out[prefix + 'n_' + e] = p['total']
    return out


def profile_rows(tag, d):
    r = dict(tag=tag, lines=d['lines'], tokens=d['tokens'], baseline=d['baseline'])
    r.update(flat_ending_table(d))
    return r


# ---------------------------------------------------------------------------
# e01: the law
# ---------------------------------------------------------------------------

def exp_law(x):
    print('e01 the law, characterised')
    out = {}
    zp, _ = vparse.parse(ZL)
    meta = meta_of(zp)
    ip, _ = vparse.parse(IT)

    def sub(pages, order, filt):
        ls = []
        for k in order:
            if not filt(k):
                continue
            for L in pages[k]['lines']:
                if L['typ'] == 'P' and L['words']:
                    ls.append(L['words'])
        return ls

    rows = []
    for tag, pages, order, lang in [
            ('ZL3b_B', zp, sorted(zp), 'B'),
            ('ZL3b_A', zp, sorted(zp), 'A'),
            ('ZL3b_all', zp, sorted(zp), None),
            ('IT2a_B', ip, [k for k in sorted(zp) if k in ip], 'B'),
            ('IT2a_A', ip, [k for k in sorted(zp) if k in ip], 'A'),
            ('IT2a_all', ip, [k for k in sorted(zp) if k in ip], None)]:
        ls = sub(pages, order, lambda k: lang is None or meta.get(k, {}).get('lang') == lang)
        d = X.ending_decomp(ls)
        out[tag] = d
        rows.append(profile_rows(tag, d))
    write_csv('endings_by_transcription.csv', list(rows[0].keys()), [list(r.values()) for r in rows])

    # by Currier section (illustration type) and by hand, on Currier B
    for dim in ('section', 'hand'):
        rows = []
        groups = defaultdict(list)
        for k in sorted(zp):
            if meta.get(k, {}).get('lang') != 'B':
                continue
            groups[meta[k].get(dim)].append(k)
        for g in sorted([g for g in groups if g], key=lambda g: -len(groups[g])):
            ls = sub(zp, groups[g], lambda k: True)
            if len(ls) < 40:
                continue
            d = X.ending_decomp(ls)
            out['by_%s_%s' % (dim, g)] = d
            r = profile_rows('%s=%s' % (dim, g), d)
            rows.append(r)
        if rows:
            write_csv('endings_by_%s.csv' % dim, list(rows[0].keys()),
                      [list(r.values()) for r in rows])

    # per-page spread of the -am rate
    spread = {}
    for tag, pages, order in (('ZL3b', zp, sorted(zp)), ('IT2a', ip, sorted(zp))):
        per = []
        for k in order:
            if k not in pages or meta.get(k, {}).get('lang') != 'B':
                continue
            ls = [L['words'] for L in pages[k]['lines'] if L['typ'] == 'P' and L['words']]
            d = X.ending_decomp(ls)
            if d['per']['am']['total'] >= 10:
                per.append(d['per']['am']['rate'])
        per.sort()
        if per:
            spread[tag] = dict(n=len(per), min=per[0], p25=per[len(per) // 4],
                               median=per[len(per) // 2], p75=per[3 * len(per) // 4],
                               max=per[-1])
    out['per_page_am'] = spread

    # every 2-glyph ending, ranked
    out['bigram_rank'] = dict(
        ZL3b=X.bigram_rank(x.lines_real, 20),
        IT2a=X.bigram_rank(x.lines_it, 20))
    write_csv('bigram_rank_ZL3b.csv', ['ending', 'n', 'final', 'interior', 'rate'],
              [[r['ending'], r['n'], r['final'], r['interior'], r['rate']]
               for r in out['bigram_rank']['ZL3b']])
    write_csv('bigram_rank_IT2a.csv', ['ending', 'n', 'final', 'interior', 'rate'],
              [[r['ending'], r['n'], r['final'], r['interior'], r['rate']]
               for r in out['bigram_rank']['IT2a']])

    out['final_glyph'] = dict(ZL3b=X.final_glyph_profile(x.lines_real),
                              IT2a=X.final_glyph_profile(x.lines_it))
    out['positional'] = dict(ZL3b=X.positional_profile(x.lines_real),
                             IT2a=X.positional_profile(x.lines_it))
    out['stem'] = dict(ZL3b=X.stem_test(x.lines_real), IT2a=X.stem_test(x.lines_it))
    out['mi'] = dict(ZL3b=X.mi_decomp(x.lines_real, nshuffle=300),
                     IT2a=X.mi_decomp(x.lines_it, nshuffle=300))
    out['sandhi_split'] = dict(ZL3b=X.sandhi_decomp(x.lines_real),
                               IT2a=X.sandhi_decomp(x.lines_it))
    out['fill'] = dict(ZL3b=X.fill_slope(x.lines_real), IT2a=X.fill_slope(x.lines_it))

    # the three controls: comma, paragraph position, and the line break itself
    ctrl = {}
    for tag, path in (('ZL3b', ZL), ('IT2a', IT)):
        cl = comma_lines(path, meta)
        nb = nf = ni = 0
        before, fin, intc = Counter(), Counter(), Counter()
        for ws in cl:
            for i, w in enumerate(ws):
                if w == ',':
                    continue
                nxt = ws[i + 1] if i + 1 < len(ws) else None
                if nxt == ',':
                    nb += 1
                    for e in END:
                        if w.endswith(e):
                            before[e] += 1
                elif i == len(ws) - 1:
                    nf += 1
                    for e in END:
                        if w.endswith(e):
                            fin[e] += 1
                else:
                    ni += 1
                    for e in END:
                        if w.endswith(e):
                            intc[e] += 1
        if nb == 0:
            ctrl[tag + '_comma'] = dict(n_before=0, n_final=nf, n_interior=ni,
                                        note='this transcription carries no comma tokens')
        else:
            ctrl[tag + '_comma'] = dict(
                n_before=nb, n_final=nf, n_interior=ni,
                p_before={e: before[e] / nb for e in END},
                p_final={e: fin[e] / nf for e in END},
                p_interior={e: intc[e] / ni for e in END},
                ratio_before_over_interior={e: (before[e] / nb) / (intc[e] / ni)
                                            if intc[e] else None for e in END},
                ratio_final_over_interior={e: (fin[e] / nf) / (intc[e] / ni)
                                           if intc[e] else None for e in END})
        pl = para_lines(path)
        cat = defaultdict(lambda: [Counter(), 0])
        for rec in pl:
            key = 'para_final' if rec['end'] else ('para_start' if rec['start'] else 'mid')
            cat[key][1] += 1
            for e in END:
                if rec['words'][-1].endswith(e):
                    cat[key][0][e] += 1
        ctrl[tag + '_paragraph'] = {k: dict(n=v[1], p={e: v[0][e] / v[1] for e in END})
                                    for k, v in cat.items()}
    out['controls'] = ctrl
    # a note on word splitting across the line break
    cont = Counter()
    for k in zp:
        if meta.get(k, {}).get('lang') != 'B':
            continue
        for L in zp[k]['lines']:
            if L['typ'] == 'P' and L['words']:
                cont[L['cont']] += 1
    out['line_continuations_B'] = dict(cont)
    save('e01_law.json', out)
    return out


# ---------------------------------------------------------------------------
# e02: where the -am tokens come from, and what the last slot can do
# ---------------------------------------------------------------------------

GRID = [
    dict(name='base', proc='base', fam='arrangement'),
    dict(name='lf_free', proc='base', lf_free=True, fam='wave7 fix 1'),
    dict(name='no_lenmask', proc='base', no_lenmask=True, fam='wave7 fix 2'),
    dict(name='free_nomask', proc='base', lf_free=True, no_lenmask=True, fam='wave7 both'),
    dict(name='pool_len', proc='pool_len', fam='procedure'),
    dict(name='joint', proc='joint', fam='procedure'),
    dict(name='stock', proc='stock', fam='procedure'),
    dict(name='stockclass', proc='stockclass', fam='procedure'),
    dict(name='fix', proc='fix', fam='machinery repair'),
    dict(name='preplan', proc='preplan', fam='procedure'),
    dict(name='abbrev', proc='abbrev', fam='procedure'),
    dict(name='copy', proc='copy', fam='procedure'),
]


def build(x, spec, seed=1):
    if spec.get('proc') == 'copy':
        base = build(x, dict(proc='base'), seed)
        return X.recut(base, x.order, X.widths_of(x.real, x.order))
    g = X.ProcGen(x.B, seed=seed, sigma_letter=x.sigma,
                  proc=spec.get('proc', 'base'),
                  lf_cut=spec.get('lf_cut', 0.5),
                  rare_last=spec.get('rare_last', True),
                  lf_free=spec.get('lf_free', False),
                  no_lenmask=spec.get('no_lenmask', False),
                  carry=spec.get('carry', 0.0))
    return g.gen_corpus(x.layout)


def aggregate(runs):
    """Mean over seeds of every scalar, plus the seed sd of the headline laws."""
    def walk(vals):
        if isinstance(vals[0], dict):
            return {k: walk([v[k] for v in vals]) for k in vals[0]}
        if isinstance(vals[0], list):
            return vals[0]
        if all(isinstance(v, (int, float)) or v is None for v in vals):
            xs = [v for v in vals if v is not None]
            return statistics.mean(xs) if xs else None
        return vals[0]
    out = walk(runs)
    sd = {}
    for k in ('boundary_MI', 'line_fill', 'sandhi_lift4', 'cross_lift4',
              'gallows_start', 'H2', 'lag1_repeat_pct'):
        xs = [r['laws'][k] for r in runs if r['laws'].get(k) is not None]
        sd[k] = statistics.pstdev(xs) if len(xs) > 1 else 0.0
    for e in END:
        xs = [r['laws']['endings']['per'][e]['rate'] for r in runs
              if r['laws']['endings']['per'][e]['rate'] is not None]
        sd['lf_' + e] = statistics.pstdev(xs) if len(xs) > 1 else 0.0
    out['seed_sd'] = sd
    return out


def leak_profile(lines):
    """Where the tokens of each ending come from, by the type's total count."""
    cnt = Counter(w for ws in lines for w in ws)
    intc = Counter(w for ws in lines for w in ws[:-1])
    finc = Counter(w for ws in lines for w in ws[-1:])
    def band(w):
        c = cnt[w]
        return '1' if c == 1 else ('2-3' if c <= 3 else ('4-10' if c <= 10 else '11+'))
    out = {}
    for e in END:
        it = [w for w in intc if w.endswith(e)]
        ft = [w for w in finc if w.endswith(e)]
        out[e] = dict(
            interior_tokens=sum(intc[w] for w in it), interior_types=len(it),
            interior_from_hapax=sum(intc[w] for w in it if cnt[w] == 1),
            interior_bands=dict(Counter(band(w) for w in it)),
            final_tokens=sum(finc[w] for w in ft), final_types=len(ft),
            final_from_rare=sum(finc[w] for w in ft if cnt[w] <= 3),
            final_bands=dict(Counter(band(w) for w in ft)))
    return out


def length_conditional(lines):
    """P(ends -am | line-final, last-word length) and the line-final length
    distribution.  The machinery gets lengths 4 and 5 right and misses the
    others, which is where most of its missing -am tokens are."""
    fin, am = Counter(), Counter()
    for ws in lines:
        w = ws[-1]
        fin[len(w)] += 1
        if w.endswith('am'):
            am[len(w)] += 1
    return dict(length_dist=dict(sorted(fin.items())),
                p_am={L: (am[L] / fin[L]) for L in sorted(fin) if fin[L] >= 30})


def position_class(lines):
    """The type-level position class: for every type, the share of its uses that
    are line-final.  How large is the line-final sub-lexicon, and how much of the
    line-final position does it supply?"""
    cnt, fin = Counter(), Counter()
    for ws in lines:
        for i, w in enumerate(ws):
            cnt[w] += 1
            if i == len(ws) - 1:
                fin[w] += 1
    nlf = sum(fin.values())
    ntok = sum(cnt.values())
    out = dict(types=len(cnt), tokens=ntok, line_final=nlf)
    for cut in (0.5, 0.9, 1.0):
        ty = [w for w in cnt if fin.get(w, 0) / cnt[w] >= cut]
        out['cut_%.1f' % cut] = dict(
            types=len(ty), type_share=len(ty) / len(cnt),
            tokens=sum(cnt[w] for w in ty), token_share=sum(cnt[w] for w in ty) / ntok,
            final_tokens=sum(fin.get(w, 0) for w in ty),
            final_slot_share=sum(fin.get(w, 0) for w in ty) / nlf)
    only_lf = [w for w in cnt if fin.get(w, 0) == cnt[w]]
    out['only_line_final'] = dict(types=len(only_lf),
                                  tokens=sum(cnt[w] for w in only_lf),
                                  final_slots=sum(cnt[w] for w in only_lf) / nlf)
    for e in END:
        ty = [w for w in cnt if w.endswith(e)]
        out['ending_' + e] = dict(
            types=len(ty),
            types_lf_leaning=sum(1 for w in ty if fin.get(w, 0) / cnt[w] >= 0.5),
            final_tokens_from_rare=sum(fin.get(w, 0) for w in ty if cnt[w] <= 3),
            final_tokens=sum(fin.get(w, 0) for w in ty))
    return out


def exp_diag(x):
    print('e02 the diagnosis')
    out = {}
    out['real_ZL3b'] = dict(leak=leak_profile(x.lines_real),
                            length=length_conditional(x.lines_real),
                            klass=position_class(x.lines_real))
    out['real_IT2a'] = dict(leak=leak_profile(x.lines_it),
                            length=length_conditional(x.lines_it),
                            klass=position_class(x.lines_it))
    for name in ('base', 'joint', 'stock', 'stockclass', 'fix'):
        spec = next(g for g in GRID if g['name'] == name)
        pages = build(x, spec, 1)
        lines = S7.L6.lines_of(pages, x.order)
        out[name] = dict(leak=leak_profile(lines), length=length_conditional(lines),
                         klass=position_class(lines))
        e = out[name]['leak']
        print('  %-12s interior -am %4d (hapax %4d)  line-final -am %4d from %3d types'
              % (name, e['am']['interior_tokens'], e['am']['interior_from_hapax'],
                 e['am']['final_tokens'], e['am']['final_types']))
    print('  %-12s interior -am %4d (hapax %4d)  line-final -am %4d from %3d types'
          % ('real', out['real_ZL3b']['leak']['am']['interior_tokens'],
             out['real_ZL3b']['leak']['am']['interior_from_hapax'],
             out['real_ZL3b']['leak']['am']['final_tokens'],
             out['real_ZL3b']['leak']['am']['final_types']))
    save('e02_diag.json', out)
    return out


# ---------------------------------------------------------------------------
# e03: the grid, every model against every law
# ---------------------------------------------------------------------------

def exp_proc(x, half='A'):
    names = [g['name'] for g in GRID]
    sel = names[:len(names) // 2] if half == 'A' else names[len(names) // 2:]
    print('e03 the grid, half %s: %s' % (half, ', '.join(sel)))
    path = os.path.join(OUT, 'e03_grid.json')
    out = json.load(open(path)) if os.path.exists(path) else {}
    for spec in GRID:
        if spec['name'] not in sel:
            continue
        runs = []
        for sd in (1, 2, 3):
            runs.append(score(x, build(x, spec, sd),
                              name=spec['name'] if sd == 1 else ''))
        agg = aggregate(runs)
        agg['family'] = spec['fam']
        out[spec['name']] = agg
    save('e03_grid.json', out)
    rows = []
    for name, r in out.items():
        if 'laws' not in r:
            continue
        row = profile_rows(name, r['laws']['endings'])
        row['family'] = r.get('family', '')
        row['types'] = r['full']['types']
        row['sep'] = r['n_separated']
        row['rep3'] = r['rep']['rep3']
        row['MI'] = r['laws']['boundary_MI']
        row['fill'] = r['laws']['line_fill']
        row['slope'] = r['laws']['fill']['slope']
        row['within'] = r['laws']['sandhi_lift4']
        row['cross'] = r['laws']['cross_lift4']
        row['cross_gap'] = r['laws']['cross_gap']
        row['gallows'] = r['laws']['gallows_start']
        row['lag1'] = r['laws']['lag1_repeat_pct']
        row['H2'] = r['laws']['H2']
        row['mi_fin_excess'] = r['laws']['mi']['final']['excess']
        row['mi_int_excess'] = r['laws']['mi']['interior']['excess']
        rows.append(row)
    if rows:
        hdr = list(rows[0].keys())
        write_csv('grid.csv', hdr, [[r.get(h) for h in hdr] for r in rows])
    return out


# ---------------------------------------------------------------------------
# e04: nulls
# ---------------------------------------------------------------------------

def exp_nulls(x):
    print('e04 nulls')
    out = {}
    real = x.real
    variants = {
        'real': real,
        'shuffle_global': S7.shuffle_global(real, x.order, seed=11),
        'shuffle_within_lines': S7.shuffle_within_lines(real, x.order, seed=11),
        'unigram_draw': S7.unigram_draw(real, x.order, seed=11),
    }
    # random line breaks: keep the words in order, cut at random widths drawn
    # from the corpus's own width distribution
    wbp = X.widths_of(real, x.order)
    rng = random.Random(23)
    out_rand = {}
    for p in x.order:
        toks = [w for L in real[p] for w in L]
        widths = wbp[p] or [60]
        rows, i = [], 0
        while i < len(toks):
            wdt = rng.choice(widths)
            row, used = [], 0
            while i < len(toks) and used + len(toks[i]) <= wdt:
                row.append(toks[i])
                used += len(toks[i]) + 1
                i += 1
            if not row:
                row = [toks[i]]
                i += 1
            rows.append(row)
        out_rand[p] = rows
    variants['random_breaks'] = out_rand
    for k, pages in variants.items():
        lines = S7.L6.lines_of(pages, x.order)
        out[k] = dict(endings=X.ending_decomp(lines),
                      mi=X.mi_decomp(lines, nshuffle=100),
                      fill=X.fill_slope(lines))
        e = out[k]['endings']['per']
        print('  %-22s am %.3f  om %.3f  ry %.3f  m-rate %.3f'
              % (k, e['am']['rate'] or 0, e['om']['rate'] or 0, e['ry']['rate'] or 0,
                 X.final_glyph_profile(lines).get('m', {}).get('rate', 0)))
    save('e04_nulls.json', out)
    return out


# ---------------------------------------------------------------------------

def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    t0 = time.time()
    x = setup(recompute=(which == 'cache'))
    if which == 'cache':
        print('  setup %.1fs' % (time.time() - t0))
        return
    jobs = dict(law=exp_law, diag=exp_diag, proc=exp_proc, nulls=exp_nulls)
    if which == 'all':
        exp_law(x)
        exp_diag(x)
        exp_proc(x, 'A')
        exp_proc(x, 'B')
        exp_nulls(x)
    else:
        jobs[which](x, *sys.argv[2:])
    print('  done %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
