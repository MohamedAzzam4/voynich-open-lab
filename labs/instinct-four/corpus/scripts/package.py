import sys, os, re, json, csv, hashlib, shutil
sys.path.insert(0,'/workspace/voynich/scripts'); import ivtff
from collections import Counter
BASE='/workspace/voynich'; RAW=os.path.join(BASE,'raw'); OUT=os.path.join(BASE,'out')
SECT={'A':'astronomical','B':'biological','C':'cosmological','H':'herbal','P':'pharmaceutical','S':'marginal-stars','T':'text-only','Z':'zodiac'}
h,p,l=ivtff.parse(os.path.join(RAW,'ZL3b-n.txt'))
p=ivtff.assign_page_comments(p,os.path.join(RAW,'ZL3b-n.txt'))
porder=[x['page'] for x in p]; pv={x['page']:x['vars'] for x in p}; pc={x['page']:x['comments'] for x in p}
os.makedirs(os.path.join(OUT,'corpora'),exist_ok=True)

def eff(x,key):
    v=pv[x.page].get(key,'?')
    if v=='@': v='?'
    return x.tags.get(key,v)

# pages.tsv
with open(os.path.join(OUT,'zl3b_pages.tsv'),'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,delimiter='\t')
    w.writerow(['page','order','quire','page_in_quire','folio_in_quire','bifolio','illus','section',
                'currier','hand','currier_hand','extraneous','loci','loci_P','tokens','tokens_P','types_P','comments'])
    for i,pg in enumerate(porder,1):
        locs=[x for x in l if x.page==pg]; locsP=[x for x in locs if x.ltype[0]=='P']
        tk=[t for x in locsP for t in x.tokens]
        w.writerow([pg,i,pv[pg].get('Q',''),pv[pg].get('P',''),pv[pg].get('F',''),pv[pg].get('B',''),
            pv[pg].get('I',''),SECT.get(pv[pg].get('I','?'),'?'),pv[pg].get('L','') or '?',pv[pg].get('H','') or '?',
            pv[pg].get('C',''),pv[pg].get('X',''),len(locs),len(locsP),len(tk),len(tk),len(set(tk)),
            ' | '.join(pc[pg])[:200]])

# corpora
def dump(fn, locs):
    with open(os.path.join(OUT,'corpora',fn),'w',encoding='utf-8') as f:
        for x in locs:
            if x.tokens: f.write(' '.join(x.tokens)+'\n')
dump('zl3b_P_all.txt',[x for x in l if x.ltype[0]=='P'])
dump('zl3b_P_currierA.txt',[x for x in l if x.ltype[0]=='P' and eff(x,'L')=='A'])
dump('zl3b_P_currierB.txt',[x for x in l if x.ltype[0]=='P' and eff(x,'L')=='B'])
dump('zl3b_P_unassigned.txt',[x for x in l if x.ltype[0]=='P' and eff(x,'L') not in ('A','B')])
dump('zl3b_all_loci.txt',l)
# locus-keyed corpus (page.num TAB tokens)
with open(os.path.join(OUT,'corpora','zl3b_P_keyed.tsv'),'w',encoding='utf-8') as f:
    for x in l:
        if x.ltype[0]=='P' and x.tokens:
            f.write('%s.%d\t%s\t%s\t%s\n'%(x.page,x.num,eff(x,'L'),eff(x,'H'),' '.join(x.tokens)))

# manifest
man={'primary_source':{'url':'http://www.voynich.nu/data/ZL3b-n.txt',
   'retrieved':'2026-12-30','sha256':hashlib.sha256(open(os.path.join(RAW,'ZL3b-n.txt'),'rb').read()).hexdigest(),
   'bytes':os.path.getsize(os.path.join(RAW,'ZL3b-n.txt')),
   'file_header':'#=IVTFF Eva- 2.0 M 5','file_version_line':'# Version 3b of 13/05/2025',
   'format_spec':'IVTFF 2.0.2 (July 2025) http://www.voynich.nu/software/ivtt/IVTFF_format.pdf'},
 'all_downloaded_files':{}}
for fn in sorted(os.listdir(RAW)):
    pth=os.path.join(RAW,fn)
    man['all_downloaded_files'][fn]={'sha256':hashlib.sha256(open(pth,'rb').read()).hexdigest(),'bytes':os.path.getsize(pth)}
json.dump(man,open(os.path.join(OUT,'MANIFEST.json'),'w'),indent=1)
# checksums of outputs
lines=[]
for root,dirs,fs in os.walk(OUT):
    for fn in sorted(fs):
        if fn=='SHA256SUMS': continue
        pth=os.path.join(root,fn)
        rel=os.path.relpath(pth,OUT)
        lines.append('%s  %s'%(hashlib.sha256(open(pth,'rb').read()).hexdigest(),rel))
open(os.path.join(OUT,'SHA256SUMS'),'w').write('\n'.join(sorted(lines))+'\n')
print('\n'.join(sorted(lines)))
