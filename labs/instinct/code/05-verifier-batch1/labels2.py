import re,json,html,random,statistics
from collections import Counter
random.seed(1)
rows=json.load(open('/workspace/voynich/tokens.json'))
labels=[r[4] for r in rows if r[2]=='L']; text=[r[4] for r in rows if r[2]!='L']
uniq=sorted(set(labels)); tc=Counter(text)
print('label tokens %d distinct %d = %.2f%% of %d tokens'%(len(labels),len(uniq),100*len(labels)/len(rows),len(rows)))
print('distinct labels also in running text: %d/%d (%.0f%%)'%(sum(1 for w in uniq if w in tc),len(uniq),100*sum(1 for w in uniq if w in tc)/len(uniq)))

iau=json.load(open('/workspace/voynich/star_names_raw.json'))
t=open('/workspace/voynich/wp_const88.html',encoding='utf-8',errors='replace').read()
trs=re.findall(r'<tr[^>]*>(.*?)</tr>',t,re.S)
consts=[];gens=[]
for r in trs:
    tds=re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S)
    cells=[re.sub(r'\[.*?\]','',html.unescape(re.sub(r'(?s)<[^>]*>','',c))).strip() for c in tds]
    if len(cells)>=5 and '/' in cells[0]:
        consts.append(re.sub(r'/.*$','',cells[0]).strip()); gens.append(re.sub(r'/.*$','',cells[3]).strip())
months=['ianuarius','februarius','martius','aprilis','maius','iunius','iulius','augustus','september','october','november','december']
zodiac=['aries','taurus','gemini','cancer','leo','virgo','libra','scorpius','sagittarius','capricornus','aquarius','pisces']
heads=['cor','cauda','caput','lucida','stella','oculus','humerus','pes','genu','manus','dorsum','venter','cornu','spina','lingua','dens','testa','clavus','umbo','vertex','cuspis','extremitas','pars','os','auris','nodus','palma']
latin_star=[h+' '+g for h in heads for g in gens]+['cor leonis','cor scorpii','cauda leonis','caput medusae','stella polaris','stella maris','regulus','spica','capella','arcturus','vindemiatrix','procyon','antecanis','lucida']
def norm(s):
    s=s.lower().replace('-',' ')
    s=re.sub(r'[^a-z ]','',s)
    return re.sub(r'\s+',' ',s).strip()
def toks(names):
    out=set()
    for n in names:
        n=norm(n)
        if not n: continue
        out.add(n.replace(' ',''))
        for w in n.split():
            if len(w)>=3: out.add(w)
    return out
lat_set=toks(latin_star)|toks(consts)|toks(gens)|toks(months)|toks(zodiac)
iau_set=toks(iau)
all_set=lat_set|iau_set
print('name strings: latin-star/constellation set %d, IAU star names %d, union %d'%(len(lat_set),len(iau_set),len(all_set)))
EVA=[('cth','ct'),('ckh','ck'),('cph','cp'),('cfh','cf'),('ch','c'),('sh','s'),('ii','i')]
def eva2lat(s):
    s=s.lower()
    for a,b in EVA: s=s.replace(a,b)
    return s.replace('y','i').replace('k','c').replace('v','u').replace('j','i')
def skel(s): return re.sub(r'[aeiouy]','',s)
def build_index(names):
    N=set(names); D=set()
    for n in names:
        for i in range(len(n)): D.add(n[:i]+n[i+1:])
    return N,D
def match1(s,N,D):
    if s in N or s in D: return True
    for i in range(len(s)):
        d=s[:i]+s[i+1:]
        if d in N or d in D: return True
    return False
for nm,sset in (('LATIN star/constellation/month set',lat_set),('IAU star names',iau_set)):
    N,D=build_index(sset)
    strict=[w for w in uniq if w in sset]
    permA=[w for w in uniq if eva2lat(w) in sset]
    permB=[w for w in uniq if len(skel(eva2lat(w)))>=2 and skel(eva2lat(w)) in {skel(x) for x in sset}]
    permC=[w for w in uniq if len(w)>=4 and match1(eva2lat(w),N,D)]
    print('\n== %s (%d names)'%(nm,len(sset)))
    print(' strict exact:',len(strict),strict[:12])
    print(' permissive A (translit exact):',len(permA),permA[:12])
    print(' permissive B (consonant skeleton):',len(permB),permB[:12])
    print(' permissive C (edit dist <=1):',len(permC),permC[:12])
    nulls=[]
    for tr in range(200):
        sh=[''.join(random.sample(list(w),len(w))) for w in uniq if len(w)>=4]
        nulls.append(sum(1 for w in sh if match1(eva2lat(w),N,D)))
    print(' null (shuffled labels, 200 trials): mean %.1f sd %.1f  vs observed %d'%(statistics.mean(nulls),statistics.pstdev(nulls),len(permC)))
