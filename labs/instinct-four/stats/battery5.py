#!/usr/bin/env python3
"""Part 5: fixed positional entropy, next-symbol prediction accuracy,
word-length CV, line-position effects at matched n, bootstrap error bars."""
import json, collections, math, random
import corpora as C, vstats as V

OUT = '/workspace/voy/out/'

def positional(seqs, tag, res):
    out = {}
    for pos in range(6):
        sub = [s[pos] for s in seqs if len(s) > pos]
        out[f'pos{pos+1}'] = dict(n=len(sub), H=round(V.H(collections.Counter(sub)), 3))
    last = [s[-1] for s in seqs]
    out['last'] = dict(n=len(last), H=round(V.H(collections.Counter(last)), 3))
    res[tag] = out
    print(f"{tag:22s} " + '  '.join(f"{k}={v['H']:.2f}" for k, v in out.items()))

def predict_accuracy(seq, order, folds=3):
    """Top-1 accuracy of an order-`order` model predicting the next symbol,
    scored out of sample. Includes a 'most frequent' order-0 baseline."""
    n = len(seq); bounds = [round(i * n / folds) for i in range(folds + 1)]
    hit = 0; tot = 0; hit0 = 0
    for f in range(folds):
        lo, hi = bounds[f], bounds[f + 1]
        train = seq[:lo] + seq[hi:]; test = seq[lo:hi]
        ctx = collections.defaultdict(collections.Counter)
        for i in range(len(train) - order):
            ctx[tuple(train[i:i + order])][train[i + order]] += 1
        best = {c: cnt.most_common(1)[0][0] for c, cnt in ctx.items()}
        glob = collections.Counter(train).most_common(1)[0][0]
        for i in range(order, len(test)):
            p = best.get(tuple(test[i - order:i]), glob)
            hit += (p == test[i]); hit0 += (glob == test[i]); tot += 1
    return hit / tot, hit0 / tot

def main():
    res = {}
    v = C.load_vms()
    lat = C.load_plain(C.DATA + 'chirila_Latin_Aix.txt')
    occ = C.load_occitan()
    heb = C.load_hebrew(vowels=False)
    ar = C.load_quran()
    ita = C.load_plain(C.DATA + 'chirila_Rettorica.txt')
    nor = C.load_plain(C.DATA + 'chirila_Codex_Wormianus_dip.txt')
    eng = C.load_plain(C.DATA + 'chirila_Cirurgie.txt')

    # words as symbol lists (glyphs for VMS, characters for the rest)
    vms_words = [w.split() for w in [l.rstrip('\n').split('\t')[11] for l in
                 open('/workspace/voy/vms.words.tsv', encoding='utf-8').readlines()[1:]
                 if l.rstrip('\n').split('\t')[9] == '1']]
    print('--- symbol entropy by position inside the word')
    p = {}
    positional(vms_words, 'VMS glyphs', p)
    for tag, toks in [('Latin', V.sample(lat, 20000, 0)), ('Old Occitan', V.sample(occ, 20000, 0)),
                      ('Hebrew', V.sample(heb, 15000, 0)), ('Arabic', V.sample(ar, 20000, 0)),
                      ('Italian', V.sample(ita, 20000, 0)), ('Old Norse', V.sample(nor, 20000, 0))]:
        positional([list(t) for t in toks], tag, p)
    res['positional'] = p

    print('\n--- word-length dispersion')
    cv = {}
    sets = [('VMS (EVA chars)', v['all']), ('VMS (glyphs)', [' '.join(x) for x in vms_words])]
    for tag, toks in [('Latin (Aix)', V.sample(lat, 20000, 0)), ('Old Occitan', V.sample(occ, 20000, 0)),
                      ('Hebrew', V.sample(heb, 15000, 0)), ('Arabic', V.sample(ar, 20000, 0)),
                      ('Italian', V.sample(ita, 20000, 0)), ('Old Norse', V.sample(nor, 20000, 0)),
                      ('Middle English', V.sample(eng, 20000, 0))]:
        sets.append((tag, toks))
    for tag, toks in sets:
        lens = [len(t) for t in toks]
        n = len(lens); mu = sum(lens) / n
        sd = (sum((x - mu) ** 2 for x in lens) / n) ** 0.5
        cv[tag] = dict(mean=mu, sd=sd, cv=sd / mu, min=min(lens), max=max(lens),
                       p10=sorted(lens)[int(0.1 * n)], p90=sorted(lens)[int(0.9 * n)])
        print(f"{tag:22s} mean={mu:5.2f} sd={sd:4.2f} cv={sd/mu:5.3f} p10={cv[tag]['p10']:2d} p90={cv[tag]['p90']:2d} max={max(lens)}")
    res['wordlen_cv'] = cv

    print('\n--- next-symbol prediction accuracy (out of sample)')
    pa = {}
    streams = {'VMS glyphs': list(v['glyph_all']), 'VMS EVA chars': C.chars_of(v['all']),
               'Latin': C.chars_of(V.sample(lat, 60000, 0)),
               'Old Occitan': C.chars_of(V.sample(occ, 60000, 0)),
               'Hebrew': C.chars_of(heb), 'Arabic': C.chars_of(V.sample(ar, 60000, 0)),
               'CIPHER Latin->substitution': C.chars_of(C.cipher_substitution(V.sample(lat, 10000, 0))),
               'CIPHER Latin->bigram expansion': C.chars_of(C.cipher_bigram_expansion(V.sample(lat, 10000, 0)))}
    for tag, seq in streams.items():
        a1, base = predict_accuracy(seq, 1)
        a2, _ = predict_accuracy(seq, 2)
        a3, _ = predict_accuracy(seq, 3)
        pa[tag] = dict(acc_o1=a1, acc_o2=a2, acc_o3=a3, baseline=base, V=len(set(seq)))
        print(f"{tag:32s} V={len(set(seq)):3d} baseline={base:.3f} o1={a1:.3f} o2={a2:.3f} o3={a3:.3f}")
    res['prediction'] = pa

    print('\n--- line position effects (VMS), TTR matched on n')
    lines = v['lines']
    first = [l[0] for l in lines if len(l) > 2]
    last = [l[-1] for l in lines if len(l) > 2]
    mid = [w for l in lines if len(l) > 2 for w in l[1:-1]]
    lp = {}
    nmin = min(len(first), len(last))
    for tag, toks in [('line-initial', first), ('line-final', last), ('line-medial', mid)]:
        s = V.sample(toks, nmin, 7)
        c = collections.Counter(s)
        lp[tag] = dict(n=len(s), types=len(c), ttr=len(c) / len(s),
                       len_mean=sum(len(t) for t in s) / len(s),
                       last_glyph=collections.Counter(t[-1] for t in s).most_common(5),
                       last_glyph_H=V.H(collections.Counter(t[-1] for t in s)))
        print(f"{tag:14s} n={len(s)} types={len(c)} TTR={lp[tag]['ttr']:.3f} len={lp[tag]['len_mean']:.2f} "
              f"H(last glyph)={lp[tag]['last_glyph_H']:.2f} top_last={lp[tag]['last_glyph']}")
    res['line_positions'] = lp

    # where do adjacent word repeats happen?
    pos_of_rep, pos_all = collections.Counter(), collections.Counter()
    for l in lines:
        for i in range(len(l) - 1):
            pos_all[i] += 1
            if l[i] == l[i + 1]:
                pos_of_rep[i] += 1
    rep = {k: [pos_of_rep.get(k, 0), pos_all[k], pos_of_rep.get(k, 0) / pos_all[k]] for k in range(10) if pos_all[k]}
    res['adjacent_repeat_position'] = rep
    print('\nadjacent-repeat rate by position in line [reps, pairs, rate]:', {k: [a, b, round(c, 3)] for k, (a, b, c) in rep.items()})

    # bootstrap error bars on the headline held-out numbers
    print('\n--- held-out bits, bootstrap over windows (mean, sd)')
    boot = {}
    for tag, seq in [('VMS glyphs', list(v['glyph_all'])), ('VMS EVA chars', C.chars_of(v['all'])),
                     ('Latin', C.chars_of(V.sample(lat, 200000, 0))),
                     ('Old Occitan', C.chars_of(V.sample(occ, 200000, 0))),
                     ('Hebrew', C.chars_of(heb)), ('Arabic', C.chars_of(V.sample(ar, 200000, 0)))]:
        vals = {1: [], 2: [], 3: []}
        for s in range(4):
            w = V.sample(seq, min(len(seq), 120000), s)
            h = V.heldout_multi(w, orders=(1, 2, 3))
            for o in vals:
                vals[o].append(h[o])
        boot[tag] = {f'b{o}': [sum(vals[o]) / len(vals[o]),
                               (sum((x - sum(vals[o]) / len(vals[o])) ** 2 for x in vals[o]) / len(vals[o])) ** 0.5]
                     for o in vals}
        print(f"{tag:16s} " + '  '.join(f"b{o}={boot[tag][f'b{o}'][0]:.3f}±{boot[tag][f'b{o}'][1]:.3f}" for o in vals))
    res['bootstrap_bits'] = boot
    json.dump(res, open(OUT + 'part5.json', 'w'), indent=1)
    print('wrote part5.json')

if __name__ == '__main__':
    main()
