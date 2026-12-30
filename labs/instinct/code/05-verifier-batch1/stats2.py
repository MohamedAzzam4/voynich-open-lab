import re, math, json
from collections import Counter
def H_from_counts(c):
    n=sum(c.values()); return -sum((v/n)*math.log2(v/n) for v in c.values() if v>0)
def cond_H(seq, order=1):
    idx={}
    ids=[]
    for ch in seq:
        if ch not in idx: idx[ch]=len(idx)
        ids.append(idx[ch])
    ctx=Counter(); joint={}
    for i in range(order,len(ids)):
        c=tuple(ids[i-order:i]); ctx[c]+=1
        joint.setdefault(c,Counter())[ids[i]]+=1
    N=sum(ctx.values()); H=0
    for c,n in ctx.items():
        sub=joint[c]
        H+=(n/N)*(-sum((m/n)*math.log2(m/n) for m in sub.values()))
    return H
def ioc(seq):
    c=Counter(seq); N=len(seq); return sum(v*(v-1) for v in c.values())/(N*(N-1))

rows=json.load(open('/workspace/voynich/tokens.json'))
words=[r[4] for r in rows]
lat=open('/workspace/voynich/latin.txt').read()
it=open('/workspace/voynich/italian.txt').read()

MAPS={
 'digraph6':{'cth':'T','ckh':'K','cph':'P','cfh':'F','ch':'C','sh':'S'},
 'digraph6+ii':{'cth':'T','ckh':'K','cph':'P','cfh':'F','ch':'C','sh':'S','ii':'I'},
 'digraph6+qo':{'cth':'T','ckh':'K','cph':'P','cfh':'F','ch':'C','sh':'S','qo':'Q'},
}
for name,mp in MAPS.items():
    ws=[]
    for w in words:
        s=w
        for k in sorted(mp,key=len,reverse=True): s=s.replace(k,mp[k])
        ws.append(s)
    stream=' '.join(ws)
    nos=stream.replace(' ','')
    print(f"{name:14s} alpha={len(set(nos))} H1={H_from_counts(Counter(nos)):.3f} H2(nospace)={cond_H(nos,1):.3f} H2(withspace)={cond_H(stream,1):.3f} H3(withspace)={cond_H(stream,2):.3f} IoC={ioc(nos):.4f}")
print(f"Latin    alpha={len(set(lat.replace(' ',''))) } H1={H_from_counts(Counter(lat.replace(' ',''))):.3f} H2(nospace)={cond_H(lat.replace(' ',''),1):.3f} H2(withspace)={cond_H(lat,1):.3f} H3(withspace)={cond_H(lat,2):.3f} IoC={ioc(lat.replace(' ','')):.4f}")
print(f"Italian  alpha={len(set(it.replace(' ',''))) } H1={H_from_counts(Counter(it.replace(' ',''))):.3f} H2(nospace)={cond_H(it.replace(' ',''),1):.3f} H2(withspace)={cond_H(it,1):.3f} H3(withspace)={cond_H(it,2):.3f} IoC={ioc(it.replace(' ','')):.4f}")
