import sys, os, json, csv, hashlib, re
sys.path.insert(0,'/workspace/voynich/scripts')
import ivtff
from collections import Counter, defaultdict

BASE='/workspace/voynich'
SRC=os.path.join(BASE,'raw','ZL3b-n.txt')
OUT=os.path.join(BASE,'out')

SECT={'A':'astronomical','B':'biological/balneological','C':'cosmological','H':'herbal',
      'P':'pharmaceutical','S':'marginal-stars','T':'text-only','Z':'zodiac','?':'unset'}

def nchars(tok):
    """character count of a token: @nnn; = 1 char, ligature content = its chars"""
    t=re.sub(r'@\d{3};','X',tok)
    return len(t)

header,pages,loci=ivtff.parse(SRC)
pages=ivtff.assign_page_comments(pages, SRC)
pinfo={p['page']:p for p in pages}

# effective page vars per locus (page vars + text tags, '@' = unset until tag)
rows=[]; tokrows=[]
gidx=0
for loc in loci:
    pv=pinfo[loc.page]['vars']
    def eff(key):
        v=pv.get(key,'?')
        if v=='@': v=None
        if key in loc.tags: v=loc.tags[key]
        return v if v else '?'
    L=eff('L'); H=eff('H')
    toks=loc.tokens
    rows.append(dict(page=loc.page, quire=pv.get('Q','?'), folio=pv.get('F','?'),
        pinq=pv.get('P','?'), bifolio=pv.get('B','?'), illus=pv.get('I','?'),
        sect=SECT.get(pv.get('I','?'),'?'), currier=L, hand=H, currier_hand=pv.get('C','?'),
        xvar=pv.get('X',''), num=loc.num, locator=loc.locator, ltype=loc.ltype,
        generic=loc.ltype[0], ntokens=len(toks),
        nchars=sum(nchars(t) for t in toks),
        unread=loc.flags['unread']+loc.flags['unread_any'], alt=loc.flags['alt'],
        lig=loc.flags['lig'], high=loc.flags['high'], uspace=loc.flags['uspace'],
        draw=loc.flags['draw'], para_start=loc.flags['para_start'], para_end=loc.flags['para_end'],
        text=loc.text, raw=loc.raw))
    for i,t in enumerate(toks,1):
        gidx+=1
        tokrows.append(dict(page=loc.page, num=loc.num, ltype=loc.ltype, sect=SECT.get(pv.get('I','?'),'?'),
            currier=L, hand=H, pos=i, gi=gidx, token=t,
            unread=1 if ('?' in t) else 0,
            alt=1 if loc.flags['alt'] else 0,
            high=1 if re.search(r'@\d{3};',t) else 0,
            nchars=nchars(t)))

os.makedirs(OUT,exist_ok=True)
with open(os.path.join(OUT,'zl3b_loci.tsv'),'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),delimiter='\t'); w.writeheader(); w.writerows(rows)
with open(os.path.join(OUT,'zl3b_tokens.tsv'),'w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(tokrows[0].keys()),delimiter='\t'); w.writeheader(); w.writerows(tokrows)

# ---------- stats ----------
def tokset(sel, strict=False):
    out=[]
    for r in rows:
        if not sel(r): continue
        if strict:
            out.extend(r['text'].split())  # placeholder, recomputed below
        else:
            out.extend([t for t in r['text'].split() if t])
    return out

# recompute token lists honouring separators: rebuild from loci
by_locus={}
for loc in loci:
    by_locus[(loc.page,loc.num)]=loc
def tokens_for(sel, strict=False):
    res=[]
    for r in rows:
        if not sel(r): continue
        loc=by_locus[(r['page'],r['num'])]
        toks=loc.tokens; seps=loc.seps
        if not strict:
            res.extend(toks)
        else:
            # merge across ',' only
            cur=[]; 
            if toks:
                cur=[toks[0]]
                for k,s in enumerate(seps):
                    if k+1<len(toks):
                        if s==',':
                            cur[-1]=cur[-1]+toks[k+1]
                        else:
                            cur.append(toks[k+1])
            res.extend(cur)
    return res

def profile(toks,label):
    c=Counter(toks)
    tot=len(toks)
    nchar=sum(nchars(t) for t in toks)
    d=dict(label=label,tokens=tot,types=len(c),chars=nchar,
           ttr=round(len(c)/tot,4) if tot else 0,
           mean_word_len=round(nchar/tot,3) if tot else 0,
           hapax=sum(1 for k,v in c.items() if v==1),
           top=c.most_common(10))
    return d

allt=tokens_for(lambda r: True)
pt=tokens_for(lambda r: r['generic']=='P')
stats={'source':SRC,'header':header,
  'pages_in_file':len(pages),'loci':len(loci),
  'locators':dict(Counter(l.locator for l in loci)),
  'types':dict(Counter(l.ltype for l in loci)),
  'generic':dict(Counter(l.ltype[0] for l in loci)),
  'all_text':profile(allt,'all loci'),
  'p_text':profile(pt,'P loci only'),
  'p_text_strict_uspace_merged':profile(tokens_for(lambda r: r['generic']=='P',strict=True),'P loci, uncertain spaces merged'),
  'currier':{}, 'hand':{}, 'section':{}, 'generic_by_currier':{}
}
for L in ['A','B','?']:
    sel=lambda r,L=L: r['currier']==L
    stats['currier'][L]=dict(pages=sum(1 for p in pages if (p['vars'].get('L') or '?')==L),
        loci=sum(1 for r in rows if sel(r)),
        profile=profile(tokens_for(sel),'Currier '+L),
        profile_P=profile(tokens_for(lambda r,L=L: r['currier']==L and r['generic']=='P'),'Currier %s, P only'%L))
for H in ['1','2','3','4','5','?']:
    sel=lambda r,H=H: r['hand']==H
    stats['hand'][H]=dict(pages=sum(1 for p in pages if (p['vars'].get('H') or '?')==H),
        loci=sum(1 for r in rows if sel(r)), profile=profile(tokens_for(sel),'hand '+H))
for S in sorted(set(r['sect'] for r in rows)):
    sel=lambda r,S=S: r['sect']==S
    stats['section'][S]=dict(pages=sum(1 for p in pages if SECT.get(p['vars'].get('I','?'),'?')==S),
        loci=sum(1 for r in rows if sel(r)), profile=profile(tokens_for(sel),S))
for L in ['A','B']:
    for S in sorted(set(r['sect'] for r in rows)):
        sel=lambda r,L=L,S=S: r['currier']==L and r['sect']==S
        t=tokens_for(sel)
        if t: stats['generic_by_currier'][L+'|'+S]=dict(tokens=len(t),types=len(set(t)),loci=sum(1 for r in rows if sel(r)))
stats['uncertainty']={
  'loci_with_alternatives':sum(1 for r in rows if r['alt']),
  'loci_with_unreadable':sum(1 for r in rows if r['unread']),
  'loci_with_ligature':sum(1 for r in rows if r['lig']),
  'loci_with_high_ascii':sum(1 for r in rows if r['high']),
  'loci_with_uncertain_space':sum(1 for r in rows if r['uspace']),
  'loci_with_drawing_intrusion':sum(1 for r in rows if r['draw']),
  'total_alternatives':sum(r['alt'] for r in rows),
  'total_unreadable_marks':sum(r['unread'] for r in rows),
  'total_ligatures':sum(r['lig'] for r in rows),
  'total_high_ascii':sum(r['high'] for r in rows),
  'total_uncertain_spaces':sum(r['uspace'] for r in rows),
  'paragraphs_started':sum(r['para_start'] for r in rows),
}
stats['pages_without_text']=[p['page'] for p in pages if not any(r['page']==p['page'] for r in rows)]
stats['pages_without_currier']=[p['page'] for p in pages if p['vars'].get('L') in (None,'@')]
json.dump(stats,open(os.path.join(OUT,'stats.json'),'w'),indent=1)
print(json.dumps({k:v for k,v in stats.items() if k in ('pages_in_file','loci','generic','all_text','p_text','p_text_strict_uspace_merged','uncertainty')},indent=1)[:4000])
