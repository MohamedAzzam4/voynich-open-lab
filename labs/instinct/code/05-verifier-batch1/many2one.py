import numpy as np, json, random, math
from collections import Counter
random.seed(5); np.random.seed(5)
LOG=np.load('/workspace/voynich/LOG.npy'); A=LOG.shape[0]
meta=json.load(open('/workspace/voynich/alphabet.json')); SPL=meta['SPL']
vseq=np.load('/workspace/voynich/vseq.npy'); K=20
def tri(x): return x[:-2],x[1:-1],x[2:]
a,b,c=tri(vseq)
idx=np.random.choice(len(a),50000,replace=False); a,b,c=a[idx],b[idx],c[idx]
def fullcost(key,x):
    p,q,r=tri(x); return -LOG[key[p],key[q],key[r]].sum()/len(p)
held=np.load('/workspace/voynich/held.npy')
plain=-LOG[held[:-2],held[1:-1],held[2:]].sum()/len(held)
print('Latin plaintext bits/sym: %.4f'%plain)
key=np.array([(i*7)%23 for i in range(K)]+[SPL],dtype=np.int32)
cur=-LOG[key[a],key[b],key[c]].sum()/len(a); best=cur; bestkey=key.copy()
for it in range(20000):
    T=1.2*(0.01/1.2)**(it/20000)
    i=random.randrange(K); j=random.randrange(23)
    old=key[i]
    if old==j: continue
    key[i]=j
    new=-LOG[key[a],key[b],key[c]].sum()/len(a)
    if new<=cur or random.random()<math.exp(-(new-cur)/T):
        cur=new
        if cur<best: best=cur; bestkey=key.copy()
    else:
        key[i]=old
print('MANY-TO-ONE best sample %.4f full %.4f'%(best,fullcost(bestkey,vseq)))
print('mapping (distinct letters used): %d'%len(set(bestkey[:K])))
