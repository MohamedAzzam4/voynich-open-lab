import sys, os, re, json, math
sys.path.insert(0,'/workspace/voynich/scripts')
import ivtff
from collections import Counter, defaultdict
BASE='/workspace/voynich'; RAW=os.path.join(BASE,'raw'); OUT=os.path.join(BASE,'out')
h,p,l=ivtff.parse(os.path.join(RAW,'ZL3b-n.txt'))
p=ivtff.assign_page_comments(p,os.path.join(RAW,'ZL3b-n.txt'))
pv={x['page']:x['vars'] for x in p}
SECT={'A':'astronomical','B':'biological','C':'cosmological','H':'herbal','P':'pharmaceutical','S':'marginal-stars','T':'text-only','Z':'zodiac'}
def eff(loc,key):
    v=pv[loc.page].get(key,'?')
    if v=='@': v='?'
    return loc.tags.get(key,v)

def entropy(counter):
    n=sum(counter.values()); 
    return -sum((v/n)*math.log2(v/n) for v in counter.values() if v) if n else 0

def prof(locs):
    toks=[t for x in locs for t in x.tokens]
    c=Counter(toks)
    L=[len(re.sub(r'@\d{3};','X',t)) for t in toks]
    return dict(loci=len(locs), tokens=len(toks), types=len(c),
        ttr=round(len(c)/len(toks),4) if toks else 0,
        hapax=sum(1 for v in c.values() if v==1),
        mean_len=round(sum(L)/len(L),3) if L else 0,
        unigram_entropy=round(entropy(c),3),
        top10=c.most_common(10))

R={}
R['by_currier']={}
for L in ['A','B','?']:
    sel=[x for x in l if eff(x,'L')==L]
    if sel: R['by_currier'][L]=prof(sel)
    selP=[x for x in l if eff(x,'L')==L and x.ltype[0]=='P']
    if selP: R['by_currier'][L+'_Ponly']=prof(selP)
R['by_hand']={H:prof([x for x in l if eff(x,'H')==H]) for H in ['1','2','3','4','5','?'] if any(eff(x,'H')==H for x in l)}
R['by_section']={}
for S in sorted(set(pv[x['page']].get('I','?') for x in p)):
    sel=[x for x in l if pv[x.page].get('I')==S]
    R['by_section'][SECT.get(S,S)]=prof(sel)
    R['by_section'][SECT.get(S,S)]['pages']=sum(1 for x in p if x['vars'].get('I')==S)
R['section_x_currier']={}
for S in sorted(set(pv[x['page']].get('I','?') for x in p)):
    for L in ['A','B']:
        sel=[x for x in l if pv[x.page].get('I')==S and eff(x,'L')==L]
        if sel: R['section_x_currier'][SECT.get(S,S)+'|'+L]=prof(sel)
# char freq A vs B (P only)
R['char_freq']={}
for L in ['A','B']:
    c=Counter()
    for x in l:
        if eff(x,'L')!=L or x.ltype[0]!='P': continue
        for ch in re.sub(r'[{}]','',x.text):
            if ch!=' ': c[ch]+=1
    n=sum(c.values())
    R['char_freq'][L]={k:round(100*v/n,2) for k,v in c.most_common()}
# word length distribution
R['len_dist']={}
for L in ['A','B']:
    c=Counter(len(re.sub(r'@\d{3};','X',t)) for x in l if eff(x,'L')==L and x.ltype[0]=='P' for t in x.tokens)
    R['len_dist'][L]={str(k):c[k] for k in sorted(c)}
# high ascii inventory
hi=Counter()
for x in l:
    for m in re.finditer(r'@(\d{3});',x.raw): hi[m.group(0)]+=1
R['high_ascii_codes']=dict(hi)
# anomalies
R['anomalies']={
 'locus_with_capital_I':[x.page+'.'+str(x.num)+' :: '+x.text[:60] for x in l if re.search(r'(?<![@\d;])I',x.text)][:10],
 'apostrophe_contexts':Counter(re.sub(r'[^{}]+','',m) for x in l for m in re.findall(r'\{[^}]*\'[^}]*\}',x.text)).most_common(5),
 'pages_no_currier':[x['page'] for x in p if x['vars'].get('L') in (None,'@')],
 'text_only_pages':[x['page'] for x in p if x['vars'].get('I')=='T'],
 'pages_zero_tokens':[x['page'] for x in p if not any(y.page==x['page'] for y in l)],
 'loci_zero_tokens':sum(1 for x in l if not x.tokens),
 'loci_with_unreadable':sorted(set(x.page for x in l if x.flags['unread'] or x.flags['unread_any'])),
}
# paragraph structure
R['paragraphs']=dict(starts=sum(1 for x in l if x.flags['para_start']), ends=sum(1 for x in l if x.flags['para_end']))
json.dump(R,open(os.path.join(OUT,'structure.json'),'w'),indent=1)
for k in ['by_currier','by_hand','paragraphs','anomalies']:
    print(k,json.dumps(R[k],indent=1)[:2500])
print('SECTIONS'); 
for k,v in R['by_section'].items(): print(' ',k,v['pages'],v['loci'],v['tokens'],v['types'],v['ttr'])
print('HIGH ASCII',R['high_ascii_codes'])
print('CHAR A',list(R['char_freq']['A'].items())[:14])
print('CHAR B',list(R['char_freq']['B'].items())[:14])
