import json,re
from collections import Counter,defaultdict
import numpy as np
rows=json.load(open('tokens.json'))
vw=[r[4] for r in rows]
lat=open('latin.txt').read().split()
def build(words, np_, ns):
    toks=Counter(words)
    pre=Counter(); suf=Counter()
    for w in words:
        for L in range(0,4):
            if len(w)-L>=1: pre[w[:L]]+=1
        for L in range(0,5):
            if len(w)-L>=1: suf[w[-L:] if L else '']+=1
    P=[p for p,_ in pre.most_common(np_)]
    S=[s for s,_ in suf.most_common(ns)]
    return P,S
def decompose(words,P,S):
    Pset=set(P); Sset=set(S)
    out=[]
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
        out.append(best)
    return out
def coverage(words,np_=20,ns=24,minstem=2,label=''):
    P,S=build(words,np_,ns)
    dec=decompose(words,P,S)
    stems=Counter(d[3] for d in dec if d)
    known={s for s,c in stems.items() if c>=minstem}
    ok=0
    for d in dec:
        if d and d[3] in known: ok+=1
    print('%s: prefixes %s'%(label,P[:8]))
    print('   suffixes %s'%S[:8])
    print('   coverage %.4f  (stems %d, known %d)'%(ok/len(words),len(stems),len(known)))
    return ok/len(words)
print('VOYNICH tokens %d types %d'%(len(vw),len(set(vw))))
coverage(vw,label='Voynich top20/24')
coverage(vw,minstem=1,label='Voynich top20/24 (stem seen once)')
print('\nLATIN tokens %d types %d'%(len(lat),len(set(lat))))
coverage(lat,label='Latin top20/24')
coverage(lat,minstem=1,label='Latin top20/24 (stem seen once)')
print('\nItalian for reference:')
it=open('italian.txt').read().split()
coverage(it,label='Italian top20/24')
