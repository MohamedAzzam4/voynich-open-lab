#!/usr/bin/env python3
"""Fill the report skeleton with tables generated straight from out/*.json."""
import json, math

OUT = '/workspace/voy/out/'
r = json.load(open(OUT + 'results.json'))
ho = json.load(open(OUT + 'heldout_equal.json'))
p3 = json.load(open(OUT + 'part3.json'))
p4 = json.load(open(OUT + 'part4.json'))
p5 = json.load(open(OUT + 'part5.json'))
p6 = json.load(open(OUT + 'part6.json'))
sc = json.load(open(OUT + 'scorecard.json'))

def f(x, n=3):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return '-'
    return f'{x:.{n}f}'

NAT = ['Latin (Albert of Aix)', 'Latin (Secreta Secretorum)', 'Old Occitan (Bartsch)',
       'Hebrew (Genesis, unpointed)', 'Hebrew (Genesis, pointed)', 'Arabic (Quran)',
       'Italian (Rettorica)', 'Middle English (Cirurgie)', 'Old Norse (Codex Wormianus)',
       'Old Spanish (Picatrix)']

def t_word():
    L = ['| corpus | tokens (full) | TTR @10k | hapax share of types | mean word len | len CV | top-1 word share | Zipf slope (r1-1000) | Heaps beta |',
         '|---|---|---|---|---|---|---|---|---|']
    for k in ['VMS all', 'VMS Currier A', 'VMS Currier B'] + NAT:
        a = r[k]['agg']
        L.append(f"| {k} | {r[k]['n_full']} | {f(a['ttr'][0])} | {f(a['hapax_share'][0])} | "
                 f"{f(a['len_mean'][0],2)} | {f(a['len_sd'][0]/a['len_mean'][0])} | {f(a['top1'][0])} | "
                 f"{f(a['zipf_slope'][0])} | {f(a['heaps_beta'][0])} |")
    return '\n'.join(L)

def t_entropy():
    L = ['| corpus | symbols | H0 | H1 | H2 | held-out b1 | held-out b2 | held-out b3 |',
         '|---|---|---|---|---|---|---|---|']
    order = ['VMS EVA characters', 'VMS glyphs', 'VMS glyphs Currier A', 'VMS glyphs Currier B'] + \
            ['Latin (Albert of Aix)', 'Latin (Secreta)', 'Old Occitan (Bartsch)', 'Hebrew (Genesis, unpointed)',
             'Hebrew (Genesis, pointed)', 'Arabic (Quran)', 'Italian (Rettorica)',
             'Middle English (Cirurgie)', 'Old Norse (Codex)',
             'CIPHER Latin->substitution', 'CIPHER Latin->Vigenere', 'CIPHER Latin->homophonic',
             'CIPHER Latin->bigram expansion',
             'NULL VMS glyphs shuffled', 'NULL VMS glyph order-1 Markov',
             'NULL VMS glyph order-2 Markov', 'NULL VMS glyph order-3 Markov']
    for k in order:
        d = ho[k]
        L.append(f"| {k} | {d['V']} | {f(d['H0'])} | {f(d['H1'])} | {f(d['H2'])} | "
                 f"{f(d['b1'])} | {f(d['b2'])} | {f(d['b3'])} |")
    return '\n'.join(L)

def t_predict():
    L = ['| corpus | symbols | most-frequent baseline | order-1 | order-2 | order-3 |',
         '|---|---|---|---|---|---|']
    for k in ['VMS glyphs', 'VMS EVA chars', 'Latin', 'Old Occitan', 'Hebrew', 'Arabic',
              'CIPHER Latin->substitution', 'CIPHER Latin->bigram expansion']:
        d = p5['prediction'][k]
        L.append(f"| {k} | {d['V']} | {f(d['baseline'])} | {f(d['acc_o1'])} | {f(d['acc_o2'])} | {f(d['acc_o3'])} |")
    return '\n'.join(L)

def t_repetition():
    L = ['| corpus | adjacent-repeat excess (x i.i.d.) | excess d=2-5 | excess d=6-10 | repeated bigram coverage | repeated trigram coverage | repeated 4-gram coverage |',
         '|---|---|---|---|---|---|---|']
    for k in ['VMS all', 'VMS Currier A', 'VMS Currier B', 'Latin (Albert of Aix)', 'Old Occitan',
              'Italian', 'Hebrew', 'Arabic', 'Old Norse']:
        d = p4['repetition_normalised'][k]
        L.append(f"| {k} | {f(d['d1'],2)} | {f(d['d2_5'],2)} | {f(d['d6_10'],2)} | "
                 f"{f(d['obs_big2'])} | {f(d['obs_big3'])} | {f(d['obs_big4'])} |")
    return '\n'.join(L)

def t_scorecard():
    L = ['| statistic | Voynich | controls min | controls median | controls max | outside control range? |',
         '|---|---|---|---|---|---|']
    for x in sc:
        L.append(f"| {x['stat']} | {f(x['vms'])} | {f(x['lo'])} | {f(x['med'])} | {f(x['hi'])} | "
                 f"{'**yes**' if x['outside'] else 'no'} |")
    return '\n'.join(L)

def t_zipf():
    L = ['| corpus | ranks 1-50 | ranks 1-200 | ranks 1-1000 | ranks 1-5000 |',
         '|---|---|---|---|---|']
    for k in ['VMS all', 'VMS Currier A', 'VMS Currier B', 'Latin (Albert of Aix)', 'Old Occitan',
              'Italian', 'Hebrew', 'Arabic']:
        d = p4['zipf'][k]
        L.append('| ' + k + ' | ' + ' | '.join(f(d[kk][0]) for kk in ('50', '200', '1000', '5000')) + ' |')
    return '\n'.join(L)

def t_conv():
    L = ['| transcription | tokens | types | mean word len | H1 | H2 |',
         '|---|---|---|---|---|---|']
    for k in ['EVA (Takahashi IT2a) body', 'Maximal (chirila)', 'Minimal (chirila)',
              'Maximal Simplified (chirila)', 'EVA labels/marginalia only']:
        d = p3['conventions'][k]
        L.append(f"| {k} | {d['tokens']} | {d['types']} | {f(d['len_mean'],2)} | {f(d['H1'])} | {f(d['H2'])} |")
    return '\n'.join(L)

def t_ab():
    d = p3['reference_distances']; n = p3['AB_null']
    L = ['| comparison | word-distribution JSD (bits) | mean word length difference | H0 difference |',
         '|---|---|---|---|']
    for k, v in d.items():
        L.append(f"| {k} | {f(v['jsd'])} | {f(v['dlen'])} | {f(v['dH0'])} |")
    L.append(f"| permutation null for A vs B (300 random 114/82 page splits) | "
             f"{f(n['jsd'][0])} +/- {f(n['jsd'][1])} | {f(n['dlen'][0])} +/- {f(n['dlen'][1])} | "
             f"{f(n['dH0'][0])} +/- {f(n['dH0'][1])} |")
    return '\n'.join(L)

def t_boot():
    L = ['| corpus | held-out b1 | held-out b2 | held-out b3 |', '|---|---|---|---|']
    for k, v in p5['bootstrap_bits'].items():
        L.append(f"| {k} | {f(v['b1'][0])} +/- {f(v['b1'][1])} | {f(v['b2'][0])} +/- {f(v['b2'][1])} | "
                 f"{f(v['b3'][0])} +/- {f(v['b3'][1])} |")
    return '\n'.join(L)

def t_transforms():
    L = ['| transformation of the same 10k Latin words | types | mean word len | H1 | held-out b1 | held-out b2 |',
         '|---|---|---|---|---|---|']
    for k, v in p4['transformations'].items():
        L.append(f"| {k} | {v['types']} | {f(v['len_mean'],2)} | {f(v['H1'])} | {f(v['b1'])} | {f(v['b2'])} |")
    return '\n'.join(L)

def t_line():
    L = ['| position in line | n (matched) | types | TTR | mean word len | H of final glyph | top final glyphs |',
         '|---|---|---|---|---|---|---|']
    for k, v in p5['line_positions'].items():
        top = ', '.join(f'{g}({c})' for g, c in v['last_glyph'])
        L.append(f"| {k} | {v['n']} | {v['types']} | {f(v['ttr'])} | {f(v['len_mean'],2)} | "
                 f"{f(v['last_glyph_H'])} | {top} |")
    return '\n'.join(L)

def t_prefix():
    L = ['| corpus | distinct 2-symbol prefixes | mean types per prefix | largest family | share of tokens in top-20 prefixes |',
         '|---|---|---|---|---|']
    for k, v in p4['prefix_families'].items():
        L.append(f"| {k} | {v['prefixes']} | {f(v['mean_types_per_prefix'],1)} | {v['max_types_per_prefix']} | "
                 f"{f(v['top20_prefix_share'])} |")
    return '\n'.join(L)

T = {'T_WORD': t_word(), 'T_ENTROPY': t_entropy(), 'T_PREDICT': t_predict(), 'T_REP': t_repetition(),
     'T_SCORE': t_scorecard(), 'T_ZIPF': t_zipf(), 'T_CONV': t_conv(), 'T_AB': t_ab(),
     'T_BOOT': t_boot(), 'T_TRANS': t_transforms(), 'T_LINE': t_line(), 'T_PREFIX': t_prefix()}

s = open('/workspace/voy/report_skeleton.md', encoding='utf-8').read()
for k, v in T.items():
    s = s.replace('{{' + k + '}}', v)
open('/workspace/voy/REPORT.md', 'w', encoding='utf-8').write(s)
print('wrote REPORT.md', len(s), 'chars;', 'unfilled:', [k for k in T if '{{' + k + '}}' in s])
