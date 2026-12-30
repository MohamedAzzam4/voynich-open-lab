#!/usr/bin/env python3
"""Wave 11 lane A: the look-ahead line model.  Experiments.

    python3 w11run.py corpus       # e01  the corpus, the -m law restated, IT2a
    python3 w11run.py memoryless   # e02  the memoryless family, scored
    python3 w11run.py lookahead    # e03  the look-ahead family, scored
    python3 w11run.py asym         # e04  what look-ahead predicts, tested
    python3 w11run.py units        # e05  what the units are: line, clause, verse
    python3 w11run.py nulls        # e06  null controls and a positive control
    python3 w11run.py it           # e07  cross-transcription on IT2a
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

import w11lib as W
L = W.L

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')
TAB = os.path.join(HERE, '..', 'tables')


def jnum(x):
    if isinstance(x, dict):
        return {k: jnum(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jnum(v) for v in x]
    if isinstance(x, (np.floating,)):
        return float(x)
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, float):
        return None if (math.isnan(x) or math.isinf(x)) else round(x, 6)
    return x


def save(name, obj):
    os.makedirs(DATA, exist_ok=True)
    with open(os.path.join(DATA, name + '.json'), 'w') as f:
        json.dump(jnum(obj), f, indent=1, sort_keys=False)


def csv(name, header, rows):
    os.makedirs(TAB, exist_ok=True)
    with open(os.path.join(TAB, name + '.csv'), 'w') as f:
        f.write(','.join(header) + '\n')
        for r in rows:
            f.write(','.join('' if v is None else str(v) for v in r) + '\n')


def avg_scores(acc):
    """Average a list of score dicts, recursing into the nested ones."""
    def merge(vals):
        if isinstance(vals[0], (list, tuple)):
            return list(vals[0])
        if isinstance(vals[0], dict):
            ks = set(vals[0])
            if any(set(v) != ks for v in vals):
                return vals[0]
            return {k: merge([v[k] for v in vals]) for k in vals[0]}
        if all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in vals):
            return statistics.mean(vals)
        return vals[0]
    return {k: merge([a[k] for a in acc]) for k in acc[0]}


def page_streams(c):
    by, marks = defaultdict(list), defaultdict(list)
    for li, p in enumerate(c['page_of']):
        by[p].extend(c['lines'][li])
        marks[p].extend(c['marks'][li])
    return by, marks


def pair_counts(c):
    pc = Counter()
    for Ln in c['lines']:
        for i in range(len(Ln) - 1):
            pc[(Ln[i], Ln[i + 1])] += 1
    for i in range(len(c['lines']) - 1):
        if c['page_of'][i] == c['page_of'][i + 1]:
            pc[(c['lines'][i][-1], c['lines'][i + 1][0])] += 1
    return pc


KEYS = ['lines', 'tok_mean', 'tok_sd', 'char_cv', 'lf_m', 'end_am', 'li_gallows',
        'li_ch', 'len_pos_ratio', 'cls', 'coverage', 'mi_in_raw', 'mi_cross_raw',
        'lift_cross', 'm.p_final_given_m', 'm.single_m_rate', 'm.multi_m_rate',
        'm.len_end_m_mean', 'm.len_other_mean', 'm.len_end_m_sd', 'm.len_other_sd']


def report(tag, scores, keys=None):
    keys = keys or KEYS
    rows = W.tabulate(scores, keys)
    print('%-26s ' % tag + ' '.join('%s' % k.split('.')[-1][:9] for k in keys))
    for r in rows:
        print('%-26s ' % r[0] + ' '.join('%-9s' % ('-' if v is None else v) for v in r[1:]))
    return rows


# ---------------------------------------------------------------------------
# e01  the corpus, and the -m law restated
# ---------------------------------------------------------------------------

def exp_corpus():
    out = {}
    for tag, which in (('ZL3b', 'ZL'), ('IT2a', 'IT')):
        c = L.corpus(which)
        s = W.score_ext(c['lines'], full=True)
        s['pages'] = len(c['pages'])
        s['types'] = L.class_stat(c['lines'])['types']
        s['never_interior'] = L.class_stat(c['lines'])['never_interior']
        out[tag] = s
        print('== %s: %d pages, %d lines, %d tokens, %d types' %
              (tag, s['pages'], s['lines'], s['tokens'], s['types']))
        m = s['m']
        print('   -m tokens %d, line-final %d, P(final|-m)=%.4f' %
              (m['m_tokens'], m['m_final'], m['p_final_given_m']))
        print('   lines with exactly one -m: %d, end at it %d = %.4f' %
              (m['single_m_lines'], m['single_m_end'], m['single_m_rate']))
        print('   lines with 2+ -m: %d, end at one %d = %.4f' %
              (m['multi_m_lines'], m['multi_m_end'], m['multi_m_rate']))
        print('   lines by #-m:', m['lines_by_m'])
        print('   P(final | -m at position k):',
              {k: (v[2] and round(v[2], 2), v[1]) for k, v in m['pos_break'].items()})
        print('   length of lines ending -m: %.2f (sd %.2f, n %d); other: %.2f (sd %.2f)' %
              (m['len_end_m_mean'], m['len_end_m_sd'], m['n_end_m'],
               m['len_other_mean'], m['len_other_sd']))
        cd = s['class_decomp']
        print('   class %d coverage %.4f  bands:' % (cd['cls'], cd['coverage']),
              {k: (v['types'], v['slots']) for k, v in cd.items() if k.startswith('band')})
    # the position hazard for all words, for the -m comparison
    c = L.corpus('ZL')
    rows = L.boundaries(c)
    pos = defaultdict(lambda: [0, 0])
    for r in rows:
        pos[min(r['k'], 14)][1] += 1
        pos[min(r['k'], 14)][0] += r['brk']
    out['pos_hazard_all'] = {k: [v[0], v[1], v[0] / v[1]] for k, v in sorted(pos.items())}
    pos = {k: [v[0], v[1], v[0] / v[1]] for k, v in pos.items()}
    print('   P(final | position k), all words:',
          {k: round(v[2], 3) for k, v in sorted(pos.items())})
    save('e01_corpus', out)


# ---------------------------------------------------------------------------
# e02  the memoryless family
# ---------------------------------------------------------------------------

def fit_family(c):
    rows = L.boundaries(c)
    cnt, keys, slots = W.form_keys(c['lines'])
    y = np.array([r['brk'] for r in rows], dtype=float)
    z = np.zeros(len(y))
    pc = pair_counts(c)
    models = {}
    models['constant'] = (None, np.zeros(1))
    models['position'] = ('pos', L.fit_logit(W.design(rows, keys, cnt, slots, form=False),
                                             y, z, l2=1.0))
    X1 = W.design(rows, keys, cnt, slots, form=False)
    models['position_form1'] = ('f1', L.fit_logit(
        np.hstack([X1, _form1(rows)]), y, z, l2=1.0))
    models['position_form3'] = ('f3', L.fit_logit(
        W.design(rows, keys, cnt, slots, right_final=False), y, z, l2=1.0))
    models['position_form3_m'] = ('f3m', L.fit_logit(
        W.design(rows, keys, cnt, slots, m_inter=True), y, z, l2=2.0))
    models['position_form3_rf'] = ('f3rf', L.fit_logit(
        W.design(rows, keys, cnt, slots), y, z, l2=1.0))
    models['position_form3_pair'] = ('f3p', L.fit_logit(
        W.design(rows, keys, cnt, slots, pair=pc), y, z, l2=1.0))
    models['position_form3_m_pair'] = ('f3mp', L.fit_logit(
        W.design(rows, keys, cnt, slots, pair=pc, m_inter=True), y, z, l2=2.0))
    sat, cells = W.saturated_m_hazard(rows)
    models['saturated_m'] = (sat, cells)
    return rows, models, cnt, keys, slots, pc


def _form1(rows):
    """wave 10's form features, so the comparison carries its own baseline."""
    FIN = ['y', 'm', 'n', 'l', 'r', 's', 'd']
    out = []
    for r in rows:
        f = [0.0] * (len(FIN) + 1 + len(L.ONSETS) + 2)
        lg = L.lastg(r['a'])
        f[FIN.index(lg) if lg in FIN else len(FIN)] = 1.0
        f[len(FIN) + 1 + L.ONSETS.index(L.onset(r['b']))] = 1.0
        f[-2] = L.glen(r['a']) - 5.0
        f[-1] = L.glen(r['b']) - 5.0
        out.append(f)
    return np.array(out)


def gen_memoryless(c, models, keys, cnt, slots, pc, reps=4, seed=3):
    by, _ = page_streams(c)
    out = {}
    for name, (kind, beta) in models.items():
        if name == 'constant':
            hz = lambda k, a, b: 0.107
        elif kind == 'pos':
            hz = W.hazard_from(beta, keys, cnt, slots, form=False)
        elif kind == 'f1':
            FIN = ['y', 'm', 'n', 'l', 'r', 's', 'd']

            def hz(k, a, b):
                x = W.pos_feat(k)
                f = [0.0] * (len(FIN) + 1 + len(L.ONSETS) + 2)
                lg = L.lastg(a)
                f[FIN.index(lg) if lg in FIN else len(FIN)] = 1.0
                f[len(FIN) + 1 + L.ONSETS.index(L.onset(b))] = 1.0
                f[-2] = L.glen(a) - 5.0
                f[-1] = L.glen(b) - 5.0
                x = x + f
                return 1.0 / (1.0 + math.exp(-float(np.dot(beta, x))))
        elif kind == 'f3':
            hz = W.hazard_from(beta, keys, cnt, slots, right_final=False)
        elif kind == 'f3rf':
            hz = W.hazard_from(beta, keys, cnt, slots)
        elif kind == 'f3m':
            hz = W.hazard_from(beta, keys, cnt, slots, m_inter=True)
        elif kind == 'f3p':
            hz = W.hazard_from(beta, keys, cnt, slots, pair=pc)
        elif kind == 'f3mp':
            hz = W.hazard_from(beta, keys, cnt, slots, pair=pc, m_inter=True)
        else:
            hz = kind if callable(kind) else beta
        acc = []
        for rep in range(reps):
            rng = random.Random(seed + rep)          # one stream for the whole corpus
            lines = []
            for p in c['pages']:
                lines.extend(W.gen_hazard(by[p], hz, rng))
            acc.append(W.score_ext(lines))
        out[name] = avg_scores(acc)
    return out


def exp_memoryless():
    c = L.corpus('ZL')
    rows, models, cnt, keys, slots, pc = fit_family(c)
    out = gen_memoryless(c, models, keys, cnt, slots, pc)
    real = W.score_ext(c['lines'], full=True)
    order = ['constant', 'position', 'position_form1', 'position_form3',
             'position_form3_rf', 'position_form3_m', 'position_form3_pair',
             'position_form3_m_pair', 'saturated_m']
    scores = [('REAL', real)] + [(k, out[k]) for k in order]
    rowsout = report('memoryless', scores)
    csv('e02_memoryless', ['model'] + KEYS, rowsout)
    save('e02_memoryless', dict(scores={k: v for k, v in scores},
                                cells=models['saturated_m'][1]))
    print('\nform slots: %d last-3-glyph keys (min count %d)' % (len(keys), W.FORM_MIN))




# ---------------------------------------------------------------------------
# e03  the look-ahead family
# ---------------------------------------------------------------------------

def gen_lookahead(c, pc, reps=3, seed=11, hz=None):
    by, _ = page_streams(c)
    out = {}
    def run(name, fn):
        acc = []
        for rep in range(reps):
            rng = random.Random(seed + rep)          # one stream for the whole corpus
            lines = []
            for p in c['pages']:
                lines.extend(fn(by[p], rng))
            acc.append(W.score_ext(lines))
        out[name] = avg_scores(acc)

    # (1) choose the line-final word first, then fill to it
    for kmin in (5, 7, 9, 10):
        run('LA1_anchor_first_k%d' % kmin,
            lambda t, rng, kmin=kmin: W.gen_anchor_first(t, kmin, 15, 9))
    # (2) plan the length, then place the -m word at its end
    for target, hw in ((9, 2), (10, 2), (9, 4)):
        run('LA2_target_%d_hw%d' % (target, hw),
            lambda t, rng, target=target, hw=hw: W.gen_target_anchor(t, target, hw))
    # (3) the line-state model: hazard, plus a hard -m stop after a minimum
    if hz is not None:
        for kmin in (8, 9, 10):
            run('LA4_mstop_k%d' % kmin,
                lambda t, rng, kmin=kmin: W.gen_mstop(t, hz, kmin, rng))
    # (3b) compose a clause and end it at its -m word
    for kmin in (7, 9):
        run('LA3_clause_k%d' % kmin,
            lambda t, rng, kmin=kmin: W.gen_clause_anchor(t, pc, kmin, 15, 9))
    return out


def exp_lookahead():
    c = L.corpus('ZL')
    pc = pair_counts(c)
    rows, models, cnt, keys, slots, _ = fit_family(c)
    hz = W.hazard_from(models['position'][1], keys, cnt, slots, form=False)
    out = gen_lookahead(c, pc, hz=hz)
    real = W.score_ext(c['lines'], full=True)
    scores = [('REAL', real)] + list(out.items())
    rowsout = report('lookahead', scores)
    csv('e03_lookahead', ['model'] + KEYS, rowsout)
    save('e03_lookahead', dict(scores=dict(scores)))
    # the c_k table, which is the measurement the two families disagree on
    print('\nP(line ends in -m | line length k):')
    ks = [4, 6, 8, 9, 10, 11, 12, 13]
    print('%-26s ' % 'model' + ' '.join('k=%-5d' % k for k in ks))
    for name, s in scores:
        cb = s['m']['c_by_len']
        print('%-26s ' % name + ' '.join(
            '%-7s' % (('%.3f' % cb[k][2]) if cb.get(k) and cb[k][2] is not None else '-')
            for k in ks))





# ---------------------------------------------------------------------------
# e04  what look-ahead predicts that left-to-right does not
# ---------------------------------------------------------------------------

def pmi_tables(c):
    """Pair counts and unigram counts over every adjacent pair in the stream."""
    pc = pair_counts(c)
    uni = Counter()
    for Ln in c['lines']:
        for w in Ln:
            uni[w] += 1
    n = sum(uni.values())
    pairs = sum(pc.values())
    return pc, uni, n, pairs


def pmi(pc, uni, n, pairs, a, b):
    cab = pc.get((a, b), 0)
    if not cab:
        return None
    return math.log2((cab / pairs) / ((uni[a] / n) * (uni[b] / n)))


def exp_asym():
    c = L.corpus('ZL')
    pc, uni, n, npairs = pmi_tables(c)
    lines = c['lines']
    # (a) the anchor's joint with its predecessor, line-final vs interior, with a
    #     within-type permutation null
    by_type = defaultdict(lambda: {'fin': [], 'int': []})
    for Ln in lines:
        for i, w in enumerate(Ln):
            if not w.endswith('m') or i == 0:
                continue
            v = pmi(pc, uni, n, npairs, Ln[i - 1], w)
            if v is None:
                continue
            by_type[w]['fin' if i == len(Ln) - 1 else 'int'].append(v)
    obs = [v for t in by_type for v in by_type[t]['fin']]
    rng = random.Random(5)
    null = []
    for _ in range(400):
        acc = []
        for t, d in by_type.items():
            allv = d['fin'] + d['int']
            k = len(d['fin'])
            if not allv:
                continue
            idx = rng.sample(range(len(allv)), k)
            acc.extend(allv[i] for i in idx)
        null.append(statistics.mean(acc) if acc else 0.0)
    res = dict(
        n_fin=len(obs),
        pmi_fin=statistics.mean(obs) if obs else None,
        pmi_int=statistics.mean([v for t in by_type for v in by_type[t]['int']]) or None,
        null_mean=statistics.mean(null), null_sd=statistics.pstdev(null),
        z=((statistics.mean(obs) - statistics.mean(null)) / (statistics.pstdev(null) or 1e-9))
        if obs else None,
    )
    print('(a) anchor-predecessor PMI, line-final -m vs interior -m of the same types:')
    print('    fin %.3f (n %d)  interior %.3f  within-type null %.3f (sd %.3f)  z %.2f' %
          (res['pmi_fin'], res['n_fin'], res['pmi_int'], res['null_mean'],
           res['null_sd'], res['z']))

    # (b) the successor side: what follows the anchor, in the line and across the break
    after_fin, after_int = [], []
    for li, Ln in enumerate(lines):
        for i, w in enumerate(Ln):
            if not w.endswith('m') or i == len(Ln) - 1:
                continue
            v = pmi(pc, uni, n, npairs, w, Ln[i + 1])
            if v is not None:
                after_int.append(v)
    for li, Ln in enumerate(lines[:-1]):
        if c['page_of'][li] != c['page_of'][li + 1]:
            continue
        w = Ln[-1]
        if not w.endswith('m'):
            continue
        v = pmi(pc, uni, n, npairs, w, lines[li + 1][0])
        if v is not None:
            after_fin.append(v)
    res['succ_int'] = statistics.mean(after_int) if after_int else None
    res['succ_fin'] = statistics.mean(after_fin) if after_fin else None
    print('(b) anchor-successor PMI: interior %.3f (n %d)  across the break %.3f (n %d)' %
          (res['succ_int'], len(after_int), res['succ_fin'], len(after_fin)))

    # (c) is the line-final word predictable from the line's own content better
    #     than from what precedes the line?  page-held-out, unigram backoff.
    pages = c['pages']
    half = set(pages[::2])
    def train(sel):
        uni2, bi = Counter(), Counter()
        for li, Ln in enumerate(lines):
            if (c['page_of'][li] in half) != sel:
                continue
            for i, w in enumerate(Ln):
                uni2[w] += 1
                if i:
                    bi[(Ln[i - 1], w)] += 1
        tot = sum(uni2.values())
        return uni2, bi, tot
    out_c = {}
    for sel in (True, False):
        u, bi, tot = train(sel)
        def lp(w, prev=None, lam=0.7):
            p0 = (u[w] + 0.5) / (tot + 1e-9)
            if prev is None:
                return math.log(p0)
            c1 = bi.get((prev, w), 0)
            pa = (u[prev] + 0.5) / tot
            p1 = c1 / (pa * tot + 1e-9)
            return math.log(lam * p1 + (1 - lam) * p0)
        acc_uni, acc_prev, acc_ctrl = [], [], []
        for li, Ln in enumerate(lines):
            if (c['page_of'][li] in half) != sel or len(Ln) < 2:
                continue
            acc_uni.append(lp(Ln[-1]))
            acc_prev.append(lp(Ln[-1], Ln[-2]))
            acc_ctrl.append(lp(Ln[-2], Ln[-3] if len(Ln) > 2 else None))
        out_c[sel] = dict(uni=statistics.mean(acc_uni), prev=statistics.mean(acc_prev),
                          ctrl=statistics.mean(acc_ctrl), n=len(acc_uni))
    res['predict'] = out_c
    print('(c) held-out log P(line-final word): unigram %.3f, given the word before %.3f;'
          ' control (second-to-last, given its predecessor) %.3f' %
          (out_c[True]['uni'], out_c[True]['prev'], out_c[True]['ctrl']))

    # (d) length regularity conditional on the anchor
    m = W.m_law(lines)
    res['len'] = dict(end_m_mean=m['len_end_m_mean'], end_m_sd=m['len_end_m_sd'],
                      other_mean=m['len_other_mean'], other_sd=m['len_other_sd'])
    print('(d) length: lines ending in -m %.2f (sd %.2f), others %.2f (sd %.2f)' %
          (m['len_end_m_mean'], m['len_end_m_sd'], m['len_other_mean'], m['len_other_sd']))
    save('e04_asym', res)


# ---------------------------------------------------------------------------
# e05  what the units are
# ---------------------------------------------------------------------------

def exp_units():
    c = L.corpus('ZL')
    lines = c['lines']
    out = {}

    # (1) does the -m word mark a boundary in the TEXT, or only in the LINE?
    def onset_mix(pairs):
        d = Counter(L.onset(b) for b in pairs)
        t = sum(d.values())
        return {k: d[k] / t for k in L.ONSETS} if t else {}
    after_int_m = onset_mix([Ln[i + 1] for Ln in lines for i, w in enumerate(Ln)
                             if w.endswith('m') and i < len(Ln) - 1])
    after_other = onset_mix([Ln[i + 1] for Ln in lines for i, w in enumerate(Ln)
                             if not w.endswith('m') and i < len(Ln) - 1])
    line_init = onset_mix([Ln[0] for Ln in lines])
    all_tok = onset_mix([w for Ln in lines for w in Ln])
    out['onset'] = dict(after_interior_m=after_int_m, after_other=after_other,
                        line_initial=line_init, all_tokens=all_tok)
    print('(1) onset mix: after an interior -m %s' % {k: round(v, 3) for k, v in after_int_m.items()})
    print('    after an ordinary word    %s' % {k: round(v, 3) for k, v in after_other.items()})
    print('    at a line start           %s' % {k: round(v, 3) for k, v in line_init.items()})

    # (2) verse: is the length distribution quantised?
    hist = Counter(len(Ln) for Ln in lines)
    tot = len(lines)
    out['length_hist'] = {k: hist[k] / tot for k in sorted(hist)}
    print('(2) line length distribution: %s' %
          {k: round(hist[k] / tot, 3) for k in sorted(hist)})

    # (3) list / table: are consecutive lines parallel?
    same_first = sum(1 for i in range(len(lines) - 1)
                     if c['page_of'][i] == c['page_of'][i + 1]
                     and lines[i][0] == lines[i + 1][0])
    pairs = sum(1 for i in range(len(lines) - 1) if c['page_of'][i] == c['page_of'][i + 1])
    firsts = Counter(Ln[0] for Ln in lines)
    exp_same = sum((v / tot) ** 2 for v in firsts.values()) * pairs
    rng = random.Random(9)
    null = []
    for _ in range(500):
        sh = [Ln[0] for Ln in lines]
        rng.shuffle(sh)
        null.append(sum(1 for i in range(pairs) if sh[i] == sh[i + 1]))
    lens = [len(Ln) for Ln in lines]
    obs_corr = statistics.correlation(lens[:-1], lens[1:]) if hasattr(statistics, 'correlation') else None
    out['parallel'] = dict(same_first=same_first, pairs=pairs, expected=same_first and exp_same,
                           null_mean=statistics.mean(null), null_sd=statistics.pstdev(null),
                           len_corr=obs_corr)
    print('(3) consecutive lines with the same first word: %d of %d, null %.1f (sd %.1f)'
          % (same_first, pairs, statistics.mean(null), statistics.pstdev(null)))
    print('    corr(length[i], length[i+1]) = %s' % obs_corr)

    # (4) does the -m word close a unit bigger than the line?  the next line after
    #     a line ending in -m vs after any other line
    a = Counter(lines[i + 1][0] for i in range(len(lines) - 1)
                if c['page_of'][i] == c['page_of'][i + 1] and lines[i][-1].endswith('m'))
    b = Counter(lines[i + 1][0] for i in range(len(lines) - 1)
                if c['page_of'][i] == c['page_of'][i + 1] and not lines[i][-1].endswith('m'))
    # (5) serial dependence of line length, within pages, against a within-page shuffle
    bypage = defaultdict(list)
    for li, p in enumerate(c['page_of']):
        bypage[p].append(len(lines[li]))
    def ac(pairs):
        x = [v[0] for v in pairs]; y = [v[1] for v in pairs]
        return statistics.correlation(x, y) if len(x) > 2 else None
    obs_pairs = []
    for p, ls in bypage.items():
        obs_pairs.extend(list(zip(ls[:-1], ls[1:])))
    rng2 = random.Random(13)
    null = []
    for _ in range(300):
        pp = []
        for p, ls in bypage.items():
            sh = list(ls)
            rng2.shuffle(sh)
            pp.extend(list(zip(sh[:-1], sh[1:])))
        null.append(ac(pp))
    out['serial'] = dict(obs=ac(obs_pairs), null_mean=statistics.mean(null),
                         null_sd=statistics.pstdev(null),
                         z=(ac(obs_pairs) - statistics.mean(null)) / (statistics.pstdev(null) or 1e-9))
    print('(5) within-page corr(length[i], length[i+1]) = %.3f, shuffle null %.3f (sd %.3f), z %.1f'
          % (out['serial']['obs'], out['serial']['null_mean'], out['serial']['null_sd'],
             out['serial']['z']))
    out['next_after_m'] = dict(n=sum(a.values()), top=a.most_common(10))
    out['next_after_other'] = dict(n=sum(b.values()), top=b.most_common(10))
    save('e05_units', out)


# ---------------------------------------------------------------------------
# e06  null controls
# ---------------------------------------------------------------------------

def exp_nulls():
    c = L.corpus('ZL')
    lines = c['lines']
    out = {}
    # (1) exchangeable breaks: keep the page's own line lengths, permute which
    #     words get them.  This is the null for the class and the -m law.
    by, _ = page_streams(c)
    bylines = defaultdict(list)
    for li, p in enumerate(c['page_of']):
        bylines[p].append(lines[li])
    acc = []
    rng = random.Random(21)
    for rep in range(30):
        new = []
        for p in c['pages']:
            toks = list(by[p])
            ls = [len(x) for x in bylines[p]]
            rng.shuffle(ls)
            i = 0
            for k in ls:
                new.append(toks[i:i + k])
                i += k
        acc.append(W.score_ext(new))
    null = avg_scores(acc)
    out['exchangeable'] = null
    print('(1) exchangeable breaks, real line lengths:')
    print('    cls %.0f coverage %.3f  P(final|-m) %.3f  single-m %.3f  lf_m %.3f  end_am %.3f'
          % (null['cls'], null['coverage'], null['m']['p_final_given_m'],
             null['m']['single_m_rate'], null['lf_m'], null['end_am']))
    print('    REAL: cls 803 coverage 0.518  P(final|-m) 0.808  single-m 0.869  lf_m 0.181  end_am 0.803')
    save('e06_nulls', out)


# ---------------------------------------------------------------------------
# e07  cross-transcription
# ---------------------------------------------------------------------------

def exp_it():
    out = {}
    for tag, which in (('ZL3b', 'ZL'), ('IT2a', 'IT')):
        c = L.corpus(which)
        rows, models, cnt, keys, slots, pc = fit_family(c)
        hz = W.hazard_from(models['position_form3_rf'][1], keys, cnt, slots)
        by, _ = page_streams(c)
        res = {'REAL': W.score_ext(c['lines'], full=True)}
        for name, fn in (('LA1_anchor_first_k9',
                          lambda t, rng: W.gen_anchor_first(t, 9, 15, 9)),
                         ('memoryless_form3_rf',
                          lambda t, rng: W.gen_hazard(t, hz, rng))):
            acc = []
            for rep in range(2):
                rng = random.Random(31 + rep)
                ls = []
                for p in c['pages']:
                    ls.extend(fn(by[p], rng))
                acc.append(W.score_ext(ls))
            res[name] = avg_scores(acc)
        out[tag] = res
        print('== %s' % tag)
        report('', [(k, v) for k, v in res.items()],
               ['lines', 'tok_sd', 'lf_m', 'end_am', 'li_gallows', 'cls', 'coverage',
                'm.p_final_given_m', 'm.single_m_rate', 'm.len_end_m_mean', 'mi_cross_raw'])
    save('e07_it', out)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'corpus'
    cmds = {'corpus': exp_corpus, 'memoryless': exp_memoryless,
            'lookahead': exp_lookahead, 'asym': exp_asym, 'units': exp_units,
            'nulls': exp_nulls, 'it': exp_it}
    cmds.get(cmd, exp_corpus)()
