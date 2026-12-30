#!/usr/bin/env python3
"""Part 2: glyph-level VMS stats, equal-size held-out entropy at orders 0-4,
Currier A/B tests, repetition tables, transcription-convention variants."""
import json, collections, math, random
import corpora as C, vstats as V

OUT = '/workspace/voy/out/'
CHARS = 120000     # equal character budget for the held-out comparison

def streams():
    v = C.load_vms()
    s = collections.OrderedDict()
    s['VMS EVA characters'] = C.chars_of(v['all'])
    s['VMS glyphs'] = list(v['glyph_all'])
    s['VMS glyphs Currier A'] = list(v['glyph_A'])
    s['VMS glyphs Currier B'] = list(v['glyph_B'])
    for name, path in [('Latin (Albert of Aix)', 'chirila_Latin_Aix.txt'),
                       ('Latin (Secreta)', 'chirila_Secreta_Secretorum_LAT.txt'),
                       ('Italian (Rettorica)', 'chirila_Rettorica.txt'),
                       ('Middle English (Cirurgie)', 'chirila_Cirurgie.txt'),
                       ('Old Norse (Codex)', 'chirila_Codex_Wormianus_dip.txt')]:
        s[name] = C.chars_of(C.load_plain(C.DATA + path))
    s['Old Occitan (Bartsch)'] = C.chars_of(C.load_occitan())
    s['Hebrew (Genesis, unpointed)'] = C.chars_of(C.load_hebrew(vowels=False))
    s['Hebrew (Genesis, pointed)'] = C.chars_of(C.load_hebrew(vowels=True))
    s['Arabic (Quran)'] = C.chars_of(C.load_quran())
    lat = C.load_plain(C.DATA + 'chirila_Latin_Aix.txt')
    lat10 = V.sample(lat, 10000, 0)
    s['CIPHER Latin->substitution'] = C.chars_of(C.cipher_substitution(lat10))
    s['CIPHER Latin->Vigenere'] = C.chars_of(C.cipher_vigenere(lat10))
    s['CIPHER Latin->homophonic'] = C.chars_of(C.cipher_homophonic(lat10))
    s['CIPHER Latin->bigram expansion'] = C.chars_of(C.cipher_bigram_expansion(lat10))
    # VMS-derived nulls
    s['NULL VMS glyphs shuffled'] = V.shuffle(list(v['glyph_all']), 5)
    s['NULL VMS glyph order-1 Markov'] = V.markov_sample(list(v['glyph_all']), 1, 6, CHARS)
    s['NULL VMS glyph order-2 Markov'] = V.markov_sample(list(v['glyph_all']), 2, 7, CHARS)
    s['NULL VMS glyph order-3 Markov'] = V.markov_sample(list(v['glyph_all']), 3, 8, CHARS)
    return v, s

def equal_stream(seq, n=CHARS, seed=0):
    if len(seq) <= n:
        return list(seq)
    st = random.Random(seed).randrange(0, len(seq) - n)
    return seq[st:st + n]

def main():
    v, s = streams()
    out = {}
    for name, seq in s.items():
        seq = equal_stream(seq)
        h = V.heldout_multi(seq, orders=(0, 1, 2, 3, 4))
        c = collections.Counter(seq)
        row = dict(n=len(seq), V=len(c), H0=V.H(c), H1=V.cond_entropy_plugin(seq, 1),
                   H2=V.cond_entropy_plugin(seq, 2), H3=V.cond_entropy_plugin(seq, 3))
        row.update({f'b{o}': h[o] for o in h})
        out[name] = row
        print(f"{name:34s} V={row['V']:3d} H0={row['H0']:.3f} H1={row['H1']:.3f} H2={row['H2']:.3f} "
              f"b0={h[0]:.3f} b1={h[1]:.3f} b2={h[2]:.3f} b3={h[3]:.3f} b4={h[4]:.3f}", flush=True)
    json.dump(out, open(OUT + 'heldout_equal.json', 'w'), indent=1)

    # ---------------- word length at glyph level
    wl = {}
    for tag, toks in [('VMS EVA', v['all']), ('VMS glyphs', [w.split() for w in
                      [l.rstrip('\n').split('\t')[11] for l in open('/workspace/voy/vms.words.tsv').readlines()[1:]
                       if l.rstrip('\n').split('\t')[9] == '1']])]:
        lens = [len(t) for t in toks]
        n = len(lens); mu = sum(lens) / n
        wl[tag] = dict(mean=mu, sd=(sum((x - mu) ** 2 for x in lens) / n) ** 0.5,
                       hist={k: v / n for k, v in sorted(collections.Counter(lens).items())})
    json.dump(wl, open(OUT + 'wordlen_glyph.json', 'w'), indent=1)
    print('word length', {k: (round(v['mean'], 2), round(v['sd'], 2)) for k, v in wl.items()})

if __name__ == '__main__':
    main()
