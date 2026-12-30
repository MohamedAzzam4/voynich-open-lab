import json,random,math
from collections import Counter
import numpy as np
random.seed(3); np.random.seed(3)
lat=open('/workspace/voynich/latin.txt').read().replace(' ','')
def ioc(s):
    c=Counter(s); N=len(s)
    return sum(v*(v-1) for v in c.values())/(N*(N-1))
print('Latin plaintext IoC: %.4f (alphabet %d)'%(ioc(lat),len(set(lat))))
sub=lat[:200000]
freq=Counter(sub); N=len(sub)
p={k:v/N for k,v in freq.items()}
for M in (26,30,40,50,60,80):
    ks={l:max(1,round(p[l]*M)) for l in freq}
    syms={}
    nxt=0
    for l in freq:
        syms[l]=list(range(nxt,nxt+ks[l])); nxt+=ks[l]
    ct=''.join(chr(0x100+random.choice(syms[c])) for c in sub)
    print(' homophonic cipher, %d symbols (letters %d): IoC=%.4f'%(nxt,len(freq),ioc(ct)))
# Voynich
rows=json.load(open('/workspace/voynich/tokens.json')); words=[r[4] for r in rows]
D={'cth':'T','ckh':'K','cph':'P','cfh':'F','ch':'C','sh':'S'}
def mrg(w):
    s=w
    for k in sorted(D,key=len,reverse=True): s=s.replace(k,D[k])
    return s
raw=''.join(words); dig=''.join(mrg(w) for w in words)
print('\nVoynich raw EVA IoC: %.4f (alphabet %d, %d chars)'%(ioc(raw),len(set(raw)),len(raw)))
print('Voynich digraph-merged IoC: %.4f (alphabet %d)'%(ioc(dig),len(set(dig))))
it=open('/workspace/voynich/italian.txt').read().replace(' ','')
print('Italian plaintext IoC: %.4f'%ioc(it))
