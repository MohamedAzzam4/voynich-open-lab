import numpy as np, json, random
from collections import Counter
random.seed(5); np.random.seed(5)
meta=json.load(open('alphabet.json')); LA=meta['LA']; SPL=meta['SPL']
lat=open('latin.txt').read(); DICT=set(lat.split())
vseq=np.load('vseq.npy'); key=np.load('vkey.npy')
tops=json.load(open('topsyms.json'))
dec=[]
for v in vseq:
    if v==20: dec.append(' ')
    else:
        p=int(key[v]); dec.append(chr(97+p) if p<23 else '?')
dec=''.join(dec)
w=dec.split()
hit=sum(1 for x in w if x in DICT)/len(w)
print('Voynich decode: %d tokens, dictionary hit rate %.3f'%(len(w),hit))
print('sample:',dec[:120])
# gibberish baselines
letters='abcdefghilmnopqrstuvxy'
vfreq=Counter(dec.replace(' ',''))
tot=sum(vfreq.values()); alpha=sorted(vfreq); pv=np.array([vfreq[a]/tot for a in alpha])
lens=[len(x) for x in w]
def gen(n):
    out=[]
    for L in random.choices(lens,k=n):
        out.append(''.join(np.random.choice(alpha,size=L,p=pv)))
    return out
hits=[sum(1 for x in gen(len(w)) if x in DICT)/len(w) for _ in range(5)]
print('gibberish (Voynich letter freq + word lengths): %.3f'%np.mean(hits))
latfreq=Counter(lat.replace(' ',''))
lt=sum(latfreq.values()); la=sorted(latfreq); pl=np.array([latfreq[a]/lt for a in la])
def gen2(n):
    return [''.join(np.random.choice(la,size=L,p=pl)) for L in random.choices(lens,k=n)]
hits2=[sum(1 for x in gen2(len(w)) if x in DICT)/len(w) for _ in range(5)]
print('gibberish (Latin letter freq + Voynich lengths): %.3f'%np.mean(hits2))
# shuffled-Voynich control: same letters, random word order/lengths
print('dictionary size %d'%len(DICT))
