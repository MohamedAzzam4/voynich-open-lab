import json,random,re
from collections import Counter,defaultdict
import numpy as np
random.seed(11); np.random.seed(11)

D={'cth':'T','ckh':'K','cph':'P','cfh':'F','ch':'C','sh':'S'}
def mrg(w):
    s=w
    for k in sorted(D,key=len,reverse=True): s=s.replace(k,D[k])
    return s

def mpdensity(types, alpha):
    """fraction of types that have another type at Hamming distance 1 (same length, one glyph swapped)"""
    bylen=defaultdict(set)
    for t in types: bylen[len(t)].add(t)
    hit=0
    for t in types:
        L=len(t); found=False
        for i in range(L):
            for a in alpha:
                if a==t[i]: continue
                v=t[:i]+a+t[i+1:]
                if v in bylen[L] and v!=t:
                    found=True; break
            if found: break
        hit+=found
    return hit/len(types)

rows=json.load(open('tokens.json'))
vw=[mrg(r[4]) for r in rows]
raw=[r[4] for r in rows]
V=set(vw); Vraw=set(raw)
alphaV=sorted(set(''.join(vw)))
print('Voynich types: %d (raw EVA letters: %d) alphabet %d'%(len(V),len(Vraw),len(alphaV)))
print('MPD Voynich (glyph units, digraphs merged): %.4f'%mpdensity(V,alphaV))
print('MPD Voynich (raw EVA letters): %.4f'%mpdensity(Vraw,sorted(set(''.join(raw)))))
# paragraph-only
P=set(mrg(r[4]) for r in rows if r[2]=='P')
print('MPD Voynich paragraph-only types: %.4f (n=%d)'%(mpdensity(P,alphaV),len(P)))

lat=open('latin.txt').read().split()
LT=set(lat); alphaL=sorted(set(''.join(lat)))
print('\nLatin types: %d alphabet %d'%(len(LT),len(alphaL)))
print('MPD Latin (Caesar I-VII): %.4f'%mpdensity(LT,alphaL))
# size-matched subsample of Latin types
samp=random.sample(sorted(LT),len(V))
print('MPD Latin, size-matched random %d types: %.4f'%(len(samp),mpdensity(set(samp),alphaL)))
# Italian for reference
it=open('italian.txt').read().split()
IT=set(it)
print('MPD Italian (Dante): %.4f (types %d)'%(mpdensity(IT,sorted(set(''.join(it)))),len(IT)))
samp=random.sample(sorted(IT),len(V)); print('MPD Italian size-matched: %.4f'%mpdensity(set(samp),sorted(set(''.join(it)))))
json.dump({'voy':mpdensity(V,alphaV),'lat':mpdensity(LT,alphaL)},open('mpd_out.json','w'))
