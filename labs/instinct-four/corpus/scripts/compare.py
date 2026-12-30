import sys, os, re, json
sys.path.insert(0,'/workspace/voynich/scripts')
import ivtff
from collections import Counter, defaultdict
BASE='/workspace/voynich'; RAW=os.path.join(BASE,'raw'); OUT=os.path.join(BASE,'out')

files=['ZL3b-n.txt','IT2a-n.txt','VT0e-n.txt','RF1b-e.txt','GC2a-n.txt','CD2a-n.txt','FG2a-n.txt']
res={}
locs={}
for fn in files:
    h,p,l=ivtff.parse(os.path.join(RAW,fn))
    toks=[t for loc in l for t in loc.tokens]
    locs[fn]={(x.page,x.num):x for x in l}
    res[fn]=dict(alphabet=h.get('alphabet'),pages=len(p),loci=len(l),
        generic=dict(Counter(x.ltype[0] for x in l)),
        tokens=len(toks),types=len(set(toks)),
        chars=sum(len(re.sub(r'@\d{3};','X',t)) for t in toks))
print(json.dumps(res,indent=1))

# locus-level agreement vs ZL
zl=locs['ZL3b-n.txt']
agree={}
for fn in files[1:]:
    o=locs[fn]
    common=set(zl)&set(o)
    same=sum(1 for k in common if zl[k].text==o[k].text)
    zl_only=len(set(zl)-set(o)); o_only=len(set(o)-set(zl))
    # token-level: how many ZL tokens appear in a different count
    agree[fn]=dict(common_loci=len(common),identical_text=same,
        pct_identical=round(100*same/len(common),2) if common else None,
        loci_only_in_ZL=zl_only,loci_only_in_other=o_only)
print(json.dumps(agree,indent=1))

# token count per common locus disagreement distribution (EVA files only)
tokcmp={}
for fn in ['IT2a-n.txt','VT0e-n.txt','RF1b-e.txt']:
    o=locs[fn]; common=set(zl)&set(o)
    dt=Counter(len(o[k].tokens)-len(zl[k].tokens) for k in common)
    tokcmp[fn]={str(k):v for k,v in sorted(dt.items())[:12]}
print(json.dumps(tokcmp,indent=1))

# ---- Annex 1 page audit ----
txt=open(os.path.join(RAW,'IVTFF_format.txt'),encoding='utf-8',errors='replace').read()
i=txt.find('Annex 1: List of pages')
annex=txt[i:]
rows=re.findall(r'(?m)^\s*(\d{1,2})\s+(f[0-9A-Za-z]+)\s+([A-T])\s+([A-X])\s+(Y|NO)\s*(\d+)?',annex)
print('annex rows',len(rows))
use={r[1]:(r[4],r[2],r[3],r[5]) for r in rows}
h,p,l=ivtff.parse(os.path.join(RAW,'ZL3b-n.txt'))
infile=set(x['page'] for x in p)
annexY=[k for k,v in use.items() if v[0]=='Y']
missing=[k for k in annexY if k not in infile]
extra=[k for k in infile if k not in use]
print('annex pages',len(use),'annex Y',len(annexY),'in file',len(infile))
print('annex-Y missing from file:',missing)
print('in file but not in annex:',extra)
# folios
folios=sorted(set(int(re.match(r'f(\d+)',k).group(1)) for k in use if re.match(r'f\d+',k)))
allf=set(range(1,117))
print('folios present',len(folios),'missing folio numbers',sorted(allf-set(folios)))
json.dump(dict(per_file=res,agreement=agree,tokencmp=tokcmp,
    annex=dict(total=len(use),marked_Y=len(annexY),in_file=len(infile),
    missing=missing,extra=extra,missing_folios=sorted(allf-set(folios)))),
    open(os.path.join(OUT,'crosscheck.json'),'w'),indent=1)
