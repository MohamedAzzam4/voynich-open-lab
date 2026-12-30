import numpy as np, json, random
from collections import Counter
def build():
    lat=open('/workspace/voynich/latin.txt').read()
    cut=len(lat)*5//6; train,held=lat[:cut],lat[cut:]
    LA=sorted(set(train.replace(' ','')))+[' ']
    L={c:i for i,c in enumerate(LA)}; SPL=L[' ']
    tr=np.array([L[c] for c in train],dtype=np.int32)
    he=np.array([L[c] for c in held],dtype=np.int32)
    A=len(LA)
    C1=np.bincount(tr,minlength=A).astype(float); P1=C1/C1.sum()
    C2=np.zeros((A,A)); np.add.at(C2,(tr[:-1],tr[1:]),1)
    C2+=1e-9; P2=C2/C2.sum(axis=1,keepdims=True)
    C3=np.zeros((A,A,A)); np.add.at(C3,(tr[:-2],tr[1:-1],tr[2:]),1)
    rs=C3.sum(axis=2,keepdims=True)
    P3=np.divide(C3,rs,out=np.zeros_like(C3),where=rs>0)
    P=np.maximum(0.72*P3+0.24*P2[None,:,:]+0.04*P1[None,None,:],1e-12)
    np.save('/workspace/voynich/LOG.npy',np.log2(P).astype(np.float32))
    np.save('/workspace/voynich/held.npy',he)
    json.dump({'LA':LA,'SPL':SPL},open('/workspace/voynich/alphabet.json','w'))
    return LA,SPL
if __name__=='__main__':
    LA,SPL=build(); print('saved',len(LA),SPL)
