import numpy as np, json, random, math
from collections import Counter
random.seed(99); np.random.seed(99)
LOG=np.load('LOG.npy'); A=LOG.shape[0]
meta=json.load(open('alphabet.json')); LA=meta['LA']; SPL=meta['SPL']
L={c:i for i,c in enumerate(LA)}
lat=open('latin.txt').read()
plain=lat[20000:20000+174000]          # Voynich-sized slice
DICT=set(lat[:20000].split())|set(lat[194000:].split())
pids=np.array([L[c] for c in plain],dtype=np.int32)
LETTERS=[i for i in range(A) if i!=SPL]
# cipher: plaintext -> ciphertext per state
enc=[]
for s in range(3):
    p=LETTERS[:]; random.shuffle(p); enc.append({SPL:SPL,**{a:b for a,b in zip(LETTERS,p)}})
true_key=np.zeros((3,A),dtype=np.int32)   # ciphertext -> plaintext
for s in range(3):
    for a,b in enc[s].items(): true_key[s,b]=a
ct=np.array([enc[i%3][int(x)] for i,x in enumerate(pids)],dtype=np.int32)
def tri(x): return x[:-2],x[1:-1],x[2:]
a,b,c=tri(ct); pos=np.arange(len(a))
samp=np.random.choice(len(a),40000,replace=False)
sa,sb,sc,sp=a[samp],b[samp],c[samp],pos[samp]
def cst(keys): return -LOG[keys[sp%3,sa],keys[(sp+1)%3,sb],keys[(sp+2)%3,sc]].mean()
def full(keys):
    aa,bb,cc=tri(ct); ii=np.arange(len(aa))
    return -LOG[keys[ii%3,aa],keys[(ii+1)%3,bb],keys[(ii+2)%3,cc]].mean()
keys=np.zeros((3,A),dtype=np.int32); keys[:,SPL]=SPL
cf=Counter(ct.tolist()); pf=Counter(pids.tolist())
order=sorted(LETTERS,key=lambda i:-cf.get(i,0)); lord=sorted(LETTERS,key=lambda i:-pf.get(i,0))
for s in range(3):
    for c_,p_ in zip(order,lord): keys[s,c_]=p_
print('init cost %.4f | plaintext cost %.4f'%(cst(keys),full(np.tile(np.arange(A),(3,1)).astype(np.int32))))
for rnd in range(4):
    for s in range(3):
        cur=cst(keys); best=cur; bk=keys[s].copy()
        for it in range(5000):
            T=0.6*(0.005/0.6)**(it/5000)
            i=random.choice(LETTERS); j=random.choice(LETTERS)
            if i==j: continue
            keys[s,i],keys[s,j]=keys[s,j],keys[s,i]
            new=cst(keys)
            if new<=cur or random.random()<math.exp(-(new-cur)/T):
                cur=new
                if cur<best: best=cur; bk=keys[s].copy()
            else: keys[s,i],keys[s,j]=keys[s,j],keys[s,i]
        keys[s]=bk
    acc=[float(np.mean([keys[s,i]==true_key[s,i] for i in LETTERS])) for s in range(3)]
    print('round %d sample %.4f full %.4f acc %s'%(rnd,cst(keys),full(keys),[round(x,3) for x in acc]))
dec=''.join(chr(97+keys[i%3,int(x)]) if x!=SPL else ' ' for i,x in enumerate(ct))
w=dec.split(); hit=sum(1 for x in w if x in DICT)/len(w)
tw=plain.split(); th=sum(1 for x in tw if x in DICT)/len(tw)
print('word-hit recovered %.3f | true %.3f'%(hit,th))
print(dec[:150]); print(plain[:150])
json.dump({'hit':hit,'true':th,'cost':float(full(keys))},open('hmm3.json','w'))
