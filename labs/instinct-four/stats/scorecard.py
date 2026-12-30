#!/usr/bin/env python3
"""Part 6: assemble the scorecard - every statistic, VMS vs the range spanned by
the natural-language controls, and whether VMS falls outside it.
Also computes two measures not yet in the other parts: symbol positional
concentration and word-level (bigram) held-out predictability."""
import json, collections, math, random
import corpora as C, vstats as V

OUT = '/workspace/voy/out/'
N = 10000

def positional_concentration(tokens, glyph=False):
    """For each symbol: P(word-initial), P(word-medial), P(word-final).
    Returns the frequency-weighted mean entropy of that 3-way distribution
    (0 = every occurrence in the same position, 1.58 = evenly spread)."""
    init, med, fin = collections.Counter(), collections.Counter(), collections.Counter()
    for w in tokens:
        s = w.split() if glyph else list(w)
        if len(s) == 1:
            init[s[0]] += 1
            continue
        init[s[0]] += 1; fin[s[-1]] += 1
        for g in s[1:-1]:
            med[g] += 1
    syms = set(init) | set(med) | set(fin)
    tot = collections.Counter()
    tot.update(init); tot.update(med); tot.update(fin)
    hs, wts = [], []
    for s in syms:
        counts = [init.get(s, 0), med.get(s, 0), fin.get(s, 0)]
        n = sum(counts)
        if n < 20:
            continue
        h = -sum((c / n) * math.log2(c / n) for c in counts if c)
        hs.append(h); wts.append(n)
    return dict(weighted_H=sum(h * w for h, w in zip(hs, wts)) / sum(wts),
                n_syms=len(hs),
                final_share_of_total=sum(fin.values()) / sum(tot.values()))

def word_bigram_bits(tokens):
    return V.heldout_multi(tokens, orders=(0, 1))

def main():
    v = C.load_vms()
    lat = C.load_plain(C.DATA + 'chirila_Latin_Aix.txt')
    occ = C.load_occitan()
    heb = C.load_hebrew(vowels=False)
    ar = C.load_quran()
    ita = C.load_plain(C.DATA + 'chirila_Rettorica.txt')
    nor = C.load_plain(C.DATA + 'chirila_Codex_Wormianus_dip.txt')
    eng = C.load_plain(C.DATA + 'chirila_Cirurgie.txt')
    spa = C.load_plain(C.DATA + 'chirila_Picatrix.txt')

    extra = {}
    print('--- positional concentration (weighted mean H of initial/medial/final)')
    pc = {}
    vgw = [l.rstrip('\n').split('\t')[11] for l in
           open('/workspace/voy/vms.words.tsv', encoding='utf-8').readlines()[1:]
           if l.rstrip('\n').split('\t')[9] == '1']
    for tag, toks, g in [('VMS glyphs', vgw, True), ('VMS EVA chars', v['all'], False),
                         ('Latin', V.sample(lat, 20000, 0), False),
                         ('Old Occitan', V.sample(occ, 20000, 0), False),
                         ('Hebrew', V.sample(heb, 15000, 0), False),
                         ('Arabic', V.sample(ar, 20000, 0), False),
                         ('Italian', V.sample(ita, 20000, 0), False),
                         ('Old Norse', V.sample(nor, 20000, 0), False),
                         ('Middle English', V.sample(eng, 20000, 0), False),
                         ('Old Spanish', V.sample(spa, 20000, 0), False)]:
        pc[tag] = positional_concentration(toks, glyph=g)
        print(f"{tag:18s} H_pos={pc[tag]['weighted_H']:.3f} (n_syms={pc[tag]['n_syms']})")
    extra['positional_concentration'] = pc

    print('\n--- word-level bigram held-out bits (predictability of the next word)')
    wb = {}
    for tag, toks in [('VMS all', v['all']), ('VMS Currier A', v['A']), ('VMS Currier B', v['B']),
                      ('Latin', V.sample(lat, 12000, 0)), ('Old Occitan', V.sample(occ, 12000, 0)),
                      ('Hebrew', V.sample(heb, 12000, 0)), ('Arabic', V.sample(ar, 12000, 0)),
                      ('Italian', V.sample(ita, 12000, 0))]:
        h = word_bigram_bits(V.sample(toks, 10000, 0))
        wb[tag] = h
        print(f"{tag:18s} unigram={h[0]:.3f} bigram={h[1]:.3f} gain={h[0]-h[1]:.3f}")
    extra['word_bigram_bits'] = wb
    json.dump(extra, open(OUT + 'part6.json', 'w'), indent=1)

    # ------------------------------------------------ scorecard
    res = json.load(open(OUT + 'results.json'))
    ho = json.load(open(OUT + 'heldout_equal.json'))
    p4 = json.load(open(OUT + 'part4.json'))
    p5 = json.load(open(OUT + 'part5.json'))

    NAT = ['Latin (Albert of Aix)', 'Latin (Secreta Secretorum)', 'Old Occitan (Bartsch)',
           'Hebrew (Genesis, unpointed)', 'Arabic (Quran)', 'Italian (Rettorica)',
           'Middle English (Cirurgie)', 'Old Norse (Codex Wormianus)', 'Old Spanish (Picatrix)']
    rows = []

    def add(stat, vms, vals, note=''):
        vals = [x for x in vals if x is not None and not (isinstance(x, float) and math.isnan(x))]
        rows.append(dict(stat=stat, vms=vms, lo=min(vals), hi=max(vals),
                         med=sorted(vals)[len(vals) // 2],
                         outside=(vms < min(vals) or vms > max(vals)), note=note))

    g = res['VMS all']['agg']
    add('TTR @10k tokens', g['ttr'][0], [res[k]['agg']['ttr'][0] for k in NAT])
    add('hapax share of types @10k', g['hapax_share'][0], [res[k]['agg']['hapax_share'][0] for k in NAT])
    add('mean word length (EVA chars)', g['len_mean'][0], [res[k]['agg']['len_mean'][0] for k in NAT],
        'script-dependent')
    add('word-length CV (EVA chars)', g['len_sd'][0] / g['len_mean'][0],
        [res[k]['agg']['len_sd'][0] / res[k]['agg']['len_mean'][0] for k in NAT], 'script-dependent')
    add('Zipf slope (ranks 1-1000)', g['zipf_slope'][0], [res[k]['agg']['zipf_slope'][0] for k in NAT])
    add('Heaps beta', g['heaps_beta'][0], [res[k]['agg']['heaps_beta'][0] for k in NAT])
    add('H0 unigram (bits/symbol)', g['H0'][0], [res[k]['agg']['H0'][0] for k in NAT], 'EVA characters')
    add('H1 conditional (plug-in)', g['H1'][0], [res[k]['agg']['H1'][0] for k in NAT], 'EVA characters')
    add('H2 conditional (plug-in)', g['H2'][0], [res[k]['agg']['H2'][0] for k in NAT], 'EVA characters')
    add('held-out bits, order 1 (EVA chars)', ho['VMS EVA characters']['b1'],
        [ho[k]['b1'] for k in NAT if k in ho])
    add('held-out bits, order 2 (EVA chars)', ho['VMS EVA characters']['b2'],
        [ho[k]['b2'] for k in NAT if k in ho])
    add('held-out bits, order 1 (glyphs)', ho['VMS glyphs']['b1'],
        [ho[k]['b1'] for k in NAT if k in ho], 'VMS glyphs vs letters')
    add('held-out bits, order 2 (glyphs)', ho['VMS glyphs']['b2'],
        [ho[k]['b2'] for k in NAT if k in ho], 'VMS glyphs vs letters')
    add('next-symbol accuracy, order 1', p5['prediction']['VMS glyphs']['acc_o1'],
        [p5['prediction'][k]['acc_o1'] for k in ['Latin', 'Old Occitan', 'Hebrew', 'Arabic']])
    add('next-symbol accuracy, order 2', p5['prediction']['VMS glyphs']['acc_o2'],
        [p5['prediction'][k]['acc_o2'] for k in ['Latin', 'Old Occitan', 'Hebrew', 'Arabic']])
    add('adjacent-repeat excess over iid', p4['repetition_normalised']['VMS all']['d1'],
        [p4['repetition_normalised'][k]['d1'] for k in
         ['Latin (Albert of Aix)', 'Old Occitan', 'Italian', 'Hebrew', 'Arabic', 'Old Norse']])
    add('repeated bigram coverage', p4['repetition_normalised']['VMS all']['obs_big2'],
        [p4['repetition_normalised'][k]['obs_big2'] for k in
         ['Latin (Albert of Aix)', 'Old Occitan', 'Italian', 'Hebrew', 'Arabic', 'Old Norse']])
    add('repeated trigram coverage', p4['repetition_normalised']['VMS all']['obs_big3'],
        [p4['repetition_normalised'][k]['obs_big3'] for k in
         ['Latin (Albert of Aix)', 'Old Occitan', 'Italian', 'Hebrew', 'Arabic', 'Old Norse']])
    add('top-20 prefix share of tokens', p4['prefix_families']['VMS all']['top20_prefix_share'],
        [p4['prefix_families'][k]['top20_prefix_share'] for k in
         ['Latin (Albert of Aix)', 'Old Occitan', 'Hebrew', 'Arabic']])
    add('mean types per 2-symbol prefix', p4['prefix_families']['VMS all']['mean_types_per_prefix'],
        [p4['prefix_families'][k]['mean_types_per_prefix'] for k in
         ['Latin (Albert of Aix)', 'Old Occitan', 'Hebrew', 'Arabic']])
    add('symbol positional concentration', pc['VMS glyphs']['weighted_H'],
        [pc[k]['weighted_H'] for k in ['Latin', 'Old Occitan', 'Hebrew', 'Arabic', 'Italian',
                                       'Old Norse', 'Middle English', 'Old Spanish']])
    add('word bigram held-out bits', wb['VMS all'][1],
        [wb[k][1] for k in ['Latin', 'Old Occitan', 'Hebrew', 'Arabic', 'Italian']])

    json.dump(rows, open(OUT + 'scorecard.json', 'w'), indent=1)
    print('\n=== SCORECARD (VMS vs range over natural-language controls) ===')
    print(f"{'statistic':38s}{'VMS':>9s}{'controls lo':>12s}{'med':>9s}{'hi':>9s}  outside?")
    for r in rows:
        print(f"{r['stat']:38s}{r['vms']:9.3f}{r['lo']:12.3f}{r['med']:9.3f}{r['hi']:9.3f}  "
              f"{'YES' if r['outside'] else 'no'}")

if __name__ == '__main__':
    main()
