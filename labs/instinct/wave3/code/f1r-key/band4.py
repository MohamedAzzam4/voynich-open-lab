"""FINAL f57v band test. Self-check applied: the band line itself (f57v.3) is EXCLUDED
from the ring text, otherwise the band's own sequence is scored against its own key."""
import re, json, random, collections
import numpy as np
import sa2
from common import *

lines=open('IT2a-n.txt',encoding='utf-8').read().split('\n')
bandline=[l for l in lines if l.startswith('<f57v.3')][0]
body=bandline.split('>',1)[1]
toks=[t.strip() for t in re.split(r'<->', body) if t.strip()]
periods=[toks[i:i+17] for i in range(0,68,17)]; BAND=periods[0]
BANDSET=set(g for p in periods for g in p if g!='?')
recs=parse_eva('IT2a-n.txt')
bodyrecs=[r for r in recs if text_type(r['code'])=='P']
allw=[w for r in bodyrecs for w in r['words']]
freq=collections.Counter(g for w in allw for g in w); tot=sum(freq.values())

# ring text = f57v circular lines EXCLUDING the band line
ringrecs=[r for r in recs if r['folio']=='f57v' and text_type(r['code'])=='C' and not r['loc'].startswith('f57v.3')]
ring=[w for r in ringrecs for w in r['words']]
print("ring loci used:",[r['loc'] for r in ringrecs]," tokens:",len(ring))
print("ring glyph inventory:",sorted({g for w in ring for g in w},key=lambda g:-freq.get(g,0)))

def seq_of(words):
    o=[]
    for w in words: o.extend(list(w)); o.append(' ')
    return o[:-1]
R=seq_of(ring)

lat=load_getbible('vbooks.json'); lmw=sa2.norm_corpus(lat)
logp,V=sa2.build_lm(lmw,order=4)
def sc(seq,km):
    dec=[26 if g==' ' else km.get(g,-1) for g in seq]
    t=0.0;n=0
    for i in range(3,len(dec)):
        q=dec[i-3:i+1]
        if min(q)<0: continue
        t+=logp[((q[0]*V+q[1])*V+q[2])*V+q[3]]; n+=1
    return (t/n if n else float('nan')),n

kb={g:i for i,g in enumerate(BAND)}
sb,nb=sc(R,kb)
print("\nband key on ring text (band excluded): %.4f over %d quadgrams"%(sb,nb))
print("reference real Latin: -0.640 over 2396 quadgrams")

rng=random.Random(20261230)
draws=[]
for _ in range(5000):
    gs=list(BAND); rng.shuffle(gs)
    s,n=sc(R,{g:i for i,g in enumerate(gs)})
    if n==nb: draws.append(s)
draws=np.array(draws)
print("null B (same 17 glyphs, order shuffled, %d draws with n=%d): mean %.4f sd %.4f"%(len(draws),nb,draws.mean(),draws.std()))
print("  band percentile %.2f, p=%.4f"%(100*(draws<sb).mean(),(draws>=sb).mean()))

# null A: random 17-glyph sets, coverage-matched
INV=sorted(freq); dA=[]
for _ in range(3000):
    gs=rng.sample(INV,17)
    s,n=sc(R,{g:i for i,g in enumerate(gs)})
    if abs(n-nb)<=0.1*nb: dA.append(s)
dA=np.array(dA)
print("null A (random 17-glyph sets, coverage-matched, %d): mean %.4f sd %.4f  band percentile %.1f"%(
    len(dA),dA.mean(),dA.std(),100*(dA<sb).mean()))

# leave-one-out with matched null per reduced key
print("\nleave-one-out (drop glyph i, rescore, null = 500 shuffles of the reduced key):")
for i,g in enumerate(BAND):
    if g=='?': continue
    k=[x for j,x in enumerate(BAND) if j!=i]
    s,n=sc(R,{x:j for j,x in enumerate(k)})
    if n==0: continue
    dd=[]
    for _ in range(500):
        gs=list(k); rng.shuffle(gs)
        ss,nn=sc(R,{x:j for j,x in enumerate(gs)})
        if nn==n: dd.append(ss)
    dd=np.array(dd)
    print("   drop %-2s score %.3f n=%3d percentile %5.1f"%(g,s,n,100*(dd<s).mean() if len(dd) else float('nan')))

# coverage numbers
print("\ncoverage:")
print("  corpus glyph tokens not in band: %.1f%%"%(100*sum(freq[g] for g in freq if g not in BANDSET)/tot))
print("  corpus word tokens spellable with band glyphs only: %.2f%%"%(100*sum(1 for w in allw if all(g in BANDSET for g in w))/len(allw)))
print("  ring tokens spellable with band glyphs only: %.2f%%"%(100*sum(1 for w in ring if all(g in BANDSET for g in w))/len(ring)))
json.dump(dict(band=[str(g) for g in BAND],score=float(sb),n=int(nb),
               nullB_mean=float(draws.mean()),nullB_sd=float(draws.std()),
               pct=float(100*(draws<sb).mean()),p=float((draws>=sb).mean()),
               nullA_mean=float(dA.mean()),nullA_pct=float(100*(dA<sb).mean())),
          open('band_final.json','w'),indent=1)
