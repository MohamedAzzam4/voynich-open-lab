"""Minimal-pair density under ONE explicit definition, at both aggregation units,
plus a matched-type-count comparison. Written to answer the verifier's objection.

Definition
  token     : Voynich = tuple of EVA glyphs; alphabetic text = tuple of characters
  neighbour : w' = w with exactly one position replaced by one symbol from the text's
              own symbol inventory (Voynich: the manuscript's EVA glyph set;
              Latin/Italian/German: the corpus letter set)
  density   : fraction of distinct word types having at least one neighbour type
  unit A    : corpus-wide  = over all types of the text
  unit B    : per-page     = density computed inside one folio (>=20 words), then averaged
              over folios, with the inventory fixed to the corpus inventory
"""
import json, collections, random
import numpy as np
import gen, gen2
from common import *

def density(types, inv):
    s=set(types); n=0
    for w in types:
        hit=False
        for i in range(len(w)):
            for x in inv:
                if x!=w[i] and w[:i]+(x,)+w[i+1:] in s: hit=True; break
            if hit: break
        if hit: n+=1
    return n/max(1,len(types))

def per_page(folios, inv):
    vals=[]
    for f,lines in folios.items():
        ws=[w for l in lines for w in l]
        if len(ws)<20: continue
        vals.append(density(sorted(set(ws)),inv))
    return float(np.mean(vals)), float(np.std(vals)), len(vals)

F=gen.folio_map()
keys=list(F)
voy_all=sorted({w for k in keys for l in F[k] for w in l})
VINV=sorted({g for w in voy_all for g in w})
print("Voynich types %d, glyph inventory %d"%(len(voy_all),len(VINV)))

lat=load_getbible('vbooks.json'); ita=load_getbible('giovanni.json'); ger=load_getbible('luther1545.json')
def chars(ws): return [tuple(w) for w in ws]
L=chars(lat); I=chars(ita); G=chars(ger)

# synthetic corpora: fit on 80% of folios, generate one folio per real folio
tr=[k for i,k in enumerate(keys) if i%5]
syn={}
for name,cls in [('v1',gen.SlotGen),('v2',gen2.SlotGen2)]:
    g=cls(mutate_p=0.15).fit([F[k] for k in tr])
    corpus={}
    for k in keys:
        corpus[k]=g.folio([len(l) for l in F[k]], random.Random(sum(map(ord,k))%99991))
    syn[name]=corpus
    print(name,"generated folios",len(corpus),"words",sum(len(l) for c in corpus.values() for l in c))

rows={}
def add(name,folios,inv):
    types=sorted({w for k in folios for l in folios[k] for w in l})
    cw=density(types,inv)
    pp,sd,n=per_page(folios,inv)
    rows[name]=dict(types=len(types),corpus_wide=cw,per_page=pp,per_page_sd=sd,pages=n)
    print("%-22s types %6d  corpus-wide %.3f  per-page %.3f (sd %.3f, %d pages)"%(name,len(types),cw,pp,sd,n))

add('voynich_real',F,VINV)
add('voynich_v1_synth',syn['v1'],VINV)
add('voynich_v2_synth',syn['v2'],VINV)

# alphabetic texts as pseudo-folios: chunks of the same word counts
def chunked(ws):
    out=collections.OrderedDict(); i=0
    for k in keys:
        n=sum(len(l) for l in F[k])
        out[k]=[chars(ws[i:i+n])]; i+=n
    return out
for nm,ws in [('latin_real',lat),('italian_real',ita),('german_real',ger)]:
    fol=chunked(ws)
    inv=sorted({c for w in ws for c in w})
    add(nm,fol,inv)

# matched type counts: sample 7491 types and recompute corpus-wide density
K=len(voy_all)
print("\nmatched-type-count (%d types), 5 draws:"%K)
rng=random.Random(0)
for nm,ws in [('latin',lat),('italian',ita),('german',ger)]:
    types=list({tuple(w) for w in ws}); inv=sorted({c for w in ws for c in w})
    vals=[density(rng.sample(types,K),inv) for _ in range(5)]
    print("  %-8s %.3f (sd %.3f)"%(nm,np.mean(vals),np.std(vals)))
    rows[nm+'_matched7491']=dict(corpus_wide=float(np.mean(vals)),types=K)
# voynich matched: sample 7491 types from its own 7491 = itself; instead sample types from the
# alphabetic texts is the right direction; also report voynich at 2000 types for scale
vals=[density(rng.sample(voy_all,2000),VINV) for _ in range(5)]
print("  voynich at 2000 types %.3f"%np.mean(vals))
json.dump(rows,open('minpair.json','w'),indent=1,default=str)
