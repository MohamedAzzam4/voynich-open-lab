#!/usr/bin/env python3
"""Wave 14 lane A: the boundary form term.

  python3 w14run.py instrument    # corpus, the MI ladder, the ceilings
  python3 w14run.py tables        # the interpolated form table, held out
  python3 w14run.py generate      # S4 and the finer tables, on the char machine
  python3 w14run.py oracle        # the same table on the corpus's own vocabulary
  python3 w14run.py collocation   # where the break went, and the sandhi profile
  python3 w14run.py it2a          # the second transcription
  python3 w14run.py open          # the consolidated open list
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w14lib as M                                                     # noqa: E402

L = M.L
W = M.W12
W11 = M.W11
W12 = M.W12

DATA = os.path.join(HERE, '..', 'data')
TAB = os.path.join(HERE, '..', 'tables')
LAM = [0.0, 0.2, 0.2, 0.4, 0.2]
REPS = 2


def save(name, obj):
    os.makedirs(DATA, exist_ok=True)
    p = os.path.join(DATA, name + '.json')
    with open(p, 'w') as f:
        json.dump(obj, f, indent=1, default=float)
    print('wrote', p)


def csv(name, header, rows):
    os.makedirs(TAB, exist_ok=True)
    p = os.path.join(TAB, name + '.csv')
    with open(p, 'w') as f:
        f.write(','.join(header) + '\n')
        for r in rows:
            f.write(','.join('' if v is None else str(v) for v in r) + '\n')
    print('wrote', p)


def r4(x):
    return None if x is None else round(float(x), 4)


# ---------------------------------------------------------------------------
# e01  the instrument, the ladder, the ceilings
# ---------------------------------------------------------------------------

def exp_instrument():
    out = {}
    for which in ('ZL', 'IT'):
        c = L.corpus(which)
        lines = c['lines']
        cs = L.class_stat(lines)
        lad = M.ladder(lines, widths=(1, 2, 3, 4), right=(1, 2, 3), reps=200)
        # the (context width x output width) grid, which is where wave 13's
        # 0.546 and 1.49 come from: the diagonal widens BOTH alphabets.
        grid = {}
        for k1 in (1, 2, 3):
            for k2 in (1, 2, 3):
                grid['%d_%d' % (k1, k2)] = L.mi(
                    M.inline_pairs(lines),
                    lambda a, k=k1: M.ctx(a, k),
                    lambda b, k=k2: M.firstn(b, k))
        out[which] = dict(
            lines=len(lines), tokens=cs['tokens'], types=cs['types'],
            cls=cs['cls'], coverage=cs['coverage'], baseline=cs['baseline'],
            ladder=lad, grid=grid)
        print(which, 'tokens', cs['tokens'], 'types', cs['types'],
              'MI1', round(lad['ladder'][0]['mi'], 4),
              'grid diag', [round(grid['%d_%d' % (k, k)], 4) for k in (1, 2, 3)])
    save('e01_instrument', out)
    return out


# ---------------------------------------------------------------------------
# e02  the table: held-out weights, held-out information, the ceiling
# ---------------------------------------------------------------------------

def exp_tables():
    """The table at each context width: what it delivers on lines it was not
    estimated on, and what its own joint asserts."""
    c = L.corpus('ZL')
    lines = c['lines']
    ip = M.inline_pairs(lines)
    H = M.ent(Counter(L.firstg(b) for a, b in ip))
    out = dict(H_first=H, n=len(ip), k=[], sweep=[])
    cands = {1: [[x] for x in (0.7, 0.8, 0.85, 0.9, 0.95, 0.98, 1.0)],
             2: [[a, b] for a in (0.8, 0.9, 0.95, 1.0) for b in (0.2, 0.3, 0.4, 0.5)],
             3: [[a, b, c_] for a in (0.9, 0.95, 1.0) for b in (0.2, 0.3, 0.4)
                 for c_ in (0.05, 0.1, 0.2, 0.3)],
             4: [[0.9, 0.2, 0.1, 0.1], [0.95, 0.2, 0.1, 0.1], [0.9, 0.3, 0.1, 0.05]]}
    for k in (1, 2, 3, 4):
        res = []
        for lams in cands[k]:
            res.append((M.cv_table(lines, k, lams, folds=5), lams))
        res.sort()
        ce, lams = res[0]
        t = M.FormTable(k, lams).fit(ip)
        mj = M.model_joint(t, ip)
        out['k'].append(dict(k=k, lam=lams, CV_CE=ce, CV_MI=H - ce,
                             model_MI=mj['mi'], model_gap=mj['gap'],
                             model_p_y_qo=mj['p_y_given_qo'],
                             model_p_y_o=mj['p_y_given_o'],
                             cells=len(t.tab[k]), cells1=len(t.tab[1]),
                             pairs_per_cell=len(ip) / max(1, len(t.tab[k])),
                             top3=[[round(a, 4), b] for a, b in res[:3]]))
        print('k', k, 'lam', lams, 'CV CE', round(ce, 4), 'CV MI', round(H - ce, 4),
              'model MI', round(mj['mi'], 4), 'model gap', round(mj['gap'], 4))
    # the smoothing trade-off at k=1: an under-smoothed table matches the
    # corpus's number exactly, and that is the trap, not the closure
    for lam in (0.5, 0.7, 0.85, 0.9, 0.95, 0.98, 1.0):
        t = M.FormTable(1, [lam]).fit(ip)
        mj = M.model_joint(t, ip)
        ce = M.cv_table(lines, 1, [lam], folds=5)
        out['sweep'].append(dict(lam=lam, CV_CE=ce, CV_MI=H - ce,
                                 model_MI=mj['mi'], model_gap=mj['gap']))
        print('  lam', lam, 'CV CE', round(ce, 4), 'CV MI', round(H - ce, 4),
              'model MI', round(mj['mi'], 4), 'model gap', round(mj['gap'], 4))
    # the decomposition of wave 12's 8-class table
    members = defaultdict(set)
    for a, b in ip:
        members[L.onset(b)].add(L.firstg(b))
    P = defaultdict(Counter)
    for a, b in ip:
        P[L.lastg(a)][L.onset(b)] += 1
    plg = Counter(L.lastg(a) for a, b in ip)
    Pu = defaultdict(Counter)
    for lg, cc in P.items():
        tot = sum(cc.values())
        for c_, v in cc.items():
            for g in members[c_]:
                Pu[lg][g] += (v / tot) / len(members[c_])
    Pf = defaultdict(Counter)
    for a, b in ip:
        Pf[L.lastg(a)][L.firstg(b)] += 1

    def mi_of(tab):
        pg = Counter()
        n = len(ip)
        for lg, cc in tab.items():
            tot = sum(cc.values())
            for c_, v in cc.items():
                pg[c_] += v / tot * plg[lg] / n
        tot = 0.0
        for lg, cc in tab.items():
            t_ = sum(cc.values())
            for c_, v in cc.items():
                q = v / t_
                if q > 0 and pg[c_] > 0:
                    tot += (plg[lg] / n) * q * math.log2(q / pg[c_])
        return tot
    out['decomposition'] = dict(
        class_only=mi_of(P), uniform_within_class=mi_of(Pu), exact_first_glyph=mi_of(Pf),
        class_members={k: sorted(v) for k, v in members.items()})
    # the ceiling: the previous word's identity
    wd = L.mi(ip, lambda a: a, L.firstg)
    wda = L.mi_adj(ip, lambda a: a, L.firstg, reps=200)
    out['ceiling'] = dict(full_word_mi=wd, full_word_adj=wda['adj'],
                          full_word_null=wda['null'],
                          pairs_per_word=len(ip) / len(Counter(a for a, b in ip)))
    print('decomposition', {k: round(v, 4) for k, v in out['decomposition'].items() if isinstance(v, float)})
    print('ceiling full word', round(wd, 4), 'adj', round(wda['adj'], 4))
    save('e02_tables', out)
    return out


# ---------------------------------------------------------------------------
# e03  generation on the character machine
# ---------------------------------------------------------------------------

def models_of(c):
    lines = c['lines']
    wms = {r: W.WordModel(4, LAM).train(W.word_stream(lines, r))
           for r in ('ini', 'int', 'fin')}
    hz = W.hazard_fn(W.fit_width_hazard(lines, 2)['theta'])
    return wms, hz


def exp_generate():
    c = L.corpus('ZL')
    lines = c['lines']
    wms, hz = models_of(c)
    sandhi = W.onset_table(lines)
    ip = M.inline_pairs(lines)
    tabs = {}
    for k in (1, 2, 3):
        lam, _, _, _ = M.tune_lambdas(lines, k)
        tabs[k] = M.FormTable(k, lam).fit(ip)
    # held-out table: fitted on the even lines only
    tr = M.inline_pairs([x for i, x in enumerate(lines) if i % 2 == 0])
    lam2, _, _, _ = M.tune_lambdas(lines, 2)
    tab_ho = M.FormTable(2, lam2).fit(tr)

    specs = [('S4', lambda rng: M.gen_s4(c, hz, rng, wms, sandhi)),
             ('F1', lambda rng: M.gen_form(c, hz, rng, wms, tabs[1])),
             ('F2', lambda rng: M.gen_form(c, hz, rng, wms, tabs[2])),
             ('F3', lambda rng: M.gen_form(c, hz, rng, wms, tabs[3])),
             ('F2_heldout', lambda rng: M.gen_form(c, hz, rng, wms, tab_ho)),
             ('F2_cross', lambda rng: M.gen_form(c, hz, rng, wms, tabs[2], cross=True))]
    out = dict(real=None, models={})
    real = M.score(lines)
    out['real'] = real
    print('REAL MI', [round(real['mi_k'][str(k)], 4) for k in (1, 2, 3)],
          'sandhi in', round(real['sandhi']['inline']['gap'], 4),
          'cross', round(real['sandhi']['cross']['gap'], 4))
    keys = ['mi_in_raw', 'mi_onset', 'tok_sd', 'char_cv', 'lf_m', 'li_gallows',
            'cls', 'coverage', 'len_pos_ratio', 'types', 'count.hapax',
            'count.doubleton', 'cluster.page', 'cluster.section']
    for name, fn in specs:
        reps = []
        for r in range(REPS):
            rng = random.Random(7 + 1000 * r)
            gl, po = fn(rng)
            s = M.score(gl)
            s['run'] = W.run_structure(gl, po)
            s['rep3'] = sum(1 for t, c in Counter(
                tuple(Ln[i:i + 3]) for Ln in gl for i in range(len(Ln) - 2)
            ).items() if c >= 2)
            reps.append(s)
        agg = M.mean_reps(reps, keys)
        agg['mi_k'] = {str(k): statistics.mean([r['mi_k'][str(k)] for r in reps])
                       for k in (1, 2, 3)}
        agg['sandhi_in'] = statistics.mean([r['sandhi']['inline']['gap'] for r in reps])
        agg['sandhi_cross'] = statistics.mean([r['sandhi']['cross']['gap'] for r in reps])
        agg['lift_in'] = statistics.mean([r['sandhi']['inline']['lift'] for r in reps])
        agg['lift_cross'] = statistics.mean([r['sandhi']['cross']['lift'] for r in reps])
        agg['m_law'] = statistics.mean([r['m']['p_final_given_m'] for r in reps])
        agg['rep3'] = statistics.mean([r['rep3'] for r in reps])
        agg['run_r'] = statistics.mean([r['run']['r'] for r in reps])
        agg['run_null'] = statistics.mean([r['run']['null'] for r in reps])
        agg['firstg'] = reps[0]['firstg']
        agg['lastg'] = reps[0]['lastg']
        out['models'][name] = dict(mean=agg, rep0=reps[0])
        print(name, 'MI1', round(agg['mi_k']['1'], 4), 'MI2', round(agg['mi_k']['2'], 4),
              'sandhi in', round(agg['sandhi_in'], 4), 'cross', round(agg['sandhi_cross'], 4),
              'types', round(agg['types']), 'hapax', round(agg['count.hapax'], 3),
              'rep3', round(agg['rep3']), 'run r', round(agg['run_r'], 3))
    save('e03_generate', out)
    return out


# ---------------------------------------------------------------------------
# e04  the same table on the corpus's own vocabulary: where the ceiling is
# ---------------------------------------------------------------------------

def role_tables(c, role):
    """The corpus's own word table for a position, split by first glyph, so a
    word with a chosen first glyph can be drawn from it directly."""
    cnt = W.word_stream(c['lines'], role)
    by = defaultdict(Counter)
    for w, v in cnt.items():
        by[L.firstg(w)][w] += v
    out = {}
    for g, cc in by.items():
        keys = list(cc)
        p = np.array([cc[k] for k in keys], float)
        out[g] = (keys, np.cumsum(p / p.sum()))
    keys = list(cnt)
    p = np.array([cnt[k] for k in keys], float)
    out['*'] = (keys, np.cumsum(p / p.sum()))
    return out


def pick(tab, rng):
    keys, cdf = tab
    return keys[int(np.searchsorted(cdf, rng.random() * cdf[-1]))]


def gen_oracle(c, hz, rng, tabs, table, paircount=None, pair_beta=None,
               hard=None):
    """Words from the corpus's own position tables, first glyph from the form
    table, breaks from the width hazard with an optional collocation term.

    This is not a generator of the vocabulary (the tables are the corpus's), so
    it is the instrument for the ceiling and for the line-scope, not a model of
    the text.
    """
    lines, page_of = [], []
    for page, ntoks in W12.page_budgets(c):
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            role = 'fin' if rng.random() < hz(k) else ('ini' if k == 1 else 'int')
            prev = cur[-1] if cur else None
            g = table.sample(prev, rng) if prev is not None else None
            tb = tabs[role]
            w = pick(tb[g] if (g is not None and g in tb) else tb['*'], rng)
            cur.append(w)
            made += 1
            if len(cur) >= 2 and prev is not None:
                pass
            # the break is decided after the word is known, because the
            # collocation term reads the pair
            close = rng.random() < hz(len(cur))
            if paircount is not None and close and prev is not None:
                pc = paircount.get((prev, w), 0)
                if hard is not None and pc >= hard:
                    close = False
                elif pair_beta is not None:
                    # a graded filter: the corpus's own fitted pair coefficient
                    close = rng.random() < hz(len(cur)) * math.exp(
                        pair_beta * math.log1p(pc))
            if close:
                lines.append(cur)
                page_of.append(page)
                cur = []
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


def exp_oracle():
    c = L.corpus('ZL')
    lines = c['lines']
    hz = W.hazard_fn(W.fit_width_hazard(lines, 2)['theta'])
    ip = M.inline_pairs(lines)
    tabs = {r: role_tables(c, r) for r in ('ini', 'int', 'fin')}
    out = dict(real=M.score(lines), models={})
    print('REAL MI', [round(out['real']['mi_k'][str(k)], 4) for k in (1, 2, 3)])
    for k in (1, 2, 3):
        lam, _, _, _ = M.tune_lambdas(lines, k)
        tab = M.FormTable(k, lam).fit(ip)
        reps = []
        for r in range(REPS):
            rng = random.Random(11 + 1000 * r)
            gl, po = gen_oracle(c, hz, rng, tabs, tab)
            s = M.score(gl)
            reps.append(s)
        agg = dict(mi_k={str(kk): statistics.mean([x['mi_k'][str(kk)] for x in reps])
                         for kk in (1, 2, 3)},
                   sandhi_in=statistics.mean([x['sandhi']['inline']['gap'] for x in reps]),
                   sandhi_cross=statistics.mean([x['sandhi']['cross']['gap'] for x in reps]),
                   types=statistics.mean([x['types'] for x in reps]),
                   tok_sd=statistics.mean([x['tok_sd'] for x in reps]))
        out['models']['O%d' % k] = agg
        print('O%d' % k, {kk: round(v, 4) for kk, v in agg['mi_k'].items()},
              'sandhi in', round(agg['sandhi_in'], 4), 'cross', round(agg['sandhi_cross'], 4),
              'types', round(agg['types']))
    save('e04_oracle', out)
    return out


# ---------------------------------------------------------------------------
# e05  where the break went: the sandhi profile under each break rule
# ---------------------------------------------------------------------------

def sandhi_profile(lines):
    return W.sandhi_profile(lines)


def exp_collocation():
    c = L.corpus('ZL')
    lines = c['lines']
    rows = L.boundaries(c)
    pc = Counter((r['a'], r['b']) for r in rows)
    y = np.array([r['brk'] for r in rows])
    z = np.zeros(len(y))
    cnt, keys, slots = W11.form_keys(lines)
    Xf = W11.design(rows, keys, cnt, slots, pos=False, form=True, pair=None)
    Xp = W11.design(rows, keys, cnt, slots, pos=True, form=False, pair=None)
    Xj = W11.design(rows, keys, cnt, slots, pos=True, form=True, pair=None)
    Xjp = W11.design(rows, keys, cnt, slots, pos=True, form=True, pair=pc)
    models = dict(pos=L.fit_logit(Xp, y, z, l2=1.0),
                  form=L.fit_logit(Xf, y, z, l2=1.0),
                  joint=L.fit_logit(Xj, y, z, l2=1.0),
                  joint_pair=L.fit_logit(Xjp, y, z, l2=1.0))
    # the independent-line-start null: the same line-final and line-initial
    # words, paired at random.  If the corpus's cross gap is inside this band,
    # the line-scope needs no mechanism beyond the absence of the term across
    # the break.
    lasts = [Ln[-1] for Ln in lines]
    firsts = [Ln[0] for Ln in lines]
    rng = random.Random(9)
    ng, nm = [], []
    for _ in range(200):
        f2 = firsts[:]
        rng.shuffle(f2)
        xp = list(zip(lasts, f2))
        qo = [(a, b) for a, b in xp if b.startswith('qo')]
        bo = [(a, b) for a, b in xp if b.startswith('o') and not b.startswith('qo')]
        f_ = lambda ps: sum(1 for a, b in ps if a.endswith('y')) / len(ps)
        ng.append(f_(qo) - f_(bo))
        nm.append(L.mi(xp, L.lastg, L.firstg))
    null = dict(gap=statistics.mean(ng), gap_sd=statistics.pstdev(ng),
                mi=statistics.mean(nm), mi_sd=statistics.pstdev(nm))
    def rate(sel):
        s_ = [r for r in rows if sel(r)]
        return dict(n=len(s_), rate=sum(r['brk'] for r in s_) / max(1, len(s_)))
    out = dict(rows=len(rows), break_rate=float(y.mean()), models={},
               null=null,
               rates=dict(all=rate(lambda r: True),
                          y_to_qo=rate(lambda r: r['a'].endswith('y') and r['b'].startswith('qo')),
                          y_to_o=rate(lambda r: r['a'].endswith('y') and r['b'].startswith('o')
                                      and not r['b'].startswith('qo')),
                          to_qo=rate(lambda r: r['b'].startswith('qo'))),
               bands=[], real=sandhi_profile(lines),
               real_mi=dict(inline=L.mi_adj(M.inline_pairs(lines), L.lastg, L.firstg, reps=200),
                            cross=L.mi_adj(M.cross_pairs(lines), L.lastg, L.firstg, reps=200)))
    print('real sandhi in', round(out['real']['inline']['gap'], 4),
          'cross', round(out['real']['cross']['gap'], 4),
          'MI cross', round(out['real_mi']['cross']['mi'], 4))
    print('independent line starts: gap', round(null['gap'], 4), 'sd', round(null['gap_sd'], 4),
          'MI', round(null['mi'], 4), 'sd', round(null['mi_sd'], 4))
    print('break rates', {k: (v['n'], round(v['rate'], 4)) for k, v in out['rates'].items()})
    # the descriptive gradient
    for lo, hi in ((1, 1), (2, 2), (3, 5), (6, 20), (21, 10 ** 9)):
        sel = [r for r in rows if lo <= pc[(r['a'], r['b'])] <= hi]
        out['bands'].append(dict(band='%d-%s' % (lo, 'inf' if hi > 10 ** 8 else hi),
                                 n=len(sel),
                                 rate=sum(r['brk'] for r in sel) / max(1, len(sel))))
    print('bands', [(b['band'], round(b['rate'], 3), b['n']) for b in out['bands']])

    # generate breaks on the real token stream, per page
    by_page = defaultdict(list)
    for li, p in enumerate(c['page_of']):
        by_page[p].extend(c['lines'][li])
    pages = c['pages']
    specs = [('pos', 'pos', None, None), ('form', 'form', None, None),
             ('joint', 'joint', None, None), ('joint_pair', 'joint_pair', None, None)]
    for name, mk, hard, beta in specs:
        beta_ = models[mk]
        f = W11.hazard_from(beta_, keys, cnt, slots, pos=mk in ('pos', 'joint', 'joint_pair'),
                            form=mk in ('form', 'joint', 'joint_pair'),
                            pair=pc if mk == 'joint_pair' else None)
        acc = []
        for seed in range(12):
            rng = random.Random(3000 + seed)
            gl = []
            for p in pages:
                gl.extend(L.gen_hazard(by_page[p], f, rng))
            gl = [Ln for Ln in gl if Ln]
            sp = sandhi_profile(gl)
            acc.append(dict(inline=sp['inline']['gap'], cross=sp['cross']['gap'],
                            lift_in=sp['inline']['lift'], lift_cross=sp['cross']['lift'],
                            mi_cross=L.mi(M.cross_pairs(gl), L.lastg, L.firstg),
                            mi_in=L.mi(M.inline_pairs(gl), L.lastg, L.firstg),
                            tok_sd=statistics.pstdev([len(x) for x in gl]),
                            lf_m=sum(1 for x in gl if x[-1].endswith('m')) / len(gl)))
        agg = {k: statistics.mean([a[k] for a in acc]) for k in acc[0]}
        sd = {k: statistics.pstdev([a[k] for a in acc]) for k in acc[0]}
        out['models'][name] = dict(mean=agg, sd=sd,
                                   pair_coef=float(models[mk][-1]) if mk == 'joint_pair' else None)
        print(name, 'in', round(agg['inline'], 4), 'cross', round(agg['cross'], 4),
              'MI cross', round(agg['mi_cross'], 4), 'sd', round(sd['cross'], 4),
              'tok sd', round(agg['tok_sd'], 3), 'lf m', round(agg['lf_m'], 3))

    # the joint instrument: the form table AND the collocation filter
    tabs = {r: role_tables(c, r) for r in ('ini', 'int', 'fin')}
    hz = W.hazard_fn(W.fit_width_hazard(lines, 2)['theta'])
    ip = M.inline_pairs(lines)
    lam2, _, _, _ = M.tune_lambdas(lines, 2)
    tab = M.FormTable(2, lam2).fit(ip)
    beta_pc = float(models['joint_pair'][-1])
    for name, kw in (('oracle_form', dict()),
                     ('oracle_form_hard', dict(paircount=pc, hard=21)),
                     ('oracle_form_graded', dict(paircount=pc, pair_beta=beta_pc))):
        acc = []
        for r in range(REPS):
            rng = random.Random(21 + 1000 * r)
            gl, po = gen_oracle(c, hz, rng, tabs, tab, **kw)
            sp = sandhi_profile(gl)
            s = M.score(gl)
            acc.append(dict(inline=sp['inline']['gap'], cross=sp['cross']['gap'],
                            lift_in=sp['inline']['lift'], lift_cross=sp['cross']['lift'],
                            mi_in=s['mi_in_raw'], mi_cross=L.mi(M.cross_pairs(gl), L.lastg, L.firstg),
                            tok_sd=s['tok_sd'], lf_m=s['lf_m'], types=s['types']))
        agg = {k: statistics.mean([a[k] for a in acc]) for k in acc[0]}
        out['models'][name] = agg
        print(name, 'in', round(agg['inline'], 4), 'cross', round(agg['cross'], 4),
              'MI in', round(agg['mi_in'], 4), 'MI cross', round(agg['mi_cross'], 4),
              'tok sd', round(agg['tok_sd'], 3))
    save('e05_collocation', out)
    return out


# ---------------------------------------------------------------------------
# e06  the second transcription
# ---------------------------------------------------------------------------

def exp_it2a():
    c = L.corpus('IT')
    lines = c['lines']
    ip = M.inline_pairs(lines)
    out = dict(lines=len(lines), tokens=sum(len(x) for x in lines),
               types=len(set(w for Ln in lines for w in Ln)),
               ladder=M.ladder(lines, widths=(1, 2, 3), right=(1, 2), reps=200),
               real=M.score(lines), models={})
    print('IT2a MI1', round(out['ladder']['ladder'][0]['mi'], 4),
          'sandhi in', round(out['real']['sandhi']['inline']['gap'], 4),
          'cross', round(out['real']['sandhi']['cross']['gap'], 4))
    wms, hz = models_of(c)
    for k in (1, 2):
        lam, _, _, _ = M.tune_lambdas(lines, k)
        tab = M.FormTable(k, lam).fit(ip)
        reps = []
        for r in range(REPS):
            rng = random.Random(31 + 1000 * r)
            gl, po = M.gen_form(c, hz, rng, wms, tab)
            reps.append(M.score(gl))
        agg = dict(mi_k={str(kk): statistics.mean([x['mi_k'][str(kk)] for x in reps])
                         for kk in (1, 2, 3)},
                   sandhi_in=statistics.mean([x['sandhi']['inline']['gap'] for x in reps]),
                   sandhi_cross=statistics.mean([x['sandhi']['cross']['gap'] for x in reps]),
                   types=statistics.mean([x['types'] for x in reps]),
                   hapax=statistics.mean([x['count']['hapax'] for x in reps]),
                   lf_m=statistics.mean([x['lf_m'] for x in reps]))
        out['models']['F%d' % k] = agg
        print('F%d' % k, {kk: round(v, 4) for kk, v in agg['mi_k'].items()},
              'sandhi in', round(agg['sandhi_in'], 4), 'cross', round(agg['sandhi_cross'], 4))
    # the collocation profile on IT2a
    rows = L.boundaries(c)
    pc = Counter((r['a'], r['b']) for r in rows)
    y = np.array([r['brk'] for r in rows])
    z = np.zeros(len(y))
    cnt, keys, slots = W11.form_keys(lines)
    Xjp = W11.design(rows, keys, cnt, slots, pos=True, form=True, pair=pc)
    beta = L.fit_logit(Xjp, y, z, l2=1.0)
    f = W11.hazard_from(beta, keys, cnt, slots, pos=True, form=True, pair=pc)
    by_page = defaultdict(list)
    for li, p in enumerate(c['page_of']):
        by_page[p].extend(c['lines'][li])
    acc = []
    for seed in range(12):
        rng = random.Random(5000 + seed)
        gl = []
        for p in c['pages']:
            gl.extend(L.gen_hazard(by_page[p], f, rng))
        gl = [Ln for Ln in gl if Ln]
        sp = sandhi_profile(gl)
        acc.append(dict(inline=sp['inline']['gap'], cross=sp['cross']['gap'],
                        mi_cross=L.mi(M.cross_pairs(gl), L.lastg, L.firstg)))
    out['collocation'] = {k: statistics.mean([a[k] for a in acc]) for k in acc[0]}
    print('IT2a collocation in', round(out['collocation']['inline'], 4),
          'cross', round(out['collocation']['cross'], 4))
    save('e06_it2a', out)
    return out


# ---------------------------------------------------------------------------
# e07  the consolidated open list
# ---------------------------------------------------------------------------

def exp_open():
    """The shortest honest list of what no model in the repository reproduces,
    each with the number that shows it is open.  Numbers come from this lane's
    own runs where the file exists; the two phrase-stock figures are wave 13's
    and are labelled with their source."""
    gen = json.load(open(os.path.join(DATA, 'e03_generate.json')))
    col = json.load(open(os.path.join(DATA, 'e05_collocation.json')))
    real = gen['real']
    f1 = gen['models']['F1']['mean']
    f2 = gen['models']['F2']['mean']
    items = [
        dict(item='the type inventory and the hapax share',
             real=dict(types=real['types'], hapax=real['count']['hapax']),
             best=dict(name='F2, the character machine', types=f2['types'],
                       hapax=f2['count.hapax']),
             note='every arm of the character machine is 19 per cent over on types '
                  'and 0.05 over on hapax; wave 13 lane A needs a self-citation rate of '
                  '0.25 to reach 4,683 types, at which hapax is 0.591 and doubleton 0.164'),
        dict(item='the content of the phrase stock',
             real=dict(repeated_trigram_types=110, occurrences=240),
             best=dict(name='wave 13 M1b / M2 / M4', types_reproduced='0 or 1 of 110'),
             note='three generative mechanisms land on the count and reproduce none of the '
                  'material; the stock is carried, not generated (wave 13 lane B)'),
        dict(item='the line-length serial correlation within a page',
             real=dict(r=0.3442, null=0.2216, z=7.2),
             best=dict(name='F1 / F2', r=f1['run_r'], r2=f2['run_r']),
             note='every joint model in the branch sits at zero; wave 11 measured the '
                  'corpus value against a within-page shuffle null'),
        dict(item='the word-length distribution, seen as the line character width',
             real=dict(char_cv=real['char_cv']),
             best=dict(name='F2', char_cv=f2['char_cv']),
             note='the character model is 0.05 wide on a mean of 47.7 characters'),
        dict(item='the length-position ratio under the form table',
             real=dict(len_pos=real['len_pos_ratio']),
             best=dict(name='F2', len_pos=f2['len_pos_ratio']),
             note='a form table implemented by prefixing the character model costs the '
                  'line-final short-word profile; wave 12 S4 has the same 1.20'),
        dict(item='the distributional signal beyond form',
             real=dict(unrelated_collocation_bits=1.68),
             best=dict(name='23 real corpora', range='2.69 to 11.20'),
             note='wave 12 lane B: the manuscript is last of 25 on every distributional '
                  'measure; nothing in this branch models it'),
    ]
    save('e07_open', dict(items=items, closed=dict(
        line_layer='wave 12 S2', section_clustering='wave 13 lane A',
        doubleton_share='wave 13 lane A (0.120 against 0.109)',
        boundary_form_term='this lane: MI 0.211 of 0.261, sandhi 0.363 of 0.401',
        sandhi_line_scope='this lane: the cross gap is inside the independent-line-start null')))
    return items


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'instrument'
    {'instrument': exp_instrument, 'tables': exp_tables, 'generate': exp_generate,
     'oracle': exp_oracle, 'collocation': exp_collocation, 'it2a': exp_it2a,
     'open': exp_open}[what]()
