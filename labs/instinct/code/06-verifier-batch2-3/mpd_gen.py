import json,random
from collections import Counter,defaultdict
import numpy as np
random.seed(707); np.random.seed(707)
D={'cth':'T','ckh':'K','cph':'P','cfh':'F','ch':'C','sh':'S'}
def mrg(w):
    s=w
    for k in sorted(D,key=len,reverse=True): s=s.replace(k,D[k])
    return s
rows=json.load(open('tokens.json')); vw=[mrg(r[4]) for r in rows]
pages=defaultdict(list)
for r in rows:
    if r[2]=='P': pages[r[0]].append(mrg(r[4]))
pages={k:v for k,v in pages.items() if len(v)>=40}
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
    return pr,rest[:len(rest)-len(sf)],sf
P=Counter();M=Counter();S=Counter();PM=defaultdict(Counter);MS=defaultdict(Counter)
for w in vw:
    a,b,c=dec(w); P[a]+=1;M[b]+=1;S[c]+=1;PM[a][b]+=1;MS[b][c]+=1
def mk(c):
    it=list(c); w=np.array([c[i] for i in it],float); return it,w/w.sum()
PA=mk(P); MA=mk(M); SA=mk(S)
PMA={k:mk(v) for k,v in PM.items()}; MSA={k:mk(v) for k,v in MS.items()}
def gen1(n):
    out=[]
    while len(out)<n:
        w=PA[0][np.random.choice(len(PA[0]),p=PA[1])]+MA[0][np.random.choice(len(MA[0]),p=MA[1])]+SA[0][np.random.choice(len(SA[0]),p=SA[1])]
        if w: out.append(w)
    return out
def gen2(n):
    out=[]
    while len(out)<n:
        a=PA[0][np.random.choice(len(PA[0]),p=PA[1])]
        st=PMA.get(a,MA); b=st[0][np.random.choice(len(st[0]),p=st[1])]
        su=MSA.get(b,SA); c=su[0][np.random.choice(len(su[0]),p=su[1])]
        w=a+b+c
        if w: out.append(w)
    return out
def mpd(types,alpha):
    ts=list(types); bylen=defaultdict(set)
    for t in ts: bylen[len(t)].add(t)
    hit=0
    for t in ts:
        L=len(t); f=False
        for i in range(L):
            for a in alpha:
                if a!=t[i] and t[:i]+a+t[i+1:] in bylen[L]: f=True;break
            if f: break
        hit+=f
    return hit/len(ts)
A=sorted(set(''.join(vw)))
rv=np.mean([mpd(set(ws),A) for ws in pages.values()])
g1=np.mean([mpd(set(gen1(len(ws))),A) for ws in pages.values()])
g2=np.mean([mpd(set(gen2(len(ws))),A) for ws in pages.values()])
print('PER-PAGE MPD: real %.3f | v1 slots %.3f | v2 slot-conditioned %.3f  (%d pages)'%(rv,g1,g2,len(pages)))
# corpus-wide
print('CORPUS-WIDE MPD: real %.3f | v1 %.3f | v2 %.3f'%(mpd(set(vw),A),mpd(set(gen1(len(vw))),A),mpd(set(gen2(len(vw))),A)))
# Latin page-sized chunks
lat=open('latin.txt').read().split(); AL=sorted(set(''.join(lat)))
sizes=[len(v) for v in pages.values()]; chunks=[];i=0
while i<len(lat)-max(sizes):
    n=random.choice(sizes); chunks.append(lat[i:i+n]); i+=n
print('LATIN per-chunk (page-sized) MPD: %.3f over %d chunks'%(np.mean([mpd(set(c),AL) for c in chunks]),len(chunks)))
print('LATIN corpus-wide MPD: %.3f'%mpd(set(lat),AL))
