#!/usr/bin/env python3
"""Run the full battery over every corpus and dump results.json."""
import json, collections, math, random, sys
import corpora as C, vstats as V

N = 10000      # tokens per analysis window
WINDOWS = 5    # contiguous windows for the cheap (plug-in) metrics
OUT = '/workspace/voy/out/'

def cheap(tokens):
    c = collections.Counter(tokens)
    n = len(tokens)
    types = len(c)
    hapax = sum(1 for v in c.values() if v == 1)
    lens = [len(t) for t in tokens]
    mu = sum(lens) / n
    sd = (sum((x - mu) ** 2 for x in lens) / n) ** 0.5
    cs = C.chars_of(tokens)
    r1 = V.repeat_at_distance(tokens, 1)[1]
    rd = V.repeat_at_distance(tokens, 10)
    iid = sum((x / n) ** 2 for x in c.values())
    b2 = V.ngram_repetition(tokens, 2)
    b3 = V.ngram_repetition(tokens, 3)
    z = V.zipf_fit(tokens)
    hp = V.heaps_fit(tokens)
    return dict(tokens=n, types=types, ttr=types / n, hapax_share=hapax / types,
                hapax_token_share=hapax / n, len_mean=mu, len_sd=sd,
                top1=c.most_common(1)[0][1] / n,
                adj_repeat=r1, iid_expected=iid, adj_excess=r1 / iid if iid else 0,
                repeat_d2_10=sum(rd[d] for d in range(2, 11)) / 9,
                bigram_rep=b2['covered_share'], trigram_rep=b3['covered_share'],
                zipf_slope=z['slope'], zipf_r2=z['r2'], heaps_beta=hp['beta'],
                H0=V.H(collections.Counter(cs)), H1=V.cond_entropy_plugin(cs, 1),
                H2=V.cond_entropy_plugin(cs, 2))

def aggregate(tokens, name):
    rows = [cheap(V.sample(tokens, N, s)) for s in range(WINDOWS)]
    agg = {}
    for k in rows[0]:
        vals = [r[k] for r in rows]
        agg[k] = [sum(vals) / len(vals), (sum((v - sum(vals) / len(vals)) ** 2 for v in vals) / len(vals)) ** 0.5]
    # heldout on two windows
    ho_char, ho_word = [], []
    for s in (0, 1):
        w = V.sample(tokens, N, s)
        ho_char.append(V.heldout_multi(C.chars_of(w), orders=(0, 1, 2, 3)))
        ho_word.append(V.heldout_multi(w, orders=(0, 1)))
    for o in (0, 1, 2, 3):
        agg[f'bits_c{o}'] = [sum(h[o] for h in ho_char) / 2, 0.0]
    for o in (0, 1):
        agg[f'bits_w{o}'] = [sum(h[o] for h in ho_word) / 2, 0.0]
    return agg

def build():
    v = C.load_vms()
    lat = C.load_plain(C.DATA + 'chirila_Latin_Aix.txt')
    lat_s = C.load_plain(C.DATA + 'chirila_Secreta_Secretorum_LAT.txt')
    occ = C.load_occitan()
    heb = C.load_hebrew(vowels=False)
    hebv = C.load_hebrew(vowels=True)
    ar = C.load_quran()
    ita = C.load_plain(C.DATA + 'chirila_Rettorica.txt')
    eng = C.load_plain(C.DATA + 'chirila_Cirurgie.txt')
    nor = C.load_plain(C.DATA + 'chirila_Codex_Wormianus_dip.txt')
    spa = C.load_plain(C.DATA + 'chirila_Picatrix.txt')
    lat10 = V.sample(lat, N, 0)

    corp = collections.OrderedDict()
    corp['VMS all'] = ('vms', v['all'])
    corp['VMS Currier A'] = ('vms', v['A'])
    corp['VMS Currier B'] = ('vms', v['B'])
    corp['Latin (Albert of Aix)'] = ('natural', lat)
    corp['Latin (Secreta Secretorum)'] = ('natural', lat_s)
    corp['Old Occitan (Bartsch)'] = ('natural', occ)
    corp['Hebrew (Genesis, unpointed)'] = ('natural', heb)
    corp['Hebrew (Genesis, pointed)'] = ('natural', hebv)
    corp['Arabic (Quran)'] = ('natural', ar)
    corp['Italian (Rettorica)'] = ('natural', ita)
    corp['Middle English (Cirurgie)'] = ('natural', eng)
    corp['Old Norse (Codex Wormianus)'] = ('natural', nor)
    corp['Old Spanish (Picatrix)'] = ('natural', spa)
    # ciphers on the same 10k-token Latin window
    corp['CIPHER Latin->substitution'] = ('cipher', C.cipher_substitution(lat10))
    corp['CIPHER Latin->Vigenere'] = ('cipher', C.cipher_vigenere(lat10))
    corp['CIPHER Latin->homophonic'] = ('cipher', C.cipher_homophonic(lat10))
    corp['CIPHER Latin->transposition'] = ('cipher', C.cipher_transposition(lat10))
    corp['CIPHER Latin->bigram expansion'] = ('cipher', C.cipher_bigram_expansion(lat10))
    # nulls from the VMS itself
    corp['NULL VMS word-shuffled'] = ('null', V.shuffle(v['all'], 1))
    corp['NULL VMS letters-shuffled'] = ('null', V.shuffle(C.chars_of(v['all']), 2))
    # words drawn i.i.d. from the VMS's own frequency distribution: right vocabulary,
    # right frequencies, zero syntax. The baseline every repetition measure is judged against.
    rng = random.Random(11)
    words, probs = zip(*[(w, c) for w, c in collections.Counter(v['all']).most_common()])
    corp['NULL VMS i.i.d. words'] = ('null', rng.choices(words, weights=probs, k=N))
    # pseudo-words of the same lengths generated from the VMS order-2 character model:
    # keeps word length + local letter statistics, destroys word identity.
    corp['NULL VMS order-2 char words'] = ('null', markov_words(v['all'], 2, 12))
    return v, corp

def markov_words(tokens, order, seed, n=N):
    rng = random.Random(seed)
    table = collections.defaultdict(list)
    for w in tokens:
        seq = ['^'] * order + list(w) + ['$']
        for i in range(len(seq) - order):
            table[tuple(seq[i:i + order])].append(seq[i + order])
    out = []
    for _ in range(n):
        L = len(tokens[_ % len(tokens)])
        cur = ['^'] * order
        w = []
        for _ in range(L + 4):
            nxt = table.get(tuple(cur))
            ch = rng.choice(nxt) if nxt else '$'
            if ch == '$':
                break
            w.append(ch)
            cur = (cur + [ch])[1:]
        out.append(''.join(w) or 'x')
    return out

def main():
    v, corp = build()
    res = {}
    for name, (kind, tokens) in corp.items():
        res[name] = dict(kind=kind, n_full=len(tokens), types_full=len(set(tokens)))
        try:
            res[name]['agg'] = aggregate(tokens, name)
        except Exception as e:
            print('FAIL', name, type(e).__name__, e, flush=True); raise
        print('done', name, len(tokens), len(set(map(str,tokens))), flush=True)
    json.dump(res, open(OUT + 'results.json', 'w'), indent=1)
    print('wrote', OUT + 'results.json')

if __name__ == '__main__':
    main()
