import re,random
from collections import Counter,defaultdict
import numpy as np
random.seed(808); np.random.seed(808)
lines=[l.rstrip('\n') for l in open('ZL3b-n.txt',encoding='utf-8',errors='replace')]
FULL=re.compile(r'^<([^>]*)>')
recs=[]
for l in lines:
    if not l.startswith('<') or l.startswith('<!'): continue
    tag=FULL.match(l).group(1); pg=tag.split(',')[0]
    if '.' not in pg: continue
    mm=re.match(r'^[^,]*[,]([@+=*&])([A-Za-z])',tag); typ=mm.group(2) if mm else '?'
    s=re.sub(r'<[^>]*>','',l[FULL.match(l).end():])
    s=re.sub(r'\[([^\]]*)\]',lambda m:m.group(1).split(':')[0],s)
    for ch in '{}?!*': s=s.replace(ch,'')
    s=re.sub(r'@\d+;?','',s); s=re.sub(r'\d','',s)
    s=s.replace('.',' ').replace(',',' ').replace('-',' ')
    ws=[re.sub(r'[^a-z]','',w) for w in s.split()]; ws=[w for w in ws if w]
    if ws: recs.append({'typ':typ,'words':ws,'page':pg})
def width(ws): return sum(len(w) for w in ws)+len(ws)-1
for lab,sel in (('paragraph (P)',[r for r in recs if r['typ']=='P']),
                ('all loci',recs),
                ('P, >=4 words',[r for r in recs if r['typ']=='P' and len(r['words'])>=4])):
    w=np.array([width(r['words']) for r in sel])
    print('%-16s n=%4d mean %.1f sd %.1f CV %.3f  p5 %.0f p95 %.0f'%(lab,len(w),w.mean(),w.std(),w.std()/w.mean(),np.percentile(w,5),np.percentile(w,95)))
# per-page normalized: width relative to page median
P=[r for r in recs if r['typ']=='P']
bypage=defaultdict(list)
for r in P: bypage[r['page']].append(width(r['words']))
rel=[]
for r in P:
    m=np.median(bypage[r['page']])
    if m>0: rel.append(width(r['words'])/m)
rel=np.array(rel)
print('width / page-median: mean %.3f sd %.3f CV %.3f'%(rel.mean(),rel.std(),rel.std()/rel.mean()))
# last-word positional effect with within-line shuffle null
def stat(sel):
    used=[];last=[]
    for r in sel:
        if len(r['words'])<2: continue
        used.append(sum(len(w) for w in r['words'][:-1])+len(r['words'])-2); last.append(len(r['words'][-1]))
    return np.corrcoef(used,last)[0,1], np.mean([l>=6 for l in last]), np.mean(last)
sel=[r for r in P if len(r['words'])>=2]
c,p6,ml=stat(sel)
print('\nobserved: corr %.4f | P(last word >=6) %.4f | mean last len %.3f (n=%d)'%(c,p6,ml,len(sel)))
nc=[];np6=[]
for t in range(200):
    sh=[]
    for r in sel:
        w=r['words'][:]; random.shuffle(w); sh.append({'words':w})
    a,b,_=stat(sh); nc.append(a); np6.append(b)
print('within-line shuffle null: corr %.4f +- %.4f | P(last>=6) %.4f +- %.4f'%(np.mean(nc),np.std(nc),np.mean(np6),np.std(np6)))
# P(len>=6) by quartile with null
q=defaultdict(list)
for r in P:
    n=len(r['words'])
    for i,w in enumerate(r['words']): q[min(3,int(4*i/n))].append(len(w))
print('P(len>=6) by quartile: %s'%{k:round(float(np.mean([x>=6 for x in v])),4) for k,v in sorted(q.items())})
qn=defaultdict(list)
for t in range(50):
    for r in P:
        w=r['words'][:]; random.shuffle(w); n=len(w)
        for i,x in enumerate(w): qn[min(3,int(4*i/n))].append(len(x))
print('null (within-line shuffle): %s'%{k:round(float(np.mean([x>=6 for x in v])),4) for k,v in sorted(qn.items())})
