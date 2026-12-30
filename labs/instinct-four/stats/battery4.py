#!/usr/bin/env python3
"""Part 4: i.i.d.-normalised repetition, Zipf detail, positional glyph
constraints, prefix families, vowel-stripped (abjad/shorthand) controls,
and a comparison of transcription copies."""
import json, collections, math, random
import corpora as C, vstats as V

OUT = '/workspace/voy/out/'
N = 10000

def iid_of(tokens, seed=11):
    c = collections.Counter(tokens)
    words, probs = zip(*c.most_common())
    return random.Random(seed).choices(words, weights=probs, k=len(tokens))

def repetition_block(tokens, tag, res):
    iid = iid_of(tokens)
    row = {}
    for name, seq in (('obs', tokens), ('iid', iid)):
        r = {}
        rd = V.repeat_at_distance(seq, 10)
        r['d1'] = rd[1]
        r['d2_5'] = sum(rd[d] for d in range(2, 6)) / 4
        r['d6_10'] = sum(rd[d] for d in range(6, 11)) / 5
        for n in (2, 3, 4):
            r[f'big{n}'] = V.ngram_repetition(seq, n)['covered_share']
        row[name] = r
    out = {k: row['obs'][k] / row['iid'][k] if row['iid'][k] else float('nan') for k in row['obs']}
    out.update({f'obs_{k}': row['obs'][k] for k in row['obs']})
    out.update({f'iid_{k}': row['iid'][k] for k in row['obs']})
    res[tag] = out
    print(f"{tag:24s} d1 x{out['d1']:5.2f}  d2_5 x{out['d2_5']:5.2f}  d6_10 x{out['d6_10']:5.2f}  "
          f"big2 x{out['big2']:6.1f}  big3 x{out['big3']:6.1f}  big4 x{out['big4']:6.1f}")

def zipf_block(tokens, tag, res):
    c = collections.Counter(tokens)
    freqs = sorted(c.values(), reverse=True)
    row = {}
    for kmax in (50, 200, 1000, 5000):
        f = freqs[:kmax]
        if len(f) < 10:
            continue
        xs = [math.log10(i + 1) for i in range(len(f))]
        ys = [math.log10(x) for x in f]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        sxx = sum((x - mx) ** 2 for x in xs); sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        slope = sxy / sxx
        ss = sum((y - (my + slope * (x - mx))) ** 2 for x, y in zip(xs, ys))
        st = sum((y - my) ** 2 for y in ys)
        row[kmax] = (slope, 1 - ss / st)
    res[tag] = {str(k): v for k, v in row.items()}
    print(f"{tag:24s} " + '  '.join(f'k{k}:{v[0]:6.3f}(r2={v[1]:.3f})' for k, v in row.items()))

def positional(tokens, tag, res, glyph=False):
    """Entropy of the symbol in each word position, and of the first/last symbol."""
    seqs = [list(t) for t in tokens]
    out = {}
    for pos in range(0, 6):
        sub = [s[pos] for s in seqs if len(s) > pos]
        out[f'pos{pos+1}'] = dict(n=len(sub), H=V.H(collections.Counter(sub)))
    last = [s[-1] for s in seqs]
    out['last'] = dict(n=len(last), H=V.H(collections.Counter(last)))
    res[tag] = out
    print(f"{tag:24s} " + ' '.join(f"{k}={v['H']:.2f}" for k, v in out.items()))

def prefix_families(tokens, tag, res):
    c = collections.Counter(tokens)
    pref = collections.defaultdict(set)
    for w in c:
        pref[w[:2]].add(w)
    sizes = sorted((len(v) for v in pref.values()), reverse=True)
    tok_pref = collections.Counter(w[:2] for w in tokens)
    top20 = sum(v for _, v in tok_pref.most_common(20)) / len(tokens)
    res[tag] = dict(prefixes=len(pref), mean_types_per_prefix=sum(sizes) / len(sizes),
                    max_types_per_prefix=sizes[0], top20_prefix_share=top20)
    print(f"{tag:24s} prefixes={len(pref):5d} mean_types={sum(sizes)/len(sizes):6.1f} "
          f"max={sizes[0]:5d} top20_share={top20:.3f}")

def main():
    res = {}
    v = C.load_vms()
    lat = C.load_plain(C.DATA + 'chirila_Latin_Aix.txt')
    occ = C.load_occitan()
    ita = C.load_plain(C.DATA + 'chirila_Rettorica.txt')
    heb = C.load_hebrew(vowels=False)
    ar = C.load_quran()
    nor = C.load_plain(C.DATA + 'chirila_Codex_Wormianus_dip.txt')

    print('--- repetition vs its own i.i.d. null (ratio; 1.0 = no structure)')
    rep = {}
    repetition_block(v['all'], 'VMS all', rep)
    repetition_block(v['A'], 'VMS Currier A', rep)
    repetition_block(v['B'], 'VMS Currier B', rep)
    for tag, toks in [('Latin (Albert of Aix)', V.sample(lat, 36589, 0)),
                      ('Old Occitan', V.sample(occ, 36589, 0)),
                      ('Italian', V.sample(ita, 30000, 0)),
                      ('Hebrew', V.sample(heb, 17644, 0)),
                      ('Arabic', V.sample(ar, 36589, 0)),
                      ('Old Norse', V.sample(nor, 31570, 0))]:
        repetition_block(toks, tag, rep)
    res['repetition_normalised'] = rep

    print('\n--- Zipf slope by rank range')
    z = {}
    zipf_block(v['all'], 'VMS all', z)
    zipf_block(v['A'], 'VMS Currier A', z)
    zipf_block(v['B'], 'VMS Currier B', z)
    zipf_block(V.sample(lat, 36589, 0), 'Latin (Albert of Aix)', z)
    zipf_block(V.sample(occ, 36589, 0), 'Old Occitan', z)
    zipf_block(V.sample(ita, 30000, 0), 'Italian', z)
    zipf_block(heb, 'Hebrew', z)
    zipf_block(V.sample(ar, 36589, 0), 'Arabic', z)
    res['zipf'] = z

    print('\n--- positional symbol entropy inside words (glyph for VMS, letter for others)')
    p = {}
    positional(v['glyph_all'], 'VMS glyphs', p)
    positional(C.chars_of(V.sample(lat, 20000, 0)), 'Latin', p)
    positional(C.chars_of(V.sample(occ, 20000, 0)), 'Old Occitan', p)
    positional(C.chars_of(V.sample(heb, 15000, 0)), 'Hebrew', p)
    positional(C.chars_of(V.sample(ar, 20000, 0)), 'Arabic', p)
    res['positional'] = p

    print('\n--- prefix families (types sharing the first two symbols)')
    f = {}
    prefix_families(v['all'], 'VMS all', f)
    prefix_families(v['A'], 'VMS Currier A', f)
    prefix_families(v['B'], 'VMS Currier B', f)
    prefix_families(V.sample(lat, 36589, 0), 'Latin (Albert of Aix)', f)
    prefix_families(V.sample(occ, 36589, 0), 'Old Occitan', f)
    prefix_families(V.sample(heb, 17644, 0), 'Hebrew', f)
    prefix_families(V.sample(ar, 36589, 0), 'Arabic', f)
    res['prefix_families'] = f

    # ------------------------------------------------ non-cipher transformations
    print('\n--- shorthand / abjad style transformations of Latin (10k tokens)')
    lat10 = V.sample(lat, 10000, 0)
    trans = {}
    VOW = set('aeiouy')
    variants = {
        'Latin vowels stripped': [''.join(ch for ch in w if ch not in VOW) for w in lat10],
        'Latin vowels -> one symbol': [''.join('V' if ch in VOW else ch for ch in w) for w in lat10],
        'Latin consonants -> one symbol': [''.join('C' if ch not in VOW else ch for ch in w) for w in lat10],
    }
    for tag, toks in variants.items():
        toks = [t for t in toks if t]
        cs = C.chars_of(toks)
        row = dict(tokens=len(toks), types=len(set(toks)), ttr=len(set(toks)) / len(toks),
                   len_mean=sum(len(t) for t in toks) / len(toks),
                   H0=V.H(collections.Counter(cs)), H1=V.cond_entropy_plugin(cs, 1),
                   H2=V.cond_entropy_plugin(cs, 2))
        ho = V.heldout_multi(cs, orders=(1, 2, 3))
        row.update({f'b{k}': ho[k] for k in ho})
        trans[tag] = row
        print(f"{tag:32s} V={row['types']:5d} len={row['len_mean']:.2f} H1={row['H1']:.3f} H2={row['H2']:.3f} "
              f"b1={row['b1']:.3f} b2={row['b2']:.3f} b3={row['b3']:.3f}")
    res['transformations'] = trans

    # ------------------------------------------------ transcription copies
    print('\n--- transcription copies')
    copies = {'EVA Takahashi IT2a (this lane)': v['all']}
    for tag, fn in [('chirila Maximal', 'vt_Maximal_Full_Voynich_Maximal_Text.txt'),
                    ('chirila Minimal', 'vt_Minimal_Full_Voynich_Minimal_Text.txt')]:
        copies[tag] = open(C.DATA + fn, encoding='utf-8').read().split()
    cp = {}
    for tag, toks in copies.items():
        cp[tag] = dict(tokens=len(toks), types=len(set(toks)), first10=toks[:10], last10=toks[-10:])
        print(f"{tag:32s} tokens={len(toks):6d} types={len(set(toks)):5d} first={toks[:6]}")
    res['copies'] = cp
    json.dump(res, open(OUT + 'part4.json', 'w'), indent=1)
    print('wrote part4.json')

if __name__ == '__main__':
    main()
