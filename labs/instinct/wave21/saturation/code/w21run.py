#!/usr/bin/env python3
"""Wave 21 lane A: the experiments.

Run one stage at a time.  Every stage that touches a corpus writes one part file
per object under `data/parts/`, so a run resumes where it stopped and the
merge stages rebuild every table from the parts.

    python3 w21run.py e01            # the manuscript's sections and IT2a's B
    python3 w21run.py e01 real 12    # the 28 real corpora, 12 at a time
    python3 w21run.py e01m           # the reference table
    python3 w21run.py e02            # the novel share by word length, and the links
    python3 w21run.py e03            # the eight candidate processes
    python3 w21run.py e03m           # the arm table
    python3 w21run.py e04            # the sweeps
    python3 w21run.py e04m           # the sweep tables
    python3 w21run.py e05            # the verdict, candidate against every measurement
    python3 w21run.py e06            # what the two facts jointly constrain
"""
import json
import math
import os
import statistics
import sys

import numpy as np

import w21lib as W

HERE = os.path.dirname(os.path.abspath(__file__))
LANE = os.path.dirname(HERE)
DATA = os.path.join(LANE, 'data')
TAB = os.path.join(LANE, 'tables')
PARTS = os.path.join(DATA, 'parts')
for d in (DATA, TAB, PARTS):
    os.makedirs(d, exist_ok=True)

MANU = ['ZL:B', 'ZL:S', 'ZL:H', 'ZL:T', 'ZL:C', 'IT:B']
BAND = 5          # tokens of slack when a comparison is a band


def dump(path, obj):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(W.r4(obj), f, indent=1, sort_keys=True)


def load(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def part(name):
    return os.path.join(PARTS, name + '.json')


def objects():
    return MANU + ['real:' + t for t in W.REAL]


def obj_lines(tag):
    if tag.startswith('real:'):
        return W.real_object(tag.split(':', 1)[1])
    which, sec = tag.split(':')
    return W.manuscript(sec, which)


# ---------------------------------------------------------------------------
# e01: the two facts on every object, by the same code
# ---------------------------------------------------------------------------

def e01_one(tag, reps=W.REPS):
    lines, page_of = obj_lines(tag)
    if sum(len(x) for x in lines) < 900:
        rec = dict(tag=tag, note='too short for the held-out protocol',
                   support=W.support_stats(lines))
        dump(part('e01_' + tag.replace(':', '_')), rec)
        return rec
    rec = W.battery(lines, page_of, reps=reps, want_line=True)
    rec['tag'] = tag
    rec['register'] = W.META.get(tag.split(':', 1)[1], {}).get('register') \
        if tag.startswith('real:') else 'manuscript'
    rec['language'] = W.META.get(tag.split(':', 1)[1], {}).get('language') \
        if tag.startswith('real:') else 'voynich'
    dump(part('e01_' + tag.replace(':', '_')), rec)
    return rec


def e01(which='manu', budget=None):
    if which == 'manu':
        tags = MANU
    elif which == 'real':
        tags = ['real:' + t for t in W.REAL]
    else:
        tags = [which]
    done, n = 0, 0
    for t in tags:
        if os.path.exists(part('e01_' + t.replace(':', '_'))):
            continue
        e01_one(t)
        n += 1
        if budget and n >= int(budget):
            print('e01: %d measured this call, %d of %d objects left'
                  % (n, len([x for x in tags
                             if not os.path.exists(part('e01_' + x.replace(':', '_')))]),
                     len(tags)))
            return
    print('e01 %s complete: %d objects' % (which, len(tags)))


def e01m():
    rows = []
    for t in objects():
        r = load(part('e01_' + t.replace(':', '_')))
        if r and 'held' in r:
            rows.append(r)
    dump(os.path.join(DATA, 'e01_reference.json'), dict(objects=rows))
    cols = ['tag', 'language', 'register', 'support.tokens', 'support.types',
            'support.mean_len', 'support.H_word', 'support.log2_types',
            'support.deficit', 'support.hapax', 'support.doubleton',
            'support.mid_share', 'support.top10', 'support.top100',
            'breadth4.heldout.breadth', 'breadth1.heldout.breadth',
            'breadth1_norm.heldout.breadth', 'xent4', 'xent1_norm',
            'held.real_types', 'held.gen_types', 'held.ratio', 'held.novel',
            'heaps.beta', 'word.page_ttr100', 'word.analytic_ttr100',
            'novel_len.long_share', 'novel_len.long_novel_share',
            'line.m_law', 'line.mi_in', 'line.len_pos_ratio', 'line.li_gallows']
    write_csv(os.path.join(TAB, 't01_reference.csv'), [flat_row(r) for r in rows], cols)
    print('e01m: %d objects' % len(rows))


# ---------------------------------------------------------------------------
# e02: where the novel share sits, and what predicts it
# ---------------------------------------------------------------------------

def e02():
    rows = []
    for t in objects():
        r = load(part('e01_' + t.replace(':', '_')))
        if r and 'novel_len' in r:
            rows.append(r)
    out = dict(objects=len(rows), by_len={}, link={})
    # the novel share as a function of word length, averaged over the objects
    for k in range(1, 15):
        key = str(k)
        shares, contrib, toks = [], [], []
        for r in rows:
            b = r['novel_len']['by_len'].get(key)
            if not b or not b.get('tokens'):
                continue
            shares.append(b['share'])
            contrib.append(b['contribution'])
            toks.append(b['tokens'])
        if shares:
            out['by_len'][key] = dict(objects=len(shares),
                                      share_mean=statistics.mean(shares),
                                      share_lo=min(shares), share_hi=max(shares),
                                      contribution_mean=statistics.mean(contrib))
    # the manuscript against the real corpora, by length band
    manu = [r for r in rows if r['tag'] in MANU]
    real = [r for r in rows if r['tag'].startswith('real:')]

    def band(rs, lo, hi):
        v = [sum(b['contribution'] for k, b in r['novel_len']['by_len'].items()
                 if lo <= int(k) <= hi) for r in rs]
        return dict(n=len(v), mean=statistics.mean(v), lo=min(v), hi=max(v)) if v else None
    out['bands'] = {'short_1_7': dict(manuscript=band(manu, 1, 7), real=band(real, 1, 7)),
                    'long_8_up': dict(manuscript=band(manu, 8, 40), real=band(real, 8, 40))}
    # what predicts the novel share
    x4 = [r['breadth4']['heldout']['breadth'] for r in rows]
    L = [r['support']['mean_len'] for r in rows]
    V = [r['support']['log2_types'] for r in rows]
    nov = [r['held']['novel'] for r in rows]
    ratio = [r['held']['ratio'] for r in rows]
    tail = [r['novel_len']['long_share'] for r in rows]
    out['link'] = dict(
        novel_on_breadth=W.ols(x4, nov),
        novel_on_breadth_len=W.ols([a * b for a, b in zip(x4, L)], nov),
        novel_on_log2_types=W.ols(V, nov),
        novel_on_headroom=W.ols([a * b - c for a, b, c in zip(x4, L, V)], nov),
        novel_on_long_share=W.ols(tail, nov),
        ratio_on_breadth=W.ols(x4, ratio),
        ratio_on_headroom=W.ols([a * b - c for a, b, c in zip(x4, L, V)], ratio),
        breadth_on_log2_types=W.ols(V, x4),
        headroom_manuscript=[round(a * b - c, 3) for a, b, c in zip(x4, L, V)
                             if True][:len(rows)],
    )
    dump(os.path.join(DATA, 'e02_decompose.json'), out)
    write_csv(os.path.join(TAB, 't02_by_len.csv'),
              [dict(length=k, **v) for k, v in out['by_len'].items()],
              ['length', 'objects', 'share_mean', 'share_lo', 'share_hi',
               'contribution_mean'])
    print('e02: %d objects, %d length bands' % (len(rows), len(out['by_len'])))


# ---------------------------------------------------------------------------
# e03: the eight candidate processes
# ---------------------------------------------------------------------------

def e03(only=None, seeds=2):
    for arm in (only and [only] or list(W.ARMS)):
        p = part('e03_' + arm)
        if os.path.exists(p):
            continue
        runs = W.run_arm(arm, reps=seeds)
        dump(p, dict(arm=arm, statement=W.ARMS[arm][0], params=W.ARMS[arm][1],
                     runs=[W.flatten(r) for r in runs],
                     detail=[dict(novel_len=r.get('novel_len'),
                                  support=r['support'], heaps=r['heaps'],
                                  word=r['word'], line=r.get('line'),
                                  held=r.get('held'),
                                  breadth4=r['breadth4']['heldout']['breadth'],
                                  breadth1=r['breadth1']['heldout']['breadth'],
                                  breadth1_norm=r['breadth1_norm']['heldout']['breadth'],
                                  xent4=r['xent4'], xent1_norm=r['xent1_norm'])
                             for r in runs]))
        print('e03 %s done' % arm)


def e03m():
    rows = []
    for arm in W.ARMS:
        r = load(part('e03_' + arm))
        if not r:
            continue
        flat = r['runs']
        rec = dict(arm=arm, statement=r['statement'], params=r['params'])
        for k in flat[0]:
            v = [f.get(k) for f in flat]
            v = [x for x in v if isinstance(x, (int, float)) and not isinstance(x, bool)]
            if v:
                rec[k] = statistics.mean(v)
                rec[k + '__lo'] = min(v)
                rec[k + '__hi'] = max(v)
        rows.append(rec)
    dump(os.path.join(DATA, 'e03_arms.json'), dict(arms=rows))
    cols = ['arm', 'statement', 'params', 'support.types', 'support.mean_len',
            'support.H_word', 'support.deficit', 'support.hapax',
            'support.doubleton', 'support.mid_share', 'support.top10',
            'support.top100', 'breadth4.heldout.breadth',
            'breadth1.heldout.breadth', 'breadth1_norm.heldout.breadth',
            'xent4', 'held.real_types', 'held.gen_types', 'held.ratio',
            'held.novel', 'heaps.beta', 'word.page_ttr100',
            'word.analytic_ttr100', 'novel_len.long_share',
            'novel_len.long_novel_share', 'line.m_law', 'line.mi_in',
            'line.mi_cross', 'line.len_pos_ratio', 'line.li_gallows',
            'line.lift_in', 'line.cls', 'line.coverage']
    write_csv(os.path.join(TAB, 't03_arms.csv'), [flat_row(r) for r in rows], cols)
    print('e03m: %d arms' % len(rows))


# ---------------------------------------------------------------------------
# e04: the sweeps
# ---------------------------------------------------------------------------

def e04(only=None, seeds=2):
    for kind, specs in W.sweeps().items():
        if only and kind != only:
            continue
        for i, spec in enumerate(specs):
            name = 'e04_%s_%02d' % (kind, i)
            if os.path.exists(part(name)):
                continue
            runs = W.run_sweep(kind, spec, reps=seeds)
            dump(part(name), dict(kind=kind, spec=spec,
                                  runs=[W.flatten(r) for r in runs],
                                  novel_len=[r.get('novel_len') for r in runs]))
            print('e04 %s %s done' % (kind, spec))


def e04m():
    rows = []
    for kind, specs in W.sweeps().items():
        for i, spec in enumerate(specs):
            r = load(part('e04_%s_%02d' % (kind, i)))
            if not r:
                continue
            rec = dict(kind=kind, **spec)
            for k in r['runs'][0]:
                v = [f.get(k) for f in r['runs']]
                v = [x for x in v if isinstance(x, (int, float)) and not isinstance(x, bool)]
                if v:
                    rec[k] = statistics.mean(v)
            rows.append(rec)
    dump(os.path.join(DATA, 'e04_sweeps.json'), dict(points=rows))
    cols = ['kind', 'k', 'fillers', 'bound', 'theta', 'support.types',
            'support.mean_len', 'support.hapax', 'support.doubleton',
            'support.top10', 'breadth4.heldout.breadth', 'held.ratio',
            'held.novel', 'heaps.beta', 'word.page_ttr100', 'line.m_law',
            'line.mi_in', 'line.len_pos_ratio', 'novel_len.long_share']
    write_csv(os.path.join(TAB, 't04_sweeps.csv'), [flat_row(r) for r in rows], cols)
    print('e04m: %d points' % len(rows))


# ---------------------------------------------------------------------------
# e05: the verdict, candidate against every standing measurement
# ---------------------------------------------------------------------------

# The branch's own values for the measurements a candidate has to keep, each with
# the source the reference table reproduces.  Bands are the manuscript's own
# section range where more than one section carries the number.
# The measurements a candidate has to keep, with the label the record uses.  The
# pass band for each is derived, not chosen: it is the range the manuscript's own
# four fittable sections span for that measurement, widened by 15 per cent of its
# own width on each side, so a candidate is judged against the manuscript at the
# manuscript's own size rather than against a number picked here.
TARGETS = {
    'support.types': 'types in 6,259 tokens (B 1,403)',
    'support.mean_len': 'mean word length in glyphs (B 5.00)',
    'support.hapax': 'hapax share of types (B 0.666)',
    'support.doubleton': 'doubleton share of types (B 0.103)',
    'support.top10': 'token mass in the top 10 types (B 0.234)',
    'support.top100': 'top-100 coverage (B 0.626)',
    'breadth4.heldout.breadth': 'next-glyph breadth at order 4 (B 1.608)',
    'held.novel': 'novel-form share (B 0.174)',
    'word.page_ttr100': 'page types per token at 100 (B 0.734)',
    'line.m_law': 'P(line-final | -m) (B 0.983 on 59 tokens)',
    'line.mi_in': 'in-line boundary MI (B 0.316)',
    'line.mi_cross': 'cross-break boundary MI (B 0.123)',
    'line.len_pos_ratio': 'line-final over line-initial length (B 2.14)',
    'line.li_gallows': 'line-initial gallows rate (B 0.164)',
    'heaps.beta': 'type-discovery slope 1,000 to 6,259 tokens (B 0.673)',
}
WIDEN = 0.15


def e05():
    ref = load(os.path.join(DATA, 'e01_reference.json'))
    if not ref:
        raise SystemExit('run e01m first')
    out = dict(targets=dict(TARGETS), widen=WIDEN, arms={})
    # the manuscript's own value for every target, and the band derived from it
    manu = [r for r in ref['objects'] if r['tag'] in ('ZL:B', 'ZL:S', 'ZL:H', 'ZL:T')]
    out['manuscript'] = {}
    bands = {}
    for k in TARGETS:
        v = [dig(r, k) for r in manu]
        v = [x for x in v if x is not None]
        if not v:
            continue
        lo, hi = min(v), max(v)
        w = (hi - lo) * WIDEN
        bands[k] = (lo - w, hi + w)
        out['manuscript'][k] = dict(lo=lo, hi=hi, n=len(v), band=bands[k])
    # the type count is the one target the sections cannot set a band for: S holds
    # 3,087 types at 10,889 tokens and B holds 1,403 at 6,259, so the range across
    # sections is a range across sizes.  B's own value is the reference and the
    # band is +-12 per cent of it, which is the width wave 19 used for T's
    # replication spread.
    if 'support.types' in bands:
        b0 = dig([r for r in ref['objects'] if r['tag'] == 'ZL:B'][0], 'support.types')
        bands['support.types'] = (b0 * 0.88, b0 * 1.12)
        out['manuscript']['support.types']['band'] = bands['support.types']
        out['manuscript']['support.types']['note'] = 'band is B +-12%, not the section range'
    for arm in W.ARMS:
        r = load(part('e03_' + arm))
        if not r:
            continue
        rec = dict(statement=r['statement'], params=r['params'], checks={},
                   passed=0, total=0)
        for k, label in TARGETS.items():
            band = bands.get(k)
            v = [dig_fl(f, k) for f in r['runs']]
            v = [x for x in v if isinstance(x, (int, float))]
            if not v or band is None:
                continue
            m = statistics.mean(v)
            ok = band[0] <= m <= band[1]
            rec['checks'][k] = dict(label=label, value=m, lo=min(v), hi=max(v),
                                    band=list(band), pass_=ok)
            rec['total'] += 1
            rec['passed'] += 1 if ok else 0
        out['arms'][arm] = rec
    dump(os.path.join(DATA, 'e05_verdict.json'), out)
    rows = []
    for arm, rec in out['arms'].items():
        row = dict(arm=arm, passed=rec['passed'], total=rec['total'])
        for k in TARGETS:
            c = rec['checks'].get(k)
            row[k] = (1 if c['pass_'] else 0) if c else None
        rows.append(row)
    write_csv(os.path.join(TAB, 't05_verdict.csv'), rows,
              ['arm', 'passed', 'total'] + list(TARGETS))
    print('e05: %d arms scored' % len(out['arms']))


def dig(rec, path):
    cur = rec
    for k in path.split('.'):
        if not isinstance(cur, dict):
            return None
        cur = cur.get(k)
    return cur if isinstance(cur, (int, float)) else None


def dig_fl(flat, path):
    v = flat.get(path)
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


# ---------------------------------------------------------------------------
# e06: what the two facts jointly constrain
# ---------------------------------------------------------------------------

def e06():
    ref = load(os.path.join(DATA, 'e01_reference.json'))
    arms = load(os.path.join(DATA, 'e03_arms.json'))
    sw = load(os.path.join(DATA, 'e04_sweeps.json'))
    out = {}
    objs = ref['objects']
    # the manuscript's corner, as a rectangle in (novel share, breadth)
    manu = [r for r in objs if r['tag'] in ('ZL:B', 'ZL:S', 'ZL:H', 'ZL:T')]
    real = [r for r in objs if r['tag'].startswith('real:')]
    out['corner'] = dict(
        novel=dict(manuscript=[min(r['held']['novel'] for r in manu),
                               max(r['held']['novel'] for r in manu)],
                   real=[min(r['held']['novel'] for r in real),
                         max(r['held']['novel'] for r in real)]),
        breadth=dict(manuscript=[min(r['breadth4']['heldout']['breadth'] for r in manu),
                                max(r['breadth4']['heldout']['breadth'] for r in manu)],
                     real=[min(r['breadth4']['heldout']['breadth'] for r in real),
                           max(r['breadth4']['heldout']['breadth'] for r in real)]))
    # which arms land inside both intervals at once
    lo_n, hi_n = out['corner']['novel']['manuscript']
    lo_b, hi_b = out['corner']['breadth']['manuscript']
    inside = {}
    for a in arms['arms']:
        n, b = a.get('held.novel'), a.get('breadth4.heldout.breadth')
        if n is None or b is None:
            continue
        inside[a['arm']] = dict(novel=n, breadth=b,
                                in_novel=lo_n <= n <= hi_n,
                                in_breadth=lo_b <= b <= hi_b,
                                both=(lo_n <= n <= hi_n) and (lo_b <= b <= hi_b),
                                types=a.get('support.types'),
                                page_ttr=a.get('word.page_ttr100'),
                                m_law=a.get('line.m_law'),
                                mi_in=a.get('line.mi_in'))
    out['arms_in_corner'] = inside
    # the sweeps' trajectories
    traj = {}
    for p in sw['points']:
        traj.setdefault(p['kind'], []).append(dict(
            spec={k: p[k] for k in ('k', 'fillers', 'bound', 'theta') if k in p},
            novel=p.get('held.novel'), breadth=p.get('breadth4.heldout.breadth'),
            types=p.get('support.types'), page_ttr=p.get('word.page_ttr100'),
            m_law=p.get('line.m_law'), mi_in=p.get('line.mi_in'),
            hapax=p.get('support.hapax'), long_share=p.get('novel_len.long_share')))
    for k in traj:
        traj[k].sort(key=lambda d: (d['novel'] if d['novel'] is not None else 9))
    out['trajectories'] = traj
    # the headroom quantity: breadth times mean length minus log2 of the inventory
    hr = [(r['breadth4']['heldout']['breadth'] * r['support']['mean_len'] -
           r['support']['log2_types'], r['held']['novel'], r['tag']) for r in objs]
    out['headroom'] = dict(
        manuscript=sorted([(round(a, 2), round(b, 3), c) for a, b, c in hr
                           if c in ('ZL:B', 'ZL:S', 'ZL:H', 'ZL:T')]),
        real_lo=min(a for a, b, c in hr if c.startswith('real:')),
        real_hi=max(a for a, b, c in hr if c.startswith('real:')),
        link=W.ols([a for a, b, c in hr], [b for a, b, c in hr]))
    dump(os.path.join(DATA, 'e06_constraint.json'), out)
    write_csv(os.path.join(TAB, 't06_corner.csv'),
              [dict(arm=k, **{kk: vv for kk, vv in v.items()})
               for k, v in inside.items()],
              ['arm', 'novel', 'breadth', 'in_novel', 'in_breadth', 'both',
               'types', 'page_ttr', 'm_law', 'mi_in'])
    print('e06: %d arms, %d sweep points' % (len(inside),
                                             sum(len(v) for v in traj.values())))


# ---------------------------------------------------------------------------

def flat_row(rec):
    """A CSV row: the battery's nested record flattened, identity kept."""
    out = dict(W.flatten(rec))
    for k in ('tag', 'arm', 'language', 'register', 'statement', 'params',
              'kind', 'k', 'fillers', 'bound', 'theta', 'passed', 'total'):
        if k in rec:
            out[k] = rec[k]
    return out


def write_csv(path, rows, cols):
    if not rows:
        return
    with open(path, 'w', encoding='utf-8') as f:
        f.write(','.join(cols) + '\n')
        for r in rows:
            cells = []
            for c in cols:
                v = r.get(c)
                if v is None:
                    cells.append('')
                elif isinstance(v, bool):
                    cells.append('1' if v else '0')
                elif isinstance(v, float):
                    cells.append('%.4f' % v)
                else:
                    cells.append('"%s"' % str(v).replace('"', "'"))
            f.write(','.join(cells) + '\n')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'e01'
    arg = sys.argv[2] if len(sys.argv) > 2 else None
    arg2 = sys.argv[3] if len(sys.argv) > 3 else None
    fn = globals().get(cmd)
    if fn is None:
        raise SystemExit('unknown stage %s' % cmd)
    if cmd == 'e01':
        e01(arg or 'manu', arg2)
    elif cmd in ('e03', 'e04'):
        fn(arg, int(arg2) if arg2 else 2)
    else:
        fn()
