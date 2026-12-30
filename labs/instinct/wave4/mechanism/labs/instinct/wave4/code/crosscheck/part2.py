"""Independent recomputation of the gemini-neon Round 11-12 claims."""
import os, json, math, random, itertools, re
from collections import Counter, defaultdict
from ivtff2 import parse2
import numpy as np

HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,'..','..','..','..','..'))
ZL=os.path.join(ROOT,'data','ZL3b-n.txt')
IT=os.path.join(ROOT,'data','IT2a-n.txt')

def pages_tags(path):
    pages={}
    for line in open(path,encoding='utf-8',errors='replace'):
        if not line.startswith('<'): continue
        m=re.match(r'^<([^>,]*)>',line)
        if not m: continue
        pg=m.group(1)
        if '.' in pg: continue
        pages[pg]=dict(re.findall(r'\$([A-Z])=([^ >]*)',line))
    return pages

# ---------- A. f49v margin column ----------
def margin_column(path,page='f49v'):
    col=[]
    for line in open(path,encoding='utf-8',errors='replace'):
        if not line.startswith('<'+page+'.'): continue
        m=re.match(r'^<[^>]*>',line)
        if not m: continue
        head=line[:m.end()]
        lm=re.search(r'[,]([@+=*&])([A-Za-z])',head)
        if not lm or lm.group(2)!='L': continue
        body=line[m.end():].strip()
        body=re.sub(r'<[^>]*>','',body).strip()
        if body: col.append(body)
    return col

def period_test(col, reps=10000, seed=1):
    n=len(col)
    def lagmatch(s,lag=7):
        k=sum(1 for i in range(len(s)-lag) if s[i]==s[i+lag])
        return k/(len(s)-lag)
    obs=lagmatch(col)
    rng=random.Random(seed); sh=list(col); vals=[]
    for _ in range(reps):
        rng.shuffle(sh); vals.append(lagmatch(sh))
    vals=np.array(vals)
    return dict(n=n, col=col, lag7=obs, null_mean=float(vals.mean()),
                p=float((vals>=obs).sum()+1)/(reps+1), max_null=float(vals.max()))

# ---------- B. conjugate bifolio symmetry ----------
def folio(pg):
    m=re.match(r'f(\d+)',pg)
    return 'f'+m.group(1) if m else pg

def fkey(f):
    m=re.match(r'f(\d+)',f)
    return int(m.group(1)) if m else 10**6

def leaf_vectors(recs, strip_core=False):
    vec=defaultdict(Counter)
    for r in recs:
        v=vec[folio(r['page'])]
        for w in r['words']:
            x=w if not strip_core else ''.join(c for c in w if c not in 'qeyi')
            if x: v[x]+=1
    return vec

def cos(a,b):
    ks=set(a)|set(b)
    num=sum(a[k]*b[k] for k in ks)
    da=math.sqrt(sum(v*v for v in a.values())); db=math.sqrt(sum(v*v for v in b.values()))
    return num/(da*db) if da and db else 0.0

def bifolio_quires(path, strip_core=False):
    pages=pages_tags(path); pgs,recs=parse2(path)
    vec=leaf_vectors([r for r in recs if r['ltype'] in ('P','C','R')], strip_core)
    byq=defaultdict(list)
    for pg,t in pages.items():
        byq[t.get('Q')].append(pg)
    out={}
    for q,pgs_ in byq.items():
        leaves=sorted({folio(p) for p in pgs_}, key=fkey)
        # physical pairing from $B
        b_of={}
        for p in pgs_:
            b_of.setdefault(folio(p), set()).add(pages[p].get('B'))
        k=len(leaves)//2
        if k<3 or len(leaves)%2: continue
        first=leaves[:k]; second=leaves[k:]
        if any(f not in vec for f in leaves): continue
        phys=[(leaves[i], leaves[len(leaves)-1-i]) for i in range(k)]
        # every bijection first->second
        best=[]
        for perm in itertools.permutations(second):
            vals=[cos(vec[a],vec[b]) for a,b in zip(first,perm)]
            best.append(sum(vals)/len(vals))
        # identify the physical pairing's permutation
        target=[None]*k
        for i,(a,b) in enumerate(phys):
            target[i]=b
        obs=sum(cos(vec[a],vec[b]) for a,b in phys)/k
        arr=np.array(best)
        rank=int((arr>obs).sum())+1
        # adjacent-leaf reference: i with i+1
        adj=sum(cos(vec[leaves[i]],vec[leaves[i+1]]) for i in range(len(leaves)-1))/(len(leaves)-1)
        out[q]=dict(sheets=k,leaves=len(leaves),obs=obs,null_mean=float(arr.mean()),null_sd=float(arr.std()),
                    rank=rank,total=len(arr),p=rank/len(arr),z=(obs-arr.mean())/arr.std() if arr.std() else None,
                    adjacent=adj, pairs=[(a,b,round(cos(vec[a],vec[b]),4)) for a,b in phys])
    return out

# ---------- C. page-level features and a real-vs-real AUC band ----------
def page_features(recs, min_tokens=40):
    bypage=defaultdict(list)
    for r in recs:
        if r['ltype'] in ('P','C','R'): bypage[r['page']].append(r)
    rows=[]
    for pg,rs in bypage.items():
        words=[w for r in rs for w in r['words']]
        if len(words)<min_tokens: continue
        lens=[len(w) for w in words]
        # glyph entropy
        g=Counter(c for w in words for c in w); n=sum(g.values())
        H1=-sum((v/n)*math.log2(v/n) for v in g.values())
        bg=Counter((w[i],w[i+1]) for w in words for i in range(len(w)-1))
        p1=Counter(w[i] for w in words for i in range(len(w)-1)); nb=sum(bg.values())
        H2=-sum((c/nb)*math.log2((c/nb)/(p1[(x)]/nb)) for (x,y),c in bg.items())
        # IoC over glyphs
        ioc=sum(v*(v-1) for v in g.values())/(n*(n-1)) if n>1 else 0
        # boundary MI
        ps=[(a,b) for r in rs for a,b in zip(r['words'],r['words'][1:])]
        if ps:
            j=Counter((a[-1],b[0]) for a,b in ps); pa=Counter(a[-1] for a,b in ps); pb=Counter(b[0] for a,b in ps)
            m=sum((c/len(ps))*math.log2((c/len(ps))/((pa[x]/len(ps))*(pb[y]/len(ps)))) for (x,y),c in j.items())
            bq=sum(1 for a,b in ps if b.startswith('qo'))/len(ps)
            d=sum(1 for a,b in ps if a.endswith('y')); qq=sum(1 for a,b in ps if a.endswith('y') and b.startswith('qo'))
            gap=(qq/d)-bq if d else 0.0
        else:
            m=0.0; gap=0.0
        # lag-1 repeats
        lag1=sum(1 for a,b in ps if a==b)/len(ps) if ps else 0
        # line fill correlation
        xs=[];ys=[]
        for r in rs:
            if len(r['words'])<2: continue
            xs.append(sum(len(w) for w in r['words'][:-1])+len(r['words'])-2)
            ys.append(len(r['words'][-1]))
        lf=float(np.corrcoef(xs,ys)[0,1]) if len(xs)>3 and np.std(xs)>0 and np.std(ys)>0 else 0.0
        top=Counter(words).most_common(10)
        rows.append(dict(page=pg,n=len(words),len_mean=float(np.mean(lens)),len_sd=float(np.std(lens)),
                         H1=H1,H2=H2,ioc=ioc,bmi=m,yqo_gap=gap,lag1=lag1,linefill=lf,
                         top10=sum(c for _,c in top)/len(words),
                         q_init=sum(1 for w in words if w.startswith('qo'))/len(words),
                         final_m=sum(1 for w in words if w.endswith('m'))/len(words),
                         h2h1=H1-H2))
    return rows

def auc(scores, labels):
    order=np.argsort(scores); ranks=np.empty(len(scores)); ranks[order]=np.arange(1,len(scores)+1)
    pos=labels==1; n1=pos.sum(); n0=(~pos).sum()
    if n1==0 or n0==0: return 0.5
    return (ranks[pos].sum()-n1*(n1+1)/2)/(n1*n0)
