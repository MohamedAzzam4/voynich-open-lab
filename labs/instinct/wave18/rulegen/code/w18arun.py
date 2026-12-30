#!/usr/bin/env python3
"""Wave 18 lane A: the experiments behind the report.

  e01  wave 12's published numbers reproduced, and the same two arms re-read
       with the exact E: raw, null, excess, and which pairs the five-shuffle
       expectation recorded as zero
  e02  the five rungs, both arms, both transcriptions: iid, section, page,
       line, edge
  e03  the cross-corpus frame: every corpus's own generator, at the iid and
       line rungs, so the manuscript's ratio has a range to sit in
  e04  the generator's own seed spread, which is the width of the arm
  e05  controls: threshold, distance, form class, and the line geometry
  e06  the sentences this forces the branch to withdraw, with the numbers
  t    rebuild every CSV table from the data files

Usage: python3 w18arun.py e01 [n_from] [n_to]
Every experiment resumes: a corpus already in the file is skipped.
"""
import json
import os
import statistics
import sys

import w18alib as A
import w17blib as B
import w12lib as W

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = A.DATA
TAB = A.TAB


# ---------------------------------------------------------------------------
# e01  the published numbers, and the same arms under the exact E
# ---------------------------------------------------------------------------

def exp_e01():
    res = A.load('e01_reproduce')
    res['_check_manu'] = A.check_manu()
    for tag in A.MANU:
        for arm in ('real', 'rulegen'):
            key = '%s/%s' % (tag, arm)
            if key in res:
                continue
            S = A.prep_gen(tag, arm, 1)
            pub = A.published_arm(tag, arm)
            # wave 12's own function, same settings, d = 1 only
            dp = W.dist_profile(S['lines'], dists=(1,), cmin=5, reps=5, thr=5)
            rep = dp['rows'][0]['unrel']
            O = B.counts(S, 1)
            Ex = B.E_iid(S, 1)
            E5 = A.e5_expectation(S, seed=11, reps=5)
            E5b = A.e5_expectation(S, seed=1, reps=5)
            un = S['unrel']
            raw = B.wpm(O[un], Ex[un])
            nul = [B.wpm(B.counts(dict(S, lines=B.shuffle_iid(S, 5 + r)), 1)[un], Ex[un])
                   for r in range(40)]
            res[key] = dict(
                published=pub,
                reproduced=dict(assoc=rep['assoc'], null=rep['null'],
                                excess=rep['excess'],
                                matches_published=(abs(rep['excess'] - pub['excess']) < 1e-6
                                                   and abs(rep['assoc'] - pub['assoc']) < 1e-6)),
                exact=dict(raw=raw, null=statistics.mean(nul),
                           null_sd=statistics.pstdev(nul),
                           excess=raw - statistics.mean(nul), reps=40,
                           e5_raw=B.wpm(O[un], E5[un]),
                           e5_null=rep['null'],
                           e5_excess=rep['excess']),
                buckets=A.buckets(S, E5b, Ex),
                buckets_seed11=A.buckets(S, E5, Ex),
                n=S['n'], lines=len(S['lines']),
                tokens=sum(len(x) for x in S['lines']),
                mean_line=statistics.mean(len(x) for x in S['lines']),
                attested=int(((O >= 5) & un).sum()),
                mass=float(O[(O >= 5) & un].sum()))
            r = res[key]
            print('%-18s pub %.3f (null %.3f)  exact %.3f (null %.3f sd %.3f)  '
                  'excess %.3f  zero-E pairs %d share %.3f' % (
                      key, r['published']['excess'], r['published']['null'],
                      r['exact']['raw'], r['exact']['null'], r['exact']['null_sd'],
                      r['exact']['excess'], r['buckets']['zero']['pairs'],
                      r['buckets']['zero']['share_published'] or 0.0))
            A.save('e01_reproduce', res)
    tab_e01(res)


def tab_e01(res=None):
    res = res or A.load('e01_reproduce')
    rows = []
    for tag in A.MANU:
        for arm in ('real', 'rulegen'):
            key = '%s/%s' % (tag, arm)
            if key not in res:
                continue
            r = res[key]
            rows.append(dict(corpus=tag, arm=arm, n=r['n'], lines=r['lines'],
                             tokens=r['tokens'], mean_line=r['mean_line'],
                             attested=r['attested'], mass=r['mass'],
                             pub_raw=r['published']['assoc'],
                             pub_null=r['published']['null'],
                             pub_excess=r['published']['excess'],
                             exact_raw=r['exact']['raw'],
                             exact_null=r['exact']['null'],
                             exact_null_sd=r['exact']['null_sd'],
                             exact_excess=r['exact']['excess'],
                             zero_pairs=r['buckets']['zero']['pairs'],
                             zero_share=r['buckets']['zero']['share_published'],
                             zero_mass=r['buckets']['zero']['mass']))
    A.table('t01_reproduce', rows,
            ['corpus', 'arm', 'n', 'lines', 'tokens', 'mean_line', 'attested',
             'mass', 'pub_raw', 'pub_null', 'pub_excess', 'exact_raw',
             'exact_null', 'exact_null_sd', 'exact_excess', 'zero_pairs',
             'zero_share', 'zero_mass'])


# ---------------------------------------------------------------------------
# e02  the five rungs, both arms
# ---------------------------------------------------------------------------

def exp_e02(lo=0, hi=99):
    res = A.load('e02_chain')
    keys = ['%s/%s' % (t, a) for t in A.MANU for a in ('real', 'rulegen')]
    for key in keys[lo:hi]:
        if key in res:
            continue
        tag, arm = key.split('/')
        S = A.prep_gen(tag, arm, 1)
        ch200 = A.chain(S, reps=200)
        ch40 = A.chain(S, reps=40)
        res[key] = dict(n=S['n'], lines=len(S['lines']),
                        tokens=sum(len(x) for x in S['lines']),
                        mean_line=statistics.mean(len(x) for x in S['lines']),
                        rungs=ch200, rungs40=ch40)
        print('%-18s ' % key + '  '.join('%s %.3f' % (r['rung'], r['excess'])
                                         for r in ch200))
        A.save('e02_chain', res)
    tab_e02(res)


def tab_e02(res=None):
    res = res or A.load('e02_chain')
    rows = []
    for key in ['%s/%s' % (t, a) for t in A.MANU for a in ('real', 'rulegen')]:
        if key not in res:
            continue
        tag, arm = key.split('/')
        for r in res[key]['rungs']:
            rows.append(dict(corpus=tag, arm=arm, rung=r['rung'], d=r['d'],
                             thr=r['thr'], reps=r['reps'], raw=r['raw'],
                             null=r['null'], null_sd=r['null_sd'],
                             excess=r['excess'], attested=r['attested'],
                             mass=r['mass'], z=r['excess'] / r['null_sd']
                             if r['null_sd'] else None))
    A.table('t02_chain', rows,
            ['corpus', 'arm', 'rung', 'd', 'thr', 'reps', 'raw', 'null',
             'null_sd', 'excess', 'attested', 'mass', 'z'])


# ---------------------------------------------------------------------------
# e03  the cross-corpus frame
# ---------------------------------------------------------------------------

def exp_e03_summary():
    """Where the manuscript's ratio sits, and whether inventory size explains it."""
    res = A.load('e03_cross')
    if 'voynich' not in res:
        return
    tags = [t for t in res if not t.startswith('_') and t not in A.MANU]
    out = {}
    for kind in ('iid', 'line'):
        corps = [t for t in res if not t.startswith('_')]
        real = {t: res[t]['rungs'][kind]['real_excess'] for t in corps}
        gen = {t: res[t]['rungs'][kind]['gen_excess'] for t in corps}
        ratio = {t: real[t] / gen[t] for t in corps}
        xs = [ratio[t] for t in tags]
        man = {t: A.z_of(ratio[t], xs) for t in A.MANU if t in ratio}
        # retention: how much of a text's own excess its form generator keeps
        ret = {t: gen[t] / real[t] for t in corps}
        # inventory-size regression over the real corpora, as wave 12 and 17 did
        import math
        nx = [math.log(res[t]['n_real']) for t in tags]
        ny = [math.log(ratio[t]) for t in tags]
        mx = sum(nx) / len(nx)
        my = sum(ny) / len(ny)
        sxx = sum((x - mx) ** 2 for x in nx)
        slope = sum((x - mx) * (y - my) for x, y in zip(nx, ny)) / sxx
        resid = [y - (my + slope * (x - mx)) for x, y in zip(nx, ny)]
        sd = (sum(r * r for r in resid) / (len(resid) - 1)) ** 0.5
        out[kind] = dict(
            real_ratio=dict(min=min(xs), max=max(xs),
                            median=statistics.median(xs),
                            mean=sum(xs) / len(xs)),
            manu=man,
            real_retention=dict(min=min(ret[t] for t in tags),
                                max=max(ret[t] for t in tags),
                                median=statistics.median(ret[t] for t in tags)),
            manu_retention={t: ret[t] for t in A.MANU if t in ret},
            inventory=dict(slope=slope, resid_sd=sd,
                           manu_z={t: (math.log(ratio[t]) - (my + slope * (math.log(res[t]['n_real']) - mx))) / sd
                                   for t in A.MANU if t in ratio}))
    res['_summary'] = out
    A.save('e03_cross', res)
    for kind, v in out.items():
        print(kind, 'ratio real %.2f-%.2f median %.2f | retention real %.2f-%.2f '
                   'median %.2f' % (v['real_ratio']['min'], v['real_ratio']['max'],
                                    v['real_ratio']['median'],
                                    v['real_retention']['min'],
                                    v['real_retention']['max'],
                                    v['real_retention']['median']))
        print('    manu ratio', json.dumps(v['manu'], sort_keys=True))
        print('    manu retention', json.dumps(v['manu_retention'], sort_keys=True),
              'inventory z', json.dumps(v['inventory']['manu_z'], sort_keys=True))


def exp_e03(lo=0, hi=99, reps=40):
    res = A.load('e03_cross')
    for tag in A.order()[lo:hi]:
        if tag in res:
            continue
        R = A.prep_gen(tag, 'real')
        G = A.prep_gen(tag, 'rulegen', 1)
        out = dict(n_real=R['n'], n_gen=G['n'],
                   real=A.line_stats(R['lines']), gen=A.line_stats(G['lines']),
                   rungs={})
        for kind in ('iid', 'line'):
            out['rungs'][kind] = A.compare(R, G, kind, reps)
        res[tag] = out
        c = out['rungs']['iid']
        print('%-16s iid real %.3f gen %.3f ratio %.2f  | line %.3f %.3f %.2f' % (
            tag, c['real_excess'], c['gen_excess'], c['ratio'],
            out['rungs']['line']['real_excess'], out['rungs']['line']['gen_excess'],
            out['rungs']['line']['ratio']))
        A.save('e03_cross', res)
    tab_e03(res)


def tab_e03(res=None):
    res = res or A.load('e03_cross')
    rows = []
    for tag in A.order():
        if tag not in res:
            continue
        r = res[tag]
        row = dict(corpus=tag, n_real=r['n_real'], n_gen=r['n_gen'],
                   lines_real=r['real']['lines'], lines_gen=r['gen']['lines'],
                   mean_line_real=r['real']['mean'], mean_line_gen=r['gen']['mean'])
        for kind in ('iid', 'line'):
            c = r['rungs'][kind]
            row['%s_real' % kind] = c['real_excess']
            row['%s_gen' % kind] = c['gen_excess']
            row['%s_gap' % kind] = c['gap']
            row['%s_ratio' % kind] = c['ratio']
            row['%s_retention' % kind] = c['retention']
        try:
            pr = A.published_arm(tag, 'real')
            pg = A.published_arm(tag, 'rulegen')
            row['pub_ratio'] = pr['excess'] / pg['excess']
            row['pub_real'] = pr['excess']
            row['pub_gen'] = pg['excess']
        except (KeyError, StopIteration):
            pass
        rows.append(row)
    A.table('t03_cross', rows,
            ['corpus', 'n_real', 'n_gen', 'lines_real', 'lines_gen',
             'mean_line_real', 'mean_line_gen',
             'iid_real', 'iid_gen', 'iid_gap', 'iid_ratio', 'iid_retention',
             'line_real', 'line_gen', 'line_gap', 'line_ratio', 'line_retention',
             'pub_real', 'pub_gen', 'pub_ratio'])


# ---------------------------------------------------------------------------
# e04  the generator's own seed spread
# ---------------------------------------------------------------------------

SEEDS = {'voynich': (1, 2, 3, 4, 5, 6, 7, 8), 'it2a': (1, 2, 3, 4)}


def exp_e04(reps=40):
    res = A.load('e04_seeds')
    for tag, seeds in SEEDS.items():
        for seed in seeds:
            key = '%s/s%d' % (tag, seed)
            if key in res:
                continue
            G = A.prep_gen(tag, 'rulegen', seed)
            ch = A.chain(G, reps=reps)
            res[key] = dict(n=G['n'], lines=len(G['lines']),
                            tokens=sum(len(x) for x in G['lines']),
                            mean_line=statistics.mean(len(x) for x in G['lines']),
                            rungs=ch)
            print('%-12s ' % key + '  '.join('%s %.3f' % (r['rung'], r['excess'])
                                             for r in ch))
            A.save('e04_seeds', res)
    tab_e04(res)


def tab_e04(res=None):
    res = res or A.load('e04_seeds')
    rows = []
    for key in sorted(res):
        tag, s = key.split('/')
        for r in res[key]['rungs']:
            rows.append(dict(corpus=tag, seed=s.lstrip('s'), rung=r['rung'],
                             raw=r['raw'], null=r['null'], null_sd=r['null_sd'],
                             excess=r['excess'], attested=r['attested'],
                             mass=r['mass']))
    A.table('t04_seeds', rows,
            ['corpus', 'seed', 'rung', 'raw', 'null', 'null_sd', 'excess',
             'attested', 'mass'])


# ---------------------------------------------------------------------------
# e05  controls on the two manuscript arms
# ---------------------------------------------------------------------------

def exp_e05():
    res = A.load('e05_controls')
    for tag in A.MANU:
        key = tag
        if key in res:
            continue
        R = A.prep_gen(tag, 'real')
        G = A.prep_gen(tag, 'rulegen', 1)
        out = dict(real=A.line_stats(R['lines']), gen=A.line_stats(G['lines']),
                   arms={})
        for arm, S in (('real', R), ('rulegen', G)):
            arm_out = {}
            for thr in (3, 5, 10):
                for kind in ('iid', 'line'):
                    arm_out['thr%d_%s' % (thr, kind)] = A.rung_value(
                        S, kind, 40, 1, thr)['excess']
            for d in (2, 4):
                for kind in ('iid', 'line'):
                    arm_out['d%d_%s' % (d, kind)] = A.rung_value(
                        S, kind, 40, d, 5)['excess']
            for cls in ('rel', 'all'):
                for kind in ('iid', 'line'):
                    arm_out['%s_%s' % (cls, kind)] = A.rung_value(
                        S, kind, 40, 1, 5, cls)['excess']
            out['arms'][arm] = arm_out
        out['gen_distance_seeds'] = {}
        for seed in (1, 2, 5):
            Gs = A.prep_gen(tag, 'rulegen', seed)
            out['gen_distance_seeds']['s%d' % seed] = {
                'd%d_%s' % (d, kind): A.rung_value(Gs, kind, 40, d)['excess']
                for d in (1, 2, 4) for kind in ('iid', 'line')}
        res[key] = out
        print(tag, json.dumps(out['arms'], sort_keys=True)[:300])
        A.save('e05_controls', res)
    tab_e05(res)


def tab_e05(res=None):
    res = res or A.load('e05_controls')
    rows = []
    for tag, r in res.items():
        for arm, vals in r['arms'].items():
            for k in sorted(vals):
                rows.append(dict(corpus=tag, arm=arm, variant=k, excess=vals[k]))
        for seed, vals in r.get('gen_distance_seeds', {}).items():
            for k in sorted(vals):
                rows.append(dict(corpus=tag, arm='gen_' + seed, variant=k,
                                 excess=vals[k]))
        rows.append(dict(corpus=tag, arm='geometry', variant='mean_line_real',
                         excess=r['real']['mean']))
        rows.append(dict(corpus=tag, arm='geometry', variant='mean_line_gen',
                         excess=r['gen']['mean']))
    A.table('t05_controls', rows, ['corpus', 'arm', 'variant', 'excess'])


# ---------------------------------------------------------------------------
# e06  what this forces the branch to withdraw
# ---------------------------------------------------------------------------

def exp_e06():
    e1 = A.load('e01_reproduce')
    e2 = A.load('e02_chain')
    e3 = A.load('e03_cross')
    e4 = A.load('e04_seeds')
    out = []

    def num(x):
        return None if x is None else round(x, 3)

    if 'voynich/real' in e1 and 'voynich/rulegen' in e1:
        r = e1['voynich/real']
        g = e1['voynich/rulegen']
        out.append(dict(
            where='wave12/semantics §3, §7 (the d = 1 row) and §8 verdict row 4',
            sentence='"the form generator sits at the shuffle floor, 0.59 against '
                     'the manuscript\'s 1.68"',
            forced_by='generator arm at the iid rung with the exact E: %.3f raw '
                      'against a null of %.3f, an excess of %.3f, which is %.1f '
                      'standard errors above its own floor' % (
                          g['exact']['raw'], g['exact']['null'],
                          g['exact']['excess'],
                          g['exact']['excess'] / g['exact']['null_sd']),
            replaces='the generator is not at the floor; it keeps %.0f per cent of '
                     'the manuscript\'s excess (%.3f against %.3f)' % (
                         100 * g['exact']['excess'] / r['exact']['excess'],
                         g['exact']['excess'], r['exact']['excess'])))
        out.append(dict(
            where='wave12/semantics §7 cross-transcription table, the row '
                  '"rulegen value for the same"',
            sentence='"0.59 | 0.58"',
            forced_by='the same two arms with the exact E: %.3f on ZL3b, %.3f on '
                      'IT2a' % (
                          e1['voynich/rulegen']['exact']['excess'],
                          e1['it2a/rulegen']['exact']['excess']),
            replaces='the two numbers, with the same estimator and the same null'))
    if 'voynich/real' in e2 and 'voynich/rulegen' in e2:
        rungs = {r['rung']: r for r in e2['voynich/real']['rungs']}
        gr = {r['rung']: r for r in e2['voynich/rulegen']['rungs']}
        out.append(dict(
            where='wave12/semantics §3, the sentence "The form generator produces '
                  '0.59 bits of unrelated collocation where the manuscript '
                  'produces 1.68" and the ratio "2.8"',
            sentence='"the form generator produces 0.59 bits ... the manuscript '
                     '1.68 ... ratio 2.8"',
            forced_by='exact E at every rung: manuscript %.3f / generator %.3f '
                      '(iid), %.3f / %.3f (line), %.3f / %.3f (edge)' % (
                          rungs['iid']['excess'], gr['iid']['excess'],
                          rungs['line']['excess'], gr['line']['excess'],
                          rungs['edge05']['excess'], gr['edge05']['excess']),
            replaces='the ratio survives at %.2f, %.2f and %.2f, but both numbers '
                     'move and the gap narrows from 1.09 to %.3f bits' % (
                         rungs['iid']['excess'] / gr['iid']['excess'],
                         rungs['line']['excess'] / gr['line']['excess'],
                         rungs['edge05']['excess'] / gr['edge05']['excess'],
                         rungs['iid']['excess'] - gr['iid']['excess'])))
    if e3:
        tags = [t for t in e3 if not t.startswith('_') and t not in A.MANU]
        iid_ratio = [e3[t]['rungs']['iid']['ratio'] for t in tags]
        line_ratio = [e3[t]['rungs']['line']['ratio'] for t in tags]
        m_iid = e3['voynich']['rungs']['iid']['ratio']
        m_line = e3['voynich']['rungs']['line']['ratio']
        zi = A.z_of(m_iid, iid_ratio)
        zl = A.z_of(m_line, line_ratio)
        out.append(dict(
            where='wave12/semantics §8 verdict row 4, the inference that the form '
                  'generator\'s low value is evidence of something beyond form in '
                  'the manuscript',
            sentence='"No. The form generator sits at the shuffle floor on every '
                     'measure"',
            forced_by='the manuscript\'s own real/generator ratio is %.2f at the '
                      'iid rung and %.2f at the line rung against %.2f to %.2f and '
                      '%.2f to %.2f in the 24 real corpora (rank %d of 25, z %.2f '
                      'and %d of 25, z %.2f)' % (
                          m_iid, m_line, min(iid_ratio), max(iid_ratio),
                          min(line_ratio), max(line_ratio),
                          zi['rank'], zi['z'], zl['rank'], zl['z']),
            replaces='the arm cannot separate the manuscript from a real text; '
                     'what it measures is how much of any text\'s association the '
                     'branch\'s form model leaves unexplained'))
    if e4:
        vals = {}
        for key, r in e4.items():
            tag = key.split('/')[0]
            for x in r['rungs']:
                vals.setdefault((tag, x['rung']), []).append(x['excess'])
        out.append(dict(
            where='wave12/semantics §1 and §2 (the rulegen surrogate is one draw)',
            sentence='a single generator seed is reported as the generator',
            forced_by='; '.join('%s %s: %.3f to %.3f, sd %.3f' % (
                tag, rung, min(v), max(v), statistics.pstdev(v))
                for (tag, rung), v in sorted(vals.items()) if rung == 'iid'),
            replaces='every generator number is a draw from a distribution; the '
                     'arm\'s width is that spread, and this lane reports it'))
    A.save('e06_withdraw', out)
    for o in out:
        print('-', o['where'])


# ---------------------------------------------------------------------------
# tables
# ---------------------------------------------------------------------------

def exp_tables():
    tab_e01()
    tab_e02()
    tab_e03()
    tab_e04()
    tab_e05()


def main(argv):
    what = argv[1] if len(argv) > 1 else 'e01'
    lo = int(argv[2]) if len(argv) > 2 else 0
    hi = int(argv[3]) if len(argv) > 3 else 99
    if what == 'e01':
        exp_e01()
    elif what == 'e02':
        exp_e02(lo, hi)
    elif what == 'e03':
        exp_e03(lo, hi)
    elif what == 'e03s':
        exp_e03_summary()
    elif what == 'e04':
        exp_e04()
    elif what == 'e05':
        exp_e05()
    elif what == 'e06':
        exp_e06()
    elif what == 't':
        exp_tables()
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main(sys.argv)
