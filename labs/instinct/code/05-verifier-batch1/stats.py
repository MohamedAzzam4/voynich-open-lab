import re, json, math
from collections import Counter
import numpy as np

def H_from_counts(c):
    n=sum(c.values()); 
    if n==0: return 0
    return -sum((v/n)*math.log2(v/n) for v in c.values() if v>0)

def cond_H(seq, order=1, alpha=None):
    # H(X_t | previous order symbols) via conditional counts
    idx={}
    def sid(ch):
        if ch not in idx: idx[ch]=len(idx)
        return idx[ch]
    ids=[sid(ch) for ch in seq]
    K=len(idx)
    ctx=Counter(); joint=Counter()
    for i in range(order,len(ids)):
        c=tuple(ids[i-order:i]); ctx[c]+=1; joint[(c,ids[i])]+=1
    H=0; N=sum(ctx.values())
    for c,n in ctx.items():
        sub={}
        for (cc,s),m in joint.items():
            if cc==c: sub[s]=m
        h=-sum((m/n)*math.log2(m/n) for m in sub.values())
        H+=(n/N)*h
    return H, K, N

def ioc(seq):
    c=Counter(seq); N=len(seq)
    return sum(v*(v-1) for v in c.values())/(N*(N-1))

# ---------- Voynich ----------
DIGRAPHS=['cth','ckh','cph','cfh','ch','sh']
def vmerge(w, merge_ii=False):
    s=w
    for d in DIGRAPHS:
        s=s.replace(d,'\u00e9' if False else {'cth':'T','ckh':'K','cph':'P','cfh':'F','ch':'C','sh':'S'}[d])
    if merge_ii: s=s.replace('ii','I')
    return s

rows=json.load(open('/workspace/voynich/tokens.json'))
words=[r[4] for r in rows]
def toks_to_stream(ws):
    return ' '.join(vmerge(w) for w in ws)

def stream_stats(seq, label):
    letters=[c for c in seq if c!=' ']
    h1=H_from_counts(Counter(letters))
    h2,K,N=cond_H(letters,1)
    h3,_,_=cond_H(letters,2)
    print(f"{label:22s} chars={len(letters):7d} alpha={len(set(letters)):3d} H1={h1:.3f} H2={h2:.3f} H3={h3:.3f} IoC={ioc(letters):.4f}")
    return dict(label=label,chars=len(letters),alpha=len(set(letters)),H1=h1,H2=h2,H3=h3,IoC=ioc(letters))

res=[]
res.append(stream_stats(toks_to_stream(words),'Voynich EVA+digraph'))
res.append(stream_stats(toks_to_stream(words).replace(' ',''),'Voynich nospace'))
# no digraph merge
res.append(stream_stats(' '.join(words),'Voynich raw EVA'))

# ---------- Latin ----------
def strip_html(fn):
    t=open(fn,encoding='utf-8',errors='replace').read()
    t=re.sub(r'(?is)<(script|style).*?</\1>','',t)
    t=re.sub(r'(?s)<[^>]*>',' ',t)
    t=t.replace('&nbsp;',' ').replace('&amp;','&')
    return t
lat=' '.join(strip_html(f'/workspace/voynich/gall{i}.shtml') for i in range(1,8))
lat=re.sub(r'[^A-Za-z ]',' ',lat).lower()
lat=re.sub(r'\s+',' ',lat).strip()
# drop thelatinlibrary boilerplate lines (english words) crudely: keep as is
print('latin chars:',len(lat))
res.append(stream_stats(lat,'Latin Caesar'))

# ---------- Italian ----------
it=open('/workspace/voynich/pg1000.txt',encoding='utf-8',errors='replace').read()
i0=it.find('*** START OF THE PROJECT GUTENBERG')
i1=it.find('*** END OF THE PROJECT GUTENBERG')
it=it[i0:i1]
it=re.sub(r'[^A-Za-z ]',' ',it).lower()
it=re.sub(r'\s+',' ',it).strip()
print('italian chars:',len(it))
res.append(stream_stats(it,'Italian Dante'))

json.dump({'voy_latin':lat,'voy_italian':it,'stats':res},open('/workspace/voynich/refs.json','w'))
open('/workspace/voynich/latin.txt','w').write(lat)
open('/workspace/voynich/italian.txt','w').write(it)

# word-level for voynich
print('\nVoynich word stats: tokens',len(words),'types',len(set(words)))
c=Counter(words)
print('Hapax:',sum(1 for v in c.values() if v==1),'of',len(c))
# zipf
freqs=np.array(sorted(c.values(),reverse=True),dtype=float)
ranks=np.arange(1,len(freqs)+1)
sel=(ranks<=2000)&(freqs>=2)
slope=np.polyfit(np.log(ranks[sel]),np.log(freqs[sel]),1)[0]
print('Zipf slope (ranks 1..2000, freq>=2):',round(slope,3))
for lo,hi in [(1,100),(1,1000),(10,5000)]:
    s=(ranks>=lo)&(ranks<=hi)
    print(f'  slope rank {lo}-{hi}:',round(np.polyfit(np.log(ranks[s]),np.log(freqs[s]),1)[0],3))
print('mean word length:',round(np.mean([len(w) for w in words]),3))
