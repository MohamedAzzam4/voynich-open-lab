import sys, os, re, json
sys.path.insert(0,'/workspace/voynich/scripts')
import ivtff
from collections import Counter, defaultdict
BASE='/workspace/voynich'; RAW=os.path.join(BASE,'raw'); OUT=os.path.join(BASE,'out')

def norm_chars(t):
    """strip notation: alternatives->first, ligature braces, high-ascii codes, separators"""
    t=re.sub(r'\[([^\]]*)\]', lambda m:m.group(1).split(':')[0], t)
    t=t.replace('{','').replace('}','')
    t=re.sub(r'@\d{3};','',t)
    return t

def chars_only(loc):
    s=norm_chars(loc.raw)
    s=re.sub(r'<!.*?>','',s); s=re.sub(r'<[@%$].*?>','',s)
    s=s.replace('<->','').replace('<~>','')
    s=re.sub(r'[.,]','',s)
    return s

def toks_norm(loc):
    return [norm_chars(t) for t in loc.tokens]

zl_h,zl_p,zl_l=ivtff.parse(os.path.join(RAW,'ZL3b-n.txt'))
zl={(x.page,x.num):x for x in zl_l}

def lev(a,b):
    if a==b: return 0
    if abs(len(a)-len(b))>20: return 99
    prev=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        cur=[i]+[0]*len(b)
        for j,cb in enumerate(b,1):
            cur[j]=min(prev[j]+1,cur[j-1]+1,prev[j-1]+(ca!=cb))
        prev=cur
    return prev[-1]

out={}
for fn in ['IT2a-n.txt','VT0e-n.txt','RF1b-e.txt']:
    h,p,l=ivtff.parse(os.path.join(RAW,fn))
    o={(x.page,x.num):x for x in l}
    common=set(zl)&set(o)
    ident=0; ident_chars=0; tokmatch=0; dist=Counter(); ex=[]
    for k in common:
        a,b=zl[k],o[k]
        if a.text==b.text: ident+=1
        ca,cb=chars_only(a),chars_only(b)
        if ca==cb: ident_chars+=1
        else:
            d=lev(ca,cb); dist[min(d,10)]+=1
            if len(ex)<6: ex.append((k[0]+'.'+str(k[1]),ca[:40],cb[:40],d))
        if toks_norm(a)==toks_norm(b): tokmatch+=1
    n=len(common)
    out[fn]=dict(common=n, identical_raw=ident, pct_raw=round(100*ident/n,2),
        identical_chars_only=ident_chars, pct_chars=round(100*ident_chars/n,2),
        identical_tokens_norm=tokmatch, pct_tokens=round(100*tokmatch/n,2),
        edit_dist_hist={str(k):v for k,v in sorted(dist.items())},
        examples=ex)
print(json.dumps(out,indent=1)[:5000])

# character inventory of ZL (resolved first-alternative, high-ascii kept)
ci=Counter()
for x in zl_l:
    for ch in chars_only(x):
        ci[ch]+=1
print('distinct chars', len(ci))
print(sorted(ci.items(), key=lambda kv:-kv[1])[:40])
print('non-ascii/odd:', [c for c in ci if not c.isalnum() and c not in '.'])
json.dump(dict(agreement=out,char_inventory=dict(ci)),open(os.path.join(OUT,'agreement.json'),'w'),indent=1)
