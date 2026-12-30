import numpy as np, json, random, math
from collections import Counter
LOG=np.load('/workspace/voynich/LOG.npy'); A=LOG.shape[0]
meta=json.load(open('/workspace/voynich/alphabet.json')); SPL=meta['SPL']
vseq=np.load('/workspace/voynich/vseq.npy'); K=20
def tri(x): return x[:-2],x[1:-1],x[2:]
def fullcost(key,x):
    a,b,c=tri(x); return -LOG[key[a],key[b],key[c]].sum()/len(a)
def anneal(x,key0,iters,T0,nsamp=50000):
    a,b,c=tri(x); idx=np.random.choice(len(a),nsamp,replace=False); a,b,c=a[idx],b[idx],c[idx]
    key=key0.copy(); cur=-LOG[key[a],key[b],key[c]].sum()/len(a); best=cur; bestkey=key.copy()
    for it in range(iters):
        T=T0*(0.01/T0)**(it/iters)
        i=random.randrange(K); j=random.randrange(K)
        if i==j or key[i]==key[j]: continue
        key[i],key[j]=key[j],key[i]
        new=-LOG[key[a],key[b],key[c]].sum()/len(a)
        if new<=cur or random.random()<math.exp(-(new-cur)/T):
            cur=new
            if cur<best: best=cur; bestkey=key.copy()
        else: key[i],key[j]=key[j],key[i]
    return best,bestkey
res=[]
for seed in range(10,16):
    random.seed(seed); np.random.seed(seed)
    k0=np.array(np.random.permutation(23)[:K].tolist()+[SPL],dtype=np.int32)
    b,bk=anneal(vseq,k0,18000,1.5)
    fc=fullcost(bk,vseq); res.append(fc)
    print('seed %d full %.4f'%(seed,fc))
print('range over restarts: %.3f-%.3f, best %.3f'%(min(res),max(res),min(res)))
