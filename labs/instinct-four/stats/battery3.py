#!/usr/bin/env python3
"""Part 3: Currier A/B, repetition at distance, transcription conventions,
Zipf detail, line-position effects."""
import json, collections, math, random
import corpora as C, vstats as V

OUT = '/workspace/voy/out/'
N = 10000

# ------------------------------------------------------------------ helpers
def page_tokens():
    rows = [l.rstrip('\n').split('\t') for l in open('/workspace/voy/vms.words.tsv', encoding='utf-8')][1:]
    by_page = collections.OrderedDict()
    for r in rows:
        if r[9] != '1':
            continue
        by_page.setdefault((r[0], r[5]), []).append(r[10])
    return by_page

def cat(groups):
    out = []
    for g in groups:
        out.extend(g)
    return out

def dist(a, b, seed=0):
    a = V.sample(a, N, seed); b = V.sample(b, N, seed)
    ma = sum(len(t) for t in a) / len(a); mb = sum(len(t) for t in b) / len(b)
    return dict(jsd=V.jsd_rest(a, b), dlen=abs(ma - mb),
                dH0=abs(V.H(collections.Counter(C.chars_of(a))) - V.H(collections.Counter(C.chars_of(b)))))

def main():
    res = {}
    bp = page_tokens()
    A = [(k, v) for k, v in bp.items() if k[1] == 'A']
    B = [(k, v) for k, v in bp.items() if k[1] == 'B']
    obs = dist(cat([v for _, v in A]), cat([v for _, v in B]))
    res['AB_observed'] = obs
    print('A vs B observed', {k: round(v, 4) for k, v in obs.items()})

    # permutation null: same page counts, random assignment of pages
    pool = A + B
    nA = len(A)
    rng = random.Random(42)
    null = []
    for it in range(300):
        idx = list(range(len(pool))); rng.shuffle(idx)
        g1 = [pool[i][1] for i in idx[:nA]]
        g2 = [pool[i][1] for i in idx[nA:]]
        null.append(dist(cat(g1), cat(g2), seed=it))
    res['AB_null'] = {k: [sum(d[k] for d in null) / len(null),
                          (sum((d[k] - sum(x[k] for x in null) / len(null)) ** 2 for d in null) / len(null)) ** 0.5,
                          sum(1 for d in null if d[k] >= obs[k]) / len(null)]
                      for k in obs}
    print('A/B permutation null (mean, sd, p>=obs):', {k: [round(x, 4) for x in v] for k, v in res['AB_null'].items()})

    # reference distances between corpora
    lat = C.load_plain(C.DATA + 'chirila_Latin_Aix.txt')
    ita = C.load_plain(C.DATA + 'chirila_Rettorica.txt')
    occ = C.load_occitan()
    heb = C.load_hebrew(vowels=False)
    ar = C.load_quran()
    ref = {}
    ref['Latin vs Latin (two halves)'] = dist(lat[:len(lat) // 2], lat[len(lat) // 2:], 1)
    ref['Latin vs Occitan'] = dist(lat, occ, 2)
    ref['Latin vs Italian'] = dist(lat, ita, 3)
    ref['Occitan vs Italian'] = dist(occ, ita, 4)
    ref['Hebrew vs Arabic'] = dist(heb, ar, 5)
    ref['VMS A vs VMS B'] = obs
    res['reference_distances'] = ref
    for k, v in ref.items():
        print(f'{k:32s}', {kk: round(vv, 4) for kk, vv in v.items()})

    # ---------------------------------------------------------- repetition
    v = C.load_vms()
    rep = {}
    sets = {'VMS all': v['all'], 'VMS Currier A': v['A'], 'VMS Currier B': v['B'],
            'Latin (Albert of Aix)': V.sample(lat, 20000, 0),
            'Old Occitan': V.sample(occ, 20000, 0),
            'Italian': V.sample(ita, 20000, 0),
            'Hebrew': V.sample(heb, 20000, 0),
            'Arabic': V.sample(ar, 20000, 0),
            'NULL VMS i.i.d. words': None}
    rngw = random.Random(11)
    words, probs = zip(*collections.Counter(v['all']).most_common())
    sets['NULL VMS i.i.d. words'] = rngw.choices(words, weights=probs, k=20000)
    for name, toks in sets.items():
        c = collections.Counter(toks); n = len(toks)
        iid = sum((x / n) ** 2 for x in c.values())
        rd = V.repeat_at_distance(toks, 20)
        b2 = V.ngram_repetition(toks, 2); b3 = V.ngram_repetition(toks, 3); b4 = V.ngram_repetition(toks, 4)
        rep[name] = dict(iid=iid, d1=rd[1], d1_excess=rd[1] / iid,
                         d2=rd[2], d2_excess=rd[2] / iid,
                         d3_5=sum(rd[d] for d in range(3, 6)) / 3,
                         d3_5_excess=sum(rd[d] for d in range(3, 6)) / 3 / iid,
                         d6_10_excess=sum(rd[d] for d in range(6, 11)) / 5 / iid,
                         d11_20_excess=sum(rd[d] for d in range(11, 21)) / 10 / iid,
                         big2=b2['covered_share'], big3=b3['covered_share'], big4=b4['covered_share'],
                         rep2=b2['repeated_type_share'], rep3=b3['repeated_type_share'])
        print(f"{name:26s} d1x={rep[name]['d1_excess']:.2f} d2x={rep[name]['d2_excess']:.2f} "
              f"d3_5x={rep[name]['d3_5_excess']:.2f} d6_10x={rep[name]['d6_10_excess']:.2f} "
              f"big2={rep[name]['big2']:.3f} big3={rep[name]['big3']:.3f} big4={rep[name]['big4']:.3f}")
    res['repetition'] = rep

    # ---------------------------------------------------------- line effects
    lines = v['lines']
    first = [l[0] for l in lines if len(l) > 2]
    last = [l[-1] for l in lines if len(l) > 2]
    mid = [w for l in lines if len(l) > 2 for w in l[1:-1]]
    lin = {}
    for tag, toks in [('line-initial', first), ('line-final', last), ('line-medial', mid)]:
        c = collections.Counter(toks); n = len(toks)
        lens = [len(t) for t in toks]
        gl = collections.Counter(g for t in toks for g in [t[-1]])
        lin[tag] = dict(n=n, types=len(c), ttr=len(c) / n, len_mean=sum(lens) / n,
                        H0=V.H(collections.Counter(C.chars_of(toks))),
                        top=c.most_common(8),
                        last_glyph=gl.most_common(6))
        print(tag, {k: (round(x, 3) if isinstance(x, float) else x) for k, x in lin[tag].items() if k != 'top'})
        print('   top:', lin[tag]['top'])
    res['line_positions'] = lin

    # ---------------------------------------------------------- conventions
    conv = {}
    def stat(tokens, tag):
        c = collections.Counter(tokens); n = len(tokens)
        lens = [len(t) for t in tokens]
        cs = C.chars_of(tokens)
        conv[tag] = dict(tokens=n, types=len(c), ttr=len(c) / n,
                         len_mean=sum(lens) / n,
                         len_sd=(sum((x - sum(lens) / n) ** 2 for x in lens) / n) ** 0.5,
                         H0=V.H(collections.Counter(cs)), H1=V.cond_entropy_plugin(cs, 1),
                         H2=V.cond_entropy_plugin(cs, 2),
                         top=c.most_common(6))
        print(f'{tag:34s} n={n:6d} V={len(c):5d} TTR={conv[tag]["ttr"]:.3f} '
              f'len={conv[tag]["len_mean"]:.2f} H1={conv[tag]["H1"]:.3f} H2={conv[tag]["H2"]:.3f}')
    stat(v['all'], 'EVA (Takahashi IT2a) body')
    stat([w for w in v['all']], 'EVA body (dup)')
    stat(v['all'] + [r for r in []], 'EVA body')
    stat([w for w, m in zip(v['all'], [x for x in v['meta']]) if m[5] in 'AB'], 'EVA body, Currier A+B only')
    stat([r[10] for r in [l.rstrip('\n').split('\t') for l in open('/workspace/voy/vms.words.tsv', encoding='utf-8')][1:]
          if r[9] == '0'], 'EVA labels/marginalia only')
    for tag, fn in [('Maximal (chirila)', 'vt_Maximal_Full_Voynich_Maximal_Text.txt'),
                    ('Minimal (chirila)', 'vt_Minimal_Full_Voynich_Minimal_Text.txt'),
                    ('Maximal Simplified (chirila)', 'vt_Maximal_Simplified_Full_Voynich_Maximal_Simplified_Text.txt')]:
        toks = open(C.DATA + fn, encoding='utf-8').read().split()
        stat(toks, tag)
    res['conventions'] = conv
    json.dump(res, open(OUT + 'part3.json', 'w'), indent=1)
    print('wrote part3.json')

if __name__ == '__main__':
    main()
