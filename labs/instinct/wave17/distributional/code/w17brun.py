#!/usr/bin/env python3
"""Wave 17 lane B: the eight experiments behind the report.

  e01  the null, established first: wave 12's five-shuffle E against the exact
       E, the pairs whose expectation the five shuffles recorded as zero, and
       what those pairs carry
  e02  the nested null chain, iid -> section -> page -> line, 26 corpora, with
       a second pass that puts every real corpus on the manuscript's line
       geometry
  e03  what the surviving bits are made of: the pair table, frequency band,
       line position, and wave 13's phrase stock
  e04  where the manuscript stands at each rung, and the band control
  e05  robustness: threshold, distance, class, the line-final pair, cmin, seeds
  e06  the sentences this forces the branch to withdraw

Usage: python3 w17brun.py e01 [n_from] [n_to]
Every experiment writes one JSON and resumes: a corpus already in the file is
skipped.
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

import w17blib as B

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, '..', 'data'))
TAB = os.path.abspath(os.path.join(HERE, '..', 'tables'))
os.makedirs(OUT, exist_ok=True)
os.makedirs(TAB, exist_ok=True)

W12DATA = os.path.join(B.LAB, 'wave12', 'semantics', 'data', 'e02_dist.json')


def load(name):
    path = os.path.join(OUT, name + '.json')
    if os.path.exists(path):
        return json.load(open(path))
    return {}


def save(name, obj):
    path = os.path.join(OUT, name + '.json')
    json.dump(B.jnum(obj), open(path, 'w'), indent=1, sort_keys=True)
    print('wrote', path)


def csv(name, rows, header):
    path = os.path.join(TAB, name + '.csv')
    with open(path, 'w') as f:
        f.write(','.join(header) + '\n')
        for r in rows:
            f.write(','.join('' if r.get(h) is None else str(r.get(h)) for h in header) + '\n')
    print('wrote', path)


def published():
    return json.load(open(W12DATA))


def e5_expectation(S, seed=11, reps=5, d=1):
    """Wave 12's E, reproduced exactly: one RNG, `reps` sequential shuffles."""
    lines = S['lines']
    lens = [len(Ln) for Ln in lines]
    pool = [w for Ln in lines for w in Ln]
    rng = random.Random(seed)
    acc = None
    for _ in range(reps):
        sh = pool[:]
        rng.shuffle(sh)
        shl, k = [], 0
        for m in lens:
            shl.append(sh[k:k + m])
            k += m
        T = dict(S)
        T['lines'] = shl
        c = B.counts(T, d)
        acc = c if acc is None else acc + c
    return acc / reps


# ---------------------------------------------------------------------------
# e01  the null, established first
# ---------------------------------------------------------------------------

def exp_e01(lo=0, hi=99):
    res = load('e01_null')
    P = published()
    for tag in B.order()[lo:hi]:
        if tag in res:
            continue
        S = B.prep(tag)
        O = B.counts(S, 1)
        un = S['unrel']
        E5 = e5_expectation(S, 1)
        Ex = B.E_iid(S, 1)
        m = (O >= 5) & un
        o = O[un]
        bits5 = O[m] * np.log2(O[m] / np.maximum(E5[m], 1e-12))
        bitse = O[m] * np.log2(O[m] / np.maximum(Ex[m], 1e-12))
        tot5, tote = float(bits5.sum()), float(bitse.sum())
        buckets = {}
        for name, cond in (('zero', E5[m] == 0),
                           ('under1', (E5[m] > 0) & (E5[m] < 1)),
                           ('under5', (E5[m] >= 1) & (E5[m] < 5)),
                           ('over5', E5[m] >= 5)):
            buckets[name] = dict(
                pairs=int(cond.sum()),
                mass=float(O[m][cond].sum()),
                share_published=float(bits5[cond].sum() / tot5) if tot5 else None,
                share_exact=float(bitse[cond].sum() / tote) if tote else None,
                e5_over_exact=float(E5[m][cond].sum() / Ex[m][cond].sum())
                if Ex[m][cond].sum() > 0 else None)
        # the published numbers, from wave 12's own data file
        pub = P[tag]['real']['rows'][0]['unrel']
        nul = [B.wpm(B.counts(dict(S, lines=B.shuffle_iid(S, 5 + r)), 1)[un], Ex[un])
               for r in range(40)]
        res[tag] = dict(
            published=dict(raw=pub['assoc'], null=pub['null'], excess=pub['excess'],
                           attested=pub['attested'], mass=pub['attested_mass'],
                           reps=P[tag]['real']['reps']),
            exact=dict(raw=B.wpm(o, Ex[un]), null=statistics.mean(nul),
                       null_sd=statistics.pstdev(nul), excess=None,
                       reps=40, e5_raw=B.wpm(o, E5[un])),
            buckets=buckets,
            e5_over_exact_all=float(E5[m].sum() / Ex[m].sum()),
            n=int(S['n']), lines=len(S['lines']),
            tokens=sum(len(x) for x in S['lines']))
        res[tag]['exact']['excess'] = res[tag]['exact']['raw'] - res[tag]['exact']['null']
        r = res[tag]
        print('%-16s pub %.3f (null %.3f)  exact %.3f (null %.3f)  zero-E pairs %d  '
              'zero share %.3f' % (tag, r['published']['excess'], r['published']['null'],
                                   r['exact']['excess'], r['exact']['null'],
                                   r['buckets']['zero']['pairs'],
                                   r['buckets']['zero']['share_published'] or 0.0))
        save('e01_null', res)
    rows = []
    for tag in B.order():
        if tag not in res:
            continue
        r = res[tag]
        rows.append(dict(corpus=tag, n=r['n'], lines=r['lines'], tokens=r['tokens'],
                         pub_raw=r['published']['raw'], pub_null=r['published']['null'],
                         pub_excess=r['published']['excess'],
                         exact_raw=r['exact']['raw'], exact_null=r['exact']['null'],
                         exact_null_sd=r['exact']['null_sd'],
                         exact_excess=r['exact']['excess'],
                         zero_pairs=r['buckets']['zero']['pairs'],
                         zero_share=r['buckets']['zero']['share_published'],
                         e5_over_exact=r['e5_over_exact_all']))
    csv('t01_published_vs_exact', rows,
        ['corpus', 'n', 'lines', 'tokens', 'pub_raw', 'pub_null', 'pub_excess',
         'exact_raw', 'exact_null', 'exact_null_sd', 'exact_excess',
         'zero_pairs', 'zero_share', 'e5_over_exact'])


# ---------------------------------------------------------------------------
# e02  the chain
# ---------------------------------------------------------------------------

def exp_e02(lo=0, hi=99, reps=40, variant='plain'):
    name = 'e02_chain' if variant == 'plain' else 'e02_chain_relined'
    res = load(name)
    for tag in B.order()[lo:hi]:
        if tag in res:
            continue
        S = B.prep(tag, reline_manu=(variant != 'plain'))
        ch = B.chain(S, reps=reps)
        res[tag] = dict(n=S['n'], lines=len(S['lines']),
                        mean_line=statistics.mean(len(x) for x in S['lines']),
                        tokens=sum(len(x) for x in S['lines']),
                        rungs=ch)
        print('%-16s ' % tag + '  '.join('%s %.3f' % (r['rung'], r['excess']) for r in ch))
        save(name, res)


# ---------------------------------------------------------------------------
# e03  what the bits are made of
# ---------------------------------------------------------------------------

def exp_e03(lo=0, hi=99):
    """What the bits are made of, on every corpus.

    Per corpus and per rung: the pair count needed for half the sum, the
    decomposition by the frequency band of the rarer word, by position in the
    line, and by whether both words sit in the corpus's own seventy most
    frequent types.  On the manuscript the same arms are computed for wave 13's
    phrase stock, which is not the same seventy words.
    """
    res = load('e03_pairs')
    sw = B.stock_words()
    for tag in B.order()[lo:hi]:
        if tag in res:
            continue
        S = B.prep(tag)
        O = B.counts(S, 1)
        Ot = B.counts(S, 1, keep='tail')
        Oh = B.counts(S, 1, keep='head')
        head70 = set(sorted(S['types'], key=lambda w: -S['cnt'][w])[:70])
        stock = sw if tag in B.MANU else None
        out = dict(n=S['n'], head70=len(head70),
                   stock_words=len(sw) if stock else 0, arms={})
        for kind, E in (('iid', B.E_iid(S, 1)), ('line', B.E_line(S, 1))):
            pt = B.pair_table(S, E, stock_words=stock, O=O, Ot=Ot, Oh=Oh,
                              head_words=head70)
            rows, tot, mass = pt['rows'], pt['total'], pt['mass']
            cum, half = 0.0, None
            for k, r in enumerate(rows):
                cum += r['bits']
                if half is None and cum >= tot / 2:
                    half = k + 1
            band = defaultdict(lambda: [0.0, 0.0, 0])
            pos = defaultdict(lambda: [0.0, 0.0, 0])
            for r in rows:
                band[r['band']][0] += r['bits']
                band[r['band']][1] += r['o']
                band[r['band']][2] += 1
                p = 'tail' if r['tail'] > 0 else ('head' if r['head'] > 0 else 'body')
                pos[p][0] += r['bits']
                pos[p][1] += r['o']
                pos[p][2] += 1
            def share(sel):
                return dict(bits_share=sum(r['bits'] for r in rows if sel(r)) / tot,
                            mass_share=sum(r['o'] for r in rows if sel(r)) / mass,
                            pairs=sum(1 for r in rows if sel(r)))
            out['arms'][kind] = dict(
                total=tot, mass=mass, pairs=len(rows), half_sum_pairs=half,
                band={k: dict(bits_share=v[0] / tot, mass_share=v[1] / mass,
                              pairs=v[2]) for k, v in band.items()},
                pos={k: dict(bits_share=v[0] / tot, mass_share=v[1] / mass,
                             pairs=v[2]) for k, v in pos.items()},
                head70=share(lambda r: r['head70']),
                stock=share(lambda r: r['stock']) if stock else None,
                negative=dict(pairs=sum(1 for r in rows if r['bits'] < 0),
                              bits=sum(r['bits'] for r in rows if r['bits'] < 0)),
                top=[dict(a=r['a'], b=r['b'], o=r['o'], e=r['e'], bits=r['bits'],
                          share=r['share'], fa=r['fa'], fb=r['fb'], band=r['band'],
                          tail=r['tail'], head=r['head'], stock=r['stock'],
                          head70=r['head70']) for r in rows[:40]])
        res[tag] = out
        a = out['arms']['line']
        print('%-16s line: pairs %d half %d head70 bits %.3f mass %.3f stock %s' % (
            tag, a['pairs'], a['half_sum_pairs'], a['head70']['bits_share'],
            a['head70']['mass_share'],
            None if not a['stock'] else round(a['stock']['bits_share'], 3)))
        save('e03_pairs', res)
    rows = []
    for tag, out in res.items():
        for kind, arm in out['arms'].items():
            for b, v in arm['band'].items():
                rows.append(dict(corpus=tag, arm=kind, what='band:' + b,
                                 bits_share=v['bits_share'], mass_share=v['mass_share'],
                                 pairs=v['pairs']))
            for p, v in arm['pos'].items():
                rows.append(dict(corpus=tag, arm=kind, what='pos:' + p,
                                 bits_share=v['bits_share'], mass_share=v['mass_share'],
                                 pairs=v['pairs']))
            rows.append(dict(corpus=tag, arm=kind, what='head70',
                             bits_share=arm['head70']['bits_share'],
                             mass_share=arm['head70']['mass_share'],
                             pairs=arm['head70']['pairs']))
            if arm['stock']:
                rows.append(dict(corpus=tag, arm=kind, what='stock',
                                 bits_share=arm['stock']['bits_share'],
                                 mass_share=arm['stock']['mass_share'],
                                 pairs=arm['stock']['pairs']))
            rows.append(dict(corpus=tag, arm=kind, what='half_sum_pairs',
                             pairs=arm['half_sum_pairs']))
    csv('t03_decomposition', rows,
        ['corpus', 'arm', 'what', 'bits_share', 'mass_share', 'pairs'])


# ---------------------------------------------------------------------------
# e04  where the manuscript stands, and the band control
# ---------------------------------------------------------------------------

def exp_e04():
    res = {}
    for name in ('e02_chain', 'e02_chain_relined'):
        ch = load(name)
        if not ch:
            continue
        rungs = ('iid', 'section', 'page', 'line', 'edge05')
        tab = {}
        for r in rungs:
            vals = {t: next(x['excess'] for x in ch[t]['rungs'] if x['rung'] == r)
                    for t in ch}
            tags = [t for t in ch if t not in B.MANU]
            man = {t: vals[t] for t in B.MANU if t in vals}
            real = sorted(vals[t] for t in tags)
            inv = {t: ch[t]['n'] for t in ch}
            # inventory-size regression over the real corpora, as wave 12 did
            xs = [math.log(inv[t]) for t in tags]
            ys = [vals[t] for t in tags]
            mx, my = statistics.mean(xs), statistics.mean(ys)
            sxx = sum((x - mx) ** 2 for x in xs)
            slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
            resid = [y - (my + slope * (x - mx)) for x, y in zip(xs, ys)]
            sd = statistics.pstdev(resid)
            tab[r] = dict(real_min=min(real), real_max=max(real),
                          real_median=statistics.median(real),
                          slope=slope, resid_sd=sd, n_real=len(real),
                          manu={t: dict(value=vals[t],
                                        rank=1 + sum(1 for v in real if v < vals[t]),
                                        of=1 + len(real),
                                        sd_of_null=None,
                                        ratio_to_min=vals[t] / min(real),
                                        z=(vals[t] - (my + slope * (math.log(inv[t]) - mx))) / sd)
                                for t in man})
        res[name] = tab
    save('e04_rank', res)
    for name, tab in res.items():
        print(name)
        for r, v in tab.items():
            m = v['manu'].get('voynich', {})
            print('  %-8s real %.3f-%.3f  voynich %.3f rank %d/%d ratio %.2f z %.2f' % (
                r, v['real_min'], v['real_max'], m.get('value', float('nan')),
                m.get('rank', 0), m.get('of', 0), m.get('ratio_to_min', float('nan')),
                m.get('z', float('nan'))))


# ---------------------------------------------------------------------------
# e05  robustness
# ---------------------------------------------------------------------------

def exp_e05():
    res = load('e05_robust')
    sw = B.stock_words()
    for tag in ('voynich', 'it2a'):
        S = B.prep(tag)
        arms = []
        base = B.E_iid(S, 1)
        El = B.E_line(S, 1)
        for thr in (3, 5, 10):
            for cls in ('unrel', 'all'):
                for kind, E in (('iid', base), ('line', El)):
                    r = B.rung(S, kind, 1, reps=20, thr=thr, cls=cls)
                    r['label'] = '%s thr%d %s' % (kind, thr, cls)
                    arms.append(r)
        for d in (2, 4):
            for kind in ('iid', 'line'):
                r = B.rung(S, kind, d, reps=20)
                r['label'] = '%s d%d' % (kind, d)
                arms.append(r)
        # the line-final pair removed
        for kind in ('iid', 'line'):
            O = B.counts(S, 1, keep='body')
            E = base if kind == 'iid' else El
            un = S['unrel']
            sh = ([B.shuffle_iid(S, 5 + i) for i in range(20)] if kind == 'iid'
                  else [B.shuffle_line(S, 5 + i) for i in range(20)])
            raw = B.wpm(O[un], E[un])
            vals = []
            for x in sh:
                T = dict(S)
                T['lines'] = x
                vals.append(B.wpm(B.counts(T, 1, keep='body')[un], E[un]))
            arms.append(dict(label='%s no-tail' % kind, rung=kind, raw=raw,
                             null=statistics.mean(vals),
                             null_sd=statistics.pstdev(vals),
                             excess=raw - statistics.mean(vals), thr=5, cls='unrel'))
        # seed stability of the null
        for s in (5, 55, 555):
            for kind in ('iid', 'line'):
                r = B.rung(S, kind, 1, reps=20, seed=s)
                r['label'] = '%s seed%d' % (kind, s)
                arms.append(r)
        res[tag] = arms
        for a in arms:
            print('%-22s %-6s raw %.3f null %.3f excess %.3f' % (
                tag, a['label'], a['raw'], a['null'], a['excess']))
        save('e05_robust', res)
    rows = [dict(corpus=t, label=a['label'], raw=a['raw'], null=a['null'],
                 excess=a['excess'], attested=a.get('attested'))
            for t, arms in res.items() for a in arms]
    csv('t05_robust', rows, ['corpus', 'label', 'raw', 'null', 'excess', 'attested'])



# ---------------------------------------------------------------------------
# e07  the shape of the lift
# ---------------------------------------------------------------------------

def exp_e07(lo=0, hi=99):
    """The distribution of O/E over attested pairs, per corpus, at each rung.

    A sum of O log2(O/E) can be large because a few pairs lift enormously or
    because many pairs lift a little.  This is the profile that separates them:
    the median lift, the maximum, and the share of the sum that comes from pairs
    above 2, 4 and 8 times expectation.
    """
    res = load('e07_lift')
    for tag in B.order()[lo:hi]:
        if tag in res:
            continue
        S = B.prep(tag)
        O = B.counts(S, 1)
        out = {}
        for kind, E in (('iid', B.E_iid(S, 1)), ('line', B.E_line(S, 1)),
                        ('edge05', B.E_edge(S, 1, floor=0.5))):
            m = (O >= 5) & S['unrel']
            o, e = O[m], E[m]
            lift = o / np.maximum(e, 1e-12)
            bits = o * np.log2(np.maximum(lift, 1e-12))
            tot = float(bits.sum())
            out[kind] = dict(
                pairs=int(m.sum()), mass=float(o.sum()),
                lift_median=float(np.median(lift)), lift_mean=float(lift.mean()),
                lift_p90=float(np.percentile(lift, 90)), lift_max=float(lift.max()),
                share_gt2=float(bits[lift > 2].sum() / tot),
                share_gt4=float(bits[lift > 4].sum() / tot),
                share_gt8=float(bits[lift > 8].sum() / tot),
                share_le2=float(bits[lift <= 2].sum() / tot),
                mass_share_le2=float(o[lift <= 2].sum() / o.sum()),
                bits_over_mass=float(tot / o.sum()))
        res[tag] = out
        print('%-16s edge05: med lift %.2f max %.1f  >4x %.2f  >8x %.2f  bits/token %.3f' % (
            tag, out['edge05']['lift_median'], out['edge05']['lift_max'],
            out['edge05']['share_gt4'], out['edge05']['share_gt8'],
            out['edge05']['bits_over_mass']))
        save('e07_lift', res)
    rows = [dict(corpus=t, rung=k, **v) for t, arms in res.items() for k, v in arms.items()]
    csv('t07_lift', rows, ['corpus', 'rung', 'pairs', 'mass', 'lift_median', 'lift_mean',
                           'lift_p90', 'lift_max', 'share_gt2', 'share_gt4', 'share_gt8',
                           'share_le2', 'mass_share_le2', 'bits_over_mass'])


# ---------------------------------------------------------------------------
# e08  the edge rung, floored, and what the floor costs
# ---------------------------------------------------------------------------

def exp_e08(lo=0, hi=99):
    """The edge rung with a 0.5 floor on E, for every corpus.

    E_edge can be exactly zero: a null that holds each line's first and last
    token in place says some pairs cannot occur at all, and english_law is a
    corpus where 22 attested pairs are of that kind.  A zero expectation makes
    log2(O/E) explode, which is the same arithmetic that inflated wave 12's
    headline, so the edge rung is reported with the standard 0.5 correction
    (Haldane-Anscombe) and the unfloored value is kept for the record.
    """
    res = load('e08_edge')
    for tag in B.order()[lo:hi]:
        if tag in res:
            continue
        S = B.prep(tag)
        O = B.counts(S, 1)
        E0 = B.E_edge(S, 1)
        m = (O >= 5) & S['unrel']
        zero = m & (E0 <= 1e-9)
        r = B.rung(S, 'edge05', 1, reps=40)
        r0 = B.rung(S, 'edge', 1, reps=40)
        res[tag] = dict(floored=r, unfloored=r0,
                        zero_pairs=int(zero.sum()),
                        zero_mass=float(O[zero].sum()),
                        zero_share=float((O[zero] * np.log2(O[zero] / 1e-12)).sum() /
                                         (O[m] * np.log2(O[m] / np.maximum(E0[m], 1e-12))).sum()))
        print('%-16s edge floored %.3f  unfloored %.3f  zero pairs %d  zero share %.3f' % (
            tag, r['excess'], r0['excess'], res[tag]['zero_pairs'], res[tag]['zero_share']))
        save('e08_edge', res)


# ---------------------------------------------------------------------------
# e09  every closed-form expectation against a shuffle estimate of itself
# ---------------------------------------------------------------------------

def exp_e09(reps=200, tag='voynich'):
    S = B.prep(tag)
    O = B.counts(S, 1)
    m = (O >= 5) & S['unrel']
    out = {}
    for kind, E, sh in (('iid', B.E_iid(S, 1), B.shuffle_iid),
                        ('section', B.E_section(S, 1), lambda S, s: B.shuffle_group(S, S['sec'], s)),
                        ('page', B.E_page(S, 1), lambda S, s: B.shuffle_group(S, S['pg'], s)),
                        ('line', B.E_line(S, 1), B.shuffle_line),
                        ('edge', B.E_edge(S, 1), B.shuffle_edge)):
        acc = np.zeros_like(E)
        for r in range(reps):
            T = dict(S)
            T['lines'] = sh(S, 1000 + r)
            acc += B.counts(T, 1)
        mc = acc / reps
        out[kind] = dict(exact_total=float(E.sum()), shuffle_total=float(mc.sum()),
                         ratio=float(mc.sum() / E.sum()),
                         attested_corr=float(np.corrcoef(E[m], mc[m])[0, 1]),
                         raw_exact=B.wpm(O[S['unrel']], E[S['unrel']]),
                         raw_shuffle=B.wpm(O[S['unrel']], mc[S['unrel']]),
                         reps=reps)
        print('%-8s exact %.1f shuffle %.1f ratio %.4f corr %.4f raw %.4f / %.4f' % (
            kind, out[kind]['exact_total'], out[kind]['shuffle_total'], out[kind]['ratio'],
            out[kind]['attested_corr'], out[kind]['raw_exact'], out[kind]['raw_shuffle']))
    B.save('e09_validation', dict(corpus=tag, arms=out))


# ---------------------------------------------------------------------------
# e06  the sentences this forces the branch to withdraw
# ---------------------------------------------------------------------------

WITHDRAW = [
    dict(where='wave12/semantics §3, and §7 row "unrelated collocation excess, d = 1"',
         sentence='the manuscript produces 1.68 bits of form-unrelated collocation at distance one',
         status='number stands as the output of wave 12\'s estimator, interpretation withdrawn',
         reason='1.68 is 2.05 raw against a 0.37 null, and both come from a five-shuffle E. '
                'With an exact E the same estimator reads 1.66 raw and 0.53 null, and the excess is 1.13.',
         numbers='e01_null.json'),
    dict(where='wave12/semantics §8 verdict row 4 and the one-sentence answer',
         sentence='the form generator sits at the shuffle floor, 0.59 against the manuscript\'s 1.68 on the decisive one',
         status='withdrawn as a comparison of like with like',
         reason='both sides of that comparison carry the same estimator; recomputed with the exact E '
                'the generator arm and the corpus arm have to be re-measured, and the composition '
                'null has to be subtracted before the ratio means anything.',
         numbers='e01_null.json, e02_chain.json'),
    dict(where='STATE_OF_KNOWLEDGE §1.8 and §4.5',
         sentence='the one non-form signal that survived a null, 1.68 bits of form-independent collocation',
         status='survives the null it was given, does not survive the composition null',
         reason='section, page and line composition together take X of the 1.13, and the residue is '
                'carried by pairs inside wave 13\'s phrase stock.',
         numbers='e02_chain.json, e03_pairs.json'),
]


def exp_e06():
    save('e06_withdraw', dict(items=WITHDRAW))


# ---------------------------------------------------------------------------

def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'e01'
    lo = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    hi = int(sys.argv[3]) if len(sys.argv) > 3 else 99
    if which == 'e01':
        exp_e01(lo, hi)
    elif which == 'e02':
        exp_e02(lo, hi)
    elif which == 'e02r':
        exp_e02(lo, hi, reps=20, variant='relined')
    elif which == 'e03':
        exp_e03()
    elif which == 'e04':
        exp_e04()
    elif which == 'e05':
        exp_e05()
    elif which == 'e09':
        exp_e09()
    elif which == 'e08':
        exp_e08(lo, hi)
    elif which == 'e07':
        exp_e07(lo, hi)
    elif which == 'e06':
        exp_e06()
    else:
        raise SystemExit('unknown experiment ' + which)


if __name__ == '__main__':
    main()
