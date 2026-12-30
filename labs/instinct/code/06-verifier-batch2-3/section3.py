import re,math,json,random
from collections import Counter,defaultdict
import numpy as np
random.seed(303); np.random.seed(303)
lines=[l.rstrip('\n') for l in open('ZL3b-n.txt',encoding='utf-8',errors='replace')]
TAG=re.compile(r'^<([^>,]*)')
pages={}; cur=None
for l in lines:
    if l.startswith('<') and not l.startswith('<!'):
        pg=TAG.match(l).group(1)
        if '.' not in pg:
            code=re.search(r'\$I=([A-Za-z])',l)
            pages[pg]={'code':code.group(1) if code else '?','lang':None,'hand':None,'words':[],'para':[]}
            cur=pg; continue
    if l.startswith('#'):
        if cur:
            m=re.search(r"language\s+([AB])",l,re.I)
            if m and pages[cur]['lang'] is None: pages[cur]['lang']=m.group(1)
            m=re.search(r"hand\s+(\w)",l,re.I)
            if m and pages[cur]['hand'] is None: pages[cur]['hand']=m.group(1)
        continue
    if l.startswith('<') and cur:
        tag=TAG.match(l).group(1)
        typ=re.match(r'^[^,]*[,]([@+=*&])([A-Za-z])',tag)
        typ=typ.group(2) if typ else '?'
        s=re.sub(r'<[^>]*>','',l[TAG.match(l).end():])
        s=re.sub(r'\[([^\]]*)\]',lambda m:m.group(1).split(':')[0],s)
        for ch in '{}?!*': s=s.replace(ch,'')
        s=re.sub(r'@\d+;?','',s); s=re.sub(r'\d','',s)
        s=s.replace('.',' ').replace(',',' ').replace('-',' ')
        ws=[re.sub(r'[^a-z]','',w) for w in s.split()]
        ws=[w for w in ws if w]
        pages[cur]['words']+=ws
        if typ=='P': pages[cur]['para']+=ws
def dists(groups):
    return {k:Counter(v) for k,v in groups.items() if len(v)>0}
def js(p,q):
    ks=set(p)|set(q); m={k:0.5*(p.get(k,0)+q.get(k,0)) for k in ks}
    kl=lambda a,b: sum(v*math.log2(v/b[k]) for k,v in a.items() if v>0)
    return 0.5*kl(p,m)+0.5*kl(q,m)
def toprob(c):
    n=sum(c.values()); return {w:v/n for w,v in c.items()}
def mpj(groups):
    d={k:toprob(c) for k,c in dists(groups).items()}
    ks=sorted(d); vals=[js(d[ks[i]],d[ks[j]]) for i in range(len(ks)) for j in range(i+1,len(ks))]
    return float(np.mean(vals))
def mi(groups):
    tot=Counter(); n=0
    for g in groups.values(): tot.update(g); n+=sum(g.values())
    v=0.0
    for g in groups.values():
        ng=sum(g.values())
        for w,c in g.items():
            v+=(c/n)*math.log2((c/n)/((ng/n)*(tot[w]/n)))
    return v
def run(label,key,mode='para',topn=500,reps=60):
    groups=defaultdict(list)
    for d in pages.values():
        ws=d[key] if mode=='para' else d['words']
        if ws: groups[d['code']]+=ws
    groups={k:v for k,v in groups.items() if len(v)>=150}
    if len(groups)<2: return
    allw=[w for k in sorted(groups) for w in groups[k]]
    vocab=Counter(allw).most_common(topn)
    vs=set(w for w,_ in vocab)
    g2={k:[w for w in v if w in vs] for k,v in groups.items()}
    o_js=mpj(g2); o_mi=mi(dists(g2))
    sizes={k:len(v) for k,v in g2.items()}
    fl=[w for k in sorted(g2) for w in g2[k]]
    tjs=[];tmi=[]
    for r in range(reps):
        random.shuffle(fl); g={}; i=0
        for k in sorted(sizes): g[k]=fl[i:i+sizes[k]]; i+=sizes[k]
        tjs.append(mpj(g)); tmi.append(mi(dists(g)))
    pgs=[(d['code'],d[key] if mode=='para' else d['words']) for d in pages.values() if (d[key] if mode=='para' else d['words'])]
    pgs=[(c,[w for w in ws if w in vs]) for c,ws in pgs]
    pgs=[(c,ws) for c,ws in pgs if ws]
    codes=[p[0] for p in pgs]; pjs=[];pmi=[]
    for r in range(reps):
        random.shuffle(codes); g=defaultdict(list)
        for (c,ws),code in zip(pgs,codes): g[code]+=ws
        g={k:v for k,v in g.items() if len(v)>=150}
        if len(g)<2: continue
        pjs.append(mpj(g)); pmi.append(mi(dists(g)))
    print('%s [%s, top%d] sections %s'%(label,mode,topn,{k:sizes[k] for k in sorted(sizes)}))
    print('   JS %.4f | token-null %.4f sd %.4f | page-null %.4f sd %.4f'%(o_js,np.mean(tjs),np.std(tjs),np.mean(pjs),np.std(pjs)))
    print('   MI %.4f | token-null %.4f sd %.4f | page-null %.4f sd %.4f'%(o_mi,np.mean(tmi),np.std(tmi),np.mean(pmi),np.std(pmi)))
run('ALL sections','para','para',500)
run('ALL sections (all loci)','x','all',500)
