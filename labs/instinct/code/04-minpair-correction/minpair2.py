"""Same definition as minpair.py, now including the Latin-fitted control generator,
and dumping the exact synthetic corpora with checksums so the verifier can recompute."""
import json, collections, random, hashlib
import numpy as np
import gen, gen2
from common import *
from minpair import density, per_page

F=gen.folio_map(); keys=list(F)
voy_all=sorted({w for k in keys for l in F[k] for w in l}); VINV=sorted({g for w in voy_all for g in w})
lat=load_getbible('vbooks.json')
def chunked(ws):
    out=collections.OrderedDict(); i=0
    for k in keys:
        n=sum(len(l) for l in F[k]); out[k]=[ [tuple(w) for w in ws[i:i+n]] ]; i+=n
    return out
LF=chunked(lat); LINV=sorted({c for w in lat for c in w})

def dump(corpus,path):
    with open(path,'w') as f:
        for k in corpus:
            f.write('#'+k+'\n')
            for line in corpus[k]:
                f.write(' '.join(''.join(w) for w in line)+'\n')
    return hashlib.sha256(open(path,'rb').read()).hexdigest()[:16]

tr=[k for i,k in enumerate(keys) if i%5]
out={}
for name,cls,folios,inv,fit_src in [
    ('v1_voynich',gen.SlotGen,F,VINV,[F[k] for k in tr]),
    ('v2_voynich',gen2.SlotGen2,F,VINV,[F[k] for k in tr]),
    ('v2_latin',gen2.SlotGen2,LF,LINV,[LF[k] for k in tr])]:
    g=cls(mutate_p=0.15).fit(fit_src)
    corpus={k:g.folio([len(l) for l in folios[k]], random.Random(gen.dseed(k))) for k in keys}
    types=sorted({w for k in corpus for l in corpus[k] for w in l})
    cw=density(types,inv); pp,sd,n=per_page(corpus,inv)
    h=dump(corpus,'synth_%s.txt'%name)
    out[name]=dict(types=len(types),corpus_wide=cw,per_page=pp,sd=sd,sha256_16=h)
    print("%-12s types %6d corpus-wide %.3f per-page %.3f (sd %.3f) sha %s"%(name,len(types),cw,pp,sd,h))
json.dump(out,open('minpair_gen.json','w'),indent=1,default=str)
