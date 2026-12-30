exec(open('section5.py').read().split("# page-level null")[0])
import numpy as np, random
from collections import Counter, defaultdict
random.seed(111); np.random.seed(111)
allw=[w for d in pages.values() for w in d['para']]
vocab=set(w for w,_ in Counter(allw).most_common(500))
def run(sel_lang=None,sel_hand=None,label=''):
    pgs=[(d['code'],d['lang'],d['hand'],[w for w in d['para'] if w in vocab]) for d in pages.values()]
    pgs=[p for p in pgs if len(p[3])>=40]
    if sel_lang: pgs=[p for p in pgs if p[1]==sel_lang]
    if sel_hand: pgs=[p for p in pgs if p[2]==sel_hand]
    codes=[p[0] for p in pgs]; ds=[Counter(p[3]) for p in pgs]
    secs=sorted(set(codes))
    agg={s:Counter() for s in secs}
    for c,d in zip(codes,ds): agg[c].update(d)
    own=[];other=[]
    for i,(c,d) in enumerate(zip(codes,ds)):
        n=sum(d.values()); p={w:v/n for w,v in d.items()}
        for s in secs:
            if s==c:
                a=agg[s].copy()
                for w,v in d.items(): a[w]-=v
                na=sum(a.values())
                if na<50: continue
                pa={w:v/na for w,v in a.items() if v>0}
                own.append(js(p,pa))
        # pooled others
        o=Counter()
        for s in secs:
            if s!=c: o.update(agg[s])
        no=sum(o.values()); po={w:v/no for w,v in o.items()}
        other.append(js(p,po))
    print('%s pages=%d  JS(page, own-section mean)=%.4f  JS(page, other-sections mean)=%.4f  difference %.4f'%(label,len(pgs),np.mean(own),np.mean(other),np.mean(other)-np.mean(own)))
    return np.array(own),np.array(other)
run(label='all pages')
run('A',None,'Currier A')
run('B',None,'Currier B')
run('B','2','Currier B, hand 2')
