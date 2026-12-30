"""Hoax-generativity test: can a table/grille generator or a self-citation generator
reproduce the Voynich feature vector better than natural language can?
Also: index of coincidence of a simulated homophonic cipher (for the nomenclator test)."""
import json, collections, math, random, re
import numpy as np
from common import *

recs=parse_eva('IT2a-n.txt')
body=[r for r in recs if text_type(r['code'])=='P']
bwt=[tuple(w) for r in body for w in r['words']]
bw=[''.join(w) for w in bwt]
N=len(bw)
alpha=sorted({g for w in bwt for g in w}, key=lambda g:-sum(1 for w in bwt for x in w if x==g))

def features(ws, syms=None):
    ws=ws[:N] if len(ws)>=N else ws
    t=collections.Counter(ws)
    lens=[len(w) for w in ws]
    sp=' '.join(ws)
    pre=collections.Counter(w[:2] for w in ws); suf=collections.Counter(w[-2:] for w in ws)
    n=len(ws)
    # minimal-pair density
    bylen=collections.defaultdict(list)
    typ=list(set(ws))
    if len(typ)>2500:
        typ=random.Random(0).sample(typ,2500)
    ALL=set(''.join(typ))
    for w in typ: bylen[len(w)].append(w)
    mp=0; ntyp=0
    for L,lst in bylen.items():
        s=set(lst); ntyp+=len(lst)
        for w in lst:
            found=False
            for i in range(L):
                for ch in ALL:
                    if ch==w[i]: continue
                    if w[:i]+ch+w[i+1:] in s: found=True; break
                if found: break
            if found: mp+=1
    adj=sum(1 for w in ws for i in range(len(w)-1) if w[i]==w[i+1])/max(1,sum(len(w)-1 for w in ws))
    mp = mp/max(1,ntyp)
    return dict(mean_len=float(np.mean(lens)), ttr=len(t)/n, hapax=sum(1 for v in t.values() if v==1)/len(t),
                h2_spaced=h_conditional(sp,1), h1=h_entropy(collections.Counter(''.join(ws))),
                minpair=mp, prefix_top5=sum(c for _,c in pre.most_common(5))/n,
                suffix_top5=sum(c for _,c in suf.most_common(5))/n, adj_repeat=adj)

VOY=features(bw)

# ---------- generators ----------
def latin_syllables(lat):
    V='aeiouy'
    syl=collections.Counter()
    for w in lat[:40000]:
        i=0; cur=''
        while i<len(w):
            cur+=w[i]; i+=1
            if w[i-1] in V:
                j=i
                while j<len(w) and w[j] not in V and j<i+2: cur+=w[j]; j+=1
                syl[cur]+=1; cur=''; i=j
        if cur: syl[cur]+=1
    return [s for s,_ in syl.most_common(400) if len(s)<=4]

def gen_table(syl, nwords, seed=0, steps=None):
    """Rugg-style: a syllable table read with a pointer that advances by a step taken
    from a key text; words end when the pointer lands on a table cell flagged 'end'."""
    rng=random.Random(seed)
    T=len(syl)
    pos=rng.randrange(T)
    out=[]
    for _ in range(nwords):
        w=''; k=rng.choice([1,1,2,2,3])
        for _ in range(k):
            step=(steps.pop(0) if steps else rng.randrange(1,9))
            pos=(pos+step)%T
            w+=syl[pos]
            if len(w)>=7: break
        out.append(w)
    return out

def gen_selfcite(nwords, seed=0, copy_p=0.6):
    rng=random.Random(seed)
    table=[ ''.join(rng.choice(alpha) for _ in range(rng.randint(3,6))) for _ in range(12)]
    out=[]
    for _ in range(nwords):
        if rng.random()<copy_p:
            w=rng.choice(table)
        else:
            base=rng.choice(table); op=rng.random()
            i=rng.randrange(len(base))
            if op<0.4: w=base[:i]+rng.choice(alpha)+base[i+1:]
            elif op<0.7: w=base[:i]+rng.choice(alpha)+base[i:]
            elif len(base)>2: w=base[:i]+base[i+1:]
            else: w=base
            table.append(w)
        out.append(w)
    return out

lat=load_getbible('vbooks.json')
syl=latin_syllables(lat)
print("syllable table size", len(syl), "sample", syl[:12])
key=''.join(open('IT2a-n.txt',encoding='utf-8').read().split())[:1]  # unused
steps=[ (ord(c)%7)+1 for c in ' '.join(lat[:2000]) ]

G={}
G['latin_real']=features(lat[:N])
G['gen_table_latin_syllables']=features(gen_table(syl,N,seed=1,steps=list(steps*4)))
G['gen_selfcite']=features(gen_selfcite(N,seed=2))

print("\n%-30s %s"%('model','features'))
print("%-30s"%'VOYNICH', {k:round(v,3) for k,v in VOY.items()})
for k,v in G.items():
    print("%-30s"%k, {kk:round(vv,3) for kk,vv in v.items()})

# normalised distance (z-scores across the three candidate models + voynich)
keys=['mean_len','ttr','hapax','h2_spaced','h1','minpair','prefix_top5','suffix_top5','adj_repeat']
mat=np.array([[VOY[k] for k in keys]]+[[G[g][k] for k in keys] for g in G])
mu=mat.mean(0); sd=mat.std(0)+1e-9
z=(mat-mu)/sd
print("\nfeature-distance to Voynich (euclidean in z-space, lower = closer):")
for i,g in enumerate(G):
    print("  %-30s %.2f"%(g, np.linalg.norm(z[i+1]-z[0])))

# ---------- homophonic cipher IC ----------
rng=random.Random(5)
c=collections.Counter(ch for w in lat[:N] for ch in w)
sym=[]
for w in lat[:N]:
    for ch in w:
        sym.append((ch,rng.randrange(3)))
cc=collections.Counter(sym)
print("\nsimulated 3-homophone cipher: symbols %d  IC %.4f  (voynich IC %.4f)"%(len(cc), ic(sym), ic(list(''.join(bw)))))

json.dump(dict(voy=VOY,models=G,
               homophonic_sim=dict(symbols=len(cc),ic=ic(sym))),open('hoax.json','w'),indent=1)
