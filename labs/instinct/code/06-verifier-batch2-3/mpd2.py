import json,random
from collections import Counter,defaultdict
random.seed(3)
D={'cth':'T','ckh':'K','cph':'P','cfh':'F','ch':'C','sh':'S'}
def mrg(w):
    s=w
    for k in sorted(D,key=len,reverse=True): s=s.replace(k,D[k])
    return s
def mpd(types,alpha,minlen=1,maxlen=99):
    types=[t for t in types if minlen<=len(t)<=maxlen]
    bylen=defaultdict(set)
    for t in types: bylen[len(t)].add(t)
    hit=0; pairs=0
    for t in types:
        L=len(t); nb=set()
        for i in range(L):
            for a in alpha:
                if a==t[i]: continue
                v=t[:i]+a+t[i+1:]
                if v in bylen[L]: nb.add(v)
        hit+= (len(nb)>0); pairs+=len(nb)
    return hit/len(types), pairs/len(types), len(types)
rows=json.load(open('tokens.json'))
vw=[mrg(r[4]) for r in rows]; V=set(vw); aV=sorted(set(''.join(vw)))
lat=open('latin.txt').read().split(); LT=set(lat); aL=sorted(set(''.join(lat)))
it=open('italian.txt').read().split(); IT=set(it); aI=sorted(set(''.join(it)))
print('minlen | Voynich(hit,pairs,n) | Latin | Italian')
for ml in (1,3,4,5,6):
    v=mpd(V,aV,ml); l=mpd(LT,aL,ml); i=mpd(IT,aI,ml)
    print('%2d | %.3f %.2f %5d | %.3f %.2f %5d | %.3f %.2f %5d'%(ml,v[0],v[1],v[2],l[0],l[1],l[2],i[0],i[1],i[2]))
# types with freq>=2
cnt=Counter(vw); V2={w for w,c in cnt.items() if c>=2}
cntl=Counter(lat); L2={w for w,c in cntl.items() if c>=2}
print('\nfreq>=2: Voynich MPD %.3f (n=%d)  Latin %.3f (n=%d)'%(mpd(V2,aV)[0],len(V2),mpd(L2,aL)[0],len(L2)))
# max length cap
for mx in (5,6,7,8):
    print('len<=%d: Voynich %.3f Latin %.3f'%(mx,mpd(V,aV,1,mx)[0],mpd(LT,aL,1,mx)[0]))
