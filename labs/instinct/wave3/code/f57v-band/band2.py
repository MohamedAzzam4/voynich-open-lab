"""f57v band, part 2: bigger nulls, leave-one-out, other target alphabets,
and the other key-like sequences (f49v, f66r, f69r, f75v, f76r)."""
import re, json, random, collections
import numpy as np
import sa2
from common import *

lines=open('IT2a-n.txt',encoding='utf-8').read().split('\n')
body=[l for l in lines if l.startswith('<f57v.3')][0].split('>',1)[1]
toks=[t.strip() for t in re.split(r'<->', body) if t.strip()]
periods=[toks[i:i+17] for i in range(0,68,17)]
BAND=periods[0]
BANDSET=set(g for p in periods for g in p if g!='?')
recs=parse_eva('IT2a-n.txt')
ring=[w for r in recs if r['folio']=='f57v' and text_type(r['code'])=='C' for w in r['words']]
def seq_of(words):
    out=[]
    for w in words: out.extend(list(w)); out.append(' ')
    return out[:-1]
RING=seq_of(ring)

lat=load_getbible('vbooks.json'); lmw=sa2.norm_corpus(lat)
logp,V=sa2.build_lm(lmw,order=4)
def score(seq,keymap):
    dec=[26 if g==' ' else keymap.get(g,-1) for g in seq]
    tot=0.0;n=0
    for i in range(3,len(dec)):
        q=dec[i-3:i+1]
        if min(q)<0: continue
        idx=((q[0]*V+q[1])*V+q[2])*V+q[3]; tot+=logp[idx]; n+=1
    return (tot/n if n else float('nan')),n
def key_from(seq): return {g:i for i,g in enumerate(seq)}

sb,nb=score(RING,key_from(BAND))
print("band key score %.4f over %d quadgrams"%(sb,nb))

# ---- null B with many draws, and leave-one-out ----
rng=random.Random(11)
draws=[]
S=list(BAND)
for _ in range(5000):
    gs=list(S); rng.shuffle(gs)
    s,n=score(RING,key_from(gs))
    if n==nb: draws.append(s)
draws=np.array(draws)
print("null B (%d draws with identical coverage n=%d): mean %.4f sd %.4f"%(len(draws),nb,draws.mean(),draws.std()))
print("  band key percentile %.2f  (p = %.4f)"%(100*(draws<sb).mean(),(draws>=sb).mean()))

print("\nleave-one-out (drop one band glyph and its letter, rescore):")
for i,g in enumerate(BAND):
    if g=='?': continue
    k=key_from([x for j,x in enumerate(BAND) if j!=i])
    s,n=score(RING,k)
    if n>0:
        # same-draw null for this reduced key
        dd=[]
        for _ in range(300):
            gs=[x for j,x in enumerate(BAND) if j!=i]; rng.shuffle(gs)
            ss,nn=score(RING,key_from(gs))
            if nn==n: dd.append(ss)
        dd=np.array(dd)
        print("  drop %-2s -> score %.3f (n=%3d)  percentile %.1f"%(g,s,n,100*(dd<s).mean()))

# ---- other target alphabets ----
HE='אבגדהוזחטיכלמנסעפצקרשת'
AR='ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
GR='αβγδεζηθικλμνξοπρστυφχψω'
for nm,alpha,corpus in [('hebrew',HE,load_sefaria(['hv_Genesis.json','hv_Exodus.json','hv_Leviticus.json','hv_Numbers.json','hv_Deuteronomy.json'])),
                        ('arabic',AR,load_arabic('quran.txt')),
                        ('greek',GR,None)]:
    if corpus is None: continue
    m={c:i for i,c in enumerate(alpha)}
    a=np.array([m.get(c,len(alpha)) for w in corpus for c in list(w)+[' ']],dtype=np.int32)[:-1]
    V2=len(alpha)+1
    c1=np.bincount(a,minlength=V2)+1e-9; p1=c1/c1.sum(); log1=np.log10(p1)
    i2=a[:-1]*V2+a[1:]; c2=np.bincount(i2,minlength=V2*V2).astype(float); c1x=np.repeat(c1,V2)
    log2=np.where(c2>0,np.log10(np.maximum(c2,1)/c1x),np.log10(0.4)+np.repeat(log1,V2))
    i3=(a[:-2]*V2+a[1:-1])*V2+a[2:]; c3=np.bincount(i3,minlength=V2**3).astype(float); c2x=np.repeat(c2,V2)
    log3=np.where(c3>0,np.log10(np.maximum(c3,1)/np.maximum(c2x,1e-9)),np.log10(0.4)+np.repeat(log2,V2))
    i4=((a[:-3]*V2+a[1:-2])*V2+a[2:-1])*V2+a[3:]; c4=np.bincount(i4,minlength=V2**4).astype(float); c3x=np.repeat(c3,V2)
    lp=np.where(c4>0,np.log10(np.maximum(c4,1)/np.maximum(c3x,1e-9)),np.log10(0.4)+np.repeat(log3,V2))
    def sc(seq,km):
        dec=[len(alpha) if g==' ' else km.get(g,-1) for g in seq]
        t=0.0;n=0
        for i in range(3,len(dec)):
            q=dec[i-3:i+1]
            if min(q)<0: continue
            t+=lp[((q[0]*V2+q[1])*V2+q[2])*V2+q[3]]; n+=1
        return (t/n if n else float('nan')),n
    s,n=sc(RING,key_from(BAND))
    dd=[]
    for _ in range(1500):
        gs=list(BAND); rng.shuffle(gs)
        ss,nn=sc(RING,key_from(gs))
        if nn==n: dd.append(ss)
    dd=np.array(dd)
    print("target %-7s: band %.3f (n=%d)  nullB mean %.3f  percentile %.1f"%(nm,s,n,dd.mean(),100*(dd<s).mean()))

# ---- other key-like sequences ----
print("\nother key-like sequences (label lines) on f49v, f66r, f69r, f75v, f76r:")
for f in ['f49v','f66r','f69r','f75v','f76r']:
    lw=[''.join(w) for r in recs if r['folio']==f and text_type(r['code'])=='L' for w in r['words']]
    if not lw: continue
    inter=[g for g in BANDSET if any(g in w for w in lw)]
    print("  %-5s %2d label tokens: %s"%(f,len(lw),' '.join(lw)[:90]))
    print("        band glyphs present: %d/%d  %s"%(len(inter),len(BANDSET),' '.join(sorted(inter))))
