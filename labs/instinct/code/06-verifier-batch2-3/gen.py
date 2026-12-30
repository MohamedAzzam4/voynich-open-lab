import json,random
from collections import Counter,defaultdict
import numpy as np
random.seed(13); np.random.seed(13)
D={'cth':'T','ckh':'K','cph':'P','cfh':'F','ch':'C','sh':'S'}
def mrg(w):
    s=w
    for k in sorted(D,key=len,reverse=True): s=s.replace(k,D[k])
    return s
rows=json.load(open('tokens.json'))
vw=[mrg(r[4]) for r in rows]
aV=sorted(set(''.join(vw)))
def mpd(types,alpha):
    types=list(types); bylen=defaultdict(set)
    for t in types: bylen[len(t)].add(t)
    hit=0
    for t in types:
        L=len(t); f=False
        for i in range(L):
            for a in alpha:
                if a!=t[i] and t[:i]+a+t[i+1:] in bylen[L]: f=True;break
            if f: break
        hit+=f
    return hit/len(types)

# per-folio MPD
byfolio=defaultdict(list)
for r in rows: byfolio[r[0]].append(mrg(r[4]))
vals=[mpd(set(v),aV) for v in byfolio.values() if len(set(v))>=20]
print('Voynich per-folio MPD: mean %.3f median %.3f (folios %d, avg types %.0f)'%(np.mean(vals),np.median(vals),len(vals),np.mean([len(set(v)) for v in byfolio.values()])))
# Latin per-chunk with matched token counts (~215 tokens/folio)
lat=open('latin.txt').read().split()
chunks=[lat[i:i+215] for i in range(0,len(lat),215)]
lv=[mpd(set(c),sorted(set(''.join(lat)))) for c in chunks if len(set(c))>=20]
print('Latin per-215-token-chunk MPD: mean %.3f median %.3f (chunks %d)'%(np.mean(lv),np.median(lv),len(lv)))

# ---- v1: independent slots ----
pre=Counter(); suf=Counter()
for w in vw:
    for L in (1,2,3):
        if len(w)>L: pre[w[:L]]+=1
    for L in (1,2,3,4):
        if len(w)>L: suf[w[-L:]]+=1
PRE=[p for p,c in pre.most_common(40) if c>=100]; SUF=[s for s,c in suf.most_common(60) if c>=100]
def dec(w):
    pr=''
    for L in (3,2,1):
        if len(w)>L+1 and w[:L] in PRE: pr=w[:L];break
    rest=w[len(pr):]; sf=''
    for L in (4,3,2,1):
        if len(rest)>L and rest[-L:] in SUF: sf=rest[-L:];break
    return pr, rest[:len(rest)-len(sf)], sf
P=Counter();M=Counter();S=Counter();PM=defaultdict(Counter);MS=defaultdict(Counter)
for w in vw:
    pr,st,sf=dec(w); P[pr]+=1;M[st]+=1;S[sf]+=1; PM[pr][st]+=1; MS[st][sf]+=1
def draw(c):
    it=list(c); w=np.array([c[i] for i in it],float); w/=w.sum(); return it[np.random.choice(len(it),p=w)]
N=len(vw)
v1=[]
while len(v1)<N:
    w=draw(P)+draw(M)+draw(S)
    if w: v1.append(w)
print('\nv1 types %d, MPD %.3f'%(len(set(v1)),mpd(set(v1),sorted(set(''.join(v1))))))
# ---- v2: slot-conditioned (stem given prefix, suffix given stem) ----
v2=[]
while len(v2)<N:
    pr=draw(P); st=draw(PM[pr]) if PM[pr] else draw(M); sf=draw(MS[st]) if MS[st] else draw(S)
    w=pr+st+sf
    if w: v2.append(w)
print('v2 types %d, MPD %.3f'%(len(set(v2)),mpd(set(v2),sorted(set(''.join(v2))))))
# ---- null: letter-shuffled Voynich types (same length distribution, no structure) ----
sh=[''.join(random.sample(list(w),len(w))) for w in vw]
print('shuffled-words MPD %.3f'%mpd(set(sh),sorted(set(''.join(sh)))))
# ---- iid word draws (codebook) ----
c=Counter(vw); pop=list(c); p=np.array([c[w] for w in pop],float); p/=p.sum()
iid=list(np.random.choice(pop,N,p=p))
print('iid-word-draw types %d, MPD %.3f'%(len(set(iid)),mpd(set(iid),aV)))
json.dump({'v1':v1[:5000],'v2':v2[:5000]},open('gen_sample.json','w'))
