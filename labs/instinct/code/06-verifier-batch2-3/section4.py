import re,math,json,random
from collections import Counter,defaultdict
import numpy as np
random.seed(404); np.random.seed(404)
lines=[l.rstrip('\n') for l in open('ZL3b-n.txt',encoding='utf-8',errors='replace')]
TAG=re.compile(r'^<([^>,]*)')
FULL=re.compile(r'^<([^>]*)>')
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
        tag=FULL.match(l).group(1)
        mm=re.match(r'^[^,]*[,]([@+=*&])([A-Za-z])',tag)
        typ=mm.group(2) if mm else '?'
        s=re.sub(r'<[^>]*>','',l[TAG.match(l).end():])
        s=re.sub(r'\[([^\]]*)\]',lambda m:m.group(1).split(':')[0],s)
        for ch in '{}?!*': s=s.replace(ch,'')
        s=re.sub(r'@\d+;?','',s); s=re.sub(r'\d','',s)
        s=s.replace('.',' ').replace(',',' ').replace('-',' ')
        ws=[re.sub(r'[^a-z]','',w) for w in s.split()]
        ws=[w for w in ws if w]
        pages[cur]['words']+=ws
        if typ=='P': pages[cur]['para']+=ws
npara=sum(len(d['para']) for d in pages.values()); nall=sum(len(d['words']) for d in pages.values())
print('paragraph tokens %d, all loci %d'%(npara,nall))
def toprob(c):
    n=sum(c.values()); return {w:v/n for w,v in c.items()}
def js(p,q):
    ks=set(p)|set(q); m={k:0.5*(p.get(k,0)+q.get(k,0)) for k in ks}
    kl=lambda a,b: sum(v*math.log2(v/b[k]) for k,v in a.items() if v>0)
    return 0.5*kl(p,m)+0.5*kl(q,m)
def mpj(g):
    d={k:toprob(Counter(v)) for k,v in g.items() if v}
    ks=sorted(d); return float(np.mean([js(d[ks[i]],d[ks[j]]) for i in range(len(ks)) for j in range(i+1,len(ks))]))
def mi(g):
    tot=Counter(); n=0
    for v in g.values(): tot.update(v); n+=len(v)
    val=0.0
    for v in g.values():
        c=Counter(v); ng=len(v)
        for w,k in c.items(): val+=(k/n)*math.log2((k/n)/((ng/n)*(tot[w]/n)))
    return val
def test(label,groups,reps=80):
    groups={k:v for k,v in groups.items() if len(v)>=150}
    ks=sorted(groups)
    if len(ks)<2: print(label,'-> too few sections'); return
    allw=[w for k in ks for w in groups[k]]
    vocab=set(w for w,_ in Counter(allw).most_common(500))
    g={k:[w for w in v if w in vocab] for k,v in groups.items()}
    o_js=mpj(g); o_mi=mi(g)
    sizes={k:len(v) for k,v in g.items()}; fl=[w for k in ks for w in g[k]]
    tj=[];tm=[]
    for r in range(reps):
        random.shuffle(fl); gg={}; i=0
        for k in ks: gg[k]=fl[i:i+sizes[k]]; i+=sizes[k]
        tj.append(mpj(gg)); tm.append(mi(gg))
    print('%s: sections %s'%(label,{k:sizes[k] for k in ks}))
    print('   JS %.4f (token null %.4f+-%.4f)  MI %.4f (token null %.4f+-%.4f)'%(o_js,np.mean(tj),np.std(tj),o_mi,np.mean(tm),np.std(tm)))
    return o_js,o_mi,np.mean(tj),np.mean(tm)
par={}; alls={}
for d in pages.values():
    if d['para']: par[d['code']]=par.get(d['code'],[])+d['para']
    if d['words']: alls[d['code']]=alls.get(d['code'],[])+d['words']
print('\n--- paragraph text only ---')
test('all sections (para)',par)
print('\n--- all loci (incl. labels/circular) ---')
test('all sections (all loci)',alls)
for lang in ('A','B'):
    g={}
    for pg,d in pages.items():
        if d['lang']==lang and d['para']: g[d['code']]=g.get(d['code'],[])+d['para']
    print('\n--- Currier %s (para) ---'%lang)
    test('within %s'%lang,g)
# held-out gain: section-specific vs global unigram
def heldout_gain(groups,folds=5,alpha=0.1):
    ks=sorted(groups)
    V=Counter()
    for k in ks: V.update(groups[k])
    vocab=list(V); idx={w:i for i,w in enumerate(vocab)}; nv=len(vocab); N=sum(V.values())
    gains=[]
    for k in ks:
        ws=groups[k]; random.shuffle(ws)
        parts=[ws[i::folds] for i in range(folds)]
        for f in range(folds):
            test_ws=parts[f]; train_sec=[w for i,p in enumerate(parts) if i!=f for w in p]
            other=[w for kk in ks if kk!=k for w in groups[kk]]
            def ce(train):
                c=Counter(train); n=sum(c.values())
                return -np.mean([math.log2((c[w]+alpha)/(n+alpha*nv)) for w in test_ws])
            gains.append((len(test_ws),ce(other)-ce(train_sec)))
    tot=sum(g[0] for g in gains)
    return sum(g[0]*g[1] for g in gains)/tot
print('\nheld-out gain, section model vs global model (bits/word):')
g={k:v for k,v in par.items() if len(v)>=150}
print('  all sections (para): %.3f'%heldout_gain(g))
for lang in ('A','B'):
    gg={}
    for pg,d in pages.items():
        if d['lang']==lang and d['para']: gg[d['code']]=gg.get(d['code'],[])+d['para']
    gg={k:v for k,v in gg.items() if len(v)>=150}
    if len(gg)>=2: print('  within Currier %s (para): %.3f'%(lang,heldout_gain(gg)))
