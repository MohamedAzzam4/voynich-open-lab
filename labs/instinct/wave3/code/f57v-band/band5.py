"""Upper bound: what is the BEST score achievable by ANY assignment of the band's own
glyph set to 17 plaintext letters, on the f57v ring text (band excluded)?"""
import re, random, collections
import numpy as np
import sa2
from common import *
lines=open('IT2a-n.txt',encoding='utf-8').read().split('\n')
body=[l for l in lines if l.startswith('<f57v.3')][0].split('>',1)[1]
toks=[t.strip() for t in re.split(r'<->', body) if t.strip()]
periods=[toks[i:i+17] for i in range(0,68,17)]; BAND=periods[0]
recs=parse_eva('IT2a-n.txt')
ring=[w for r in recs if r['folio']=='f57v' and text_type(r['code'])=='C' and not r['loc'].startswith('f57v.3') for w in r['words']]
seq=[]
for w in ring: seq.extend(list(w)); seq.append(' ')
seq=seq[:-1]
lat=load_getbible('vbooks.json'); lmw=sa2.norm_corpus(lat)
logp,V=sa2.build_lm(lmw,order=4)
G=[g for g in BAND if g!='?']
idx=[i for i in range(3,len(seq)) if all(seq[j] in G or seq[j]==' ' for j in range(i-3,i+1))]
print("fixed evaluation positions:",len(idx))
def score(assign):   # assign: dict glyph -> letter index (0..16)
    t=0.0
    for i in idx:
        q=[26 if seq[j]==' ' else assign[seq[j]] for j in range(i-3,i+1)]
        t+=logp[((q[0]*V+q[1])*V+q[2])*V+q[3]]
    return t/len(idx)
band_assign={g:i for i,g in enumerate(BAND) if g!='?'}
print("band order score on the fixed mask: %.4f"%score(band_assign))
rng=random.Random(3)
best=(-9,None)
letters=list(range(17))
for r in range(40):
    perm=letters[:]; rng.shuffle(perm)
    cur={g:perm[k] for k,g in enumerate(G)}
    cs=score(cur)
    improved=True
    while improved:
        improved=False
        for a in range(len(G)):
            for b in range(a+1,len(G)):
                ga,gb=G[a],G[b]
                cur[ga],cur[gb]=cur[gb],cur[ga]
                s2=score(cur)
                if s2>cs: cs=s2; improved=True
                else: cur[ga],cur[gb]=cur[gb],cur[ga]
    if cs>best[0]: best=(cs,dict(cur))
print("best of 40 hill-climb restarts: %.4f"%best[0])
print("letters:",{g:chr(97+v) for g,v in best[1].items()})
print("reference real Latin: -0.640")
