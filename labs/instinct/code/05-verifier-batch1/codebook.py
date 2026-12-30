import json,random,math
from collections import Counter,defaultdict
import numpy as np
random.seed(2); np.random.seed(2)
rows=json.load(open('/workspace/voynich/tokens.json')); words=[r[4] for r in rows]
D={'cth':'T','ckh':'K','cph':'P','cfh':'F','ch':'C','sh':'S'}
def mrg(w):
    s=w
    for k in sorted(D,key=len,reverse=True): s=s.replace(k,D[k])
    return s
def H1(seq):
    c=Counter(seq); n=len(seq)
    return -sum(v/n*math.log2(v/n) for v in c.values())
def H2(seq):
    ctx=Counter(); j=defaultdict(Counter)
    for i in range(1,len(seq)):
        ctx[seq[i-1]]+=1; j[seq[i-1]][seq[i]]+=1
    N=sum(ctx.values())
    return sum(n/N*(-sum(m/n*math.log2(m/n) for m in j[k].values())) for k,n in ctx.items())
def ldist(ws):
    c=Counter(len(w) for w in ws); n=len(ws)
    return np.array([c.get(L,0)/n for L in range(1,15)])
def report(name,ws):
    s=' '.join(mrg(w) for w in ws)
    print('%-22s H1=%.3f H2=%.3f meanlen=%.3f  lens=%s'%(name,H1(s.replace(' ','')),H2(s),np.mean([len(w) for w in ws]),np.round(ldist(ws)[:10],3)))
    return ldist(ws),H1(s.replace(' ','')),H2(s)

real_ld,real_h1,real_h2=report('REAL',words)

# ---- iid from empirical word distribution ----
cnt=Counter(words); pop=list(cnt); p=np.array([cnt[w] for w in pop],dtype=float); p/=p.sum()
N=len(words)
iid=list(np.random.choice(pop,size=N,p=p))
iid_ld,iid_h1,iid_h2=report('IID word draws',iid)

# ---- slot generator: prefix + stem + suffix, independent ----
# learn prefix/suffix inventories
pre=Counter(); suf=Counter()
for w in words:
    for L in (1,2,3):
        if len(w)>L: pre[w[:L]]+=1
    for L in (1,2,3,4):
        if len(w)>L: suf[w[-L:]]+=1
PRE=[p_ for p_,c in pre.most_common(40) if c>=100]
SUF=[s_ for s_,c in suf.most_common(60) if c>=100]
print('\nprefix inventory (%d):'%len(PRE),PRE)
print('suffix inventory (%d):'%len(SUF),SUF)
def decompose(w):
    pr=''
    for L in (3,2,1):
        if len(w)>L+1 and w[:L] in PRE: pr=w[:L]; break
    rest=w[len(pr):]
    sf=''
    for L in (4,3,2,1):
        if len(rest)>L and rest[-L:] in SUF: sf=rest[-L:]; break
    stem=rest[:len(rest)-len(sf)]
    return pr,stem,sf
P=Counter(); S=Counter(); M=Counter()
for w in words:
    pr,st,sf=decompose(w); P[pr]+=1; M[st]+=1; S[sf]+=1
def draw(c):
    items=list(c); wts=np.array([c[i] for i in items],dtype=float); wts/=wts.sum()
    return items[np.random.choice(len(items),p=wts)]
slot=[]
while len(slot)<N:
    w=draw(P)+draw(M)+draw(S)
    if w: slot.append(w)
slot_ld,slot_h1,slot_h2=report('SLOT generator',slot)

print('\ncomparison vs real:')
print(' iid : dH1=%.3f dH2=%.3f  L1 length-dist=%.4f'%(iid_h1-real_h1,iid_h2-real_h2,np.abs(iid_ld-real_ld).sum()))
print(' slot: dH1=%.3f dH2=%.3f  L1 length-dist=%.4f'%(slot_h1-real_h1,slot_h2-real_h2,np.abs(slot_ld-real_ld).sum()))
print('\nword-length distributions (len 1..10):')
print(' real',np.round(real_ld[:10],3)); print(' iid ',np.round(iid_ld[:10],3)); print(' slot',np.round(slot_ld[:10],3))
json.dump({'real':[real_h1,real_h2],'iid':[iid_h1,iid_h2],'slot':[slot_h1,slot_h2],
           'ld':{'real':real_ld.tolist(),'iid':iid_ld.tolist(),'slot':slot_ld.tolist()}},open('/workspace/voynich/codebook_out.json','w'))
