import re, random, collections, json
import numpy as np
import sa2
from common import *
from scipy import stats
lines=open('IT2a-n.txt',encoding='utf-8').read().split('\n')
body=[l for l in lines if l.startswith('<f57v.3')][0].split('>',1)[1]
toks=[t.strip() for t in re.split(r'<->', body) if t.strip()]
periods=[toks[i:i+17] for i in range(0,68,17)]; BAND=periods[0]
recs=parse_eva('IT2a-n.txt')
bodyrecs=[r for r in recs if text_type(r['code'])=='P']
allw=[w for r in bodyrecs for w in r['words']]
freq=collections.Counter(g for w in allw for g in w); rank={g:i+1 for i,(g,_) in enumerate(freq.most_common())}
pos=[i for i,g in enumerate(BAND) if g!='?']
rk=[rank.get(BAND[i],29) for i in pos]
rho,p=stats.spearmanr(pos,rk)
print("band order vs corpus frequency rank: Spearman rho=%.3f p=%.3f (n=%d)"%(rho,p,len(pos)))
print("  positions:",pos)
print("  ranks:    ",rk)

# decode ring text with the band key
ring=[w for r in recs if r['folio']=='f57v' and text_type(r['code'])=='C' for w in r['words']]
L='abcdefghijklmnopqrstuvwxyz'
km={g:L[i] for i,g in enumerate(BAND)}
out=[]
for w in ring:
    s=''.join(km.get(g,'?') for g in w)
    out.append(s)
print("\nring text decoded with band key (position i -> letter a..q):")
print(' '.join(out))

# best shuffle by score, for comparison
lat=load_getbible('vbooks.json'); lmw=sa2.norm_corpus(lat)
logp,V=sa2.build_lm(lmw,order=4)
def seq_of(words):
    o=[]
    for w in words: o.extend(list(w)); o.append(' ')
    return o[:-1]
R=seq_of(ring)
def sc(seq,keymap):
    dec=[26 if g==' ' else keymap.get(g,-1) for g in seq]
    t=0.0;n=0
    for i in range(3,len(dec)):
        q=dec[i-3:i+1]
        if min(q)<0: continue
        t+=logp[((q[0]*V+q[1])*V+q[2])*V+q[3]]; n+=1
    return (t/n if n else float('nan')),n
sb,nb=sc(R,{g:i for i,g in enumerate(BAND)})
rng=random.Random(5); best=(-9,None)
for _ in range(5000):
    gs=list(BAND); rng.shuffle(gs)
    s,n=sc(R,{g:i for i,g in enumerate(gs)})
    if n==nb and s>best[0]: best=(s,gs)
print("\nbest of 5000 shuffles: %.4f (band %.4f)"%(best[0],sb))
km2={g:L[i] for i,g in enumerate(best[1])}
print(' '.join(''.join(km2.get(g,'?') for g in w) for w in ring))
