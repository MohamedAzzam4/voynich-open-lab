import numpy as np, json, random, math
random.seed(0); np.random.seed(0)
it=open('italian.txt').read()
cut=len(it)*5//6; train,held=it[:cut],it[cut:]
LA=sorted(set(train.replace(' ','')))+[' ']; L={c:i for i,c in enumerate(LA)}; SPL=L[' ']
tr=np.array([L[c] for c in train],dtype=np.int32); he=np.array([L[c] for c in held],dtype=np.int32); A=len(LA)
C1=np.bincount(tr,minlength=A).astype(float); P1=C1/C1.sum()
C2=np.zeros((A,A)); np.add.at(C2,(tr[:-1],tr[1:]),1); C2+=1e-9; P2=C2/C2.sum(axis=1,keepdims=True)
C3=np.zeros((A,A,A)); np.add.at(C3,(tr[:-2],tr[1:-1],tr[2:]),1)
rs=C3.sum(axis=2,keepdims=True); P3=np.divide(C3,rs,out=np.zeros_like(C3),where=rs>0)
LOG=np.log2(np.maximum(0.72*P3+0.24*P2[None,:,:]+0.04*P1[None,None,:],1e-12)).astype(np.float32)
vseq=np.load('vseq.npy'); K=20
def tri(x): return x[:-2],x[1:-1],x[2:]
def fullcost(key,x):
    a,b,c=tri(x); return -LOG[key[a],key[b],key[c]].sum()/len(a)
plain=-LOG[he[:-2],he[1:-1],he[2:]].sum()/len(he)
print('Italian plaintext bits/sym under Italian trigram model: %.4f'%plain)
def anneal(x,key0,iters,T0,nsamp=50000):
    a,b,c=tri(x); idx=np.random.choice(len(a),nsamp,replace=False); a,b,c=a[idx],b[idx],c[idx]
    key=key0.copy(); cur=-LOG[key[a],key[b],key[c]].sum()/len(a); best=cur; bk=key.copy()
    for it in range(iters):
        T=T0*(0.01/T0)**(it/iters)
        i=random.randrange(K); j=random.randrange(K)
        if i==j or key[i]==key[j]: continue
        key[i],key[j]=key[j],key[i]
        new=-LOG[key[a],key[b],key[c]].sum()/len(a)
        if new<=cur or random.random()<math.exp(-(new-cur)/T):
            cur=new
            if cur<best: best=cur; bk=key.copy()
        else: key[i],key[j]=key[j],key[i]
    return best,bk
for seed in range(3):
    random.seed(seed); np.random.seed(seed)
    k0=np.array(np.random.permutation(A-1)[:K].tolist()+[SPL],dtype=np.int32)
    b,bk=anneal(vseq,k0,18000,1.5)
    print(' restart%d full %.4f'%(seed,fullcost(bk,vseq)))
