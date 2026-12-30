#!/usr/bin/env python3
"""Wave 20 lane A: the experiments.

    python3 w20arun.py e01                 # the merge degree of every corpus, no breadth
    python3 w20arun.py e02 [which ...]     # the manuscript with its digraphs merged
    python3 w20arun.py e03 [TAG ...]       # every real corpus, m = 0,3,6,10
    python3 w20arun.py e03m [TAG ...]      # every real corpus at its own mass-matched m
    python3 w20arun.py e04 [TAG ...]       # the fine sweep, m = 0..12
    python3 w20arun.py e05 [TAG ...]       # which pairs: top against random and rarest
    python3 w20arun.py e06 [TAG ...]       # how far the merge has to go to reach 0.2
    python3 w20arun.py e07                 # the estimator against its own sample size
    python3 w20arun.py e08                 # tables and the answer numbers

Each stage writes its own JSON under ../data and its own CSV under ../tables, and
the per-corpus stages write one part each, so an interrupted run resumes by
re-running the corpus that is missing.
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w20alib as M                                                   # noqa: E402
import w19alib as A                                                   # noqa: E402
import w10lib as L                                                    # noqa: E402
import w12lib as W12                                                  # noqa: E402
import w15lib as X                                                    # noqa: E402
import w16lib as R                                                    # noqa: E402
import w17lib as V                                                    # noqa: E402

G = os.path.dirname(HERE)
DATA = os.path.join(G, 'data')
TAB = os.path.join(G, 'tables')
PARTS = os.path.join(DATA, 'parts')
for d in (DATA, TAB, PARTS):
    os.makedirs(d, exist_ok=True)

REPS = 3
SEED = 15
GRID = (0, 3, 6, 10)                 # every corpus
FINE = (0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12)
FINE_SET = ('english_pp', 'english_recipes', 'latin_nat', 'latin_recipes',
            'german_recipes', 'arabic')
LONG = (12, 14, 16, 18, 20, 24, 28)
CTRL_SET = ('english_pp', 'latin_nat', 'german_recipes', 'english_herbal',
            'arabic', 'hebrew')


def save(name, obj):
    with open(os.path.join(DATA, name + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(M.r4(obj), fh, indent=1, sort_keys=True)
    return obj


def csv(name, header, rows):
    with open(os.path.join(TAB, name + '.csv'), 'w', encoding='utf-8') as fh:
        fh.write(','.join(header) + '\n')
        for r in rows:
            fh.write(','.join('' if v is None else str(v) for v in r) + '\n')


def save_part(stage, tag, obj):
    fn = '%s__%s.json' % (stage, tag.replace(':', '-'))
    with open(os.path.join(PARTS, fn), 'w', encoding='utf-8') as fh:
        json.dump(M.r4(obj), fh, indent=1, sort_keys=True)


def load_parts(stage):
    out = {}
    for fn in sorted(os.listdir(PARTS)):
        if fn.startswith(stage + '__') and fn.endswith('.json'):
            with open(os.path.join(PARTS, fn), encoding='utf-8') as fh:
                out[fn[len(stage) + 2:-5]] = json.load(fh)
    return out


def r3(v):
    return None if v is None else round(v, 3)


def corpus_meta(tag):
    m = M.META.get(tag, {})
    return dict(language=m.get('language'), register=m.get('register'))


# ---------------------------------------------------------------------------
# e01: what the merge is, and how much of it the manuscript's convention is
# ---------------------------------------------------------------------------

def e01():
    """The operation's own numbers: the alphabet, the positions per word, and how
    many top-pair merges it takes a real corpus to absorb as much of the text as
    EVA's six rules absorb of section B.  No breadth, so this is cheap and it
    sets the degree the rest of the lane is calibrated on."""
    out = dict(protocol='merge degree: absorbed share of symbol positions, and the m '
                        'that reaches section B\'s own absorbed share',
               manuscript={}, real={})
    ref = None
    for tag, (sr, sp) in M.manuscript_sections().items():
        rec = dict(tokens=M.positions(sr), mean_len=M.positions(sr) / len(A.tokens(sr)),
                   alphabet=len(M._symbols(sr)), rules={})
        for k in (1, 2, 3, 6):
            mg, rules = M.merge_eva(sr, k)
            rec['rules'][str(k)] = dict(absorbed=M.absorbed(sr, mg),
                                        rules=[r['rule'] for r in rules],
                                        alphabet=len(M._symbols(mg)))
        out['manuscript'][tag] = rec
        if tag == M.MASS_TARGET_KEY:
            ref = rec['rules']['6']['absorbed']
    out['mass_target'] = dict(section=M.MASS_TARGET_KEY, absorbed=ref)
    rows = []
    for tag in M.REAL:
        lines, po = A.pag(tag)
        rec = dict(tokens=M.positions(lines), mean_len=M.positions(lines) / len(A.tokens(lines)),
                   alphabet=len(M._symbols(lines)))
        m, rules, got = M.m_for_mass(lines, ref)
        rec['m_for_mass'] = m
        rec['absorbed_at_m'] = got
        rec['rules'] = [r['rule'] for r in rules]
        out['real'][tag] = rec
        rows.append([tag] + [corpus_meta(tag)[k] for k in ('language', 'register')] +
                    [rec['tokens'], round(rec['mean_len'], 3), rec['alphabet'], m,
                     round(got, 4), ' '.join(rec['rules'])])
        print('%-18s pos %6d mean %.2f alpha %2d  m_for_mass %2d got %.3f  %s' % (
            tag, rec['tokens'], rec['mean_len'], rec['alphabet'], m, got,
            ' '.join(rec['rules'])))
    save('e01_degree', out)
    csv('e01_degree', ['corpus', 'language', 'register', 'positions', 'mean_len',
                       'alphabet', 'm_for_mass', 'absorbed_at_m', 'rules'], rows)
    return out


# ---------------------------------------------------------------------------
# e02: the manuscript with its digraphs written as single glyphs
# ---------------------------------------------------------------------------

def e02_section(tag):
    """One section, k = 0,1,2,3,6 plus the variant that merges `ct`."""
    which, s = tag.split(':')
    c = L.corpus(which)
    sr, sp = R.section_rows(c, s)
    if M.positions(sr) < 400:
        return None
    rec = dict(tokens=M.positions(sr), types=len(set(A.tokens(sr))), k={})
    for k in (0, 1, 2, 3, 6):
        if k == 0:
            mg, rules = sr, []
        else:
            mg, rules = M.merge_eva(sr, k)
        d = M.measure(mg, sp, reps=REPS, seed=SEED)
        d['rules'] = [r['rule'] for r in rules]
        d['absorbed'] = M.absorbed(sr, mg)
        rec['k'][str(k)] = d
        print('%-6s k=%d absorbed %.4f br4 %.3f br1 %.3f alpha %2d ratio %s novel %s' % (
            tag, k, d['absorbed'], d['breadth4'], d['breadth1'], d['alphabet'],
            r3(d['ratio']), r3(d['novel'])), flush=True)
    mg, rules = M.merge_eva(sr, 6, with_ct=True)
    d = M.measure(mg, sp, reps=REPS, seed=SEED)
    d['rules'] = [r['rule'] for r in rules]
    d['absorbed'] = M.absorbed(sr, mg)
    rec['k']['6+ct'] = d
    print('%-6s k=6+ct absorbed %.4f br4 %.3f br1 %.3f' % (
        tag, d['absorbed'], d['breadth4'], d['breadth1']), flush=True)
    save_part('e02', tag, rec)
    return rec


def e02(which_list=('ZL', 'IT')):
    """Every section of the requested witness, through e02_section, then merged."""
    out = dict(protocol='manuscript sections on their own lines and pages (wave 19 '
                        'e01), then with the digraph rules applied; k = rules applied, '
                        'longest first, by frequency', sections={})
    for tag in pending('e02'):
        which = tag.split(':')[0]
        if which_list and which not in which_list:
            continue
        e02_section(tag)
    for tag, rec in load_parts('e02').items():
        out['sections'][tag] = rec
    save('e02_manuscript', out)
    return out


# ---------------------------------------------------------------------------
# e03: every real corpus, the coarse grid
# ---------------------------------------------------------------------------

def e03(tags=None):
    tags = tags or M.REAL
    for tag in tags:
        lines, po = A.pag(tag)
        rec = dict(meta=corpus_meta(tag), m={})
        for m in GRID:
            mg, rules = M.merge_rules(lines, m)
            d = M.measure(mg, po, reps=REPS, seed=SEED)
            d['rules'] = [r['rule'] for r in rules]
            d['absorbed'] = M.absorbed(lines, mg)
            rec['m'][str(m)] = d
            print('%-18s m=%-2d absorbed %.4f br4 %.3f br1 %.3f alpha %2d ratio %s novel %s' % (
                tag, m, d['absorbed'], d['breadth4'], d['breadth1'], d['alphabet'],
                r3(d['ratio']), r3(d['novel'])))
        save_part('e03', tag, rec)
    return load_parts('e03')


# ---------------------------------------------------------------------------
# e03m: every real corpus at its own mass-matched merge degree
# ---------------------------------------------------------------------------

def e03m(tags=None):
    """The comparison that holds the merge degree fixed instead of the rule count:
    every corpus at the m that absorbs as much of its own text as EVA's six rules
    absorb of section B."""
    tags = tags or M.REAL
    deg = load_parts('e01')
    if 'e01_degree' in deg:
        deg = deg['e01_degree']
    else:
        with open(os.path.join(DATA, 'e01_degree.json'), encoding='utf-8') as fh:
            deg = json.load(fh)
    target = deg['mass_target']['absorbed']
    for tag in tags:
        lines, po = A.pag(tag)
        m, _, _ = M.m_for_mass(lines, target)
        rec = dict(meta=corpus_meta(tag), m=m, target=target)
        mg, rules = M.merge_rules(lines, m)
        d = M.measure(mg, po, reps=REPS, seed=SEED)
        d['rules'] = [r['rule'] for r in rules]
        d['absorbed'] = M.absorbed(lines, mg)
        rec['after'] = d
        rec['before'] = M.measure(lines, po, reps=REPS, seed=SEED)
        print('%-18s m=%d absorbed %.4f br4 %.3f -> %.3f  novel %s -> %s' % (
            tag, m, d['absorbed'], rec['before']['breadth4'], d['breadth4'],
            r3(rec['before']['novel']), r3(d['novel'])))
        save_part('e03m', tag, rec)
    return load_parts('e03m')


# ---------------------------------------------------------------------------
# e04: the fine sweep
# ---------------------------------------------------------------------------

def e04(tags=None):
    tags = tags or FINE_SET
    for tag in tags:
        lines, po = A.pag(tag)
        rec = dict(meta=corpus_meta(tag), m={})
        for m in FINE:
            mg, rules = M.merge_rules(lines, m)
            d = M.measure(mg, po, reps=REPS, seed=SEED)
            d['rules'] = [r['rule'] for r in rules]
            d['absorbed'] = M.absorbed(lines, mg)
            rec['m'][str(m)] = d
            print('%-18s m=%-2d absorbed %.4f br4 %.3f br1 %.3f alpha %2d ratio %s novel %s' % (
                tag, m, d['absorbed'], d['breadth4'], d['breadth1'], d['alphabet'],
                r3(d['ratio']), r3(d['novel'])))
        save_part('e04', tag, rec)
    return load_parts('e04')


# ---------------------------------------------------------------------------
# e05: does the merge have to be of the commonest pairs
# ---------------------------------------------------------------------------

def e05(tags=None):
    """Three ways to pick six pairs: the commonest, six drawn at random with
    probability proportional to their own count, and the six rarest.  If the
    commonest is what matters, `top` moves and `rare` does not."""
    tags = tags or CTRL_SET
    out = {}
    for tag in tags:
        lines, po = A.pag(tag)
        rec = dict(meta=corpus_meta(tag), arms={})
        base = M.measure(lines, po, reps=REPS, seed=SEED)
        rec['arms']['none'] = base
        for mode, seed in (('top', 7), ('random', 11), ('random', 12), ('rare', 7)):
            mg, rules = M.merge_rules(lines, 6, mode=mode, seed=seed)
            d = M.measure(mg, po, reps=REPS, seed=SEED)
            d['rules'] = [r['rule'] for r in rules]
            d['absorbed'] = M.absorbed(lines, mg)
            key = mode if mode != 'random' else '%s%d' % (mode, seed)
            rec['arms'][key] = d
            print('%-18s %-8s absorbed %.4f br4 %.3f ratio %s novel %s | %s' % (
                tag, key, d['absorbed'], d['breadth4'], r3(d['ratio']), r3(d['novel']),
                ' '.join(d['rules'])))
        # letter-pairs only, so no compound rule can form
        mg, rules = M.merge_rules(lines, 6, letters_only=True)
        d = M.measure(mg, po, reps=REPS, seed=SEED)
        d['rules'] = [r['rule'] for r in rules]
        d['absorbed'] = M.absorbed(lines, mg)
        rec['arms']['letters_only'] = d
        print('%-18s %-8s absorbed %.4f br4 %.3f | %s' % (
            tag, 'letters', d['absorbed'], d['breadth4'], ' '.join(d['rules'])))
        out[tag] = rec
        save_part('e05', tag, rec)
    save('e05_controls', out)
    return out


# ---------------------------------------------------------------------------
# e06: how far the merge has to go
# ---------------------------------------------------------------------------

def e06(tags=None):
    """Past twelve merges, to find where the novel share crosses the manuscript's
    band, and what the breadth is doing there."""
    tags = tags or ('english_pp', 'latin_nat', 'german_recipes')
    out = {}
    for tag in tags:
        lines, po = A.pag(tag)
        rec = dict(meta=corpus_meta(tag), m={})
        for m in LONG:
            mg, rules = M.merge_rules(lines, m)
            d = M.measure(mg, po, reps=REPS, seed=SEED)
            d['rules'] = [r['rule'] for r in rules]
            d['absorbed'] = M.absorbed(lines, mg)
            rec['m'][str(m)] = d
            print('%-18s m=%-2d absorbed %.4f br4 %.3f alpha %2d ratio %s novel %s' % (
                tag, m, d['absorbed'], d['breadth4'], d['alphabet'],
                r3(d['ratio']), r3(d['novel'])))
        out[tag] = rec
        save_part('e06', tag, rec)
    for tag, rec in load_parts('e06').items():
        out.setdefault(tag, rec)
    save('e06_long', out)
    return out


# ---------------------------------------------------------------------------
# e07: the estimator against its own sample size (wave 19 wrote this, never ran it)
# ---------------------------------------------------------------------------

def e07(tags=('english_pp', 'latin_nat', 'german_recipes', 'ZL:B')):
    """Breadth as a function of how many symbol positions the estimator sees.  A
    merge removes positions, so this is the control that says whether any movement
    is the merge or the count."""
    out = dict(protocol='one corpus cut to n tokens, paginated, breadth at order four '
                        'in sample and held out, at each n', curves={})
    for tag in tags:
        if ':' in tag:
            sr, sp = M.manuscript_sections(tag.split(':')[0], (tag.split(':')[1],))[tag]
            base, base_pages = sr, sp
        else:
            base, _ = A.pag(tag, n=23143)
            base_pages = None
        pts = {}
        for n in (1000, 2000, 4000, 6259, 9000, 12000):
            tot, cut = 0, []
            for Ln in base:
                if tot >= n:
                    break
                cut.append(Ln)
                tot += len(Ln)
            if tot < n * 0.9:
                continue
            po = A.pag_of_lines(cut)[1]
            if len(set(po)) < 2:
                continue
            b4 = A.breadth_pair(cut, po, order=4)
            pts[n] = dict(tokens=tot, positions=M.positions(cut),
                          insample=b4['insample']['breadth'],
                          heldout=b4['heldout']['breadth'])
            print('%-18s n=%5d pos %6d insample %.3f heldout %.3f' % (
                tag, tot, pts[n]['positions'], b4['insample']['breadth'],
                b4['heldout']['breadth']))
        out['curves'][tag] = pts
    save('e07_estimator', out)
    return out


# ---------------------------------------------------------------------------
# e09: the manuscript swept the same way, so the two curves can be read together
# ---------------------------------------------------------------------------

def e09(tag='ZL:B'):
    """The manuscript through the same merge grid a real corpus gets: its own
    commonest pairs, not the EVA rules.  If the transcription convention were the
    cause, this curve would start where the real corpora start."""
    which, sec = tag.split(':')
    sr, sp = M.manuscript_sections(which, (sec,))[tag]
    out = dict(protocol='one section, its own commonest pairs merged, m = 0 to 28, '
                        'wave 19 estimator on its own pages', section=tag, m={})
    for m in (0, 3, 6, 10, 12, 16, 20, 24, 28):
        mg, rules = M.merge_rules(sr, m)
        d = M.measure(mg, sp, reps=REPS, seed=SEED)
        d['rules'] = [r['rule'] for r in rules]
        d['absorbed'] = M.absorbed(sr, mg)
        out['m'][str(m)] = d
        print('%-5s m=%-2d absorbed %.4f br4 %.3f br1 %.3f alpha %2d ratio %s novel %s' % (
            tag, m, d['absorbed'], d['breadth4'], d['breadth1'], d['alphabet'],
            r3(d['ratio']), r3(d['novel'])), flush=True)
    save('e09_manuscript_long', out)
    csv('e09_manuscript_long', ['section', 'm', 'absorbed', 'alphabet', 'breadth4',
                                'breadth1', 'ratio', 'novel'],
        [[tag, m, round(d['absorbed'], 4), d['alphabet'], round(d['breadth4'], 3),
          round(d['breadth1'], 3), r3(d['ratio']), r3(d['novel'])]
         for m, d in sorted(out['m'].items(), key=lambda x: int(x[0]))])
    return out


# ---------------------------------------------------------------------------
# e08: the tables, and the numbers the answer is made of
# ---------------------------------------------------------------------------

def e08():
    out = dict(protocol='every table above, plus the reachable-gap arithmetic')
    p3 = load_parts('e03')
    p3m = load_parts('e03m')
    p4 = load_parts('e04')
    p5 = load_parts('e05')
    p6 = load_parts('e06')
    man = dict(sections=load_parts('e02'))
    save('e02_manuscript', man)
    with open(os.path.join(DATA, 'e01_degree.json'), encoding='utf-8') as fh:
        deg = json.load(fh)

    # the manuscript's own band, before and after its digraphs are merged
    ms = {}
    for tag, rec in man['sections'].items():
        ms[tag] = {k: dict(breadth4=v['breadth4'], breadth1=v['breadth1'],
                           ratio=v['ratio'], novel=v['novel'], absorbed=v['absorbed'])
                   for k, v in rec['k'].items()}
    out['manuscript'] = ms

    # the manuscript, one row per section and k
    rows = []
    for tag, rec in man['sections'].items():
        which, sec = tag.replace('-', ':').split(':')
        for k, d in rec['k'].items():
            rows.append([which, sec, k, round(d['absorbed'], 4), d['alphabet'],
                         round(d['breadth4'], 3), round(d['breadth1'], 3),
                         r3(d['ratio']), r3(d['novel']), ' '.join(d['rules'])])
    csv('e02_manuscript', ['which', 'section', 'k', 'absorbed', 'alphabet', 'breadth4',
                           'breadth1', 'ratio', 'novel', 'rules'], rows)

    # the estimator's own sample-size curve
    with open(os.path.join(DATA, 'e07_estimator.json'), encoding='utf-8') as fh:
        e7 = json.load(fh)
    rows = []
    for tag, pts in e7['curves'].items():
        for n, d in sorted(pts.items(), key=lambda x: int(x[0])):
            rows.append([tag, n, d['positions'], round(d['insample'], 3),
                         round(d['heldout'], 3)])
    csv('e07_estimator', ['object', 'tokens', 'positions', 'breadth_insample',
                          'breadth_heldout'], rows)

    # the real corpora, coarse grid
    rows = []
    for tag, rec in p3.items():
        for m, d in rec['m'].items():
            rows.append([tag, rec['meta']['language'], rec['meta']['register'], m,
                         round(d['absorbed'], 4), d['alphabet'],
                         round(d['breadth4'], 3), round(d['breadth1'], 3),
                         r3(d['ratio']), r3(d['novel'])])
    csv('e03_real', ['corpus', 'language', 'register', 'm', 'absorbed', 'alphabet',
                     'breadth4', 'breadth1', 'ratio', 'novel'], rows)

    # ranges at each m, so the answer can be read off one table
    rng = {}
    for m in GRID:
        v4 = [p3[t]['m'][str(m)]['breadth4'] for t in p3 if str(m) in p3[t]['m']]
        v1 = [p3[t]['m'][str(m)]['breadth1'] for t in p3 if str(m) in p3[t]['m']]
        vn = [p3[t]['m'][str(m)]['novel'] for t in p3 if str(m) in p3[t]['m']
              and p3[t]['m'][str(m)].get('novel') is not None]
        vr = [p3[t]['m'][str(m)]['ratio'] for t in p3 if str(m) in p3[t]['m']
              and p3[t]['m'][str(m)].get('ratio') is not None]
        rng[str(m)] = dict(n=len(v4), breadth4=(min(v4), max(v4)),
                           breadth4_mean=statistics.mean(v4),
                           breadth1=(min(v1), max(v1)),
                           novel=(min(vn), max(vn)) if vn else None,
                           ratio=(min(vr), max(vr)) if vr else None)
    out['real_ranges'] = rng
    save('e03_real', p3)
    save('e04_fine', p4)

    # the mass-matched comparison, per corpus
    rows = []
    for tag, rec in p3m.items():
        b, a = rec['before'], rec['after']
        rows.append([tag, rec['meta']['language'], rec['m'], round(a['absorbed'], 4),
                     round(b['breadth4'], 3), round(a['breadth4'], 3),
                     round(a['breadth4'] - b['breadth4'], 3),
                     r3(b['novel']), r3(a['novel']),
                     r3(b['ratio']), r3(a['ratio'])])
    csv('e03m_matched', ['corpus', 'language', 'm', 'absorbed', 'breadth4_before',
                         'breadth4_after', 'delta_breadth4', 'novel_before',
                         'novel_after', 'ratio_before', 'ratio_after'], rows)
    db = [r[6] for r in rows if r[6] is not None]
    out['matched'] = dict(n=len(rows), delta_breadth4=(min(db), max(db)),
                          delta_mean=statistics.mean(db),
                          m_values=sorted({r[2] for r in rows}))

    # fine sweep
    rows = []
    for tag, rec in p4.items():
        for m, d in rec['m'].items():
            rows.append([tag, m, round(d['absorbed'], 4), d['alphabet'],
                         round(d['breadth4'], 3), round(d['breadth1'], 3),
                         r3(d['ratio']), r3(d['novel'])])
    csv('e04_fine', ['corpus', 'm', 'absorbed', 'alphabet', 'breadth4', 'breadth1',
                     'ratio', 'novel'], rows)

    # controls
    rows = []
    for tag, rec in p5.items():
        for arm, d in rec['arms'].items():
            rows.append([tag, arm, round(d.get('absorbed', 0.0), 4), d['alphabet'],
                         round(d['breadth4'], 3), r3(d['ratio']), r3(d['novel']),
                         ' '.join(d.get('rules', []))])
    csv('e05_controls', ['corpus', 'arm', 'absorbed', 'alphabet', 'breadth4', 'ratio',
                         'novel', 'rules'], rows)

    # the long sweep, and where novel share crosses the manuscript's band
    rows = []
    for tag, rec in p6.items():
        for m, d in rec['m'].items():
            rows.append([tag, m, round(d['absorbed'], 4), d['alphabet'],
                         round(d['breadth4'], 3), r3(d['ratio']), r3(d['novel'])])
    csv('e06_long', ['corpus', 'm', 'absorbed', 'alphabet', 'breadth4', 'ratio',
                     'novel'], rows)
    cross = {}
    for tag, rec in p6.items():
        seq = sorted(((int(m), d) for m, d in rec['m'].items()))
        hit = [(m, d['novel'], d['breadth4']) for m, d in seq
               if d.get('novel') is not None]
        cross[tag] = dict(points=[dict(m=m, novel=n, breadth4=b) for m, n, b in hit],
                          reaches_033=next((m for m, n, b in hit if n <= 0.327), None),
                          reaches_020=next((m for m, n, b in hit if n <= 0.20), None))
    out['crossing'] = cross
    save('e08_answer', out)
    return out


STAGE_FN = {'e02': None, 'e03': None, 'e03m': None, 'e04': None, 'e05': None, 'e06': None}


def pending(stage):
    """The tags of one stage that have no part on disk yet."""
    have = set(load_parts(stage).keys())
    if stage == 'e02':
        order = [t for t in ('ZL:B', 'ZL:S', 'ZL:H', 'ZL:T', 'ZL:C', 'IT:B')]
    elif stage == 'e06':
        order = ['english_pp', 'latin_nat', 'german_recipes']
    elif stage in ('e04',):
        order = list(FINE_SET)
    elif stage in ('e05',):
        order = list(CTRL_SET)
    else:
        order = list(M.REAL)
    return [t for t in order if t.replace(':', '-') not in have]


def go(stage, budget=100):
    """Run one stage's pending parts until the budget is spent, so a long sweep
    fits inside one call and resumes on the next."""
    import time
    t0 = time.time()
    for tag in pending(stage):
        if time.time() - t0 > budget:
            print('[budget spent; %s still pending]' % ', '.join(pending(stage)))
            return
        print('[%s %s]' % (stage, tag), flush=True)
        if stage == 'e02':
            e02_section(tag)
        elif stage == 'e03':
            e03([tag])
        elif stage == 'e03m':
            e03m([tag])
        elif stage == 'e04':
            e04([tag])
        elif stage == 'e05':
            e05([tag])
        elif stage == 'e06':
            e06([tag])
    print('[%s complete]' % stage)


if __name__ == '__main__':
    stage = sys.argv[1] if len(sys.argv) > 1 else ''
    rest = sys.argv[2:]
    if stage == 'go':
        go(rest[0], float(rest[1]) if len(rest) > 1 else 100.0)
    elif stage == 'e01':
        e01()
    elif stage == 'e02':
        e02(tuple(rest) or e02.__defaults__[0])
    elif stage == 'e03':
        e03(rest or None)
    elif stage == 'e03m':
        e03m(rest or None)
    elif stage == 'e04':
        e04(rest or None)
    elif stage == 'e05':
        e05(rest or None)
    elif stage == 'e06':
        e06(rest or None)
    elif stage == 'e07':
        e07(tuple(rest) or e07.__defaults__[0])
    elif stage == 'e08':
        e08()
    elif stage == 'e09':
        e09(rest[0] if rest else 'ZL:B')
    else:
        print(__doc__)
