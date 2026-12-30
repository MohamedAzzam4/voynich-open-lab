import re,math,json,random
from collections import Counter,defaultdict
import numpy as np
random.seed(202); np.random.seed(202)
lines=[l.rstrip('\n') for l in open('ZL3b-n.txt',encoding='utf-8',errors='replace')]
TAG=re.compile(r'^<([^>,]*)')
pages={}; cur=None
for l in lines:
    if l.startswith('<') and not l.startswith('<!'):
        pg=TAG.match(l).group(1)
        if '.' not in pg:
            code=re.search(r'\$I=([A-Za-z])',l)
            pages[pg]={'code':code.group(1) if code else '?','lang':None,'hand':None,'words':[]}; cur=pg; continue
    if l.startswith('#'):
        if cur:
            m=re.search(r"language\s+([AB])",l,re.I)
            if m and pages[cur]['lang'] is None: pages[cur]['lang']=m.group(1)
            m=re.search(r"hand\s+(\w)",l,re.I)
            if m and pages[cur]['hand'] is None: pages[cur]['hand']=m.group(1)
        continue
    if l.startswith('<') and cur:
        s=re.sub(r'<[^>]*>','',l[TAG.match(l).end():])
        s=re.sub(r'\[([^\]]*)\]',lambda m:m.group(1).split(':')[0],s)
        for ch in '{}?!*': s=s.replace(ch,'')
        s=re.sub(r'@\d+;?','',s); s=re.sub(r'\d','',s)
        s=s.replace('.',' ').replace(',',' ').replace('-',' ')
        for w in s.split():
            w=re.sub(r'[^a-z]','',w)
            if w: pages[cur]['words'].append(w)
def js(p,q):
    ks=set(p)|set(q); m={k:0.5*(p.get(k,0)+q.get(k,0)) for k in ks}
    def kl(a,b):
        return sum(v*math.log2(v/b[k]) for k,v in a.items() if v>0)
    return 0.5*kl(p,m)+0.5*kl(q,m)
def secdists(groups):
    out={}
    for k,ws in groups.items():
        c=Counter(ws); n=len(ws)
        if n: out[k]={w:v/n for w,v in c.items()}
    return out
def mean_pairwise_js(dists,weights=None):
    ks=sorted(dists); vals=[]
    for i in range(len(ks)):
        for j in range(i+1,len(ks)):
            vals.append(js(dists[ks[i]],dists[ks[j]]))
    return float(np.mean(vals))
bysec=defaultdict(list)
for d in pages.values():
    if d['words']: bysec[d['code']]+=d['words']
obs=mean_pairwise_js(secdists(bysec))
print('observed mean pairwise JS between sections: %.4f bits'%obs)
sizes={k:len(v) for k,v in bysec.items()}
allw=[w for k in sorted(bysec) for w in bysec[k]]
def null_token(reps=100):
    out=[]
    for r in range(reps):
        random.shuffle(allw); g={}; i=0
        for k in sorted(sizes):
            g[k]=allw[i:i+sizes[k]]; i+=sizes[k]
        out.append(mean_pairwise_js(secdists(g)))
    return float(np.mean(out)),float(np.std(out))
m,s=null_token(100); print('token-shuffle null: %.4f sd %.4f'%(m,s))
def null_page(reps=100):
    keys=sorted(sizes); pgs=[(d['code'],d['words']) for d in pages.values() if d['words']]
    codes=[p[0] for p in pgs]; out=[]
    for r in range(reps):
        random.shuffle(codes); g=defaultdict(list)
        for (c,w),code in zip(pgs,codes): g[code]+=w
        out.append(mean_pairwise_js(secdists(g)))
    return float(np.mean(out)),float(np.std(out))
mp,sp=null_page(100); print('page-shuffle null:  %.4f sd %.4f'%(mp,sp))
# within-language
for lang in ('A','B'):
    sub={k:[w for pg,d in pages.items() if d['lang']==lang and d['code']==k for w in d['words']] for k in sizes}
    sub={k:v for k,v in sub.items() if len(v)>=200}
    o=mean_pairwise_js(secdists(sub))
    sz={k:len(v) for k,v in sub.items()}; aw=[w for k in sorted(sub) for w in sub[k]]
    outs=[]
    for r in range(60):
        random.shuffle(aw); g={}; i=0
        for k in sorted(sz): g[k]=aw[i:i+sz[k]]; i+=sz[k]
        outs.append(mean_pairwise_js(secdists(g)))
    print('within Currier %s: sections %s observed %.4f | token null %.4f sd %.4f'%(lang,list(sz),o,np.mean(outs),np.std(outs)))
    # page null within language
    pgs=[(d['code'],d['words']) for d in pages.values() if d['words'] and d['lang']==lang]
    codes=[p[0] for p in pgs]; outs=[]
    for r in range(60):
        random.shuffle(codes); g=defaultdict(list)
        for (c,w),code in zip(pgs,codes): g[code]+=w
        outs.append(mean_pairwise_js(secdists({k:v for k,v in g.items() if len(v)>=200})))
    print('   page-shuffle null within %s: %.4f sd %.4f'%(lang,np.mean(outs),np.std(outs)))
json.dump({'obs':obs,'tok':[m,s],'page':[mp,sp]},open('section2.json','w'))
