import re, json, sys
from collections import Counter, defaultdict

PATH='/workspace/voynich/ZL3b-n.txt'
TAG=re.compile(r'^<([^>]*)>')
INLINE=re.compile(r'<[^>]*>')
ALT=re.compile(r'\[([^\]]*)\]')

def clean(s):
    s=INLINE.sub('',s)
    def alt(m):
        c=m.group(1)
        # take preferred reading before ':'
        c=c.split(':')[0]
        return c
    s=ALT.sub(alt,s)
    s=s.replace('{','').replace('}','')
    s=re.sub(r'@\d+;?','',s)
    s=s.replace('?','').replace('!','').replace('*','')
    s=re.sub(r'\d','',s)
    return s

rows=[]  # (folio, lineref, loctype, word)
for line in open(PATH,encoding='utf-8',errors='replace'):
    line=line.rstrip('\n')
    if not line.startswith('<'): continue
    m=TAG.match(line)
    tag=m.group(1); rest=line[m.end():]
    parts=tag.split(',')
    folio=parts[0]
    locus=parts[1] if len(parts)>1 else ''
    if '.' in folio:  # e.g. <fRos.110,/L0>
        folio=folio.split('.')[0]
    # locus like @P0, +Pb, &Lz, =Pt
    mm=re.match(r'^([@+=*&])([A-Za-z])([A-Za-z]?)',locus)
    if mm:
        cont, typ, sub = mm.group(1), mm.group(2), mm.group(3)
    else:
        cont, typ, sub = '', '?', ''
    txt=clean(rest)
    txt=txt.replace('.',' ').replace(',',' ')
    txt=txt.replace('-',' ')
    for w in txt.split():
        w=re.sub(r"[^a-z]",'',w)
        if w:
            rows.append((folio,cont,typ,sub,w))

json.dump(rows,open('/workspace/voynich/tokens.json','w'))

words=[r[4] for r in rows]
print('total tokens (all loci):',len(words))
print('types:',len(set(words)))
bytype=defaultdict(int)
for r in rows: bytype[r[2]]+=1
print('tokens by locus type:',dict(sorted(bytype.items(),key=lambda x:-x[1])))
P=[r[4] for r in rows if r[2]=='P']
print('P-only tokens:',len(P),'types:',len(set(P)))
print('daiin exact all:',words.count('daiin'))
print('daiin exact P:',P.count('daiin'))
print('daiin substring all:',sum(w.count('daiin') for w in words))
print('tokens starting daiin:',sum(1 for w in words if w.startswith('daiin')))
print('top20:',Counter(words).most_common(20))
print('char inv:',sorted(set(''.join(words))))
