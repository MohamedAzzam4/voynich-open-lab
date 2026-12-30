import numpy as np, json, random, math, sys
from collections import Counter
random.seed(0); np.random.seed(0)
LOG=np.load('/workspace/voynich/LOG.npy'); A=LOG.shape[0]
meta=json.load(open('/workspace/voynich/alphabet.json')); SPL=meta['SPL']
rows=json.load(open('/workspace/voynich/tokens.json')); words=[r[4] for r in rows]
D={'cth':'T','ckh':'K','cph':'P','cfh':'F','ch':'C','sh':'S'}
def mrg(w):
    s=w
    for k in sorted(D,key=len,reverse=True): s=s.replace(k,D[k])
    return s
vw=[mrg(w) for w in words]
cnt=Counter(''.join(vw)); K=20
top=[c for c,_ in cnt.most_common(K)]; topset=set(top)
kept=[w for w in vw if set(w)<=topset]
vsym={c:i for i,c in enumerate(top)}; SP=K
seq=[]
for w in kept:
    seq.extend(vsym[c] for c in w); seq.append(SP)
vseq=np.array(seq,dtype=np.int32)
np.save('/workspace/voynich/vseq.npy',vseq); json.dump(top,open('/workspace/voynich/topsyms.json','w'))
def tri(x): return x[:-2],x[1:-1],x[2:]
def anneal(x,key0,span,iters,T0=1.2,T1=0.01,nsamp=50000):
    a,b,c=tri(x)
    idx=np.random.choice(len(a),nsamp,replace=False); a,b,c=a[idx],b[idx],c[idx]
    key=key0.copy()
    cur=-LOG[key[a],key[b],key[c]].sum()/len(a); best=cur; bestkey=key.copy()
    for it in range(iters):
        T=T0*(T1/T0)**(it/iters)
        i=random.randrange(span); j=random.randrange(span)
        if i==j or key[i]==key[j]: continue
        key[i],key[j]=key[j],key[i]
        new=-LOG[key[a],key[b],key[c]].sum()/len(a)
        if new<=cur or random.random()<math.exp(-(new-cur)/T):
            cur=new
            if cur<best: best=cur; bestkey=key.copy()
        else:
            key[i],key[j]=key[j],key[i]
    return best,bestkey
def fullcost(key,x):
    a,b,c=tri(x); return -LOG[key[a],key[b],key[c]].sum()/len(a)
held=np.load('/workspace/voynich/held.npy')
print('plaintext Latin held-out bits/sym: %.4f'%fullcost(np.arange(A,dtype=np.int32),held))
res=[]
n=int(sys.argv[1]) if len(sys.argv)>1 else 3
for seed in range(n):
    random.seed(seed); np.random.seed(seed)
    k0=np.array([(i*7+seed*3)%23 for i in range(K)]+[SPL],dtype=np.int32)
    b,bk=anneal(vseq,k0,K,iters=20000)
    fc=fullcost(bk,vseq)
    res.append((fc,seed,bk))
    print('restart%d sample %.4f full %.4f'%(seed,b,fc))
res.sort(key=lambda t:t[0])
np.save('/workspace/voynich/vkey.npy',res[0][2])
print('BEST voynich bits/sym: %.4f'%res[0][0])
