import numpy as np, json, random, math
from collections import Counter
random.seed(77); np.random.seed(77)
LOG=np.load('LOG.npy'); A=LOG.shape[0]
meta=json.load(open('alphabet.json')); LA=meta['LA']; SPL=meta['SPL']
held=np.load('held.npy')
lat=open('latin.txt').read(); cut=len(lat)*5//6; train=lat[:cut]
DICT=set(train.split())
plain_str=''.join(LA[i] if i!=SPL else ' ' for i in held)
LETTERS=[i for i in range(A) if i!=SPL]
perms=[]
for s in range(3):
    p=LETTERS[:]; random.shuffle(p); perms.append({SPL:SPL,**{a:b for a,b in zip(LETTERS,p)}})
ct=np.array([perms[i%3][int(x)] for i,x in enumerate(held)],dtype=np.int32)
# frequency-based init per state
keys=np.zeros((3,A),dtype=np.int32); keys[:,SPL]=SPL
for s in range(3):
    ids=ct[s::3]
    cf=Counter(ids.tolist()); order=sorted(LETTERS,key=lambda i:-cf.get(i,0))
    lf=Counter(held.tolist()); lord=sorted(LETTERS,key=lambda i:-lf.get(i,0))
    for c,p in zip(order,lord): keys[s,c]=p
def tri(x): return x[:-2],x[1:-1],x[2:]
a,b,c=tri(ct); pos=np.arange(len(a))
def cost(keys):
    return -LOG[keys[pos%3,a],keys[(pos+1)%3,b],keys[(pos+2)%3,c]].mean()
def full(keys):
    aa,bb,cc=tri(ct); ii=np.arange(len(aa))
    return -LOG[keys[ii%3,aa],keys[(ii+1)%3,bb],keys[(ii+2)%3,cc]].mean()
print('init cost %.4f (plaintext 2.7775)'%cost(keys))
# coordinate descent with annealing per state
for rnd in range(4):
    for s in range(3):
        best=cost(keys); bk=keys[s].copy()
        cur=best
        for it in range(6000):
            T=0.8*(0.01/0.8)**(it/6000)
            i=random.choice(LETTERS); j=random.choice(LETTERS)
            if i==j: continue
            keys[s,i],keys[s,j]=keys[s,j],keys[s,i]
            new=cost(keys)
            if new<=cur or random.random()<math.exp(-(new-cur)/T):
                cur=new
                if cur<best: best=cur; bk=keys[s].copy()
            else: keys[s,i],keys[s,j]=keys[s,j],keys[s,i]
        keys[s]=bk
    print('round %d: sample cost %.4f full %.4f acc %s'%(rnd,cost(keys),full(keys),
          [round(float(np.mean([keys[s,i]==perms[s][i] for i in LETTERS])),3) for s in range(3)]))
print('final full cost %.4f'%full(keys))
dec=''.join(chr(97+keys[i%3,int(x)]) if x!=SPL else ' ' for i,x in enumerate(ct))
words=dec.split(); hit=sum(1 for w in words if w in DICT)/len(words)
tw=plain_str.split(); thit=sum(1 for w in tw if w in DICT)/len(tw)
print('word-hit: recovered %.3f | true plaintext %.3f | tokens %d'%(hit,thit,len(words)))
print('recovered:',dec[:120]); print('true     :',plain_str[:120])
json.dump({'hit':hit,'true_hit':thit},open('hmm2.json','w'))
