"""Structural tests: abjad/vowel structure, verbose cipher, homophonic structure,
   matched-sample comparisons. Writes structure.json"""
import json, collections, math, itertools, random
import numpy as np
from common import *

def matched(ws, N):
    ws=ws[:N]
    t=collections.Counter(ws)
    lens=[len(w) for w in ws]
    sp=' '.join(ws)
    return dict(tokens=len(ws), types=len(t), ttr=len(t)/len(ws), hapax=sum(1 for v in t.values() if v==1)/len(t),
                mean_len=sum(lens)/len(lens), h2_spaced=h_conditional(sp,1), h1=h_entropy(collections.Counter(''.join(ws))))

def bigram_matrix(ws, symbols):
    idx={s:i for i,s in enumerate(symbols)}
    n=len(symbols); M=np.zeros((n,n))
    for w in ws:
        for a,b in zip(w,w[1:]):
            if a in idx and b in idx: M[idx[a],idx[b]]+=1
    return M

def alternation(M):
    """spectral 2-colouring of the bigram graph; returns cross-class mass fraction"""
    A=M+M.T
    d=A.sum(1); d[d==0]=1
    Dm=np.diag(1/np.sqrt(d))
    An=Dm@A@Dm
    w,V=np.linalg.eigh(An)
    v=V[:,-2]                     # second largest eigenvector (Fiedler)
    lab=(v>np.median(v)).astype(int)
    tot=A.sum()
    cross=sum(A[i,j] for i in range(len(lab)) for j in range(len(lab)) if lab[i]!=lab[j])
    sizes=[int((lab==0).sum()), int((lab==1).sum())]
    return cross/tot, sizes, lab

def vowel_share(ws):
    V=set('aeiouy')
    n=sum(len(w) for w in ws); v=sum(1 for w in ws for c in w if c in V)
    return v/n

def skeleton_ratio(ws, vowels):
    types=collections.Counter(ws)
    sk=collections.Counter(''.join(c for c in w if c not in vowels) for w in ws)
    return len(sk)/len(types), len(sk)

def main():
    out={}
    recs=parse_eva('IT2a-n.txt')
    body=[r for r in recs if text_type(r['code'])=='P']
    bw=[''.join(w) for r in body for w in r['words']]   # glyph strings joined for simplicity
    # rebuild with glyph tuples for correct bigrams
    bwtuples=[tuple(w) for r in body for w in r['words']]
    N=len(bwtuples); print("voynich tokens",N)

    lat=load_getbible('vbooks.json'); ger=load_getbible('luther1545.json'); ita=load_getbible('giovanni.json')
    heb=load_sefaria(['hv_%s.json'%b for b in ['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Isaiah','Psalms','Proverbs','Job','Jeremiah','Ezekiel']])
    ara=load_arabic('quran.txt')

    print("\n=== matched-sample (first %d tokens) ==="%N)
    for nm,ws in [('voynich',bw),('latin',lat),('german',ger),('italian',ita),('hebrew',heb),('arabic',ara)]:
        r=matched(ws,N); r['vowel_share']=vowel_share(ws[:N])
        out['matched_'+nm]=r
        print(nm, {k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items()})

    print("\n=== bigram-graph alternation (2-colouring) ===")
    Vglyph=sorted({g for w in bwtuples for g in w}, key=lambda g:-sum(1 for w in bwtuples for x in w if x==g))
    for nm,ws,syms in [('voynich',[list(w) for w in bwtuples],Vglyph),
                       ('latin',[list(w) for w in lat[:N]],sorted(set(''.join(lat)))),
                       ('italian',[list(w) for w in ita[:N]],sorted(set(''.join(ita)))),
                       ('german',[list(w) for w in ger[:N]],sorted(set(''.join(ger)))),
                       ('hebrew',[list(w) for w in heb[:N]],sorted(set(''.join(heb)))),
                       ('arabic',[list(w) for w in ara[:N]],sorted(set(''.join(ara))))]:
        M=bigram_matrix(ws,syms)
        cross,sizes,lab=alternation(M)
        cls={s:lab[i] for i,s in enumerate(syms)}
        out['alternation_'+nm]=dict(cross=cross,sizes=sizes,
            class0=[s for s in syms if cls[s]==0][:40],class1=[s for s in syms if cls[s]==1][:40])
        print(nm,"cross-class bigram mass %.3f"%cross,"classes",sizes)
        if nm=='voynich':
            for c in (0,1):
                print("   class%d:"%c, ''.join('|%s'%s for s in syms if cls[s]==c))
        else:
            print("   class0:",''.join(s for s in syms if cls[s]==0)," class1:",''.join(s for s in syms if cls[s]==1))

    print("\n=== abjad / skeleton test ===")
    HEV='אעהאוי'   # vowel letters (matres lectionis + he)
    ARV='اويع'
    for nm,ws,vow in [('hebrew',heb,HEV),('arabic',ara,ARV)]:
        r,s= skeleton_ratio(ws[:N],set(vow))
        print(nm,"skeleton/type ratio %.3f  (%d skeletons)"%(r,s)); out['skel_'+nm]=r
    # voynich: search over candidate vowel sets among frequent glyphs
    top=Vglyph[:8]
    best=None
    for k in (3,4,5):
        for vs in itertools.combinations(top,k):
            r,_=skeleton_ratio([''.join(w) for w in bwtuples],set(vs))
            if best is None or r<best[0]: best=(r,vs)
    print("voynich best skeleton/type ratio %.3f with vowel-set %s"%(best[0],best[1]))
    out['skel_voynich']=dict(ratio=best[0],vowelset=list(best[1]))
    print("voynich skeleton ratio (no vowels removed): %.3f"%(len(set(bwtuples))/len(set(bwtuples))))

    print("\n=== verbose-cipher test ===")
    L=sum(len(w) for w in bwtuples); print("voynich mean word length (glyphs) %.2f"% (L/N))
    print("latin mean word length %.2f  italian %.2f  german %.2f"%(np.mean([len(w) for w in lat[:N]]),
          np.mean([len(w) for w in ita[:N]]), np.mean([len(w) for w in ger[:N]])))
    print("=> a 2:1 verbose cipher on Latin would give %.1f glyphs/word"%(2*np.mean([len(w) for w in lat[:N]])))
    # bigram-pairing stream
    for nm,ws in [('voynich',[''.join(w) for w in bwtuples]),('latin',lat[:N]),('italian',ita[:N])]:
        pairs=[]
        for w in ws:
            for i in range(0,len(w)-1,2):
                pairs.append(w[i:i+2])
        c=collections.Counter(pairs); n=len(pairs)
        acc=0;k90=0
        for _,v in c.most_common():
            acc+=v/n; k90+=1
            if acc>=0.9: break
        print(nm,"bigrams: distinct %d  covering90%% %d  IC %.4f  h1 %.2f"%(len(c),k90,ic(pairs),h_entropy(c)))
        out['bigram_'+nm]=dict(distinct=len(c),n90=k90,ic=ic(pairs),h1=h_entropy(c))

    print("\n=== homophonic-structure test ===")
    for nm,ws,syms in [('voynich',[''.join(w) for w in bwtuples],Vglyph),('latin',lat[:N],sorted(set(''.join(lat[:N]))))]:
        c=collections.Counter(ch for w in ws for ch in w); n=sum(c.values())
        h1=h_entropy(c); mx=math.log2(len(c))
        print(nm,"h1 %.3f of max %.3f  = %.3f of uniform"%(h1,mx,h1/mx)); out['flat_'+nm]=h1/mx
    # simulated homophonic cipher: 3 homophones per Latin letter
    rng=random.Random(3)
    c=collections.Counter(ch for w in lat[:N] for ch in w)
    hom={}
    for ch,_ in c.most_common():
        for k in range(3): hom[(ch,k)]=1
    # build ciphertext with homophone choice proportional to letter frequency (flattens)
    tot=sum(c.values()); share={ch:c[ch]/tot for ch in c}
    weights={}
    for ch in c:
        for k in range(3): weights[(ch,k)]=1/3
    sym=[]; 
    for w in lat[:N]:
        for ch in w: sym.append((ch,rng.randrange(3)))
    cc=collections.Counter(sym); hh=h_entropy(cc)
    print("simulated 3-homophone cipher over Latin: h1 %.3f, symbols %d, h1/log2(n)=%.3f"%(hh,len(cc),hh/math.log2(len(cc))))
    out['flat_homophonic_sim']=dict(h1=hh,symbols=len(cc),ratio=hh/math.log2(len(cc)))

    print("\n=== slot grammar / codebook signature ===")
    def trie_stats(ws):
        types=set(ws)
        bypos=collections.defaultdict(collections.Counter)
        for t in types:
            for i,ch in enumerate(t):
                bypos[min(i,6)][ch]+=1
        branch=[len(v) for k,v in sorted(bypos.items())]
        return branch
    for nm,ws in [('voynich',[''.join(w) for w in bwtuples]),('latin',lat[:N]),('italian',ita[:N])]:
        b=trie_stats(ws)
        print(nm,"distinct glyphs by position 0..6:",b); out['branch_'+nm]=b
    # minimal-pair (homophone) signature: types differing in exactly one position
    def minpair(ws):
        types=list(set(ws))
        bylen=collections.defaultdict(list)
        for t in types: bylen[len(t)].append(t)
        cnt=0
        for L2,lst in bylen.items():
            s=set(lst)
            for t in lst:
                for i in range(L2):
                    for ch in 'abcdefghijklmnopqrstuvwxyz':
                        if ch==t[i]: continue
                        u=t[:i]+ch+t[i+1:]
                        if u in s: cnt+=1; break
                    else: continue
                    break
        return cnt/len(types)
    for nm,ws in [('voynich',[''.join(w) for w in bwtuples]),('latin',lat[:N]),('italian',ita[:N]),('german',ger[:N])]:
        print(nm,"fraction of types with a 1-substitution neighbour: %.3f"%minpair(ws))
        out['minpair_'+nm]=minpair(ws)

    json.dump(out,open('structure.json','w'),indent=1,default=str)

if __name__=='__main__':
    main()
