import json
from collections import Counter
rows=json.load(open('tokens.json')); vw=[r[4] for r in rows]
lat=open('latin.txt').read().split()
it=open('italian.txt').read().split()
def build(words,np_,ns,allow_empty):
    pre=Counter(); suf=Counter()
    for w in words:
        for L in range(1 if not allow_empty else 0,4):
            if len(w)-L>=1: pre[w[:L]]+=1
        for L in range(1 if not allow_empty else 0,5):
            if len(w)-L>=1: suf[w[-L:] if L else '']+=1
    return [p for p,_ in pre.most_common(np_)],[s for s,_ in suf.most_common(ns)]
def cov(words,np_,ns,allow_empty,minstem):
    P,S=build(words,np_,ns,allow_empty); Pset=set(P); Sset=set(S)
    dec=[]
    for w in words:
        best=None
        for pl in range(0,4):
            if pl>len(w)-1: continue
            p=w[:pl]
            if p not in Pset: continue
            for sl in range(0,5):
                if sl>len(w)-pl-1: continue
                s=w[len(w)-sl:] if sl else ''
                if s not in Sset: continue
                stem=w[pl:len(w)-sl]
                if not stem: continue
                cand=(pl+sl,p,s,stem)
                if best is None or cand[0]>best[0]: best=cand
        dec.append(best)
    st=Counter(d[3] for d in dec if d); known={s for s,c in st.items() if c>=minstem}
    ok=sum(1 for d in dec if d and d[3] in known)
    return ok/len(words)
for allow_empty in (True,False):
    for minstem in (1,2,3):
        print('empty_affix=%-5s stem_min=%d : Voynich %.3f | Latin %.3f | Italian %.3f'%(allow_empty,minstem,
            cov(vw,20,24,allow_empty,minstem),cov(lat,20,24,allow_empty,minstem),cov(it,20,24,allow_empty,minstem)))
