"""f57v 4x17 band: does it work as a key?

Tests
 1. inventory / coverage: can the band's signs even spell the text it sits in?
 2. key test: band position i -> i-th plaintext letter; decode the f57v ring text and
    adjacent pages; score with a quadgram LM; compare with null keys
      null A: random 17-glyph sets from the corpus inventory, same procedure
      null B: the band's own glyph set, order shuffled
 3. order information: are band-adjacent glyph pairs more frequent in the corpus than
    random pairs drawn from the same set?  (a table would say yes, an alphabet no)
"""
import re, json, random, collections, math
import numpy as np
import sa2
from common import *

LETTERS_='abcdefghijklmnopqrstuvwxyz'

# ---------- band ----------
lines=open('IT2a-n.txt',encoding='utf-8').read().split('\n')
bandline=[l for l in lines if l.startswith('<f57v.3')][0]
body=bandline.split('>',1)[1]
toks=[t.strip() for t in re.split(r'<->', body) if t.strip()]
periods=[toks[i:i+17] for i in range(0,68,17)]
print("band tokens %d, periods %d, tail %s"%(len(toks),len(periods),toks[68:]))
for i,p in enumerate(periods): print("  P%d: %s"%(i+1,' '.join(p)))
BAND=periods[0]
# consensus position content across the four periods
print("\nposition-by-position across the 4 periods (variant readings):")
for i in range(17):
    col=[p[i] for p in periods]
    print("  %2d: %s%s"%(i+1,' '.join(col),'   <-- varies' if len(set(col))>1 else ''))

# ---------- corpus ----------
recs=parse_eva('IT2a-n.txt')
bodyrecs=[r for r in recs if text_type(r['code'])=='P']
allw=[w for r in bodyrecs for w in r['words']]
freq=collections.Counter(g for w in allw for g in w)
tot=sum(freq.values())
rank={g:i+1 for i,(g,_) in enumerate(freq.most_common())}
print("\ncorpus glyphs %d, tokens %d"%(len(freq),tot))
BANDSET=set(g for p in periods for g in p if g!='?')
print("\nband standard glyphs (%d): %s"%(len(BANDSET),' '.join(sorted(BANDSET,key=lambda g:-freq.get(g,0)))))
print("frequency of each band glyph in the body corpus:")
for g in sorted(BANDSET,key=lambda g:freq.get(g,0),reverse=True):
    print("   %-4s %7d  %.3f%%  rank %s"%(g,freq.get(g,0),100*freq.get(g,0)/tot,rank.get(g,'-')))
missing=[g for g in freq if g not in BANDSET]
missing.sort(key=lambda g:-freq[g])
print("\nglyphs NOT in the band, by frequency:")
for g in missing[:12]:
    print("   %-4s %7d  %.3f%%  rank %d"%(g,freq[g],100*freq[g]/tot,rank[g]))
missing_mass=sum(freq[g] for g in missing)/tot
print("share of corpus glyph tokens NOT in the band: %.1f%%"%(100*missing_mass))

# coverage of tokens
def covered(w,S): return all(g in S for g in w)
cov_body=sum(1 for w in allw if covered(w,BANDSET))/len(allw)
print("corpus tokens spellable with band glyphs only: %.2f%%"%(100*cov_body))

# ring text of f57v + adjacent pages
def folio_words(fol, types=('P','C','R')):
    return [w for r in recs if r['folio']==fol and text_type(r['code']) in types for w in r['words']]
ring=[w for r in recs if r['folio']=='f57v' and text_type(r['code']) in ('C',) for w in r['words']]
adj=[w for f in ('f56v','f57r','f58r') for w in folio_words(f)]
print("\nring text (Cc lines of f57v): %d tokens; adjacent pages %d tokens"%(len(ring),len(adj)))
cov_ring=sum(1 for w in ring if covered(w,BANDSET))/len(ring)
cov_adj=sum(1 for w in adj if covered(w,BANDSET))/len(adj)
print("ring tokens spellable with band glyphs only: %.2f%%"%(100*cov_ring))
print("adjacent-page tokens spellable with band glyphs only: %.2f%%"%(100*cov_adj))

# ---------- LM ----------
lat=load_getbible('vbooks.json')
lmw=sa2.norm_corpus(lat)
logp,V=sa2.build_lm(lmw,order=4)
print("\nLM built: %d words, V=%d"%(len(lmw),V))

def seq_of(words):
    out=[]
    for w in words:
        out.extend(list(w)); out.append(' ')
    return out[:-1]

def score(seq, keymap):
    dec=[26 if g==' ' else keymap.get(g,-1) for g in seq]
    tot=0.0; n=0
    for i in range(3,len(dec)):
        q=dec[i-3:i+1]
        if min(q)<0: continue
        idx=((q[0]*V+q[1])*V+q[2])*V+q[3]
        tot+=logp[idx]; n+=1
    return (tot/n if n else float('nan')), n

def key_from(seq, alpha=LETTERS_):
    return {g:i for i,g in enumerate(seq) if i<len(alpha)}

RINGSEQ=seq_of(ring); ADJSEQ=seq_of(adj)
bandseq=[g for g in BAND]
kb=key_from(bandseq)
sb,nb=score(RINGSEQ,kb); sab,nab=score(ADJSEQ,kb)
print("\nBAND KEY on ring text: mean log10/quadgram %.3f over %d quadgrams"%(sb,nb))
print("BAND KEY on adjacent pages: %.3f over %d quadgrams"%(sab,nab))
# reference: real Latin text of similar length, fully decoded
latseq=seq_of([''.join(w) for w in lmw[:400]])
_alpha={c:LETTERS_[i] for i,c in enumerate(LETTERS_)}
sref,nref=score(latseq,{c:i for i,c in enumerate(LETTERS_)})
print("reference real Latin: %.3f over %d quadgrams"%(sref,nref))

# ---------- nulls ----------
INV=sorted(freq)
rng=random.Random(20261230)
def null_run(n_draws, mode, seq, target_n=None):
    vals=[]
    for _ in range(n_draws):
        if mode=='set':
            gs=rng.sample(INV,17)
        else:
            gs=list(BANDSET); rng.shuffle(gs)
        s,n=score(seq,key_from(gs))
        if n>0 and (target_n is None or abs(n-target_n)<=0.15*target_n): vals.append(s)
    return np.array(vals)

nullA=null_run(400,'set',RINGSEQ,nb)
nullB=null_run(400,'shuffle',RINGSEQ,nb)
print("\nnull A (random 17-glyph sets, %d accepted): mean %.3f  sd %.3f  p95 %.3f"%(
    len(nullA),nullA.mean(),nullA.std(),np.percentile(nullA,95)))
print("null B (band set, order shuffled, %d): mean %.3f  sd %.3f  p95 %.3f"%(
    len(nullB),nullB.mean(),nullB.std(),np.percentile(nullB,95)))
print("band key %.3f -> percentile vs null A %.1f%%, vs null B %.1f%%"%(
    sb,100*(nullA<sb).mean(),100*(nullB<sb).mean()))

# ---------- order information ----------
pairs=[(bandseq[i],bandseq[i+1]) for i in range(16)]
bi=collections.Counter()
for w in allw:
    for a,b in zip(w,w[1:]): bi[(a,b)]+=1
tot_bi=sum(bi.values())
def pairfreq(p): return bi[p]/tot_bi
obs=[pairfreq(p) for p in pairs]
rng2=random.Random(7)
null=[]
S=sorted(BANDSET)
for _ in range(2000):
    a,b=rng2.sample(S,2)
    null.append(pairfreq((a,b)))
print("\nband-adjacent pairs: mean corpus bigram freq %.5f (median %.5f)"%(np.mean(obs),np.median(obs)))
print("random pairs among band glyphs: mean %.5f, p95 %.5f"%(np.mean(null),np.percentile(null,95)))
print("fraction of band-adjacent pairs above the random median: %.2f"%(np.mean(np.array(obs)>np.median(null))))
for p,f in zip(pairs,obs): print("   %-2s%-2s %.5f"%(p[0],p[1],f))
json.dump(dict(band=[str(g) for g in bandseq],periods=[[str(x) for x in p] for p in periods],
               cov_body=cov_body,cov_ring=cov_ring,cov_adj=cov_adj,
               band_score=float(sb),band_n=int(nb),adj_score=float(sab),nullA_mean=float(nullA.mean()),nullA_sd=float(nullA.std()),
               nullB_mean=float(nullB.mean()),nullB_sd=float(nullB.std()),
               pct_vs_A=float(100*(nullA<sb).mean()),pct_vs_B=float(100*(nullB<sb).mean()),
               pair_obs=[float(x) for x in obs],pair_null_mean=float(np.mean(null))),
          open('band.json','w'),indent=1)
