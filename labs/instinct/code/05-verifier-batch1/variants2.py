import re
from collections import Counter
PATH='/workspace/voynich/ZL3b-n.txt'
lines=[l.rstrip('\n') for l in open(PATH,encoding='utf-8',errors='replace')]
TAG=re.compile(r'^<([^>]*)>')

def parse(expand_alt=False, split_comma=True):
    toks=[]
    for line in lines:
        if not line.startswith('<'): continue
        m=TAG.match(line); rest=line[m.end():]
        s=re.sub(r'<[^>]*>','',rest)
        if expand_alt:
            s=re.sub(r'\[([^\]]*)\]',lambda m:' '.join(m.group(1).split(':')),s)
        else:
            s=re.sub(r'\[([^\]]*)\]',lambda m:m.group(1).split(':')[0],s)
        s=s.replace('{','').replace('}','').replace('?','').replace('!','').replace('*','')
        s=re.sub(r'@\d+;?','',s)
        s=re.sub(r'\d','',s)
        for ch in ('.,' if split_comma else '.'):
            s=s.replace(ch,' ')
        s=s.replace('-',' ')
        for w in s.split():
            w=re.sub(r'[^a-z]','',w)
            if w: toks.append(w)
    return toks

t=parse(expand_alt=True); print('expand both alternatives: tokens=%d types=%d daiin=%d'%(len(t),len(set(t)),t.count('daiin')))
t2=parse(expand_alt=True,split_comma=False); print('expand alt + no comma split: tokens=%d daiin=%d'%(len(t2),t2.count('daiin')))

# raw string standalone occurrences in file bodies
raw=''.join(lines)
print('raw standalone "daiin" in file (word-boundary):',len(re.findall(r'(?<![a-z])daiin(?![a-z])',raw)))
print('raw substring "daiin" in file:',raw.count('daiin'))

# daiin counts by locus type
cnt=Counter()
for line in lines:
    if not line.startswith('<'): continue
    m=TAG.match(line); tag=m.group(1); rest=line[m.end():]
    locus=tag.split(',')[1] if ',' in tag else ''
    mm=re.match(r'^[@+=*&]([A-Za-z])',locus); typ=mm.group(1) if mm else '?'
    s=re.sub(r'<[^>]*>','',rest)
    s=re.sub(r'\[([^\]]*)\]',lambda m:m.group(1).split(':')[0],s)
    s=s.replace('{','').replace('}','').replace('?','').replace('!','').replace('*','')
    s=re.sub(r'@\d+;?','',s); s=re.sub(r'\d','',s)
    for ch in '.,': s=s.replace(ch,' ')
    for w in s.split():
        w=re.sub(r'[^a-z]','',w)
        if w=='daiin': cnt[typ]+=1
print('daiin by locus type:',dict(cnt),'sum',sum(cnt.values()))
