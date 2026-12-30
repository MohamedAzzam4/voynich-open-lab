#!/usr/bin/env python3
"""Wave 11 lane B: what is the -m word?  Experiments.

  desc   the class: size, frequency profile, sections, hands, endings, stems,
         the corrected one-per-line count, Currier A, the final-glyph table  (e01)
  gram   is the -m word's identity predictable from its line, better than a
         frequency-matched control word's?  held-out log-loss and a
         pair-excluded PMI permutation test, at lags 1 to 4                   (e02)
  swap   are the -m words interchangeable in their slot?  the swap test, with
         frequency-matched line-final controls                               (e03)
  real   the same form class in the 24 real corpora of the branch            (e04)
  nulls  break permutation, the paragraph effect held to line length, the
         gallows frame, the double-ended line                               (e05)
  it     every headline number on IT2a                                      (e06)

Usage: python3 w11run.py desc
       python3 w11run.py gram
       python3 w11run.py swap
       python3 w11run.py real
       python3 w11run.py nulls
       python3 w11run.py it
       python3 w11run.py tables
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
    if isinstance(x, (np.floating,)):
        return round(float(x), 6)
    if isinstance(x, (np.integer,)):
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


def get(which='ZL'):
    c = L.corpus(which)
    return c


# ---------------------------------------------------------------------------
# e01  the class
# ---------------------------------------------------------------------------

def exp_desc(which='ZL', name='e01_desc'):
    c = get(which)
    lines, page_of = c['lines'], c['page_of']
    n, k = L.type_tables(lines)
    mc = W.mclass(lines)
    opl = W.one_per_line(lines)
    out = dict(transcription=which, corpus=dict(
        lines=len(lines), tokens=sum(n.values()), types=len(n),
        line_final_slots=sum(k.values()),
        baseline=sum(k.values()) / sum(n.values())))
    out['class'] = dict(types=mc['types'], tokens=mc['tokens'],
                        line_final=mc['line_final'], rate=mc['rate'],
                        baseline=mc['baseline'], lift=mc['rate'] / mc['baseline'],
                        share_of_tokens=mc['share_of_tokens'],
                        share_of_line_ends=mc['share_of_line_ends'])
    out['one_per_line'] = opl
    # the interior remainder
    interior = [(i, w) for i, Ln in enumerate(lines) for w in Ln[:-1] if W.is_m(w)]
    pos = Counter(len(lines[i]) - j for i, Ln in enumerate(lines)
                  for j, w in enumerate(Ln) if W.is_m(w) and j < len(Ln) - 1)
    out['interior_m'] = dict(tokens=len(interior),
                             position_from_end=dict(sorted(pos.items())))
    # frequency profile
    out['bands'] = W.class_profile(lines)
    hap = sum(1 for t in n if W.is_m(t) and n[t] == 1)
    out['openness'] = dict(
        types=mc['types'], hapaxes=hap,
        hapax_share=hap / mc['types'],
        ttr=mc['types'] / mc['tokens'],
        top1=dict(sorted(((t, n[t]) for t in n if W.is_m(t)),
                         key=lambda x: -x[1])[:10]),
        top5_share=sum(sorted((n[t] for t in n if W.is_m(t)), reverse=True)[:5]) / mc['tokens'],
        top10_share=sum(sorted((n[t] for t in n if W.is_m(t)), reverse=True)[:10]) / mc['tokens'])
    # endings
    et = W.ending_table(lines, 1)
    eb = W.ending_table(lines, 2)
    out['final_glyph'] = {g: dict(n=v['n'], lf=v['lf'], rate=v['rate'],
                                  lift=v['rate'] / out['corpus']['baseline'])
                          for g, v in sorted(et.items(), key=lambda x: -x[1]['n'])}
    out['final_bigram'] = {b: dict(n=v['n'], lf=v['lf'], rate=v['rate'])
                           for b, v in sorted(eb.items(), key=lambda x: -x[1]['n'])
                           if v['n'] >= 20}
    # sections and hands
    def by(key, label):
        d = defaultdict(lambda: [0, 0, 0])
        for li, Ln in enumerate(lines):
            s = c[key][li]
            for j, w in enumerate(Ln):
                if W.is_m(w):
                    d[s][0] += 1
                    if j == len(Ln) - 1:
                        d[s][1] += 1
            d[s][2] += len(Ln)
        return {str(s): dict(m_tokens=v[0], m_line_final=v[1],
                             rate=(v[1] / v[0]) if v[0] else None,
                             tokens=v[2],
                             m_per_1000=1000 * v[0] / v[2])
                for s, v in sorted(d.items(), key=lambda x: str(x[0]))}
    out['by_section'] = by('sec_of', 'section')
    out['by_hand'] = by('hand_of', 'hand')
    # paragraph
    endp = c['endp_of']
    pf = [i for i in range(len(lines)) if endp[i]]
    ot = [i for i in range(len(lines)) if not endp[i]]
    out['paragraph'] = dict(
        para_final=dict(lines=len(pf),
                        ends_m=sum(1 for i in pf if W.is_m(lines[i][-1])) / len(pf),
                        tokens_per_line=statistics.mean(len(lines[i]) for i in pf)),
        other=dict(lines=len(ot),
                   ends_m=sum(1 for i in ot if W.is_m(lines[i][-1])) / len(ot),
                   tokens_per_line=statistics.mean(len(lines[i]) for i in ot)))
    # stems: is -m an ending on a stem that the corpus also uses with other
    # endings?  Control matched on frequency and on glyph length, because both
    # move the answer; and a second control restricted to endings that are not
    # themselves in the ending list, which is the fair comparison for -m.
    rng = random.Random(5)
    mt = [t for t in n if W.is_m(t)]
    pool = defaultdict(list)
    pool_ns = defaultdict(list)
    for t in n:
        if W.is_m(t):
            continue
        pool[(W.band(n[t]), L.glen(t))].append(t)
        if t[-1] not in 'yrlnsdo':
            pool_ns[(W.band(n[t]), L.glen(t))].append(t)
    def reps_of(fn, which_pool):
        vals = []
        for _ in range(300):
            picks = []
            for t in mt:
                cand = which_pool.get((W.band(n[t]), L.glen(t)))
                if cand:
                    picks.append(rng.choice(cand))
            if picks:
                vals.append(sum(1 for u in picks if fn(u)) / len(picks))
        return statistics.mean(vals), statistics.stdev(vals)
    out['stems'] = dict(
        stem_exists=sum(1 for t in mt if t[:-1] in n) / len(mt),
        family_exists=sum(1 for t in mt if W.family(n, t)) / len(mt),
        family_by_ending={e: sum(1 for t in mt if t[:-1] + e in n and t[:-1] + e != t) / len(mt)
                          for e in W.ENDS},
        by_final_glyph={g: dict(types=sum(1 for t in n if t.endswith(g)),
                                family=sum(1 for t in n if t.endswith(g) and W.family(n, t)) /
                                max(1, sum(1 for t in n if t.endswith(g))))
                        for g in 'ymnlrsdo'})
    for label, fn, pl in (('stem', lambda u: u[:-1] in n, pool),
                          ('family', lambda u: W.family(n, u), pool),
                          ('family_nonend', lambda u: W.family(n, u), pool_ns)):
        mu, sd = reps_of(fn, pl)
        out['stems']['control_' + label] = mu
        out['stems']['control_' + label + '_sd'] = sd
    save(name, out)
    csv('class_bands_' + which,
        ['band', 'types', 'tokens', 'line_final', 'rate'],
        [[b['band'], b['types'], b['tokens'], b['line_final'], b['rate']]
         for b in out['bands']])
    csv('final_glyph_' + which,
        ['glyph', 'n', 'line_final', 'rate', 'lift'],
        [[g, v['n'], v['lf'], v['rate'], v['lift']]
         for g, v in out['final_glyph'].items()])
    return out


def exp_currier_a():
    """The -m law in Currier A, which the branch has never measured."""
    pz, oz = L.parse_marks(L.ZL)
    meta = {k: dict(lang=p['lang']) for k, p in pz.items()}
    out = {}
    for lang in ('A', 'B'):
        lines = []
        for k in oz:
            if meta[k]['lang'] != lang:
                continue
            for Ln in pz[k]['lines']:
                if Ln['typ'] == 'P' and Ln['words']:
                    lines.append(Ln['words'])
        n, k = L.type_tables(lines)
        mt = [t for t in n if W.is_m(t)]
        tk = sum(n[t] for t in mt)
        fi = sum(k[t] for t in mt)
        one = end = 0
        for Ln in lines:
            idx = [i for i, w in enumerate(Ln) if W.is_m(w)]
            if len(idx) == 1:
                one += 1
                if idx[0] == len(Ln) - 1:
                    end += 1
        base = sum(k.values()) / sum(n.values())
        out[lang] = dict(lines=len(lines), tokens=sum(n.values()), types=len(n),
                         m_types=len(mt), m_tokens=tk, m_line_final=fi,
                         rate=(fi / tk) if tk else None, baseline=base,
                         lift=(fi / tk) / base if tk else None,
                         lines_with_one=one, ending_at_it=end,
                         one_rate=(end / one) if one else None,
                         hapax_share=(sum(1 for t in mt if n[t] == 1) / len(mt)) if mt else None)
    save('e01b_currierA', out)
    return out


# ---------------------------------------------------------------------------
# pair-excluded PMI tables
# ---------------------------------------------------------------------------

def pmi_tables_excl(lines, page_of, exclude_lines):
    """PMI counts with every boundary belonging to an evaluated line removed, so
    that the real pairing of a word to its line carries no advantage over a
    permuted one: neither is attested in the table."""
    uni, bi = Counter(), Counter()
    for Ln in lines:
        for w in Ln:
            uni[w] += 1
    for li, Ln in enumerate(lines):
        if li in exclude_lines:
            continue
        for j in range(1, len(Ln)):
            bi[(Ln[j - 1], Ln[j])] += 1
        if li + 1 < len(lines) and page_of[li + 1] == page_of[li]:
            bi[(Ln[-1], lines[li + 1][0])] += 1
    N = sum(uni.values())
    return uni, bi, N


def pmi(uni, bi, N, u, w):
    cuw = bi.get((u, w), 0)
    cu = uni.get(u, 0)
    cw = uni.get(w, 0)
    if cu <= 0 or cw <= 0 or N <= 0:
        return 0.0
    V = len(uni) + 1
    p_cond = (cuw + 0.5) / (cu + 0.5 * V)
    p_marg = (cw + 0.5) / (N + 0.5 * V)
    return math.log2(p_cond / p_marg)


# ---------------------------------------------------------------------------
# e02  is the identity predictable from the line?
# ---------------------------------------------------------------------------

def control_tokens(lines, rng, ending=None, exclude_m=True):
    """A real line-final token of another word, in its own line, with the type
    frequency of the -m token it replaces."""
    n, _ = L.type_tables(lines)
    fin = W.line_final_tokens(lines)
    mset = [(i, w) for i, w in fin if W.is_m(w)]
    pool = defaultdict(list)
    for i, w in fin:
        if exclude_m and W.is_m(w):
            continue
        if ending is not None and not w.endswith(ending):
            continue
        pool[W.band(n[w])].append((i, w))
    for b in pool:
        pool[b].sort()
    out = []
    for i, w in mset:
        cand = pool.get(W.band(n[w]))
        if cand:
            out.append(cand[rng.randrange(len(cand))])
    return out


def lag_profile(lines, page_of, prev, nxt, pairs, uni, bi, N, lag):
    vals = []
    for li, w in pairs:
        if len(prev[li]) < lag:
            continue
        vals.append(pmi(uni, bi, N, prev[li][-lag], w))
    return vals


def exp_gram(which='ZL', name='e02_gram'):
    """Is the -m word's identity predictable from its line, better than a
    frequency-matched control word's?

    The PMI table for each arm excludes every boundary of that arm's own lines,
    so that the real pairing of a word to its line carries no advantage over a
    permuted one.  Without that exclusion the test is worthless: an arm whose
    own boundaries are in the table scores at z = +66 and an arm whose are not
    scores at z = +1.
    """
    c = get(which)
    lines, page_of = c['lines'], c['page_of']
    prev, nxt = W.context_sets(lines, page_of)
    mset = [(i, w) for i, w in W.line_final_tokens(lines) if W.is_m(w)]
    models, assign = W.build_models(lines, page_of, folds=5)

    rng = random.Random(101)
    arms = {'m': mset}
    for tag, ending in (('any', None), ('y', 'y'), ('l', 'l'), ('n', 'n'), ('r', 'r')):
        arms['ctrl_' + tag] = control_tokens(lines, rng, ending=ending)
    # a positive control: interior tokens, where the corpus does have a boundary
    # dependency.  Same number of tokens, same instrument.
    interior = [(i, Ln[j]) for i, Ln in enumerate(lines) for j in range(1, len(Ln) - 1)]
    rng2 = random.Random(202)
    arms['interior'] = [interior[rng2.randrange(len(interior))] for _ in range(len(mset))]

    out = dict(transcription=which, arms={}, lags={}, bag={}, heldout={},
               pred_glyph={})
    for tag, pairs in arms.items():
        uni, bi, N = pmi_tables_excl(lines, page_of, set(i for i, w in pairs))
        def prof(pairs, lag):
            return [pmi(uni, bi, N, prev[li][-lag], w) for li, w in pairs
                    if len(prev[li]) >= lag]
        def perm(lag, reps=400, seed=13):
            r = random.Random(seed)
            obs = prof(pairs, lag)
            lis = [i for i, w in pairs]
            ws = [w for i, w in pairs]
            dist = []
            for _ in range(reps):
                sh = ws[:]
                r.shuffle(sh)
                dist.append(statistics.mean(prof(list(zip(lis, sh)), lag)))
            mu, sd = statistics.mean(dist), statistics.stdev(dist)
            return dict(obs=statistics.mean(obs), perm=mu, sd=sd,
                        delta=statistics.mean(obs) - mu,
                        z=(statistics.mean(obs) - mu) / sd if sd else None)
        out['lags'][tag] = {lag: perm(lag) for lag in (1, 2, 3, 4)}
        def bag(pairs):
            vals = []
            for li, w in pairs:
                if prev[li]:
                    vals.append(statistics.mean(pmi(uni, bi, N, u, w) for u in prev[li]))
            return vals
        r = random.Random(19)
        obs = bag(pairs)
        lis = [i for i, w in pairs]
        ws = [w for i, w in pairs]
        dist = []
        for _ in range(300):
            sh = ws[:]
            r.shuffle(sh)
            dist.append(statistics.mean(bag(list(zip(lis, sh)))))
        mu, sd = statistics.mean(dist), statistics.stdev(dist)
        out['bag'][tag] = dict(obs=statistics.mean(obs), perm=mu, sd=sd,
                               delta=statistics.mean(obs) - mu,
                               z=(statistics.mean(obs) - mu) / sd if sd else None)
        def predglyph(pairs):
            cnt = Counter()
            for li, w in pairs:
                if prev[li]:
                    cnt[L.lastg(prev[li][-1])] += 1
            tot = sum(cnt.values())
            return {g: cc / tot for g, cc in cnt.most_common(8)}
        out['pred_glyph'][tag] = predglyph(pairs)
    allc = Counter()
    for Ln in lines:
        for j in range(1, len(Ln)):
            allc[L.lastg(Ln[j - 1])] += 1
    tot = sum(allc.values())
    out['pred_glyph']['all_pairs'] = {g: cc / tot for g, cc in allc.most_common(8)}

    # held-out trigram log-loss, paired against each control arm
    def fits(pairs):
        return [W.token_fit(models, assign, lines, page_of, i) for i, w in pairs]
    f_m = fits(mset)
    out['heldout']['m'] = dict(mean=statistics.mean(f_m), sd=statistics.stdev(f_m),
                               n=len(f_m))
    for tag in ('any', 'y', 'l', 'n', 'r'):
        diffs = []
        means = []
        for _ in range(40):
            d = control_tokens(lines, random.Random(hash(tag) % 1000 + _), ending=None if tag == 'any' else tag)
            f_c = fits(d)
            diffs.append(statistics.mean(f_m) - statistics.mean(f_c))
            means.append(statistics.mean(f_c))
        out['heldout']['ctrl_' + tag] = dict(
            mean=statistics.mean(means), paired_diff=statistics.mean(diffs),
            paired_sd=statistics.stdev(diffs))
    save(name, out)
    return out


# ---------------------------------------------------------------------------
# e03  the swap test
# ---------------------------------------------------------------------------

def exp_swap(which='ZL', name='e03_swap'):
    """Are the -m words interchangeable in a slot?

    Each arm gets a PMI table with its own lines' boundaries removed, so the real
    assignment carries no advantage over the permuted one.  The statistic is the
    mean association of the evaluated word with its left neighbour and its right
    neighbour (for a line-final word, the first word of the next line).

    The interior arm is the positive control: interior words are context-bound in
    this corpus, so the instrument must find a large swap cost there for a small
    one in the -m arm to mean anything.
    """
    c = get(which)
    lines, page_of = c['lines'], c['page_of']
    mset = [(i, len(Ln) - 1) for i, Ln in enumerate(lines) if W.is_m(Ln[-1])]
    mset = [(i, j) for i, j in mset]
    rng = random.Random(211)
    arms = {'m': mset}
    for tag, ending in (('any', None), ('y', 'y'), ('l', 'l'), ('n', 'n')):
        fin = W.line_final_tokens(lines)
        n, _ = L.type_tables(lines)
        mt = [(i, w) for i, w in fin if W.is_m(w)]
        pool = defaultdict(list)
        for i, w in fin:
            if W.is_m(w):
                continue
            if ending is not None and not w.endswith(ending):
                continue
            pool[W.band(n[w])].append((i, len(lines[i]) - 1))
        for bb in pool:
            pool[bb].sort()
        arms['ctrl_' + tag] = [pool[W.band(n[w])][rng.randrange(len(pool[W.band(n[w])]))]
                               for i, w in mt if pool.get(W.band(n[w]))]
    interior = [(i, j) for i, Ln in enumerate(lines) for j in range(1, len(Ln) - 1)]
    r2 = random.Random(303)
    arms['interior'] = [interior[r2.randrange(len(interior))] for _ in range(len(mset))]

    def run(pairs, reps=400, seed=23):
        uni, bi, N = pmi_tables_excl(lines, page_of, set(i for i, j in pairs))
        def fit(li, j):
            w = lines[li][j]
            left = pmi(uni, bi, N, lines[li][j - 1], w) if j > 0 else 0.0
            if j + 1 < len(lines[li]):
                right = pmi(uni, bi, N, w, lines[li][j + 1])
            elif li + 1 < len(lines) and page_of[li + 1] == page_of[li]:
                right = pmi(uni, bi, N, w, lines[li + 1][0])
            else:
                right = 0.0
            return left, right
        def total(pp):
            v = [fit(li, j) for li, j in pp]
            return dict(left=statistics.mean(x[0] for x in v),
                        right=statistics.mean(x[1] for x in v),
                        both=statistics.mean(x[0] + x[1] for x in v))
        r = random.Random(seed)
        obs = total(pairs)
        slots = [(li, j) for li, j in pairs]
        words = [lines[li][j] for li, j in pairs]
        # permute the words over the slots: build a fake line view is not possible,
        # so score the association of word w with the neighbours of slot (li, j)
        def total_words(assign):
            v = []
            for (li, j), w in zip(slots, assign):
                left = pmi(uni, bi, N, lines[li][j - 1], w) if j > 0 else 0.0
                if j + 1 < len(lines[li]):
                    right = pmi(uni, bi, N, w, lines[li][j + 1])
                elif li + 1 < len(lines) and page_of[li + 1] == page_of[li]:
                    right = pmi(uni, bi, N, w, lines[li + 1][0])
                else:
                    right = 0.0
                v.append((left, right))
            return dict(left=statistics.mean(x[0] for x in v),
                        right=statistics.mean(x[1] for x in v),
                        both=statistics.mean(x[0] + x[1] for x in v))
        obs = total_words(words)
        dist = defaultdict(list)
        for _ in range(reps):
            sh = words[:]
            r.shuffle(sh)
            t = total_words(sh)
            for k in t:
                dist[k].append(t[k])
        out = {}
        for k in obs:
            mu, sd = statistics.mean(dist[k]), statistics.stdev(dist[k])
            out[k] = dict(obs=obs[k], perm=mu, sd=sd, delta=obs[k] - mu,
                          z=(obs[k] - mu) / sd if sd else None)
        rr = random.Random(seed + 1)
        pw = []
        for _ in range(2000):
            x, y = rr.sample(range(len(slots)), 2)
            (i1, j1), (i2, j2) = slots[x], slots[y]
            def sc(sl, w):
                li, j = sl
                left = pmi(uni, bi, N, lines[li][j - 1], w) if j > 0 else 0.0
                if j + 1 < len(lines[li]):
                    right = pmi(uni, bi, N, w, lines[li][j + 1])
                elif li + 1 < len(lines) and page_of[li + 1] == page_of[li]:
                    right = pmi(uni, bi, N, w, lines[li + 1][0])
                else:
                    right = 0.0
                return left + right
            base = sc(slots[x], words[x]) + sc(slots[y], words[y])
            swapped = sc(slots[x], words[y]) + sc(slots[y], words[x])
            pw.append(base - swapped)
        out['pairwise'] = dict(mean=statistics.mean(pw), sd=statistics.stdev(pw),
                               share_positive=sum(1 for v in pw if v > 1e-9) / len(pw),
                               share_zero=sum(1 for v in pw if abs(v) <= 1e-9) / len(pw),
                               share_negative=sum(1 for v in pw if v < -1e-9) / len(pw))
        return out
    out = dict(transcription=which, arms={})
    for tag, pairs in arms.items():
        out['arms'][tag] = run(pairs)
        print(tag, {k: (round(v['delta'], 3), round(v['z'], 2))
                    for k, v in out['arms'][tag].items() if k != 'pairwise'},
              'pairwise', round(out['arms'][tag]['pairwise']['mean'], 3),
              round(out['arms'][tag]['pairwise']['share_positive'], 3))
    save(name, out)
    return out


# ---------------------------------------------------------------------------
# e04  the real corpora
# ---------------------------------------------------------------------------

def class_rows(lines, width, min_types, share_lo=0.015, share_hi=1.0):
    """Every final-string class of the given width, with its type count."""
    tot = sum(len(x) for x in lines)
    nfin = len(lines)
    baseline = nfin / tot
    n, k = L.type_tables(lines)
    tot_c, fin_c, hap = Counter(), Counter(), Counter()
    types = defaultdict(set)
    for Ln in lines:
        for j, w in enumerate(Ln):
            key = w[-width:] if len(w) >= width else w
            tot_c[key] += 1
            types[key].add(w)
            if n[w] == 1:
                hap[key] += 1
            if j == len(Ln) - 1:
                fin_c[key] += 1
    rows = []
    for key in tot_c:
        if len(types[key]) < min_types or tot_c[key] < 300:
            continue
        if not (share_lo <= tot_c[key] / tot <= share_hi):
            continue
        one = end = 0
        for Ln in lines:
            idx = [i for i, w in enumerate(Ln)
                   if (w[-width:] if len(w) >= width else w) == key]
            if len(idx) == 1:
                one += 1
                if idx[0] == len(Ln) - 1:
                    end += 1
        rows.append(dict(ending=key, tokens=tot_c[key], types=len(types[key]),
                         hapax_share=hap[key] / len(types[key]),
                         lf=fin_c[key], rate=fin_c[key] / tot_c[key],
                         lift=(fin_c[key] / tot_c[key]) / baseline,
                         one_per_line=one, one_rate=(end / one) if one else None,
                         share_of_line_ends=fin_c[key] / nfin))
    return baseline, rows


def exp_real():
    out = dict(corpora={}, manuscript={})
    mc = get('ZL')
    base, rows = class_rows(mc['lines'], 1, 50)
    _, rows2 = class_rows(mc['lines'], 2, 50)
    _, rows1m = class_rows(mc['lines'], 1, 50, 0.015, 0.040)
    _, rows2m = class_rows(mc['lines'], 2, 50, 0.015, 0.040)
    out['manuscript'] = dict(
        corpus='manuscript', tokens=sum(len(x) for x in mc['lines']),
        lines=len(mc['lines']), baseline=base,
        letter=max(rows, key=lambda r: r['lift']),
        bigram=max(rows2, key=lambda r: r['lift']),
        letter_matched=max(rows1m, key=lambda r: r['lift']),
        bigram_matched=max(rows2m, key=lambda r: r['lift']),
        letter_unrestricted=max(class_rows(mc['lines'], 1, 1)[1], key=lambda r: r['lift']))
    tags = L.all_real()
    for tag in tags:
        lines = L.load_real(tag)
        base1, rows1 = class_rows(lines, 1, 50)
        base2, rows2 = class_rows(lines, 2, 50)
        base1u, rows1u = class_rows(lines, 1, 1)
        best1 = max(rows1, key=lambda r: r['lift']) if rows1 else None
        best2 = max(rows2, key=lambda r: r['lift']) if rows2 else None
        bestu = max(rows1u, key=lambda r: r['lift']) if rows1u else None
        _, rows1m = class_rows(lines, 1, 50, 0.015, 0.040)
        _, rows2m = class_rows(lines, 2, 50, 0.015, 0.040)
        out['corpora'][tag] = dict(tokens=sum(len(x) for x in lines), lines=len(lines),
                                   baseline=base1, letter=best1, bigram=best2,
                                   letter_matched=max(rows1m, key=lambda r: r['lift']) if rows1m else None,
                                   bigram_matched=max(rows2m, key=lambda r: r['lift']) if rows2m else None,
                                   letter_unrestricted=bestu,
                                   n_letters=len(rows1), n_bigrams=len(rows2))
        print(tag, 'letter', best1 and (best1['ending'], round(best1['lift'], 2)),
              'bigram', best2 and (best2['ending'], round(best2['lift'], 2)),
              'unrestricted', bestu and (bestu['ending'], round(bestu['lift'], 2)))
    save('e04_real', out)
    hdr = ['corpus', 'tokens', 'lines', 'baseline', 'best_letter', 'letter_types',
           'letter_hapax_share', 'letter_rate', 'letter_lift', 'letter_one_rate',
           'letter_share_of_ends', 'best_bigram', 'bigram_types', 'bigram_rate',
           'bigram_lift', 'bigram_one_rate', 'matched_letter', 'matched_letter_lift',
           'matched_bigram', 'matched_bigram_lift']
    rows = []
    def mkrow(tag, v, M=None):
        a = v['letter'] or {}
        b = v['bigram'] or {}
        lm = (M or v).get('letter_matched') or {}
        bm = (M or v).get('bigram_matched') or {}
        return [tag, v['tokens'], v['lines'], v['baseline'],
                a.get('ending'), a.get('types'), a.get('hapax_share'),
                a.get('rate'), a.get('lift'), a.get('one_rate'),
                a.get('share_of_line_ends'),
                b.get('ending'), b.get('types'), b.get('rate'), b.get('lift'),
                b.get('one_rate'), lm.get('ending'), lm.get('lift'),
                bm.get('ending'), bm.get('lift')]
    rows.append(mkrow('manuscript', out['manuscript'], out['manuscript']))
    for tag, v in out['corpora'].items():
        rows.append(mkrow(tag, v))
    csv('real_ending_classes', hdr, rows)
    return out


# ---------------------------------------------------------------------------
# e05  nulls
# ---------------------------------------------------------------------------

def exp_nulls(which='ZL', name='e05_nulls'):
    c = get(which)
    lines, page_of = c['lines'], c['page_of']
    n, k = L.type_tables(lines)
    out = {}
    # 1. break permutation inside each page: keep the page's token stream and its
    #    line-length sequence, move the boundaries
    pages = defaultdict(list)
    for li, p in enumerate(page_of):
        pages[p].append(li)
    rng = random.Random(37)
    dist = []
    for rep in range(200):
        mfin = 0
        mtok = 0
        for p, idx in pages.items():
            toks = [w for li in idx for w in lines[li]]
            lens = [len(lines[li]) for li in idx]
            tot = len(toks)
            off = rng.randrange(tot)
            flat = toks[off:] + toks[:off]
            at = 0
            for ln in lens:
                if at + ln > tot:
                    break
                mfin += 1 if flat[at + ln - 1].endswith('m') else 0
                at += ln
            mtok += sum(1 for w in toks if w.endswith('m'))
        dist.append(mfin / mtok)
    real = sum(k[t] for t in n if W.is_m(t)) / sum(n[t] for t in n if W.is_m(t))
    out['break_permutation'] = dict(real=real, null_mean=statistics.mean(dist),
                                    null_sd=statistics.stdev(dist),
                                    z=(real - statistics.mean(dist)) / statistics.stdev(dist))
    # 2. the paragraph effect, held to line length (Mantel-Haenszel)
    endp = c['endp_of']
    strata = defaultdict(lambda: dict(para=[0, 0], other=[0, 0]))   # [not m, m]
    for li, Ln in enumerate(lines):
        sk = min(len(Ln), 11)
        which = 'para' if endp[li] else 'other'
        strata[sk][which][1 if W.is_m(Ln[-1]) else 0] += 1
    num = den = 0.0
    for sk, d in strata.items():
        pa, pb = d['para']
        oa, ob = d['other']
        tot = pa + pb + oa + ob
        if tot == 0:
            continue
        num += pb * oa / tot
        den += pa * ob / tot
    crude_para = sum(1 for i in range(len(lines)) if endp[i] and W.is_m(lines[i][-1])) / max(1, sum(1 for i in range(len(lines)) if endp[i]))
    crude_other = sum(1 for i in range(len(lines)) if not endp[i] and W.is_m(lines[i][-1])) / max(1, sum(1 for i in range(len(lines)) if not endp[i]))
    out['paragraph'] = dict(
        crude=dict(para=crude_para, other=crude_other,
                   odds_ratio=(crude_para / (1 - crude_para)) / (crude_other / (1 - crude_other))),
        mh_odds_ratio=num / den if den else None,
        strata={str(sk): d for sk, d in sorted(strata.items())})
    # 3. the gallows frame: does the line open and close on the two marked forms?
    tab = Counter()
    for Ln in lines:
        tab[(L.onset(Ln[0]) == 'G', W.is_m(Ln[-1]))] += 1
    def p_end_m(g):
        a = tab[(g, True)]
        return a / (a + tab[(g, False)])
    obs = p_end_m(True) - p_end_m(False)
    starts = [L.onset(Ln[0]) == 'G' for Ln in lines]
    ends = [W.is_m(Ln[-1]) for Ln in lines]
    rng2 = random.Random(41)
    perm = []
    for _ in range(500):
        sh = starts[:]
        rng2.shuffle(sh)
        t = Counter((g, e) for g, e in zip(sh, ends))
        perm.append(t[(True, True)] / (t[(True, True)] + t[(True, False)])
                    - t[(False, True)] / (t[(False, True)] + t[(False, False)]))
    out['gallows_frame'] = dict(
        p_end_m_gallows_start=p_end_m(True), p_end_m_other=p_end_m(False),
        diff=obs, perm_sd=statistics.stdev(perm),
        z=(obs - statistics.mean(perm)) / statistics.stdev(perm),
        table={str(k): v for k, v in tab.items()})
    # 4. the -y end, for contrast
    tab2 = Counter()
    for Ln in lines:
        tab2[(L.onset(Ln[0]) == 'G', Ln[-1].endswith('y'))] += 1
    out['gallows_frame_y'] = {str(k): v for k, v in tab2.items()}
    # 5. where the interior -m tokens sit
    out['interior_positions'] = dict(Counter(
        len(Ln) - j for Ln in lines for j, w in enumerate(Ln)
        if W.is_m(w) and j < len(Ln) - 1))
    # 6. the first line of a page
    first = [i for i in range(len(lines)) if i == 0 or page_of[i] != page_of[i - 1]]
    out['page_first_line'] = dict(
        n=len(first), ends_m=sum(1 for i in first if W.is_m(lines[i][-1])) / len(first),
        mean_len=statistics.mean(len(lines[i]) for i in first),
        other_mean_len=statistics.mean(len(lines[i]) for i in range(len(lines))
                                       if i not in set(first)))
    save(name, out)
    return out


# ---------------------------------------------------------------------------
# e07  the family detail, and the relation to wave 9's class
# ---------------------------------------------------------------------------

def exp_misc(which='ZL', name='e07_misc'):
    c = get(which)
    lines = c['lines']
    n, k = L.type_tables(lines)
    out = dict(transcription=which)
    fam = {}
    for e in ('am', 'om', 'im', 'ym', 'lm', 'gm', 'dm'):
        ts = [t for t in n if t.endswith(e) and (e != 'm')]
        tk = sum(n[t] for t in ts)
        fam[e] = dict(types=len(ts), tokens=tk, line_final=sum(k[t] for t in ts),
                      rate=(sum(k[t] for t in ts) / tk) if tk else None)
    out['family'] = fam
    out['family_share'] = {e: v['tokens'] / sum(x['tokens'] for x in fam.values())
                           for e, v in fam.items()}
    # wave 9's class
    cls = [t for t in n if k[t] / n[t] >= 0.5]
    mt = [t for t in n if W.is_m(t)]
    out['wave9_class'] = dict(
        types=len(cls), m_types_in_class=sum(1 for t in mt if t in set(cls)),
        m_share_of_class=sum(1 for t in mt if t in set(cls)) / len(cls),
        class_share_of_line_ends=sum(k[t] for t in cls) / sum(k.values()),
        m_share_of_line_ends=sum(k[t] for t in mt) / sum(k.values()))
    # length and hapax profile of line-final -m tokens
    fin_m = [Ln[-1] for Ln in lines if W.is_m(Ln[-1])]
    fin_o = [Ln[-1] for Ln in lines if not W.is_m(Ln[-1])]
    out['length'] = dict(m_mean=statistics.mean(len(w) for w in fin_m),
                         other_mean=statistics.mean(len(w) for w in fin_o),
                         m_hapax_share=sum(1 for w in fin_m if n[w] == 1) / len(fin_m),
                         other_hapax_share=sum(1 for w in fin_o if n[w] == 1) / len(fin_o))
    # the same word used both line-finally and interiorly
    both = [t for t in mt if 0 < k[t] < n[t]]
    out['mixed_use'] = dict(types=len(both), tokens=sum(n[t] for t in both),
                            tokens_line_final=sum(k[t] for t in both),
                            tokens_interior=sum(n[t] - k[t] for t in both))
    save(name, out)
    return out


# ---------------------------------------------------------------------------
# tables
# ---------------------------------------------------------------------------

def exp_tables():
    c = get('ZL')
    lines = c['lines']
    n, k = L.type_tables(lines)
    rows = []
    for t in sorted((t for t in n if W.is_m(t)), key=lambda x: (-n[x], x)):
        rows.append([t, n[t], k[t], round(k[t] / n[t], 4)])
    csv('m_types', ['type', 'tokens', 'line_final', 'rate'], rows)
    print('wrote m_types.csv', len(rows), 'rows')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'desc'
    if cmd == 'desc':
        exp_desc('ZL')
        exp_currier_a()
        exp_tables()
    elif cmd == 'gram':
        exp_gram('ZL')
    elif cmd == 'swap':
        exp_swap('ZL')
    elif cmd == 'real':
        exp_real()
    elif cmd == 'misc':
        exp_misc('ZL')
    elif cmd == 'nulls':
        exp_nulls('ZL')
    elif cmd == 'it':
        exp_desc('IT', 'e06_it_desc')
        exp_gram('IT', 'e06_it_gram')
        exp_swap('IT', 'e06_it_swap')
        exp_nulls('IT', 'e06_it_nulls')
        exp_misc('IT', 'e06_it_misc')
    else:
        raise SystemExit('unknown command %s' % cmd)
