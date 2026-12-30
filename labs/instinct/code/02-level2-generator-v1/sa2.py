"""Simulated-annealing monoalphabetic substitution attack, with a control run."""
import sys, json, math, random, collections, time
import numpy as np
from common import *

LETTERS='abcdefghijklmnopqrstuvwxyz'
def norm_corpus(words, limit_chars=3_000_000, ALPHA=None):
    keep=set(ALPHA if ALPHA else LETTERS)
    s=[]
    n=0
    for w in words:
        w=''.join(c for c in w.lower() if c in keep)
        if not w: continue
        s.append(w); n+=len(w)+1
        if n>limit_chars: break
    return s

def build_lm(words, order=4, alpha=0.0, ALPHA=None):
    """Stupid-backoff smoothed char n-gram model (Brants et al.), log10."""
    if ALPHA is None:
        ALPHA=LETTERS
    V=len(ALPHA)+1
    m={c:i for i,c in enumerate(ALPHA)}
    a=np.array([m.get(c,V-1) for w in words for c in list(w)+[' ']],dtype=np.int32)
    a=a[:-1]
    c1=np.bincount(a,minlength=V).astype(np.float64)+1e-9
    p1=c1/c1.sum()
    log1=np.log10(p1)
    i2=a[:-1]*V+a[1:]; c2=np.bincount(i2,minlength=V*V).astype(np.float64)
    c1x=np.repeat(c1,V)
    log2=np.where(c2>0, np.log10(np.maximum(c2,1)/c1x), np.log10(0.4)+np.repeat(log1,V))
    i3=(a[:-2]*V+a[1:-1])*V+a[2:]; c3=np.bincount(i3,minlength=V**3).astype(np.float64)
    c2x=np.repeat(c2,V)
    log3=np.where(c3>0, np.log10(np.maximum(c3,1)/np.maximum(c2x,1e-9)), np.log10(0.4)+np.repeat(log2,V))
    if order==4:
        i4=((a[:-3]*V+a[1:-2])*V+a[2:-1])*V+a[3:]
        c4=np.bincount(i4,minlength=V**4).astype(np.float64)
        c3x=np.repeat(c3,V)
        logp=np.where(c4>0, np.log10(np.maximum(c4,1)/np.maximum(c3x,1e-9)), np.log10(0.4)+np.repeat(log3,V))
    else:
        logp=np.repeat(log3,V)
    return logp.astype(np.float32), V

def encode_text(words, alphabet):
    """words: list of glyph lists -> int array with alphabet index, space = len(alphabet)"""
    m={g:i for i,g in enumerate(alphabet)}
    out=[]
    for w in words:
        for g in w:
            out.append(m.get(g,0))
        out.append(len(alphabet))
    return np.array(out[:-1],dtype=np.int32)

def score_of(dec, logp, V, order=4):
    if order==4:
        idx=(((dec[:-3]*V+dec[1:-2])*V+dec[2:-1])*V+dec[3:])
    else:
        idx=((dec[:-2]*V+dec[1:-1])*V+dec[2:])
    return float(logp[idx].sum())

def anneal(cipher, logp, V, iters=60000, restarts=6, order=4, seed=1, space_idx=None):
    C=int(cipher.max())+1
    best=None
    rng=random.Random(seed)
    n=len(cipher)
    plain_syms=[i for i in range(V-1)]  # letters only; space is V-1
    for r in range(restarts):
        # random injective map cipher-symbol -> plaintext letter, space fixed
        syms=list(range(C))
        targets=plain_syms[:]
        rng.shuffle(targets)
        mp={}
        for i,s in enumerate(syms):
            if s==space_idx: mp[s]=V-1
            else:
                mp[s]=targets.pop() if targets else V-1
        cur=np.array([mp[s] for s in cipher],dtype=np.int32)
        cur_s=score_of(cur,logp,V,order)
        T0=0.25; T1=0.002
        nonfix=[s for s in syms if s!=space_idx]
        for it in range(iters):
            T=T0*(T1/T0)**(it/iters)
            a,b=rng.sample(nonfix,2)
            mp[a],mp[b]=mp[b],mp[a]
            cand=np.where(cipher==a,mp[a],np.where(cipher==b,mp[b],cur))
            cs=score_of(cand,logp,V,order)
            d=(cs-cur_s)/n
            if d>=0 or rng.random()<math.exp(d/max(T,1e-9)):
                cur=cand; cur_s=cs
            else:
                mp[a],mp[b]=mp[b],mp[a]
        if best is None or cur_s>best[0]:
            best=(cur_s,dict(mp))
    return best

def decode_words(words, mp, alphabet, OUT=None):
    OUT = OUT if OUT is not None else LETTERS
    m={g:i for i,g in enumerate(alphabet)}
    out=[]
    for w in words:
        s=''
        for g in w:
            v=mp.get(m.get(g,0),0)
            s += OUT[v] if v<len(OUT) else ' '
        out.append(s)
    return out

def pct_in_vocab(decoded, vocab, minlen=1):
    d=[w for w in decoded if len(w)>=minlen]
    n=len(d)
    hit=sum(1 for w in d if w in vocab)
    return hit/n if n else 0

def run(lang, corpus_words, voy_words, alphabet, sample_words=2500, iters=45000, restarts=5, order=4, control=True, ALPHA=None):
    print("="*70); print("LANG", lang, "order", order)
    lmw=norm_corpus(corpus_words, ALPHA=ALPHA) if ALPHA is None else corpus_words
    logp,V=build_lm(lmw,order=order,ALPHA=ALPHA)
    vocab=set(lmw)
    print("LM vocab %d, corpus words %d"%(len(vocab),len(lmw)))
    # baseline: real text of comparable length
    N=sum(len(w)+1 for w in voy_words[:sample_words])
    real=' '.join(lmw[:sample_words*2])[:N]
    _A=ALPHA if ALPHA else LETTERS
    _m={c:i for i,c in enumerate(_A)}
    ra=np.array([_m.get(c,len(_A)) for c in real],dtype=np.int32)
    real_score=score_of(ra.astype(np.int32),logp,V,order)/len(ra)
    print("real-text score/char: %.4f"%real_score)
    cipher=encode_text(voy_words[:sample_words],alphabet)
    t0=time.time()
    bs,mp=anneal(cipher,logp,V,iters=iters,restarts=restarts,order=order,space_idx=len(alphabet))
    print("voynich best score/char: %.4f  (%.1fs)"%(bs/len(cipher),time.time()-t0))
    dec=decode_words(voy_words[:sample_words],mp,alphabet,ALPHA)
    print("voynich %% words in %s vocab: %.2f%%  (len>=3: %.2f%%)"%(lang,100*pct_in_vocab(dec,vocab),100*pct_in_vocab(dec,vocab,3)))
    print("sample:", ' '.join(dec[:60]))
    res=dict(lang=lang,order=order,real_score_per_char=real_score,voy_score_per_char=bs/len(cipher),
             pct_in_vocab=100*pct_in_vocab(dec,vocab),pct_in_vocab_len3=100*pct_in_vocab(dec,vocab,3),sample=' '.join(dec[:80]),
             mapping={(alphabet[k] if k<len(alphabet) else '_'):((list(ALPHA) if ALPHA else list(LETTERS))+[' '])[v] if v<len((list(ALPHA) if ALPHA else list(LETTERS))+[' ']) else ' ' for k,v in mp.items()})
    if control:
        _A=list(ALPHA) if ALPHA else list(LETTERS)
        seg=lmw[:sample_words]
        syms=sorted(set(c for w in seg for c in w))
        rng=random.Random(7); tgt=_A[:]; rng.shuffle(tgt)
        enc={s2:tgt[i] for i,s2 in enumerate(syms)}
        enc_words=[[enc[c] for c in w] for w in seg]
        ealpha=sorted(set(c for w in enc_words for c in w))
        ecipher=encode_text(enc_words,ealpha)
        es,emp=anneal(ecipher,logp,V,iters=iters,restarts=restarts,order=order,space_idx=len(ealpha))
        edec=decode_words(enc_words,emp,ealpha,_A)
        acc=sum(1 for a,b in zip(edec,seg) if a==b)/len(seg)
        print("CONTROL: score/char %.4f  exact-word recovery %.1f%%  len>=3 in vocab %.1f%% (true %.1f%%)"%(
            es/len(ecipher),100*acc,100*pct_in_vocab(edec,vocab,3),100*pct_in_vocab(seg,vocab,3)))
        print("CONTROL sample:",' '.join(edec[:25]))
        res['control']=dict(score_per_char=es/len(ecipher),word_recovery=100*acc,sample=' '.join(edec[:25]))
    json.dump(res,open('sa_%s.json'%lang,'w'),indent=1)
    return res

if __name__=='__main__':
    recs=parse_eva('IT2a-n.txt')
    body=[r for r in recs if text_type(r['code'])=='P']
    bw=[w for r in body for w in r['words']]
    alpha=sorted({g for w in bw for g in w}, key=lambda g:-sum(1 for w in bw for x in w if x==g))
    alpha=alpha[:26]
    print("voynich alphabet (top26 by freq):",alpha)
    langs={'latin':load_getbible('vbooks.json'),
           'italian':load_getbible('giovanni.json'),
           'german':load_getbible('luther1545.json')}
    which=sys.argv[1:] or ['latin','italian','german']
    for L in which:
        run(L,langs[L],bw,alpha)
