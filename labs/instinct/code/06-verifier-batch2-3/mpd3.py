import json,random
from collections import Counter,defaultdict
import numpy as np
random.seed(7); np.random.seed(7)
D={'cth':'T','ckh':'K','cph':'P','cfh':'F','ch':'C','sh':'S'}
def mrg(w):
    s=w
    for k in sorted(D,key=len,reverse=True): s=s.replace(k,D[k])
    return s
def mpd(types,alpha,minlen=1,minfreq=1,cnt=None):
    types=[t for t in types if len(t)>=minlen and (cnt is None or cnt[t]>=minfreq)]
    bylen=defaultdict(set)
    for t in types: bylen[len(t)].add(t)
    hit=0
    for t in types:
        L=len(t); found=False
        for i in range(L):
            for a in alpha:
                if a!=t[i] and t[:i]+a+t[i+1:] in bylen[L]: found=True;break
            if found: break
        hit+=found
    return hit/len(types), len(types)
rows=json.load(open('tokens.json')); vw=[mrg(r[4]) for r in rows]
V=set(vw); aV=sorted(set(''.join(vw))); cV=Counter(vw)
lat=open('latin.txt').read().split(); LT=set(lat); aL=sorted(set(''.join(lat))); cL=Counter(lat)
print('grid: minlen/minfreq -> Voynich, Latin')
for ml in (1,4,5,6):
    for mf in (1,2,5,10):
        v=mpd(V,aV,ml,mf,cV); l=mpd(LT,aL,ml,mf,cL)
        print('  len>=%d freq>=%2d : voy %.3f (n=%4d)  lat %.3f (n=%4d)'%(ml,mf,v[0],v[1],l[0],l[1]))
# subset sizes: how density scales with vocabulary size (random subsets of same size)
print('\ndensity vs vocabulary size (random subsets):')
for n in (500,1000,2000,4000,8544):
    vs=[]
    for tr in range(5):
        s=set(random.sample(sorted(V),min(n,len(V))))
        vs.append(mpd(s,aV)[0])
    ls=[]
    for tr in range(5):
        s=set(random.sample(sorted(LT),min(n,len(LT))))
        ls.append(mpd(s,aL)[0])
    print('  n=%5d  voy %.3f  lat %.3f'%(n,np.mean(vs),np.mean(ls)))
