#!/usr/bin/env python3
"""Wave 17 lane A: is section B's page-level repetition a register or a grammar?
The experiments.

    python3 w17run.py e01     # the page measurement, every corpus at B's size
    python3 w17run.py e02     # the profile behind the number, and the unigram's share of it
    python3 w17run.py e03     # the rank-band shape against the language's own mixture
    python3 w17run.py e04     # can the measurement separate the two? the regressions
    python3 w17run.py e05     # sensitivity: page size, window, n, and B's own pages
    python3 w17run.py e06     # by register: does any register produce B's value?

Each stage writes its own JSON under ../data and its own CSV under ../tables, so a
reader can run one and read one.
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
import w17lib as U                                                    # noqa: E402
import w10lib as L                                                    # noqa: E402
import w16lib as R                                                    # noqa: E402

DATA = os.path.join(os.path.dirname(HERE), 'data')
TAB = os.path.join(os.path.dirname(HERE), 'tables')
os.makedirs(DATA, exist_ok=True)
os.makedirs(TAB, exist_ok=True)

SEED = 11
REPS = 200


def save(name, obj):
    with open(os.path.join(DATA, name + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(U.r4(obj), fh, indent=1, sort_keys=True)
    return obj


def csv(name, header, rows):
    with open(os.path.join(TAB, name + '.csv'), 'w', encoding='utf-8') as fh:
        fh.write(','.join(header) + '\n')
        for r in rows:
            fh.write(','.join('' if v is None else str(v) for v in r) + '\n')


def mean(v):
    return U.mean(v)


def sd(v):
    return U.sd(v)


# ---------------------------------------------------------------------------
# e01: the page measurement, every corpus at B's size
# ---------------------------------------------------------------------------

def e01():
    out = dict(protocol=dict(tokens=U.N_B, page=U.PAGE, n=100, reps=REPS, seed=SEED),
               corpora={})
    rows = []
    for tag in U.TAGS:
        pages = U.pages_at(tag)
        m100 = U.page_measure(pages, n=100, reps=REPS, seed=SEED)
        m200 = U.page_measure(pages, n=200, reps=REPS, seed=SEED)
        if not m100:
            continue
        ttr = [p['ttr'] for p in m100]
        rec = dict(tag=tag, language=U.META.get(tag, {}).get('language', '—'),
                   register=U.META.get(tag, {}).get('register', 'Currier B prose'),
                   pages=len(m100), tokens=sum(len(x) for Lns in pages for x in Lns),
                   types=len(set(U.tokens(pages))),
                   ttr100=mean(ttr), ttr100_min=min(ttr), ttr100_max=max(ttr),
                   ttr100_sd=sd(ttr),
                   ttr200=mean([p['ttr'] for p in m200]) if m200 else None,
                   pages200=len(m200),
                   top10=mean([p['top10'] for p in m100]),
                   per_page=[dict(tokens=p['tokens'], lines=p['lines'], ttr=p['ttr'],
                                  top10=p['top10']) for p in m100])
        if ':' in tag:
            which, sec = tag.split(':')
            c = L.corpus(which)
            sr, sp = R.section_rows(c, sec)
            own = R.page_rows(sr, sp)
            om = U.page_measure(list(own.values()), n=100, reps=REPS, seed=SEED)
            rec['own_pages'] = len(om)
            rec['ttr100_own_pages'] = mean([p['ttr'] for p in om]) if om else None
        out['corpora'][tag] = rec
        rows.append([tag, rec['language'], rec['register'], rec['pages'], rec['tokens'],
                     rec['types'], round(rec['ttr100'], 4), round(rec['ttr100_min'], 4),
                     round(rec['ttr100_max'], 4),
                     None if rec['ttr200'] is None else round(rec['ttr200'], 4),
                     round(rec['top10'], 4),
                     None if rec.get('ttr100_own_pages') is None
                     else round(rec['ttr100_own_pages'], 4)])
    save('e01_pages', out)
    csv('e01_pages', ['tag', 'language', 'register', 'pages', 'tokens', 'types',
                      'ttr100', 'ttr100_min', 'ttr100_max', 'ttr200', 'top10',
                      'ttr100_own_pages'], rows)
    for tag in ('ZL:B', 'ZL:S', 'ZL:H', 'ZL:T', 'ZL:C', 'IT:B'):
        d = out['corpora'][tag]
        print('%-6s pages %2d tok %5d ttr100 %.3f [%.3f %.3f] ttr200 %s own pages %.3f'
              % (tag, d['pages'], d['tokens'], d['ttr100'], d['ttr100_min'],
                 d['ttr100_max'], d['ttr200'], d['ttr100_own_pages']))
    ranked = sorted((d['ttr100'], t) for t, d in out['corpora'].items() if ':' not in t)
    print('real corpora ttr100, lowest first:')
    for v, t in ranked:
        print('   %-18s %.3f' % (t, v))
    return out


# ---------------------------------------------------------------------------
# e02: the profile behind the number
# ---------------------------------------------------------------------------

def e02():
    out = dict(protocol=dict(tokens=U.N_B, page=U.PAGE, n=100), corpora={})
    rows = []
    for tag in U.TAGS:
        pages = U.pages_at(tag)
        p = U.profile(pages)
        an = U.analytic_ttr(pages, 100)
        obs = mean([x['ttr'] for x in U.page_measure(pages, n=100, reps=REPS, seed=SEED)])
        rec = dict(p, analytic100=an, observed100=obs,
                   local=obs - an, local_rel=obs / an if an else None)
        out['corpora'][tag] = rec
        rows.append([tag, rec['tokens'], rec['types'], round(rec['ttr'], 4),
                     round(rec['hapax'], 4), rec['k2'], round(rec['k2_share'], 4),
                     round(rec['top10'], 4), round(rec['top25'], 4),
                     round(rec['top100'], 4), round(rec['mid_share'], 4),
                     round(an, 4), round(obs, 4), round(rec['local'], 4)])
    save('e02_profile', out)
    csv('e02_profile', ['tag', 'tokens', 'types', 'ttr', 'hapax', 'k2', 'k2_share',
                        'top10', 'top25', 'top100', 'mid_share', 'analytic100',
                        'observed100', 'local'], rows)
    for tag in ('ZL:B', 'english_pp', 'english_tech', 'english_recipes', 'latin_nat'):
        d = out['corpora'][tag]
        print('%-16s types %4d hapax %.3f k2 %3d (%.3f) top10 %.3f top100 %.3f analytic %.3f obs %.3f local %+.3f'
              % (tag, d['types'], d['hapax'], d['k2'], d['k2_share'], d['top10'],
                 d['top100'], d['analytic100'], d['observed100'], d['local']))
    return out


# ---------------------------------------------------------------------------
# e03: the rank-band shape, against the language's own mixture
# ---------------------------------------------------------------------------

def e03():
    out = dict(note='observed against expected token mass by reference-unigram rank '
                     'band; the reference is the pooled unigram of every corpus of the '
                     'same language at the branch size, for the manuscript it is ZL',
               bands={}, corpora={})
    rows = []
    zl = Counter(U.tokens([U.full_lines('voynich')]))
    it = Counter(U.tokens([L.corpus('IT')['lines']]))
    for tag in U.TAGS:
        pages = U.pages_at(tag)
        n = sum(len(x) for Lns in pages for x in Lns)
        if tag == 'voynich':
            ref, refname = zl, 'ZL corpus'
        elif tag.startswith('IT:'):
            ref, refname = it, 'IT2a corpus'
        elif ':' in tag:
            ref, refname = zl, 'ZL corpus'
        else:
            ref, members = U.language_pool(U.META[tag]['language'])
            refname = '+'.join(members) if len(members) < 4 else '%s pool (%d corpora)' % (
                U.META[tag]['language'], len(members))
        bands = U.band_table(pages, ref, n)
        rec = dict(reference=refname, reference_types=len(ref), tokens=n,
                   bands=bands,
                   head=next((b['ratio'] for b in bands if b['lo'] == 1), None),
                   tail=next((b['ratio'] for b in bands if b['lo'] == 401), None))
        out['corpora'][tag] = rec
        for b in bands:
            rows.append([tag, refname, '%d-%s' % (b['lo'], b['hi'] if b['hi'] < 10 ** 9 else 'all'),
                         round(b['observed'], 1), round(b['expected'], 1),
                         None if b['ratio'] is None else round(b['ratio'], 3)])
    save('e03_bands', out)
    csv('e03_bands', ['tag', 'reference', 'rank_band', 'observed', 'expected', 'ratio'], rows)
    for tag in ('ZL:B', 'english_pp', 'english_tech', 'english_recipes', 'latin_nat',
                'english_prayer', 'latin_plin_ep'):
        d = out['corpora'][tag]
        print('%-16s ref %-24s head %.2f tail %.2f' % (tag, d['reference'], d['head'], d['tail']))
    return out


# ---------------------------------------------------------------------------
# e04: can the measurement separate the two?
# ---------------------------------------------------------------------------

def e04():
    p1 = json.load(open(os.path.join(DATA, 'e01_pages.json'), encoding='utf-8'))
    p2 = json.load(open(os.path.join(DATA, 'e02_profile.json'), encoding='utf-8'))
    real = [t for t in U.REAL]
    out = dict(protocol=dict(tokens=U.N_B, page=U.PAGE, n=100), regressions={}, position={},
               breadth={})
    y = [p1['corpora'][t]['ttr100'] for t in real]
    for name, key in (('top10_share', 'top10'), ('top100_share', 'top100'),
                      ('analytic_unigram', 'analytic100'), ('types', 'types'),
                      ('hapax_share', 'hapax')):
        x = [p2['corpora'][t][key] for t in real]
        fit = U.ols(x, y)
        fit['predictor'] = name
        fit['b_value'] = p2['corpora']['ZL:B'][key]
        fit['b_predicted'] = fit['intercept'] + fit['slope'] * fit['b_value']
        fit['b_residual'] = p2['corpora']['ZL:B']['observed100'] - fit['b_predicted']
        fit['b_in_range'] = bool(min(x) <= fit['b_value'] <= max(x))
        fit['x_min'] = min(x)
        fit['x_max'] = max(x)
        out['regressions'][name] = fit
        print('TTR100 ~ %-16s R2 %.3f  slope %+.4f  B pred %.3f resid %+.3f  B in range %s'
              % (name, fit['r2'], fit['slope'], fit['b_predicted'], fit['b_residual'],
                 fit['b_in_range']))
    for key, label in (('types', 'types'), ('hapax', 'hapax share'),
                       ('k2_share', 'doubleton share'), ('top10', 'top-10 share'),
                       ('top100', 'top-100 share'), ('ttr100', 'types per token at 100'),
                       ('ttr200', 'types per token at 200')):
        vals = []
        for t in real:
            v = p1['corpora'][t].get(key) if key in ('ttr100', 'ttr200') else p2['corpora'][t].get(key)
            if v is not None:
                vals.append((v, t))
        b = p1['corpora']['ZL:B'][key] if key in ('ttr100', 'ttr200') else p2['corpora']['ZL:B'][key]
        below = [t for v, t in vals if v < b]
        out['position'][key] = dict(b=b, real_min=min(vals)[0], real_max=max(vals)[0],
                                    real_min_tag=min(vals)[1], real_max_tag=max(vals)[1],
                                    below=len(below), of=len(vals),
                                    below_tags=[t for v, t in sorted(vals) if v < b][:6])
        print('%-22s B %.3f  real %.3f (%s) to %.3f (%s)  %d of %d below B'
              % (label, b, min(vals)[0], min(vals)[1], max(vals)[0], max(vals)[1],
                 len(below), len(vals)))
    breadth_tags = U.REAL + ['ZL:B', 'IT:B', 'ZL:S']
    for order in (4, 1):
        tab = {}
        for tag in breadth_tags:
            lines = [Ln for Lns in U.pages_at(tag) for Ln in Lns]
            tab[tag] = U.glyph_stats(lines, order=order)
        vals = [(tab[t]['breadth'], t) for t in real]
        out['breadth'][str(order)] = dict(
            per_corpus=tab,
            b=tab['ZL:B']['breadth'],
            real_min=min(vals)[0], real_min_tag=min(vals)[1],
            real_max=max(vals)[0], real_max_tag=max(vals)[1],
            b_alphabet=tab['ZL:B']['alphabet'], b_h1=tab['ZL:B']['h1'],
            b_rel=tab['ZL:B']['breadth'] / tab['ZL:B']['h1'])
        print('breadth order %d: B %.3f bits (alphabet %d, H1 %.3f, rel %.3f) real %.3f (%s) to %.3f (%s)'
              % (order, tab['ZL:B']['breadth'], tab['ZL:B']['alphabet'], tab['ZL:B']['h1'],
                 tab['ZL:B']['breadth'] / tab['ZL:B']['h1'], min(vals)[0], min(vals)[1],
                 max(vals)[0], max(vals)[1]))
    save('e04_separability', out)
    csv('e04_separability', ['predictor', 'r2', 'slope', 'intercept', 'b_value',
                             'b_predicted', 'b_residual', 'b_in_range', 'x_min', 'x_max'],
        [[k, round(v['r2'], 4), round(v['slope'], 5), round(v['intercept'], 5),
          round(v['b_value'], 4), round(v['b_predicted'], 4), round(v['b_residual'], 4),
          v['b_in_range'], round(v['x_min'], 4), round(v['x_max'], 4)]
         for k, v in out['regressions'].items()])
    return out


# ---------------------------------------------------------------------------
# e05: sensitivity
# ---------------------------------------------------------------------------

def e05():
    probe = ['ZL:B', 'ZL:S', 'english_pp', 'english_tech', 'english_recipes',
             'english_prayer', 'latin_nat', 'latin_plin_ep']
    out = dict(protocol=dict(tokens=U.N_B), page_size={}, window={}, n={}, own_pages={})
    rows = []
    for page in (200, 282, 329, 400, 500):
        rec = {}
        for tag in probe:
            pages = U.pages_at(tag, page=page)
            m = U.page_measure(pages, n=100, reps=REPS, seed=SEED)
            rec[tag] = dict(pages=len(m), ttr100=mean([x['ttr'] for x in m]))
            rows.append(['page_size', page, tag, len(m), round(rec[tag]['ttr100'], 4)])
        out['page_size'][str(page)] = rec
    for off in ('first', 'middle', 'last'):
        rec = {}
        for tag in U.REAL:
            lines = U.full_lines(tag)
            tot = sum(len(x) for x in lines)
            if tot <= U.N_B:
                sub = lines
            elif off == 'first':
                sub, _ = U.F6.cut(lines, U.N_B)
            elif off == 'last':
                acc, i = 0, len(lines)
                while i > 0 and acc + len(lines[i - 1]) <= U.N_B:
                    i -= 1
                    acc += len(lines[i])
                sub = lines[i:]
            else:
                sub = U.middle(lines, U.N_B)
            pages = U.F6.paginate(sub, max(1, int(round(sum(len(x) for x in sub) / U.PAGE))))
            m = U.page_measure(pages, n=100, reps=REPS, seed=SEED)
            rec[tag] = dict(tokens=sum(len(x) for x in sub), pages=len(m),
                            ttr100=mean([x['ttr'] for x in m]))
        out['window'][off] = rec
    for tag in probe:
        pages = U.pages_at(tag)
        rec = {}
        for n in (100, 200):
            m = U.page_measure(pages, n=n, reps=REPS, seed=SEED)
            rec[str(n)] = dict(pages=len(m), ttr=mean([x['ttr'] for x in m]),
                               top10=mean([x['top10'] for x in m]))
            rows.append(['n', n, tag, len(m), round(rec[str(n)]['ttr'], 4)])
        out['n'][tag] = rec
    for which in ('ZL', 'IT'):
        c = L.corpus(which)
        sr, sp = R.section_rows(c, 'B')
        m = U.page_measure(list(R.page_rows(sr, sp).values()), n=100, reps=REPS, seed=SEED)
        out['own_pages'][which] = dict(pages=len(m), ttr100=mean([x['ttr'] for x in m]),
                                       ttr200=mean([x['ttr'] for x in
                                                    U.page_measure(list(R.page_rows(sr, sp).values()),
                                                                   n=200, reps=REPS, seed=SEED)]))
        rows.append(['own_pages', which, 'ZL:B', len(m), round(out['own_pages'][which]['ttr100'], 4)])
    save('e05_sensitivity', out)
    csv('e05_sensitivity', ['kind', 'value', 'tag', 'pages', 'ttr'], rows)
    for page, rec in out['page_size'].items():
        print('page %-4s ' % page + '  '.join('%s %.3f' % (t.split(':')[-1], rec[t]['ttr100'])
                                             for t in probe))
    print('own pages ZL B %.3f (200: %.3f) IT B %.3f'
          % (out['own_pages']['ZL']['ttr100'], out['own_pages']['ZL']['ttr200'],
             out['own_pages']['IT']['ttr100']))
    for off, rec in out['window'].items():
        vals = [rec[t]['ttr100'] for t in U.REAL]
        print('window %-6s real mean %.3f  min %.3f  max %.3f' % (off, mean(vals), min(vals), max(vals)))
    return out


# ---------------------------------------------------------------------------
# e06: by register
# ---------------------------------------------------------------------------

def e06():
    p1 = json.load(open(os.path.join(DATA, 'e01_pages.json'), encoding='utf-8'))
    p2 = json.load(open(os.path.join(DATA, 'e02_profile.json'), encoding='utf-8'))
    b = p1['corpora']['ZL:B']['ttr100']
    groups = defaultdict(list)
    for t in U.REAL:
        groups[U.META[t]['register']].append(t)
    out = dict(b_ttr100=b, registers={})
    rows = []
    for reg, tags in sorted(groups.items(), key=lambda kv: min(p1['corpora'][t]['ttr100'] for t in kv[1])):
        vals = sorted((p1['corpora'][t]['ttr100'], t) for t in tags)
        rec = dict(n=len(tags), min=vals[0][0], min_tag=vals[0][1],
                   median=statistics.median([v for v, _ in vals]),
                   max=vals[-1][0], max_tag=vals[-1][1],
                   at_or_below_b=[t for v, t in vals if v <= b],
                   corpora=[t for v, t in vals])
        out['registers'][reg] = rec
        rows.append([reg, rec['n'], round(rec['min'], 4), rec['min_tag'],
                     round(rec['median'], 4), round(rec['max'], 4), rec['max_tag'],
                     len(rec['at_or_below_b']), ' '.join(rec['at_or_below_b'])])
    save('e06_registers', out)
    csv('e06_registers', ['register', 'n', 'min_ttr100', 'min_tag', 'median_ttr100',
                          'max_ttr100', 'max_tag', 'n_at_or_below_B', 'tags_at_or_below_B'], rows)
    for reg, rec in out['registers'].items():
        print('%-22s n %2d  %.3f (%s) to %.3f  median %.3f  at or below B: %d'
              % (reg, rec['n'], rec['min'], rec['min_tag'], rec['max'], rec['median'],
                 len(rec['at_or_below_b'])))
    return out


if __name__ == '__main__':
    stage = sys.argv[1] if len(sys.argv) > 1 else 'e01'
    fn = dict(e01=e01, e02=e02, e03=e03, e04=e04, e05=e05, e06=e06).get(stage)
    if fn is None:
        sys.stderr.write('unknown stage %s\n' % stage)
        sys.exit(2)
    fn()
