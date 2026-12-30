import re,math,json,random
from collections import Counter,defaultdict
import numpy as np
random.seed(606); np.random.seed(606)
lines=[l.rstrip('\n') for l in open('ZL3b-n.txt',encoding='utf-8',errors='replace')]
FULL=re.compile(r'^<([^>]*)>')
recs=[]; cur=None
for l in lines:
    if l.startswith('<') and not l.startswith('<!'):
        tag=FULL.match(l).group(1)
        pg=tag.split(',')[0]
        if '.' not in pg: cur=pg; code=re.search(r'\$I=([A-Za-z])',l); curcode=code.group(1) if code else '?'; continue
        mm=re.match(r'^[^,]*[,]([@+=*&])([A-Za-z])',tag)
        typ=mm.group(2) if mm else '?'
        s=re.sub(r'<[^>]*>','',l[FULL.match(l).end():])
        s=re.sub(r'\[([^\]]*)\]',lambda m:m.group(1).split(':')[0],s)
        for ch in '{}?!*': s=s.replace(ch,'')
        s=re.sub(r'@\d+;?','',s); s=re.sub(r'\d','',s)
        s=s.replace('.',' ').replace(',',' ').replace('-',' ')
        ws=[re.sub(r'[^a-z]','',w) for w in s.split()]
        ws=[w for w in ws if w]
        if ws: recs.append({'page':cur,'code':curcode,'typ':typ,'line':tag,'words':ws})
print('lines with words:',len(recs))
P=[r for r in recs if r['typ']=='P']
print('paragraph lines:',len(P))
# ---------- claim 3: line filling ----------
widths=np.array([sum(len(w) for w in r['words'])+len(r['words'])-1 for r in P])
print('\nLINE WIDTH (characters incl. spaces): mean %.2f sd %.2f CV %.3f  median %.1f  min %d max %d'%(widths.mean(),widths.std(),widths.std()/widths.mean(),np.median(widths),widths.min(),widths.max()))
wc=np.array([len(r['words']) for r in P])
print('LINE WIDTH (words): mean %.2f sd %.2f CV %.3f'%(wc.mean(),wc.std(),wc.std()/wc.mean()))
print('width percentiles:',np.round(np.percentile(widths,[1,5,25,50,75,95,99]),1))
# word length by position
pos_bins=defaultdict(list)
for r in P:
    n=len(r['words'])
    for i,w in enumerate(r['words']):
        b=min(9,int(10*i/n)); pos_bins[b].append(len(w))
print('\nmean word length by decile of line position:')
print('  ',{b:round(np.mean(v),3) for b,v in sorted(pos_bins.items())})
print('  n per bin:',{b:len(v) for b,v in sorted(pos_bins.items())})
# quartiles of position, P(len>=6)
q=defaultdict(list)
for r in P:
    n=len(r['words'])
    for i,w in enumerate(r['words']):
        q[min(3,int(4*i/n))].append(len(w))
print('P(len>=6) by line quartile:',{k:round(np.mean([x>=6 for x in v]),4) for k,v in sorted(q.items())})
print('mean len by quartile:',{k:round(np.mean(v),3) for k,v in sorted(q.items())})
# final-word correlation
used=[]; last=[]
for r in P:
    if len(r['words'])<2: continue
    u=sum(len(w) for w in r['words'][:-1])+len(r['words'])-2
    used.append(u); last.append(len(r['words'][-1]))
used=np.array(used); last=np.array(last)
print('\ncorr(width used before last word, last word length) = %.4f  (n=%d, r2=%.4f)'%(np.corrcoef(used,last)[0,1],len(used),np.corrcoef(used,last)[0,1]**2))
# null: shuffle last-word lengths
nulls=[np.corrcoef(used,np.random.permutation(last))[0,1] for _ in range(200)]
print('null (shuffled last lengths): %.4f +- %.4f'%(np.mean(nulls),np.std(nulls)))
# regression of last word length on remaining space within section
target=np.percentile(widths,90)
rem=target-used
print('target width (90th pct) %.1f; mean remaining %.1f'%(target,rem.mean()))
import itertools
for sec in sorted(set(r['code'] for r in P)):
    idx=[i for i,r in enumerate([r for r in P if len(r['words'])>=2]) if r['code']==sec]
    if len(idx)<100: continue
    x=rem[idx]; y=last[idx]
    b=np.polyfit(x,y,1)
    print('  section %s: n=%d slope %.4f (len per char of remaining space), corr %.3f'%(sec,len(idx),b[0],np.corrcoef(x,y)[0,1]))
# ---------- claim 4: copying / repeated bigrams ----------
allw=[w for r in recs for w in r['words']]
lineid=[i for i,r in enumerate(recs) for w in r['words']]
print('\nCOPYING: tokens %d'%len(allw))
big=[(allw[i],allw[i+1]) for i in range(len(allw)-1)]
c=Counter(big)
events=[(b,n) for b,n in c.items() if n>1]
print('repeated bigram types %d, repeat events (occurrences beyond first) %d'%(len(events),sum(n-1 for b,n in events)))
pos=defaultdict(list)
for i,b in enumerate(big): pos[b].append(i)
gaps=[]
for b,n in events:
    p=pos[b]; gaps+= [p[i+1]-p[i] for i in range(len(p)-1)]
gaps=np.array(gaps)
print('gap (words) between successive occurrences: median %.0f mean %.0f n=%d'%(np.median(gaps),gaps.mean(),len(gaps)))
same=sum(1 for b,n in events for i in range(len(pos[b])-1) if lineid[pos[b][i]]==lineid[pos[b][i+1]])
print('same-line repeats: %d of %d (%.2f%%)'%(same,len(gaps),100*same/len(gaps)))
# null: shuffle word order
nullmed=[]
for r in range(20):
    sh=allw[:]; random.shuffle(sh)
    bb=[(sh[i],sh[i+1]) for i in range(len(sh)-1)]
    cc=Counter(bb); pp=defaultdict(list)
    for i,b in enumerate(bb): pp[b].append(i)
    gg=[]
    for b,n in cc.items():
        if n>1:
            p=pp[b]; gg+=[p[i+1]-p[i] for i in range(len(p)-1)]
    nullmed.append(np.median(gg))
print('null (shuffled words) median gap: %.0f +- %.0f'%(np.mean(nullmed),np.std(nullmed)))
