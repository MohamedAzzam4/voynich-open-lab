import json,random,math,re
from collections import Counter,defaultdict
import numpy as np
random.seed(31); np.random.seed(31)
D={'cth':'T','ckh':'K','cph':'P','cfh':'F','ch':'C','sh':'S'}
def mrg(w):
    s=w
    for k in sorted(D,key=len,reverse=True): s=s.replace(k,D[k])
    return s
rows=json.load(open('tokens.json'))
pages=defaultdict(list)
for fol,cont,typ,sub,w in rows:
    if typ in ('P','C','R'): pages[fol].append(mrg(w))
pages={k:v for k,v in pages.items() if len(v)>=40}
vw=[mrg(r[4]) for r in rows]
pre=Counter(); suf=Counter()
for w in vw:
    for L in (1,2,3):
        if len(w)>L: pre[w[:L]]+=1
    for L in (1,2,3,4):
        if len(w)>L: suf[w[-L:]]+=1
PRE=[p for p,c in pre.most_common(40) if c>=100]; SUF=[s for s,c in suf.most_common(60) if c>=100]
def dec(w):
    pr=''
    for L in (3,2,1):
        if len(w)>L+1 and w[:L] in PRE: pr=w[:L];break
    rest=w[len(pr):]; sf=''
    for L in (4,3,2,1):
        if len(rest)>L and rest[-L:] in SUF: sf=rest[-L:];break
    return pr,rest[:len(rest)-len(sf)],sf
P=Counter();M=Counter();S=Counter();PM=defaultdict(Counter);MS=defaultdict(Counter)
for w in vw:
    a,b,c=dec(w); P[a]+=1;M[b]+=1;S[c]+=1;PM[a][b]+=1;MS[b][c]+=1
def draw(c):
    it=list(c); w=np.array([c[i] for i in it],float); w/=w.sum(); return it[np.random.choice(len(it),p=w)]
def gen1(n):
    out=[]
    while len(out)<n:
        w=draw(P)+draw(M)+draw(S)
        if w: out.append(w)
    return out
def gen2(n):
    out=[]
    while len(out)<n:
        a=draw(P); b=draw(PM[a]) if PM[a] else draw(M); c=draw(MS[b]) if MS[b] else draw(S)
        w=a+b+c
        if w: out.append(w)
    return out
def H2(seq):
    ctx=Counter(); j=defaultdict(Counter)
    for i in range(1,len(seq)): ctx[seq[i-1]]+=1; j[seq[i-1]][seq[i]]+=1
    N=sum(ctx.values()); return sum(n/N*(-sum(m/n*math.log2(m/n) for m in j[k].values())) for k,n in ctx.items())
def mpd(types):
    ts=list(types); bylen=defaultdict(set); A=sorted(set(''.join(ts)))
    for t in ts: bylen[len(t)].add(t)
    hit=0
    for t in ts:
        L=len(t); f=False
        for i in range(L):
            for a in A:
                if a!=t[i] and t[:i]+a+t[i+1:] in bylen[L]: f=True;break
            if f: break
        hit+=f
    return hit/len(ts)
def feats(ws):
    s=' '.join(ws); letters=s.replace(' ',''); c=Counter(ws); n=len(ws); L=[len(w) for w in ws]
    bigr=Counter(letters[i:i+2] for i in range(len(letters)-1)); ld=Counter(L)
    return [H2(s),
      -sum((v/len(letters))*math.log2(v/len(letters)) for v in Counter(letters).values()),
      len(c)/n, np.mean(L), np.std(L), mpd(set(ws)),
      sum(1 for v in c.values() if v==1)/len(c), sum(v for _,v in c.most_common(10))/n,
      len(bigr)/len(letters), -sum((v/n)*math.log2(v/n) for v in ld.values()),
      np.mean([w.count('y') for w in ws]), sum(1 for w in ws if w.startswith('q'))/n,
      np.mean([len(set(w))/len(w) for w in ws]),
      sum(1 for i in range(1,len(ws)) if ws[i]==ws[i-1])/n, np.std([c[w] for w in ws])]
def logreg(Xtr,ytr,Xte,iters=4000,lr=0.1,l2=1e-3):
    mu=Xtr.mean(0); sd=Xtr.std(0)+1e-9; A=(Xtr-mu)/sd; B=(Xte-mu)/sd
    w=np.zeros(A.shape[1]); b=0.0
    for it in range(iters):
        p=1/(1+np.exp(-(A@w+b)))
        w-=lr*(A.T@(p-ytr)/len(ytr)+l2*w); b-=lr*np.mean(p-ytr)
    return 1/(1+np.exp(-(B@w+b)))
def auc(sc,y):
    pos=sc[y==1]; neg=sc[y==0]
    return float(np.mean((pos[:,None]>neg[None,:])+0.5*(pos[:,None]==neg[None,:])))
def q(f):
    m=re.match(r'f(\d+)',f); return int(m.group(1))//8 if m else -1
keys=sorted(pages)
groups=np.array([q(k) for k in keys for _ in range(2)])
def run(genf,name):
    X=[];y=[]
    for k in keys:
        ws=pages[k]; X.append(feats(ws)); y.append(1)
        X.append(feats(genf(len(ws)))); y.append(0)
    X=np.array(X); y=np.array(y)
    uq=sorted(set(groups)); rng=np.random.permutation(len(uq))
    sc=np.zeros(len(y))
    for f in np.array_split(rng,5):
        te=np.isin(groups,[uq[i] for i in f])
        sc[te]=logreg(X[~te],y[~te],X[te])
    print('%s: pooled AUC %.4f'%(name,auc(sc,y)))
    return X,y
run(gen1,'v1 independent slots vs real')
run(gen2,'v2 slot-conditioned vs real')
# sanity: half-page vs other half of the SAME page (same distribution, different sample)
X=[];y=[]
for k in keys:
    ws=pages[k]; idx=np.random.permutation(len(ws)); h=len(ws)//2
    X.append(feats([ws[i] for i in idx[:h]])); y.append(1)
    X.append(feats([ws[i] for i in idx[h:]])); y.append(0)
X=np.array(X); y=np.array(y)
sc=np.zeros(len(y))
for f in np.array_split(np.random.permutation(len(y)),5):
    te=np.zeros(len(y),bool); te[f]=True
    sc[te]=logreg(X[~te],y[~te],X[te])
print('sanity: random half vs other half of same page: AUC %.4f (should be ~0.5)'%auc(sc,y))
