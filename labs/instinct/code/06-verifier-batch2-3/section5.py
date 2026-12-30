exec(open('section4.py').read().split("def test(")[0])
import numpy as np, random, math
from collections import Counter, defaultdict
random.seed(505); np.random.seed(505)
def stats_for(groups,reps=120,vocab_n=500):
    ks=sorted(groups); allw=[w for k in ks for w in groups[k]]
    vocab=set(w for w,_ in Counter(allw).most_common(vocab_n))
    g={k:[w for w in v if w in vocab] for k,v in groups.items()}
    o_js=mpj(g); o_mi=mi(g)
    sizes={k:len(v) for k,v in g.items()}; fl=[w for k in ks for w in g[k]]
    tj=[];tm=[]
    for r in range(reps):
        random.shuffle(fl); gg={}; i=0
        for k in ks: gg[k]=fl[i:i+sizes[k]]; i+=sizes[k]
        tj.append(mpj(gg)); tm.append(mi(gg))
    return o_js,o_mi,np.mean(tj),np.std(tj),np.mean(tm),np.std(tm),{k:sizes[k] for k in ks}
par=defaultdict(list)
for d in pages.values():
    if d['para']: par[d['code']]+=d['para']
print('PARAGRAPH-ONLY, all sections:')
r=stats_for(par); print('  JS %.4f MI %.4f | token null JS %.4f+-%.4f MI %.4f+-%.4f | %s'%(r[0],r[1],r[2],r[3],r[4],r[5],r[6]))
# page-level null (shuffle whole pages across sections)
def page_null(groups_fn,reps=120):
    keys=sorted(set(k for k,_ in groups_fn))
    pgs=[(k,w) for k,w in groups_fn if w]
    codes=[p[0] for p in pgs]; out=[]
    for r in range(reps):
        random.shuffle(codes); g=defaultdict(list)
        for (c,w),code in zip(pgs,codes): g[code]+=w
        g={k:v for k,v in g.items() if len(v)>=150}
        if len(g)<2: continue
        allw=[w for k in sorted(g) for w in g[k]]
        vocab=set(w for w,_ in Counter(allw).most_common(500))
        g={k:[w for w in v if w in vocab] for k,v in g.items()}
        out.append((mpj(g),mi(g)))
    return np.array(out)
pgs=[(d['code'],d['para']) for d in pages.values() if d['para']]
pn=page_null(pgs)
print('  PAGE-shuffle null: JS %.4f+-%.4f  MI %.4f+-%.4f'%(pn[:,0].mean(),pn[:,0].std(),pn[:,1].mean(),pn[:,1].std()))
# within hand 2: section B vs H (same language B, same hand)
h2=[(d['code'],d['para']) for d in pages.values() if d['hand']=='2' and d['para'] and d['code'] in ('B','H')]
print('\nhand 2 pages: %d  (B %d, H %d)'%(len(h2),sum(1 for c,_ in h2 if c=='B'),sum(1 for c,_ in h2 if c=='H')))
g=defaultdict(list)
for c,w in h2: g[c]+=w
print('  tokens:',{k:len(v) for k,v in g.items()})
r=stats_for(g,reps=200); print('  JS %.4f MI %.4f | token null JS %.4f+-%.4f MI %.4f+-%.4f'%(r[0],r[1],r[2],r[3],r[4],r[5]))
pn=page_null(h2,reps=200)
print('  PAGE-shuffle null (2 groups): JS %.4f+-%.4f MI %.4f+-%.4f'%(pn[:,0].mean(),pn[:,0].std(),pn[:,1].mean(),pn[:,1].std()))
# same for language B generally, H vs S
hb=[(d['code'],d['para']) for d in pages.values() if d['lang']=='B' and d['para'] and d['code'] in ('H','S')]
g=defaultdict(list)
for c,w in hb: g[c]+=w
print('\nCurrier B, H vs S: tokens %s'%{k:len(v) for k,v in g.items()})
r=stats_for(g,reps=200); print('  JS %.4f MI %.4f | token null JS %.4f+-%.4f'%(r[0],r[1],r[2],r[3]))
