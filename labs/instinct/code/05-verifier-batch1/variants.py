import re
from collections import Counter
PATH='/workspace/voynich/ZL3b-n.txt'
lines=[l.rstrip('\n') for l in open(PATH,encoding='utf-8',errors='replace')]
TAG=re.compile(r'^<([^>]*)>')

def build(split_comma=True, keep_alt=False, strip_uncertain=True, keep_digits=False, drop_hyphen_join=False):
    toks=[]; toksP=[]
    for line in lines:
        if not line.startswith('<'): continue
        m=TAG.match(line); tag=m.group(1); rest=line[m.end():]
        locus=tag.split(',')[1] if ',' in tag else ''
        typ=re.match(r'^[@+=*&]([A-Za-z])',locus)
        typ=typ.group(1) if typ else '?'
        s=re.sub(r'<[^>]*>','',rest)
        def altfn(m):
            c=m.group(1)
            return c.replace(':','') if keep_alt else c.split(':')[0]
        s=re.sub(r'\[([^\]]*)\]',altfn,s)
        s=s.replace('{','').replace('}','')
        s=re.sub(r'@\d+;?','',s)
        if strip_uncertain: s=s.replace('?','').replace('!','').replace('*','')
        if not keep_digits: s=re.sub(r'\d','',s)
        seps='.,' if split_comma else '.'
        for ch in seps: s=s.replace(ch,' ')
        s=s.replace('-',' ')
        for w in s.split():
            w=re.sub(r'[^a-z]','',w)
            if w:
                toks.append(w)
                if typ=='P': toksP.append(w)
    return toks,toksP

def rep(name,**kw):
    t,p=build(**kw)
    print(f"{name:45s} tokens={len(t):6d} types={len(set(t)):5d} daiin_all={t.count('daiin'):4d} daiin_P={p.count('daiin'):4d} prefix_daiin={sum(1 for w in t if w.startswith('daiin'))}")

rep('base: split ., strip uncertain, alt=first')
rep('no comma split', split_comma=False)
rep('keep both alternatives (concat)', keep_alt=True)
rep('keep ?!* as chars then strip nonletters', strip_uncertain=False)
rep('keep digits', keep_digits=True)
