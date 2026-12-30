"""f1r Marci margin key: what is actually available, and what can be tested."""
import collections, random, itertools
import numpy as np
from scipy import stats
from common import *
import sa2

print("=== what the sources give ===")
print("Reeds (15 Jul 94), via Stolfi Notes/040/html/f1r.htm and the L16 export f1r.L:")
print("  left Roman column a..z, middle Voynich column, right Roman column offset one row.")
print("  legible middle-column entries: a->d, c->r, y->g   (everything else blank/illegible)")
print("  'one of the gallows somewhere near q,r,s' - unspecified")
print("2026 MSI re-read (thevoynich.org finding-117): 7 of 24 rows at medium confidence")
print("  (b=8/d, c=c/e, f=o, l=9/y, m=4/q, t=4o/qo, y=gallows); notation ambiguous, rest unread.")
print("=> NO machine-readable 24-row mapping exists. The key cannot be run as specified;")
print("   what can be run is the legible anchor set and its consequences.")

recs=parse_eva('IT2a-n.txt')
body=[r for r in recs if text_type(r['code'])=='P']
allw=[w for r in body for w in r['words']]
freq=collections.Counter(g for w in allw for g in w); tot=sum(freq.values())

ANCH={'d':'a','r':'c','g':'y'}      # Voynich glyph -> Latin letter, Reeds reading
print("\n=== anchor plausibility (Voynich glyph frequency vs Latin letter frequency) ===")
lat=load_getbible('vbooks.json'); lmw=sa2.norm_corpus(lat)
lf=collections.Counter(c for w in lmw for c in w); lt=sum(lf.values())
for g,l in ANCH.items():
    print("  %-2s -> %-2s : voynich %.3f%%   latin %.3f%%"%(g,l,100*freq.get(g,0)/tot,100*lf[l]/lt))
vk=[freq.get(g,0)/tot for g in ANCH]; lv=[lf[l]/lt for l in ANCH]
print("  Spearman on the 3 anchors: rho=%.2f (with n=3, p=0.33 is the best possible)"%stats.spearmanr(vk,lv).statistic)

# partial decode with the anchors, scored against nulls
logp,V=sa2.build_lm(lmw,order=4)
def seq_of(words):
    o=[]
    for w in words: o.extend(list(w)); o.append(' ')
    return o[:-1]
S=seq_of([''.join(w) for w in allw[:20000]])
def sc(seq,km):
    dec=[26 if g==' ' else km.get(g,-1) for g in seq]
    t=0.0;n=0
    for i in range(3,len(dec)):
        q=dec[i-3:i+1]
        if min(q)<0: continue
        t+=logp[((q[0]*V+q[1])*V+q[2])*V+q[3]]; n+=1
    return (t/n if n else float('nan')),n
key={g:'abcdefghijklmnopqrstuvwxyz'.index(l) for g,l in ANCH.items()}
s0,n0=sc(S,key)
print("\npartial decode with the 3 anchors: %.4f over %d quadgrams (%.2f%% of positions)"%(s0,n0,100*n0/len(S)))
INV=sorted(freq); rng=random.Random(4); null=[]
for _ in range(3000):
    gs=rng.sample(INV,3)
    s,n=sc(S,{g:i for g,i in zip(gs,[0,2,24])})
    if n==n0: null.append(s)
null=np.array(null)
print("null (3 random glyphs -> a,c,y, %d draws): mean %.4f sd %.4f  anchor percentile %.1f"%(
    len(null),null.mean(),null.std(),100*(null<s0).mean()))
print("reference real Latin: -0.640")

# ================= test 2: are the key-like sequences the same order? =================
print("\n=== are the key-like sequences copies of one alphabet order? ===")
def ordered_seq(fol, codes=('L',)):
    ws=[]
    for r in recs:
        if r['folio']==fol and text_type(r['code']) in codes:
            for w in r['words']:
                if len(w)==1: ws.append(w[0])
    return ws
lists={}
lists['f57v_band']=[g for g in [t.strip() for t in __import__('re').split(r'<->', [l for l in open('IT2a-n.txt').read().split('\n') if l.startswith('<f57v.3')][0].split('>',1)[1]) if t.strip()][:17]]
for f in ['f49v','f66r','f69r','f75v','f76r']:
    lists[f]=ordered_seq(f)
    print("  %-5s single-glyph sequence: %s"%(f,' '.join(lists[f])[:80]))
names=list(lists)
for a,b in itertools.combinations(names,2):
    A=[g for g in lists[a]]; B=[g for g in lists[b]]
    shared=[g for g in set(A) if g in B]
    if len(shared)<3: 
        print("  %-6s vs %-6s : %d shared glyphs, not testable"%(a,b,len(shared))); continue
    ra={g:A.index(g) for g in shared}; rb={g:B.index(g) for g in shared}
    rho,p=stats.spearmanr([ra[g] for g in shared],[rb[g] for g in shared])
    print("  %-6s vs %-6s : %2d shared, Spearman rho %+.2f (p %.2f)"%(a,b,len(shared),rho,p))
