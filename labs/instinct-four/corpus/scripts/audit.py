import sys,re,json,os
sys.path.insert(0,'/workspace/voynich/scripts'); import ivtff
RAW='/workspace/voynich/raw'
files=['ZL3b-n.txt','IT2a-n.txt','VT0e-n.txt','RF1b-e.txt','GC2a-n.txt','CD2a-n.txt','FG2a-n.txt']
report={}
for fn in files:
    path=os.path.join(RAW,fn)
    raw=open(path,encoding='latin-1').read().split('\n')
    issues={'bad_first_char':[], 'lead_or_trail_sep':[], 'double_sep':[],
            'unbalanced_bracket':[], 'unclosed_comment':[], 'bad_atcode':[],
            'num_not_monotonic':[], 'num_not_starting_at_1':[],
            'continuation_mismatch':[], 'bad_locus_code':[], 'bad_high_ascii':[]}
    cur=None; lastnum={}; prev_ends_slash=False
    for i,line in enumerate(raw,1):
        line=line.rstrip('\r')
        if not line: 
            prev_ends_slash=False; continue
        c=line[0]
        if c not in '#</':
            issues['bad_first_char'].append(i)
        if c=='/' and not prev_ends_slash:
            issues['continuation_mismatch'].append(i)
        prev_ends_slash=line.endswith('/')
        if c=='<':
            m=ivtff.LOCUS_RE.match(line)
            if m:
                page,num,code,txt=m.group(1),int(m.group(2)),m.group(3),m.group(4)
                cur=page
                if len(code.split(';')[0])!=3: issues['bad_locus_code'].append((i,code))
                if num<1 or num>999: issues['num_not_monotonic'].append((i,num))
                if page not in lastnum:
                    if num!=1: issues['num_not_starting_at_1'].append((i,page,num))
                else:
                    if num<=lastnum[page]: issues['num_not_monotonic'].append((i,page,num,lastnum[page]))
                lastnum[page]=num
                t=txt.rstrip()
                if t and (t[0] in '.,' or t[-1] in '.,'):
                    issues['lead_or_trail_sep'].append((i,page,num,t[:20]))
                if re.search(r'(?<!<)[.,][.,]',t) or '<->\\.' in t or ',<->' in t:
                    issues['double_sep'].append((i,page,num))
        if line.count('[')!=line.count(']'): issues['unbalanced_bracket'].append(i)
        if line.count('{')!=line.count('}'): issues['unbalanced_bracket'].append(i)
        if line.count('<!')!=line.count('>'):
            pass
        for m in re.finditer(r'@(\d{1,3});',line):
            if not (128<=int(m.group(1))<=255): issues['bad_high_ascii'].append((i,m.group(0)))
    # paragraph balance
    h,p,l=ivtff.parse(path)
    ps=sum(1 for x in l if x.flags['para_start']); pe=sum(1 for x in l if x.flags['para_end'])
    report[fn]=dict(loci=len(l),paragraph_starts=ps,paragraph_ends=pe,
        issues={k:(len(v),v[:5]) for k,v in issues.items() if v})
print(json.dumps(report,indent=1))
# VT0e paragraph markers check
for fn in files:
    s=open(os.path.join(RAW,fn),encoding='latin-1').read()
    print(fn,'<%> count:',s.count('<%>'),'<$> count:',s.count('<$>'))
json.dump(report,open('/workspace/voynich/out/audit.json','w'),indent=1)
