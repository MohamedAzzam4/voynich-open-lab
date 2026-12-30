"""Real-side feature table for Currier B, and the sampling noise of an 82-page AUC."""
import json, math, random
import numpy as np
from collections import Counter, defaultdict
from ivtff2 import parse2
import part2 as P

ZL=P.ZL; IT=P.IT

def corpus_features(path,lang='B'):
    pages=P.pages_tags(path); pgs,recs=parse2(path)
    recs=[r for r in recs if pages.get(r['page'],{}).get('L')==lang and r['ltype'] in ('P','C','R')]
    words=[w for r in recs for w in r['words']]
    g=Counter(c for w in words for c in w); n=sum(g.values())
    H1=-sum((v/n)*math.log2(v/n) for v in g.values())
    bg=Counter((w[i],w[i+1]) for w in words for i in range(len(w)-1))
    p1=Counter(w[i] for w in words for i in range(len(w)-1)); nb=sum(bg.values())
    H2=-sum((c/nb)*math.log2((c/nb)/(p1[x]/nb)) for (x,y),c in bg.items())
    ioc=sum(v*(v-1) for v in g.values())/(n*(n-1))
    ps=[(a,b) for r in recs for a,b in zip(r['words'],r['words'][1:])]
    j=Counter((a[-1],b[0]) for a,b in ps); pa=Counter(a[-1] for a,b in ps); pb=Counter(b[0] for a,b in ps)
    bmi=sum((c/len(ps))*math.log2((c/len(ps))/((pa[x]/len(ps))*(pb[y]/len(ps)))) for (x,y),c in j.items())
    lag1=sum(1 for a,b in ps if a==b)/len(ps)
    # line fill: correlation of used width with last word length
    xs=[];ys=[]
    for r in recs:
        if len(r['words'])<2: continue
        xs.append(sum(len(w) for w in r['words'][:-1])+len(r['words'])-2); ys.append(len(r['words'][-1]))
    lf=float(np.corrcoef(xs,ys)[0,1])
    # line-final -m ratio, both definitions
    last=[r['words'][-1] for r in recs]
    m_final=sum(1 for w in last if w.endswith('m'))/len(last)
    m_all=sum(1 for w in words if w.endswith('m'))/len(words)
    m_interior=sum(1 for r in recs for w in r['words'][:-1] if w.endswith('m'))/max(1,sum(len(r['words'])-1 for r in recs))
    return dict(tokens=len(words),types=len(set(words)),H1=H1,H2=H2,ioc=ioc,bmi=bmi,lag1=lag1,linefill=lf,
                m_final=m_final,m_ratio=m_final/m_interior,
                qo_share=sum(1 for w in words if w.startswith('qo'))/len(words),
                o_share=sum(1 for w in words if w.startswith('o') and not w.startswith('qo'))/len(words))

def auc_null(n1,n2,reps=20000,seed=3):
    rng=np.random.default_rng(seed); vals=[]
    for _ in range(reps):
        s=rng.random(n1+n2); lab=np.array([0]*n1+[1]*n2)
        order=np.argsort(s); ranks=np.empty(len(s)); ranks[order]=np.arange(1,len(s)+1)
        pos=lab==1
        vals.append((ranks[pos].sum()-n1*(n1+1)/2)/(n1*n2))
    return float(np.mean(vals)),float(np.std(vals)),float(np.percentile(vals,2.5)),float(np.percentile(vals,97.5))

out={}
for tag,path in (('ZL3b',ZL),('IT2a',IT)):
    out[tag]=corpus_features(path,'B')
print(json.dumps(out,indent=1))
print('AUC null 41v41:',auc_null(41,41))
print('AUC null 82v82:',auc_null(82,82))
# how far apart are two AUCs on the same 82 pages?
rng=np.random.default_rng(7)
d=[]
for _ in range(20000):
    base=rng.normal(0.7,0.064,2)
    d.append(base[0]-base[1])
print('sd of the difference between two independent AUCs at SE 0.064: %.3f'%np.std(d))
json.dump(dict(features=out,auc_null_41v41=auc_null(41,41),auc_null_82v82=auc_null(82,82)),open('part2b.json','w'),indent=1)
