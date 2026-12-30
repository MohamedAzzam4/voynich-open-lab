exec(open('section5.py').read().split("# page-level null")[0])
import numpy as np, random, math
from collections import Counter, defaultdict
random.seed(909); np.random.seed(909)
# page-level: within-section vs between-section JS (paragraph text, top-500 vocab)
allw=[w for d in pages.values() for w in d['para']]
vocab=set(w for w,_ in Counter(allw).most_common(500))
pgs=[(d['code'],d['lang'],d['hand'],[w for w in d['para'] if w in vocab]) for d in pages.values()]
pgs=[p for p in pgs if len(p[3])>=30]
print('pages used:',len(pgs))
d={i:toprob(Counter(p[3])) for i,p in enumerate(pgs)}
within=[];between=[]
for i in range(len(pgs)):
    for j in range(i+1,len(pgs)):
        v=js(d[i],d[j])
        if pgs[i][0]==pgs[j][0]: within.append(v)
        else: between.append(v)
print('mean JS within section %.4f (n=%d) | between sections %.4f (n=%d) | ratio %.2f'%(np.mean(within),len(within),np.mean(between),len(between),np.mean(between)/np.mean(within)))
# same, restricted to Currier B hand 2 pages
sub=[p for p in pgs if p[1]=='B' and p[2]=='2']
d2={i:toprob(Counter(p[3])) for i,p in enumerate(sub)}
w2=[];b2=[]
for i in range(len(sub)):
    for j in range(i+1,len(sub)):
        v=js(d2[i],d2[j])
        (w2 if sub[i][0]==sub[j][0] else b2).append(v)
print('hand2/B pages: within %.4f (n=%d) between %.4f (n=%d) ratio %.2f'%(np.mean(w2),len(w2),np.mean(b2),len(b2),np.mean(b2)/np.mean(w2)))
print('hand2/B section counts:',Counter(p[0] for p in sub))
# label vs paragraph contribution: same test on all loci
allw2=[w for d in pages.values() for w in d['words']]
vocab2=set(w for w,_ in Counter(allw2).most_common(500))
pgs2=[(d['code'],[w for w in d['words'] if w in vocab2]) for d in pages.values()]
pgs2=[p for p in pgs2 if len(p[1])>=30]
d3={i:toprob(Counter(p[1])) for i,p in enumerate(pgs2)}
w3=[];b3=[]
for i in range(len(pgs2)):
    for j in range(i+1,len(pgs2)):
        v=js(d3[i],d3[j]); (w3 if pgs2[i][0]==pgs2[j][0] else b3).append(v)
print('all loci: within %.4f between %.4f ratio %.2f'%(np.mean(w3),np.mean(b3),np.mean(b3)/np.mean(w3)))
