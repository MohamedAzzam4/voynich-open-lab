#!/usr/bin/env python3
"""Wave 10 lane A: the line break was chosen.  What chose it?

Experiments, each writing a JSON file and a CSV table next to the report.

  desc     the corpus, the widths, the separators, the paragraph tags, the
           position gradients, the within-line paired tests           (e01)
  hazard   is the break placed by a position budget, by form, or by both?
           nested logistic models with a page-held-out log-loss        (e02)
  models   the candidate procedures as generators, scored on the five
           measurements the brief names                              (e03)
  mi       does the last word predict the first, once the forms are held
           fixed?  form-only generators, conditional MI               (e04)
  assoc    is the break at the text's own phrase joint?  comma proxy,
           collocation test                                          (e05)
  width    physical page, counted words, or neither?  the width
           statistics against 23 real corpora                        (e06)
  reduce   is the -m law derived from the gallows law?  look-ahead vs
           look-behind                                               (e07)
  it       the same measurements on IT2a                            (e08)

Usage: python3 w10run.py desc
       python3 w10run.py real 0 8      (the real-corpus width block, in slices)
       python3 w10run.py merge_real
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

import w10lib as L

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, '..', 'data'))
TAB = os.path.abspath(os.path.join(HERE, '..', 'tables'))
os.makedirs(OUT, exist_ok=True)
os.makedirs(TAB, exist_ok=True)


def jnum(x):
    if isinstance(x, float):
        if math.isnan(x) or math.isinf(x):
            return None
        return round(x, 6)
    if isinstance(x, dict):
        return {k: jnum(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jnum(v) for v in x]
    if isinstance(x, np.floating):
        return round(float(x), 6)
    if isinstance(x, np.integer):
        return int(x)
    return x


def save(name, obj):
    with open(os.path.join(OUT, name + '.json'), 'w', encoding='utf-8') as f:
        json.dump(jnum(obj), f, indent=1, ensure_ascii=False)
    print('wrote', name + '.json')


def csv(name, header, rows):
    with open(os.path.join(TAB, name + '.csv'), 'w', encoding='utf-8') as f:
        f.write(','.join(header) + '\n')
        for r in rows:
            f.write(','.join('' if v is None else str(v) for v in r) + '\n')
    print('wrote', name + '.csv')


# ---------------------------------------------------------------------------
# e01  the corpus, the widths, the separators, the gradients
# ---------------------------------------------------------------------------

def exp_desc():
    out = {}
    for which in ('ZL', 'IT'):
        c = L.corpus(which)
        lines = c['lines']
        toks, chars, glyphs = L.widths(lines)
        cs = L.class_stat(lines)
        sep = Counter(r['sep'] for r in L.boundaries(c) if r['brk'] == 0)
        out[which] = dict(
            pages=len(c['pages']), lines=len(lines), tokens=cs['tokens'],
            types=cs['types'], baseline=cs['baseline'], cls=cs['cls'],
            coverage=cs['coverage'], never_interior=cs['never_interior'],
            tok_mean=statistics.mean(toks), tok_sd=statistics.pstdev(toks),
            tok_cv=statistics.pstdev(toks) / statistics.mean(toks),
            tok_hist=dict(sorted(Counter(toks).items())),
            char_mean=statistics.mean(chars), char_sd=statistics.pstdev(chars),
            char_cv=statistics.pstdev(chars) / statistics.mean(chars),
            char_q={q: sorted(chars)[min(len(chars) - 1, int(q * len(chars)))]
                    for q in (0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99)},
            char_max=max(chars), glyph_mean=statistics.mean(glyphs),
            sep=dict(sep), sep_share={k: v / sum(sep.values()) for k, v in sep.items()},
            endp=sum(c['endp_of']), startp=sum(c['startp_of']),
            code=dict(Counter(c['code_of'])),
        )

    c = L.corpus('ZL')
    lines = c['lines']

    # ---- position gradients
    endpos = defaultdict(lambda: [0, 0, 0, []])
    startpos = defaultdict(lambda: [0, 0, 0, []])
    for Ln in lines:
        n = len(Ln)
        for i, w in enumerate(Ln):
            pe, ps = n - i, i + 1
            if pe <= 6:
                d = endpos[pe]
                d[0] += 1
                d[1] += w.endswith('m')
                d[2] += w.endswith('y')
                d[3].append(len(w))
            if ps <= 6:
                d = startpos[ps]
                d[0] += 1
                d[1] += L.onset(w) == 'G'
                d[2] += L.onset(w) == 'C'
                d[3].append(len(w))
    out['grad_end'] = {k: dict(n=v[0], p_m=v[1] / v[0], p_y=v[2] / v[0],
                               mean_len=statistics.mean(v[3]))
                       for k, v in sorted(endpos.items(), reverse=True)}
    out['grad_start'] = {k: dict(n=v[0], p_gallows=v[1] / v[0], p_ch=v[2] / v[0],
                                 mean_len=statistics.mean(v[3]))
                         for k, v in sorted(startpos.items())}

    # ---- within-line paired tests: the last word against its predecessors
    pairs = defaultdict(lambda: dict(n=0, m=0, y=0, gallows=0, ch=0, lens=[]))
    for Ln in lines:
        n = len(Ln)
        last = Ln[-1]
        for back in range(1, min(5, n - 1) + 1):
            w = Ln[n - 1 - back]
            d = pairs[back]
            d['n'] += 1
            d['m'] += last.endswith('m')
            d['y'] += last.endswith('y')
            d['gallows'] += L.onset(last) == 'G'
            d['ch'] += L.onset(last) == 'C'
            d['lens'].append(len(last))
            d.setdefault('pm', 0)
            d['pm'] += w.endswith('m')
            d.setdefault('pgal', 0)
            d['pgal'] += L.onset(w) == 'G'
            d.setdefault('plen', [])
            d['plen'].append(len(w))
    out['paired_last'] = {k: dict(n=v['n'],
                                  last_m=v['m'] / v['n'],
                                  prev_m=v['pm'] / v['n'],
                                  last_y=v['y'] / v['n'],
                                  last_gallows=v['gallows'] / v['n'],
                                  prev_gallows=v['pgal'] / v['n'],
                                  last_len=statistics.mean(v['lens']),
                                  prev_len=statistics.mean(v['plen']))
                          for k, v in sorted(pairs.items())}

    # first word against the second, third
    fp = defaultdict(lambda: dict(n=0, gal=0, ch=0, pgal=0, pch=0))
    for Ln in lines:
        if len(Ln) < 2:
            continue
        for fwd in range(1, min(4, len(Ln) - 1) + 1):
            w = Ln[fwd]
            d = fp[fwd]
            d['n'] += 1
            d['gal'] += L.onset(Ln[0]) == 'G'
            d['ch'] += L.onset(Ln[0]) == 'C'
            d['pgal'] += L.onset(w) == 'G'
            d['pch'] += L.onset(w) == 'C'
    out['paired_first'] = {k: dict(n=v['n'], first_gallows=v['gal'] / v['n'],
                                   later_gallows=v['pgal'] / v['n'],
                                   first_ch=v['ch'] / v['n'],
                                   later_ch=v['pch'] / v['n'])
                           for k, v in sorted(fp.items())}

    # ---- separator-conditional word distributions (the comma proxy)
    after = defaultdict(Counter)
    ta = Counter()
    before = defaultdict(Counter)
    tb = Counter()
    for li, Ln in enumerate(lines):
        for i in range(len(Ln) - 1):
            s = c['marks'][li][i]
            after[s][Ln[i + 1]] += 1
            ta[s] += 1
            before[s][Ln[i]] += 1
            tb[s] += 1
    first = Counter(Ln[0] for Ln in lines)
    last = Counter(Ln[-1] for Ln in lines)
    prof = {}
    for tag, cnt, tot in (('after_space', after['space'], ta['space']),
                          ('after_comma', after['comma'], ta['comma']),
                          ('after_gap', after['gap'], ta['gap']),
                          ('before_space', before['space'], tb['space']),
                          ('before_comma', before['comma'], tb['comma']),
                          ('line_initial', first, sum(first.values())),
                          ('line_final', last, sum(last.values()))):
        prof[tag] = dict(n=tot,
                         gallows=sum(v for w, v in cnt.items() if L.onset(w) == 'G') / tot,
                         ch=sum(v for w, v in cnt.items() if L.onset(w) == 'C') / tot,
                         qo=sum(v for w, v in cnt.items() if w.startswith('qo')) / tot,
                         m=sum(v for w, v in cnt.items() if w.endswith('m')) / tot,
                         y=sum(v for w, v in cnt.items() if w.endswith('y')) / tot,
                         mean_len=sum(len(w) * v for w, v in cnt.items()) / tot)
    out['sep_profiles'] = prof

    vocab = set(after['space']) | set(after['comma']) | set(first)
    def ll(obs, dist, tot):
        k = len(vocab)
        s = 0.0
        for w, v in obs.items():
            p = (dist.get(w, 0) + 0.5) / (tot + 0.5 * k)
            s += v * math.log(p)
        return s / sum(obs.values())
    out['comma_proxy'] = dict(
        first_under_comma=ll(first, after['comma'], ta['comma']),
        first_under_space=ll(first, after['space'], ta['space']),
        last_under_comma=ll(last, before['comma'], tb['comma']),
        last_under_space=ll(last, before['space'], tb['space']),
    )

    # ---- the censoring of the separator at the line end
    out['censoring'] = dict(
        interior_comma=ta['comma'], interior_space=ta['space'],
        interior_gap=ta['gap'],
        line_end_with_comma=0, line_end_with_separator_known=0,
        note=('IVTFF writes a separator only between two words on the same '
              'line, so a comma that fell at a line end is invisible in both '
              'transcriptions. IT2a records no commas at all: its 5,215 '
              'commas are the locus-header commas, one per line.'))
    save('e01_desc', out)

    rows = []
    for k, v in sorted(out['grad_end'].items(), reverse=True):
        rows.append(('end', k, v['n'], round(v['p_m'], 4), round(v['p_y'], 4),
                     round(v['mean_len'], 3)))
    for k, v in sorted(out['grad_start'].items()):
        rows.append(('start', k, v['n'], round(v['p_gallows'], 4),
                     round(v['p_ch'], 4), round(v['mean_len'], 3)))
    csv('position_gradients', ['side', 'position', 'n', 'p_m', 'p_y_or_ch',
                               'mean_len'], rows)


# ---------------------------------------------------------------------------
# e02  the hazard: position, form, or both
# ---------------------------------------------------------------------------

FINALS = ['y', 'm', 'n', 'l', 'r', 's', 'd']      # + an 'other' slot
ONSETS = ['G', 'Q', 'C', 'S', 'o', 'a', 'd', 'x']
FKEYS = ['fin_' + s for s in FINALS] + ['fin_other'] + \
        ['ons_' + s for s in ONSETS] + ['len_a', 'len_b']


def form_features(a, b):
    """The form of the two words at the boundary: final glyph of the left word
    (eight slots, last one 'other'), onset class of the right word, and both
    glyph lengths centred on 5."""
    f = [0.0] * (len(FINALS) + 1 + len(ONSETS) + 2)
    lg = L.lastg(a)
    f[FINALS.index(lg) if lg in FINALS else len(FINALS)] = 1.0
    f[len(FINALS) + 1 + ONSETS.index(L.onset(b))] = 1.0
    f[-2] = L.glen(a) - 5.0
    f[-1] = L.glen(b) - 5.0
    return f


KMAX = 14


def pos_features(k):
    """One-hot on the position in the line, with 14 standing for 14 or more."""
    f = [0.0] * KMAX
    f[min(int(k), KMAX) - 1] = 1.0
    return f


def rows_matrix(rows):
    X = np.array([form_features(r['a'], r['b']) for r in rows])
    y = np.array([r['brk'] for r in rows], dtype=float)
    k = np.array([r['k'] for r in rows])
    return X, y, k


def design(rows, pos=True, form=True, inter=False, extra=None):
    """Design matrix: position one-hots, then form features, then (optionally)
    the form features interacted with a late position, then any extra columns.
    Fitted jointly, the score equation for each position dummy sets
    sum(p) = sum(y) at that position, so the fitted model reproduces the
    observed marginal hazard and a corpus generated from it reproduces the
    width distribution."""
    cols = []
    if pos:
        cols.append(np.array([pos_features(r['k']) for r in rows]))
    if form:
        cols.append(np.array([form_features(r['a'], r['b']) for r in rows]))
    if inter:
        cols.append(np.array([form_features(r['a'], r['b']) if r['k'] >= 8
                              else [0.0] * len(FKEYS) for r in rows]))
    if extra is not None:
        cols.append(extra)
    return np.hstack(cols)


def char_bins(rows, c):
    out = []
    for r in rows:
        Ln = c['lines'][r['li']]
        out.append(min(13, sum(len(w) for w in Ln[:r['k']]) // 5))
    return np.array(out)


def onehot(vals, k):
    M = np.zeros((len(vals), k))
    for i, v in enumerate(vals):
        M[i, min(int(v), k - 1)] = 1.0
    return M


def hz_of(beta, pos, form, inter=False, pc=None):
    """A break hazard for generation, mirroring `design`."""
    def f(kk, a, b):
        x = []
        if pos:
            x += pos_features(kk)
        if form:
            x += form_features(a, b)
        if inter:
            x += form_features(a, b) if kk >= 8 else [0.0] * len(FKEYS)
        if pc is not None:
            x.append(math.log1p(pc.get((a, b), 0)))
        return 1.0 / (1.0 + math.exp(-float(np.dot(beta, x))))
    return f


def exp_hazard():
    c = L.corpus('ZL')
    rows = L.boundaries(c)
    Xf, y, k = rows_matrix(rows)
    Xp = np.array([pos_features(r['k']) for r in rows])
    Xc = onehot(char_bins(rows, c), 14)
    pages = sorted(set(r['page'] for r in rows))
    half = set(pages[::2])
    tr = np.array([r['page'] in half for r in rows])
    te = ~tr

    def ev(X, ridge=1.0):
        """Page-held-out log-loss, averaged over both directions of the split."""
        ll = []
        for a, b in ((tr, te), (te, tr)):
            beta = L.fit_logit(X[a], y[a], np.zeros(int(a.sum())), l2=ridge)
            ll.append(L.logloss(y[b], L._sigmoid(X[b] @ beta)))
        return statistics.mean(ll), ll

    res = {}
    models = [
        ('constant', np.ones((len(rows), 1))),
        ('position_tokens', Xp),
        ('position_chars', Xc),
        ('form_only', Xf),
        ('position_tokens_plus_form', np.hstack([Xp, Xf])),
        ('position_chars_plus_form', np.hstack([Xc, Xf])),
        ('position_tokens_plus_form_plus_chars', np.hstack([Xp, Xf, Xc])),
    ]
    for name, X in models:
        ll, both = ev(X)
        res[name] = dict(logloss=ll, logloss_split=both)
        beta = L.fit_logit(X, y, np.zeros(len(y)), l2=1.0)
        if name == 'position_tokens_plus_form':
            res[name]['beta'] = dict(zip(['pos_%d' % (i + 1) for i in range(KMAX)]
                                         + FKEYS, [round(float(x), 4) for x in beta]))
        if name == 'form_only':
            res[name]['beta'] = dict(zip(FKEYS, [round(float(x), 4) for x in beta]))
        if name == 'position_tokens_plus_form_plus_chars':
            res[name]['char_coef'] = float(beta[-1])
    # correlation between tokens-so-far and characters-so-far
    toksofar = np.array([r['k'] for r in rows], dtype=float)
    charsofar = np.array([sum(len(w) for w in c['lines'][r['li']][:r['k']])
                          for r in rows], dtype=float)
    res['corr_tokens_chars'] = float(np.corrcoef(toksofar, charsofar)[0, 1])

    # ---- the empirical 2-D table: break rate by position and form
    buckets = [(1, 5), (6, 7), (8, 9), (10, 11), (12, 19)]
    tab = []
    for lo, hi in buckets:
        for cond, name in ((lambda r: L.onset(r['b']) == 'G', 'next_gallows'),
                           (lambda r: L.onset(r['b']) == 'C', 'next_ch'),
                           (lambda r: r['a'].endswith('m'), 'prev_m'),
                           (lambda r: r['a'].endswith('y'), 'prev_y'),
                           (lambda r: True, 'all')):
            sel = [r for r in rows if lo <= r['k'] <= hi and cond(r)]
            if sel:
                tab.append(dict(bucket='%d-%d' % (lo, hi), cond=name,
                                n=len(sel),
                                rate=sum(r['brk'] for r in sel) / len(sel)))
    res['table'] = tab
    save('e02_hazard', res)
    csv('hazard_table', ['bucket', 'condition', 'n', 'break_rate'],
        [(t['bucket'], t['cond'], t['n'], round(t['rate'], 4)) for t in tab])


# ---------------------------------------------------------------------------
# e03  the procedures as generators
# ---------------------------------------------------------------------------

def pair_counter(rows):
    return Counter((r['a'], r['b']) for r in rows)


def fit_hazard_model(c):
    """Every hazard model, fitted jointly on the whole corpus."""
    rows = L.boundaries(c)
    Xf, y, k = rows_matrix(rows)
    Xp = np.array([pos_features(r['k']) for r in rows])
    pc = pair_counter(rows)
    E = np.array([math.log1p(pc[(r['a'], r['b'])]) for r in rows]).reshape(-1, 1)
    z = np.zeros(len(y))
    models = dict(
        pos=L.fit_logit(Xp, y, z, l2=1.0),
        form=L.fit_logit(Xf, y, z, l2=1.0),
        joint=L.fit_logit(np.hstack([Xp, Xf]), y, z, l2=1.0),
        joint_inter=L.fit_logit(design(rows, inter=True), y, z, l2=1.0),
        joint_pair=L.fit_logit(design(rows, extra=E), y, z, l2=1.0),
        joint_inter_pair=L.fit_logit(design(rows, inter=True, extra=E), y, z, l2=1.0),
    )
    return rows, models, pc


def gen_all(c, rows, models, pc, seed=3):
    """Every candidate procedure, run page by page on the real token stream."""
    pages = c['pages']
    by_page = defaultdict(list)
    marks_by_page = defaultdict(list)
    for li, p in enumerate(c['page_of']):
        by_page[p].extend(c['lines'][li])
        marks_by_page[p].extend(c['marks'][li])
    cap = int(round(statistics.mean([sum(len(w) for w in Ln) for Ln in c['lines']])))
    kmean = int(round(statistics.mean([len(Ln) for Ln in c['lines']])))
    paircount = Counter()
    for Ln in c['lines']:
        for i in range(len(Ln) - 1):
            paircount[(Ln[i], Ln[i + 1])] += 1
    for li in range(len(c['lines']) - 1):
        if c['page_of'][li] == c['page_of'][li + 1]:
            paircount[(c['lines'][li][-1], c['lines'][li + 1][0])] += 1

    out = {}

    def run(name, fn, reps=1):
        acc = []
        for rep in range(reps):
            rng = random.Random(seed + rep)
            lines = []
            for p in pages:
                lines.extend(fn(by_page[p], marks_by_page[p], rng))
            acc.append(L.score([Ln for Ln in lines if Ln]))
        if reps == 1:
            out[name] = acc[0]
        else:
            out[name] = {kk: statistics.mean([a[kk] for a in acc if a.get(kk) is not None])
                         for kk in acc[0] if acc[0].get(kk) is not None}

    run('fill_chars_%d' % cap, lambda t, m, rng: L.gen_fill(t, cap))
    run('count_%d' % kmean, lambda t, m, rng: L.gen_count(t, kmean))
    run('clause_%d' % cap, lambda t, m, rng: L.gen_clause(t, m, cap, 3))
    run('form_first_m', lambda t, m, rng: L.gen_form_threshold(
        t, 4, lambda a, b: a.endswith('m')))
    run('weak_joint', lambda t, m, rng: L.gen_weak_joint(t, 7, 12, paircount))
    run('window_m_5_12_9', lambda t, m, rng: L.gen_mwindow(t, 5, 12, 9))
    run('hazard_position', lambda t, m, rng: L.gen_hazard(
        t, hz_of(models['pos'], True, False), rng))
    run('hazard_form', lambda t, m, rng: L.gen_hazard(
        t, hz_of(models['form'], False, True), rng))
    run('hazard_joint', lambda t, m, rng: L.gen_hazard(
        t, hz_of(models['joint'], True, True), rng), reps=6)
    run('hazard_joint_inter', lambda t, m, rng: L.gen_hazard(
        t, hz_of(models['joint_inter'], True, True, inter=True), rng), reps=6)
    run('hazard_joint_pair', lambda t, m, rng: L.gen_hazard(
        t, hz_of(models['joint_pair'], True, True, pc=pc), rng), reps=6)
    return out, cap, kmean


def exp_models():
    c = L.corpus('ZL')
    rows, models, pc = fit_hazard_model(c)
    res, cap, kmean = gen_all(c, rows, models, pc)
    res['REAL'] = L.score(c['lines'])
    meta = dict(cap_chars=cap, count_k=kmean,
                beta_position=[round(float(x), 4) for x in models['pos']],
                beta_form=dict(zip(FKEYS, [round(float(x), 4) for x in models['form']])),
                beta_joint=dict(zip(['pos_%d' % (i + 1) for i in range(KMAX)] + FKEYS,
                                    [round(float(x), 4) for x in models['joint']])),
                beta_joint_inter=dict(zip(
                    ['pos_%d' % (i + 1) for i in range(KMAX)] + FKEYS +
                    ['late_' + f for f in FKEYS],
                    [round(float(x), 4) for x in models['joint_inter']])),
                beta_joint_pair=dict(zip(
                    ['pos_%d' % (i + 1) for i in range(KMAX)] + FKEYS + ['paircount'],
                    [round(float(x), 4) for x in models['joint_pair']])))
    save('e03_models', dict(meta=meta, scores=res))

    keys = ['lines', 'tokens', 'baseline', 'tok_mean', 'tok_sd', 'char_mean',
            'char_sd', 'char_cv', 'lf_m', 'lf_y', 'lf_gallows', 'lf_ch',
            'li_gallows', 'li_ch', 'end_am', 'end_ry', 'end_om', 'end_ly',
            'end_an', 'end_ls', 'cls', 'coverage', 'len_pos_ratio',
            'mi_in_raw', 'mi_cross_raw', 'lift_in', 'lift_cross']
    order = ['REAL', 'fill_chars_%d' % cap, 'count_%d' % kmean,
             'clause_%d' % cap, 'form_first_m', 'weak_joint', 'window_m_5_12_9',
             'hazard_position', 'hazard_form', 'hazard_joint',
             'hazard_joint_inter', 'hazard_joint_pair']
    rowsout = []
    for name in order:
        s = res[name]
        rowsout.append([name] + ['' if s.get(k) is None else
                                 (round(s[k], 4) if isinstance(s[k], float) else s[k])
                                 for k in keys])
    csv('model_scores', ['procedure'] + keys, rowsout)


# ---------------------------------------------------------------------------
# e04  does the last word predict the first?
# ---------------------------------------------------------------------------

def exp_mi():
    c = L.corpus('ZL')
    out = {}
    inp = [(a, b) for a, b, s in L.interior_pairs(c)]
    xp = L.cross_pairs(c)
    out['interior'] = L.mi_adj(inp, L.lastg, L.firstg, reps=400)
    out['cross'] = L.mi_adj(xp, L.lastg, L.firstg, reps=400)
    for tag, pairs in (('interior', inp), ('cross', xp)):
        base = sum(1 for a, b in pairs if b.startswith('qo')) / len(pairs)
        num = sum(1 for a, b in pairs if a.endswith('y') and b.startswith('qo'))
        den = sum(1 for a, b in pairs if a.endswith('y'))
        out[tag]['lift_y_qo'] = (num / den) / base
        out[tag]['p_qo'] = base
        out[tag]['p_qo_given_y'] = num / den

    # ---- form-only generators: the same token stream, breaks from the hazard
    rows, models, pc = fit_hazard_model(c)
    pages = c['pages']
    by_page = defaultdict(list)
    for li, p in enumerate(c['page_of']):
        by_page[p].extend(c['lines'][li])
    gen = {}
    specs = [('position_only', True, False, False, None, models['pos']),
             ('form_only', False, True, False, None, models['form']),
             ('joint', True, True, False, None, models['joint']),
             ('joint_inter', True, True, True, None, models['joint_inter']),
             ('joint_pair', True, True, False, pc, models['joint_pair'])]
    for name, pos, form, inter, pcc, beta in specs:
        acc = []
        for seed in range(16):
            rng = random.Random(1000 + seed)
            lines = []
            f = hz_of(beta, pos, form, inter=inter, pc=pcc)
            for p in pages:
                lines.extend(L.gen_hazard(by_page[p], f, rng))
            lines = [Ln for Ln in lines if Ln]
            xp2 = [(Ln[-1], lines[i + 1][0]) for i, Ln in enumerate(lines[:-1])]
            ip2 = [(Ln[i], Ln[i + 1]) for Ln in lines for i in range(len(Ln) - 1)]
            r = L.mi_adj(xp2, L.lastg, L.firstg, reps=40)
            ri = L.mi_adj(ip2, L.lastg, L.firstg, reps=40)
            base = sum(1 for a, b in xp2 if b.startswith('qo')) / len(xp2)
            num = sum(1 for a, b in xp2 if a.endswith('y') and b.startswith('qo'))
            den = sum(1 for a, b in xp2 if a.endswith('y'))
            acc.append(dict(mi_cross=r['mi'], mi_cross_adj=r['adj'],
                            mi_in=ri['mi'], lift_cross=(num / den) / base,
                            lines=len(lines),
                            tok_sd=statistics.pstdev([len(Ln) for Ln in lines]),
                            lf_m=sum(1 for Ln in lines if Ln[-1].endswith('m')) / len(lines),
                            li_gallows=sum(1 for Ln in lines if L.onset(Ln[0]) == 'G') / len(lines)))
        gen[name] = {k: statistics.mean([x[k] for x in acc]) for k in acc[0]}
        gen[name]['sd'] = {k: statistics.pstdev([x[k] for x in acc]) for k in acc[0]}
    out['generators'] = gen

    # ---- conditional MI given the exact final glyph and the exact first glyph
    def strat(a, b):
        return (L.lastg(a), L.firstg(b))
    out['cmi_exact'] = dict(
        interior=L.cmi(inp, strat, lambda a: a, lambda b: b, reps=60),
        cross=L.cmi(xp, strat, lambda a: a, lambda b: b, reps=60))

    # ---- form-conditioned: the next word's onset after a given final glyph
    by_final = {}
    for g in ['y', 'm', 'n', 'l', 'r', 's', 'd']:
        pi = [(a, b) for a, b in inp if L.lastg(a) == g]
        px = [(a, b) for a, b in xp if L.lastg(a) == g]
        if len(pi) > 200 and len(px) > 100:
            by_final[g] = dict(
                n_in=len(pi), n_cross=len(px),
                mi_in=L.mi_adj(pi, L.firstg, L.firstg, reps=60)['adj'],
                mi_cross=L.mi_adj(px, L.firstg, L.firstg, reps=60)['adj'],
                p_qo_in=sum(1 for a, b in pi if b.startswith('qo')) / len(pi),
                p_qo_cross=sum(1 for a, b in px if b.startswith('qo')) / len(px))
    out['by_final'] = by_final
    save('e04_mi', out)

    rowsout = []
    for k in ['interior', 'cross']:
        r = out[k]
        rowsout.append([k, r['n'], round(r['mi'], 4), round(r['null'], 4),
                        round(r['adj'], 4), round(r['z'], 1),
                        round(r['lift_y_qo'], 3)])
    for name, g in gen.items():
        rowsout.append([name, '', round(g['mi_cross'], 4), '',
                        round(g['mi_cross_adj'], 4), '', round(g['lift_cross'], 3)])
    csv('boundary_mi', ['set', 'pairs', 'mi_raw', 'null', 'mi_adj', 'z',
                        'lift_y_to_qo'], rowsout)


# ---------------------------------------------------------------------------
# e05  is the break at the text's own joint?
# ---------------------------------------------------------------------------

def exp_assoc():
    """Is the break at the text's own phrase joint, beyond the forms?

    The lexical measure is the pair's count over every adjacent pair in the
    stream, including the pairs that straddle a break, so the measure is not
    mechanically lowered by the breaks it is used to predict."""
    c = L.corpus('ZL')
    rows = L.boundaries(c)
    paircount = Counter((r['a'], r['b']) for r in rows)
    Xf, y, k = rows_matrix(rows)
    Xp = np.array([pos_features(r['k']) for r in rows])
    X = np.hstack([Xp, Xf])
    cnt = np.array([math.log1p(paircount[(r['a'], r['b'])]) for r in rows]).reshape(-1, 1)
    pages = sorted(set(r['page'] for r in rows))
    half = set(pages[::2])
    tr = np.array([r['page'] in half for r in rows])
    te = ~tr
    out = {}
    for name, E in (('joint_form', None), ('joint_form_plus_paircount', cnt)):
        ll = []
        for a_, b_ in ((tr, te), (te, tr)):
            Xa = X[a_] if E is None else np.hstack([X[a_], E[a_]])
            Xb = X[b_] if E is None else np.hstack([X[b_], E[b_]])
            beta = L.fit_logit(Xa, y[a_], np.zeros(int(a_.sum())), l2=1.0)
            ll.append(L.logloss(y[b_], L._sigmoid(Xb @ beta)))
        beta = L.fit_logit(X if E is None else np.hstack([X, E]), y,
                           np.zeros(len(y)), l2=1.0)
        out[name] = dict(logloss=statistics.mean(ll), logloss_split=ll)
        if E is not None:
            out[name]['pair_coef'] = float(beta[-1])

    # descriptive: break rate by pair frequency, and the mean log count
    band = []
    for lo, hi in ((1, 1), (2, 2), (3, 5), (6, 20), (21, 10 ** 9)):
        sel = [r for r in rows if lo <= paircount[(r['a'], r['b'])] <= hi]
        band.append(dict(band='%d-%s' % (lo, 'inf' if hi > 10 ** 8 else hi),
                         n=len(sel),
                         rate=sum(r['brk'] for r in sel) / max(1, len(sel))))
    out['by_pair_frequency'] = band
    out['pair_count_mean'] = dict(
        at_break=statistics.mean([math.log1p(paircount[(r['a'], r['b'])])
                                  for r in rows if r['brk']]),
        interior=statistics.mean([math.log1p(paircount[(r['a'], r['b'])])
                                  for r in rows if not r['brk']]))
    # the same within the largest form strata, so the effect is not the forms
    strata = defaultdict(list)
    for r in rows:
        strata[(L.lastg(r['a']), L.onset(r['b']))].append(r)
    within = []
    for key, rs in sorted(strata.items(), key=lambda kv: -len(kv[1])):
        if len(rs) < 150:
            continue
        br = [r for r in rs if r['brk']]
        it = [r for r in rs if not r['brk']]
        within.append(dict(stratum='%s->%s' % key, n=len(rs), n_break=len(br),
                           log_count_break=statistics.mean(
                               [math.log1p(paircount[(r['a'], r['b'])]) for r in br]) if br else None,
                           log_count_interior=statistics.mean(
                               [math.log1p(paircount[(r['a'], r['b'])]) for r in it]) if it else None))
    out['within_form'] = within

    # ---- is the collocation avoidance specific to the sandhi class?
    freq = L.type_tables(c['lines'])[0]
    split = {}
    for grp, pred in (('b_starts_qo', lambda r: r['b'].startswith('qo')),
                      ('b_does_not', lambda r: not r['b'].startswith('qo'))):
        rowsg = []
        for lo, hi in ((1, 1), (2, 2), (3, 5), (6, 20), (21, 10 ** 9)):
            sel = [r for r in rows if freq[r['a']] >= 21 and pred(r)
                   and lo <= paircount[(r['a'], r['b'])] <= hi]
            if len(sel) > 50:
                rowsg.append(dict(band='%d-%s' % (lo, 'inf' if hi > 10 ** 8 else hi),
                                  n=len(sel),
                                  rate=sum(r['brk'] for r in sel) / len(sel)))
        split[grp] = rowsg
    out['collocation_by_sandhi_class'] = split

    # ---- how predictable is the successor of a word, by its final glyph?
    succ = defaultdict(Counter)
    tot = Counter()
    for r in rows:
        succ[L.lastg(r['a'])][r['b']] += 1
        tot[L.lastg(r['a'])] += 1
    allsucc = Counter()
    for g in succ:
        for w, v in succ[g].items():
            allsucc[w] += v
    def H(cnt, t):
        return -sum((v / t) * math.log2(v / t) for v in cnt.values()) if t else None
    out['successor_entropy'] = dict(
        all=H(allsucc, sum(allsucc.values())),
        by_final={g: dict(n=tot[g], H=H(succ[g], tot[g]))
                  for g in tot if tot[g] >= 200})
    save('e05_assoc', out)


# ---------------------------------------------------------------------------
# e06  widths
# ---------------------------------------------------------------------------

def width_stats(lines):
    toks, chars, glyphs = L.widths(lines)
    ml = [L.mean_len(Ln) for Ln in lines]
    gl = [statistics.mean(L.glen(w) for w in Ln) for Ln in lines]
    # fill slope: the last word's length on the space already used
    a, b = [], []
    for Ln in lines:
        used = sum(len(w) for w in Ln[:-1])
        a.append(used)
        b.append(len(Ln[-1]))
    if len(a) > 2:
        ma, mb = statistics.mean(a), statistics.mean(b)
        num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
        den = sum((x - ma) ** 2 for x in a)
        slope = num / den if den else None
    else:
        slope = None
    return dict(lines=len(lines), tokens=sum(toks),
                tok_mean=statistics.mean(toks), tok_sd=statistics.pstdev(toks),
                tok_cv=statistics.pstdev(toks) / statistics.mean(toks),
                char_mean=statistics.mean(chars),
                char_sd=statistics.pstdev(chars),
                char_cv=statistics.pstdev(chars) / statistics.mean(chars),
                char_max=max(chars),
                char_p95=sorted(chars)[int(0.95 * len(chars))],
                corr_tok_meanlen=L.corr(toks, ml),
                corr_char_meanlen=L.corr(chars, gl),
                fill_slope=slope,
                len_pos=L.length_position(lines)['ratio'])


def exp_width():
    c = L.corpus('ZL')
    out = dict(manuscript=width_stats(c['lines']))
    # per page
    per = []
    by_page = defaultdict(list)
    for li, p in enumerate(c['page_of']):
        by_page[p].append(c['lines'][li])
    for p, ls in by_page.items():
        if len(ls) >= 5:
            per.append(dict(page=p, n=len(ls),
                            char_mean=statistics.mean(sum(len(w) for w in Ln) for Ln in ls),
                            char_sd=statistics.pstdev(sum(len(w) for w in Ln) for Ln in ls),
                            tok_mean=statistics.mean(len(Ln) for Ln in ls)))
    out['per_page'] = per
    out['within_page_char_sd'] = statistics.mean(x['char_sd'] for x in per)
    out['between_page_char_sd'] = statistics.pstdev([x['char_mean'] for x in per])
    # paragraph-final lines
    ends = [Ln for Ln, e in zip(c['lines'], c['endp_of']) if e]
    mids = [Ln for Ln, e in zip(c['lines'], c['endp_of']) if not e]
    out['paragraph_end'] = dict(
        n=len(ends), n_other=len(mids),
        char_mean_end=statistics.mean(sum(len(w) for w in Ln) for Ln in ends),
        char_mean_other=statistics.mean(sum(len(w) for w in Ln) for Ln in mids),
        tok_mean_end=statistics.mean(len(Ln) for Ln in ends),
        tok_mean_other=statistics.mean(len(Ln) for Ln in mids),
        lf_m_end=sum(1 for Ln in ends if Ln[-1].endswith('m')) / len(ends),
        lf_m_other=sum(1 for Ln in mids if Ln[-1].endswith('m')) / len(mids))
    # upper tail of the character width
    chars = sorted(sum(len(w) for w in Ln) for Ln in c['lines'])
    n = len(chars)
    out['char_tail'] = {q: chars[min(n - 1, int(q * n))] for q in
                        (0.90, 0.95, 0.98, 0.99, 0.995)}
    out['char_above'] = {c0: sum(1 for x in chars if x > c0) for c0 in
                         (60, 65, 70, 75, 80)}
    save('e06_width', out)


def exp_real(i0=0, i1=8):
    tags = L.all_real()[i0:i1]
    out = {}
    for tag in tags:
        try:
            lines = L.load_real(tag)
        except Exception as e:                                  # noqa: BLE001
            out[tag] = dict(error=str(e))
            continue
        out[tag] = width_stats(lines)
    save('e06_real_part%d' % i0, out)


def merge_real():
    out = {}
    for f in sorted(os.listdir(OUT)):
        if f.startswith('e06_real_part'):
            out.update(json.load(open(os.path.join(OUT, f), encoding='utf-8')))
    save('e06_real', out)
    rows = []
    for tag, s in sorted(out.items(), key=lambda kv: -(kv[1].get('char_cv') or 0)):
        if 'error' in s:
            continue
        rows.append([tag, s['lines'], round(s['char_mean'], 1),
                     round(s['char_cv'], 3), round(s['tok_cv'], 3),
                     round(s['corr_tok_meanlen'], 3),
                     round(s['corr_char_meanlen'], 3),
                     round(s['fill_slope'], 3) if s['fill_slope'] is not None else None,
                     round(s['len_pos'], 3) if s['len_pos'] else None])
    m = width_stats(L.corpus('ZL')['lines'])
    rows.append(['MANUSCRIPT', m['lines'], round(m['char_mean'], 1),
                 round(m['char_cv'], 3), round(m['tok_cv'], 3),
                 round(m['corr_tok_meanlen'], 3),
                 round(m['corr_char_meanlen'], 3),
                 round(m['fill_slope'], 3),
                 round(m['len_pos'], 3)])
    csv('width_real', ['corpus', 'lines', 'char_mean', 'char_cv', 'tok_cv',
                       'corr_tok_meanlen', 'corr_char_meanlen', 'fill_slope',
                       'len_pos_ratio'], rows)


# ---------------------------------------------------------------------------
# e07  the reduction: is -m derived from gallows?
# ---------------------------------------------------------------------------

def exp_reduce():
    c = L.corpus('ZL')
    lines = c['lines']
    # observed line-initial onset mix and the predecessor profile of each onset
    li = Counter(L.onset(Ln[0]) for Ln in lines)
    nli = sum(li.values())
    prev = defaultdict(Counter)
    ptot = Counter()
    for Ln in lines:
        for i in range(len(Ln) - 1):
            o = L.onset(Ln[i + 1])
            prev[o][L.lastg(Ln[i])] += 1
            ptot[o] += 1
    # expected line-final final-glyph mix if the only rule were the onset of the
    # next word: mix the predecessor profiles by the observed line-initial mix
    finals = ['y', 'm', 'n', 'l', 'r', 's', 'd', 'o']
    exp_mix = Counter()
    for o, cnt in li.items():
        if ptot[o] == 0:
            continue
        for g in finals:
            exp_mix[g] += (cnt / nli) * (prev[o][g] / ptot[o])
    obs = Counter(L.lastg(Ln[-1]) for Ln in lines)
    nobs = sum(obs.values())
    out = dict(
        line_initial_onset={o: li[o] / nli for o in li},
        predecessor_profile={o: {g: prev[o][g] / ptot[o] for g in finals if ptot[o]}
                             for o in ptot},
        observed_final_mix={g: obs[g] / nobs for g in finals},
        expected_final_mix_from_onset={g: exp_mix[g] for g in finals},
    )
    # look-ahead vs look-behind, unconditional
    rows = L.boundaries(c)
    base = sum(r['brk'] for r in rows) / len(rows)
    def rate(pred):
        sel = [r for r in rows if pred(r)]
        return dict(n=len(sel), rate=sum(r['brk'] for r in sel) / len(sel),
                    lift=(sum(r['brk'] for r in sel) / len(sel)) / base)
    out['break_rate'] = dict(
        base=base,
        next_gallows=rate(lambda r: L.onset(r['b']) == 'G'),
        next_ch=rate(lambda r: L.onset(r['b']) == 'C'),
        next_qo=rate(lambda r: r['b'].startswith('qo')),
        prev_m=rate(lambda r: r['a'].endswith('m')),
        prev_y=rate(lambda r: r['a'].endswith('y')),
        prev_m_and_next_gallows=rate(lambda r: r['a'].endswith('m') and L.onset(r['b']) == 'G'),
        prev_not_m_and_next_gallows=rate(lambda r: not r['a'].endswith('m') and L.onset(r['b']) == 'G'),
    )
    # the joint: does -m still predict a break when the next word's onset is
    # held fixed?
    joint = {}
    for o in ['G', 'Q', 'C', 'S', 'o', 'a', 'd', 'x']:
        for tag, pred in (('prev_m', lambda r: r['a'].endswith('m')),
                          ('prev_not_m', lambda r: not r['a'].endswith('m'))):
            sel = [r for r in rows if L.onset(r['b']) == o and pred(r)]
            if len(sel) >= 30:
                joint.setdefault(o, {})[tag] = dict(
                    n=len(sel), rate=sum(r['brk'] for r in sel) / len(sel))
    out['joint'] = joint
    save('e07_reduce', out)


# ---------------------------------------------------------------------------
# e08  IT2a
# ---------------------------------------------------------------------------

def exp_it():
    out = {}
    for which in ('ZL', 'IT'):
        c = L.corpus(which)
        s = L.score(c['lines'])
        out[which] = s
        out[which]['len_pos'] = L.length_position(c['lines'])
    save('e08_it', out)


# ---------------------------------------------------------------------------

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'desc'
    if cmd == 'desc':
        exp_desc()
    elif cmd == 'hazard':
        exp_hazard()
    elif cmd == 'models':
        exp_models()
    elif cmd == 'mi':
        exp_mi()
    elif cmd == 'assoc':
        exp_assoc()
    elif cmd == 'width':
        exp_width()
    elif cmd == 'real':
        exp_real(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == 'merge_real':
        merge_real()
    elif cmd == 'reduce':
        exp_reduce()
    elif cmd == 'it':
        exp_it()
    else:
        raise SystemExit('unknown command ' + cmd)
