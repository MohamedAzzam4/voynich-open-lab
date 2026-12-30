import json, collections, random, itertools
import numpy as np
from common import *
import hoax as H   # reuse features(), VOY, alpha

syl=H.syl
rng=random.Random(11)
pre=syl[10:18]; mid=syl[18:70]; suf=syl[70:80]
def gen_template(n):
    out=[]
    for _ in range(n):
        w=rng.choice(pre)+rng.choice(mid)+rng.choice(suf)
        if rng.random()<0.25: w=rng.choice(mid)+rng.choice(suf)
        out.append(w)
    return out
def gen_template2(n):
    """two-slot: prefix + stem, stem from a 60-entry table, occasional suffix"""
    out=[]
    for _ in range(n):
        w=rng.choice(mid)+rng.choice(suf)
        out.append(w)
    return out
G2={'gen_template_3slot':H.features(gen_template(H.N)),
    'gen_template_2slot':H.features(gen_template2(H.N))}
keys=['mean_len','ttr','hapax','h2_spaced','h1','minpair','prefix_top5','suffix_top5','adj_repeat']
print("%-28s"%'VOYNICH',{k:round(H.VOY[k],3) for k in keys})
for k,v in G2.items(): print("%-28s"%k,{kk:round(v[kk],3) for kk in keys})
allm=dict(H.G); allm.update(G2)
mat=np.array([[H.VOY[k] for k in keys]]+[[allm[g][k] for k in keys] for g in allm])
z=(mat-mat.mean(0))/(mat.std(0)+1e-9)
print("\nz-distance to Voynich:")
for i,g in enumerate(allm): print("  %-28s %.2f"%(g,np.linalg.norm(z[i+1]-z[0])))

# ---- fair skeleton test: same procedure applied to each language ----
def skel(ws, vow):
    t=collections.Counter(ws)
    s=collections.Counter(''.join(c for c in w if c not in vow) for w in ws)
    return len(s)/len(t)
bw=H.bw
lat=H.lat
ita=load_getbible('giovanni.json'); ger=load_getbible('luther1545.json')
heb=load_sefaria(['hv_%s.json'%b for b in ['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Isaiah','Psalms','Proverbs','Job','Jeremiah','Ezekiel']])
ara=[w for w in load_arabic('quran.txt')]
N=H.N
print("\nskeleton/type ratio (lower = more types per distinct consonant skeleton)")
for nm,ws,truev in [('voynich',bw,None),('latin',lat[:N],'aeiouy'),('italian',ita[:N],'aeiou'),('german',ger[:N],'aeiouy'),('hebrew',heb[:N],'אעהאוי'),('arabic',ara[:N],'اويع')]:
    al=sorted(set(''.join(ws)))
    if truev: r_true=skel(ws,set(truev))
    else: r_true=1.0
    best=None
    for k in (4,5):
        for vs in itertools.combinations([c for c in al][:8],k):
            r=skel(ws,set(vs))
            if best is None or r<best[0]: best=(r,vs)
    print("  %-8s true-vowel set %.3f | best 4-5 symbol set %.3f %s"%(nm,r_true,best[0],''.join(best[1])))
