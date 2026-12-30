"""Slot-grammar generative model (learned prefix/stem/suffix inventories + copying with
mutation) and the discriminative test: can real folios be told from generated ones?

Protocol, per fold:
  1. fit the generator on the real folios OUTSIDE the fold (so it never sees the test folios)
  2. generate, for each held-out folio, a synthetic folio with the same line structure
     (same number of lines, same words per line)
  3. train an L2 logistic regression on (real + synthetic) folios from the training folds
  4. score the held-out fold's (real + synthetic) folios -> AUC

Controls:
  * identical pipeline on Latin (Vulgata) cut into chunks with the same word counts
  * univariate AUCs, so it is visible which features carry the separation
"""
import json, collections, math, random, re, zlib
import numpy as np
from scipy import stats
from common import *

# ---------------- data ----------------
def folio_map():
    recs=parse_eva('IT2a-n.txt')
    body=[r for r in recs if text_type(r['code'])=='P']
    F=collections.OrderedDict()
    for r in body:
        F.setdefault(r['folio'],[]).append([tuple(w) for w in r['words']])
    return F

def fnum(f):
    m=re.match(r'f(\d+)([rv])', f)
    return int(m.group(1)) if m else 0

def section(f):
    n=fnum(f)
    if n<=66: return 'herbal'
    if n<=73: return 'astro'
    if 75<=n<=84: return 'bio'
    if 87<=n<=102: return 'pharma'
    if n>=103: return 'recipes'
    return 'other'

def quire(f):
    return (fnum(f)-1)//8 + 1

def dseed(*parts):
    """deterministic seed: Python's hash() is salted per process, this is not"""
    return zlib.crc32(('|'.join(map(str,parts))).encode())

# ---------------- generator ----------------
class SlotGen:
    """word = prefix(1-2 glyphs) + stem(glyph Markov chain) + suffix(1-2 glyphs);
    with probability copy_p a word is instead copied from the running table, with
    probability mutate_p mutated in its stem only (self-citation)."""
    def __init__(self, mutate_p=0.15):
        self.mutate_p=mutate_p
        self.pre={1:collections.Counter(),2:collections.Counter()}
        self.suf={1:collections.Counter(),2:collections.Counter()}
        self.len_c=collections.Counter(); self.start=collections.Counter()
        self.trans=collections.defaultdict(collections.Counter)
        self.copy_p=0.0; self.alpha=[]
    def _nz(self,c):
        t=sum(c.values()) or 1
        return {k:v/t for k,v in c.items()}
    def fit(self, folios):
        toks=[]
        for fl in folios:
            for line in fl: toks.extend(line)
        seen=set(); copies=0
        for w in toks:
            if w in seen: copies+=1
            seen.add(w)
        self.copy_p=copies/max(1,len(toks))
        self.alpha=sorted({g for w in toks for g in w})
        for w in toks:
            L=len(w)
            if L<3: continue
            pl=1 if L<5 else 2; sl=1 if L<5 else 2
            if L-pl-sl<1: continue
            self.pre[pl][w[:pl]]+=1; self.suf[sl][w[-sl:]]+=1; self.len_c[L]+=1
            st=w[pl:L-sl]
            self.start[st[0]]+=1
            for a,b in zip(st,st[1:]): self.trans[a][b]+=1
        self.P_pre={k:self._nz(v) for k,v in self.pre.items()}
        self.P_suf={k:self._nz(v) for k,v in self.suf.items()}
        self.P_len=self._nz(self.len_c); self.P_start=self._nz(self.start)
        self.P_trans={k:self._nz(v) for k,v in self.trans.items()}
        return self
    def _s(self,P,rng):
        ks=list(P); return rng.choices(ks,weights=[P[k] for k in ks])[0]
    def mutate(self,w,rng):
        w=list(w)
        pl=1 if len(w)<5 else 2; sl=1 if len(w)<5 else 2
        lo,hi=pl,max(pl+1,len(w)-sl)
        if hi<=lo: return tuple(w)
        i=rng.randrange(lo,hi); op=rng.random()
        if op<0.6: w[i]=rng.choice(self.alpha)
        elif op<0.8:
            w.insert(i,rng.choice(self.alpha))
            j=rng.randrange(lo,min(len(w)-sl,len(w)-1)) if len(w)-sl>lo else lo
            if len(w)>3: w.pop(j)
        elif len(w)>3: w.pop(i)
        return tuple(w)
    def fresh(self,rng):
        for _ in range(10):
            L=self._s(self.P_len,rng)
            pl=1 if L<5 else 2; sl=1 if L<5 else 2
            slen=L-pl-sl
            if slen<1: continue
            w=list(self._s(self.P_pre[pl],rng))
            w.append(self._s(self.P_start,rng))
            for _ in range(slen-1):
                w.append(self._s(self.P_trans.get(w[-1],self.P_start),rng))
            w+=list(self._s(self.P_suf[sl],rng))
            return tuple(w)
        return ('d','a','i','i','n')
    def word(self,rng,table):
        if table and rng.random()<self.copy_p:
            ws=[x for x,_ in table]; wt=[c for _,c in table]
            base=rng.choices(ws,weights=wt)[0]
            return self.mutate(base,rng) if self.mutate_p>0 else base
        return self.fresh(rng)
    def folio(self,structure,rng):
        table=[]; idx={}; out=[]
        for nwords in structure:
            line=[]
            for _ in range(nwords):
                w=self.word(rng,table); line.append(w)
                if w in idx: table[idx[w]]=(w,table[idx[w]][1]+1)
                else: idx[w]=len(table); table.append((w,1))
            out.append(line)
        return out

# ---------------- features ----------------
def feat(words):
    n=len(words)
    if n<20: return None
    ws=[''.join(w) for w in words]
    t=collections.Counter(ws); lens=[len(w) for w in ws]; sp=' '.join(ws)
    pre=collections.Counter(w[:2] for w in ws); suf=collections.Counter(w[-2:] for w in ws)
    types=list(t); bylen=collections.defaultdict(list)
    for w in types: bylen[len(w)].append(w)
    mp=0; ntyp=0; ALL=set(''.join(types))
    for L,lst in bylen.items():
        s=set(lst); ntyp+=len(lst)
        for w in lst:
            hit=False
            for i in range(L):
                for ch in ALL:
                    if ch!=w[i] and w[:i]+ch+w[i+1:] in s: hit=True; break
                if hit: break
            if hit: mp+=1
    adj=sum(1 for w in ws for i in range(len(w)-1) if w[i]==w[i+1])/max(1,sum(len(w)-1 for w in ws))
    return dict(mean_len=float(np.mean(lens)), sd_len=float(np.std(lens)),
        short=sum(1 for l in lens if l<=3)/n, ttr=len(t)/n,
        hapax=sum(1 for v in t.values() if v==1)/len(t),
        h1=h_entropy(collections.Counter(''.join(ws))), h2=h_conditional(sp,1), h3=h_conditional(sp,2),
        ic=ic(list(''.join(ws))), pre5=sum(c for _,c in pre.most_common(5))/n,
        suf5=sum(c for _,c in suf.most_common(5))/n, minpair=mp/max(1,ntyp), adjrep=adj,
        top1=t.most_common(1)[0][1]/n,
        bigr=len(set(a+b for w in ws for a,b in zip(w,w[1:])))/n)

def matrix(rows):
    keys=sorted(rows[0].keys())
    return np.array([[r[k] for k in keys] for r in rows]), keys

def auc(y,s):
    y=np.asarray(y); s=np.asarray(s)
    pos=s[y==1]; neg=s[y==0]
    if len(pos)==0 or len(neg)==0: return float('nan')
    return stats.mannwhitneyu(pos,neg,alternative='two-sided').statistic/(len(pos)*len(neg))

def logreg_fit(X,y,l2=1.0,iters=600,lr=0.5):
    X=np.hstack([np.ones((len(X),1)),X]); w=np.zeros(X.shape[1])
    for _ in range(iters):
        p=1/(1+np.exp(-X@w))
        w-=lr*(X.T@(p-y)/len(y)+l2*np.r_[0,w[1:]]/len(y))
    return w

GENCLS=None
def run(named_folios,label,folds=5,group=None,seed=0,mut=0.15,verbose=True):
    keys=list(named_folios)
    if group is None: group=lambda k: quire(k) if k.startswith('f') else int(k[1:])//4
    g={k:group(k) for k in keys}
    gs=sorted(set(g.values())); assign={k:i%folds for i,k in enumerate(gs)}
    fold_of={k:assign[g[k]] for k in keys}
    Xte_all=[];y_all=[];s_all=[];per={}
    for f in range(folds):
        tr=[k for k in keys if fold_of[k]!=f]; te=[k for k in keys if fold_of[k]==f]
        if not tr or not te: continue
        gen=GENCLS(mutate_p=mut).fit([named_folios[k] for k in tr])
        Xtr=[];ytr=[];Xte=[];yte=[]
        for k in tr:
            st=[len(l) for l in named_folios[k]]
            for r in range(2):
                s=gen.folio(st,random.Random(dseed(k,r,f)))
                fv=feat([w for l in s for w in l])
                if fv: Xtr.append(fv); ytr.append(1)
            fv=feat([w for l in named_folios[k] for w in l])
            if fv: Xtr.append(fv); ytr.append(0)
        for k in te:
            st=[len(l) for l in named_folios[k]]
            for r in range(2):
                s=gen.folio(st,random.Random(dseed(k,r,f)))
                fv=feat([w for l in s for w in l])
                if fv: Xte.append(fv); yte.append(1)
            fv=feat([w for l in named_folios[k] for w in l])
            if fv: Xte.append(fv); yte.append(0)
        Xtr,k1=matrix(Xtr); Xte,_=matrix(Xte)
        mu=Xtr.mean(0); sd=Xtr.std(0)+1e-9
        w=logreg_fit((Xtr-mu)/sd,np.array(ytr))
        s=1/(1+np.exp(-np.hstack([np.ones((len(Xte),1)),(Xte-mu)/sd])@w))
        per[f]=auc(yte,s); Xte_all.append(Xte); y_all.append(np.array(yte)); s_all.append(s)
    if not Xte_all: return dict(label=label,pooled=float('nan'))
    X=np.vstack(Xte_all); y=np.concatenate(y_all); s=np.concatenate(s_all)
    uni={k:auc(y,X[:,i]) for i,k in enumerate(k1)}
    means={k:(float(X[y==0,i].mean()),float(X[y==1,i].mean())) for i,k in enumerate(k1)}
    pooled=auc(y,s)
    if verbose:
        print("%-28s per-fold %s  pooled AUC %.3f"%(label,[round(v,3) for v in per.values()],pooled))
        print("    top univariate AUC:", {k:round(v,2) for k,v in sorted(uni.items(),key=lambda x:-abs(x[1]-0.5))[:6]})
    if verbose and label in ('voynich_all','LATIN_control'):
        print("    feature means (real, synth):", {k:(round(a,3),round(b,3)) for k,(a,b) in means.items()})
    return dict(label=label,per_fold={str(k):v for k,v in per.items()},pooled=pooled,univariate=uni,means=means)

def latin_chunks(F):
    lat=load_getbible('vbooks.json')
    out=collections.OrderedDict(); i=0
    for k in F:
        st=[len(l) for l in F[k]]
        if i+sum(st)>len(lat): break
        ch=[]
        for n in st:
            ch.append([tuple(w) for w in lat[i:i+n]]); i+=n
        out['c%03d'%len(out)]=ch
    return out

GENCLS=SlotGen
if __name__=='__main__':
    F=folio_map()
    print("folios %d  sections %s"%(len(F),dict(collections.Counter(section(f) for f in F))))
    res={}
    res['all']=run(F,'voynich_all')
    for sname in ['herbal','astro','bio','pharma','recipes']:
        sub={k:v for k,v in F.items() if section(k)==sname}
        if len(sub)>=8: res[sname]=run(sub,'voynich_'+sname)
    qs=collections.defaultdict(dict)
    for k,v in F.items(): qs[quire(k)][k]=v
    qres={}
    for q in sorted(qs):
        if len(qs[q])>=5:
            qres[q]=run(qs[q],'quire_%02d'%q,folds=3,group=lambda k: sum(map(ord,k))%3)
    # control: Latin cut to the same folio sizes
    L=latin_chunks(F)
    res['latin_control']=run(L,'LATIN_control')
    json.dump(dict(section=res,quire=qres),open('gen_results.json','w'),indent=1,default=str)
