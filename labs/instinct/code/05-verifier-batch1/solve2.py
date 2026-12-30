import re, json, math, random
import numpy as np
from collections import Counter
random.seed(0); np.random.seed(0)

rows=json.load(open('/workspace/voynich/tokens.json'))
words=[r[4] for r in rows]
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
    for c in w: seq.append(vsym[c])
    seq.append(SP)
vseq=np.array(seq,dtype=np.int32)

lat=open('/workspace/voynich/latin.txt').read()
cut=len(lat)*5//6; train,held=lat[:cut],lat[cut:]
LA=sorted(set(train.replace(' ','')))+[' ']
L={c:i for i,c in enumerate(LA)}; SPL=L[' ']
tr=np.array([L[c] for c in train],dtype=np.int32)
he=np.array([L[c] for c in held],dtype=np.int32)
A=len(LA)
C1=np.bincount(tr,minlength=A).astype(float); N1=C1.sum(); P1=C1/N1
C2b=np.zeros((A,A))
np.add.at(C2b,(tr[:-1],tr[1:]),1)
C2b+=1e-9; P2=C2b/C2b.sum(axis=1,keepdims=True)
C3=np.zeros((A,A,A))
np.add.at(C3,(tr[:-2],tr[1:-1],tr[2:]),1)
rs=C3.sum(axis=2,keepdims=True)
P3=np.divide(C3,rs,out=np.zeros_like(C3),where=rs>0)
P=np.maximum(0.72*P3+0.24*P2[None,:,:]+0.04*P1[None,None,:],1e-12)
LOG=np.log2(P)
print('model ok: A=%d train=%d held=%d'%(A,len(tr),len(he)))

def tri(x): return x[:-2],x[1:-1],x[2:]

def cost(key,x,idx=None):
    a,b,c=tri(x)
    if idx is not None: a,b,c=a[idx],b[idx],c[idx]
    return -LOG[key[a],key[b],key[c]].sum()/len(a)

def anneal(x,key0,span,iters=30000,T0=1.0,T1=0.01,nsamp=50000):
    a,b,c=tri(x)
    if len(a)>nsamp:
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

# ---------- control ----------
letters=[c for c in LA if c!=' ']
perm=letters[:]; random.shuffle(perm)
enc={L[p]:L[perm[k]] for k,p in enumerate(letters)}
enc[SPL]=SPL
ctrl=np.array([enc[x] for x in he],dtype=np.int32)
true_key=np.zeros(A,dtype=np.int32)
for k,p in enumerate(letters):
    true_key[L[perm[k]]]=L[p]
true_key[SPL]=SPL
print('\nCONTROL (substituted Latin, %d chars)'%len(ctrl))
plain_cost=cost(np.arange(A,dtype=np.int32),he)
print(' plaintext bits/sym %.4f | ciphertext bits/sym %.4f'%(plain_cost,cost(np.arange(A,dtype=np.int32),ctrl)))
best=None
for seed in range(4):
    random.seed(seed); np.random.seed(seed)
    k0=np.arange(A,dtype=np.int32); np.random.shuffle(k0)
    b,bk=anneal(ctrl,k0,A,iters=18000)
    acc=(bk[:A-1]==true_key[:A-1]).mean()
    print('  restart%d cost %.4f acc %.2f'%(seed,b,acc))
    if best is None or b<best[0]: best=(b,bk,acc)
print(' control best %.4f acc %.2f  (gap to plaintext %.4f bits)'%(best[0],best[2],best[0]-plain_cost))

# ---------- Voynich ----------
# key over K+1 ids: symbols -> Latin letter ids, space fixed
base=np.arange(K+1,dtype=np.int32)
base[:K]=np.arange(K,dtype=np.int32)%23   # letters only ids 0..22
base[K]=SPL
print('\nVOYNICH (%d chars, %d symbols)'%(len(vseq),K))
vbest=None
for seed in range(4):
    random.seed(seed); np.random.seed(seed)
    k0=np.array([ (i*7+seed*3)%23 for i in range(K)]+[SPL],dtype=np.int32)
    b,bk=anneal(vseq,k0,K,iters=22000,T0=1.2,T1=0.01)
    if vbest is None or b<vbest[0]: vbest=(b,bk)
    print('  restart%d bits/sym %.4f'%(seed,b))
print(' voynich best %.4f bits/sym'%vbest[0])
print(' gap voynich - latin plaintext: %.4f bits/sym'%(vbest[0]-plain_cost))
# decode sample
inv={v:k for k,v in vsym.items()}
dec=''.join((chr(ord('a')+vbest[1][v]) if v!=SP else ' ') if vbest[1][v]<23 else '?' for v in vseq[:200])
print(' sample decode:',dec)
np.save('/workspace/voynich/vkey.npy',vbest[1])
json.dump({'voy_bits':vbest[0],'latin_bits':plain_cost,'ctrl_bits':best[0],'ctrl_acc':best[2]},open('/workspace/voynich/solve_results.json','w'))
