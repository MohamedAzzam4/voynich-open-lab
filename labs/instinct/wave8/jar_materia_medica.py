"""Pre-registered test: the 40 jar inscriptions against a period materia medica lemma list.
Design fixed in lane_labels/report.md section 7 before this script ran."""
import re, html, json, random, sys, statistics
from collections import Counter, defaultdict
sys.path.insert(0,'voynich-open-lab/labs/instinct/wave4/labels')
from ivtff import parse
random.seed(20261230)
EVA=set('acdefghiklmnopqrsty')   # single-glyph EVA letters (ch/sh/cth/... are letter pairs here)

# ---------- lemma list ----------
def celt_names():
    raw=open('mm/celt.html',encoding='utf-8',errors='replace').read()
    i=raw.find('Chapters of the Text'); j=raw.find('</ol>',i)
    sec=raw[i:j]
    lis=re.findall(r'<li[^>]*>(.*?)</li>', sec, flags=re.S)
    out=[]
    for x in lis:
        s=re.sub(r'<[^>]+>',' ',x); s=html.unescape(s); s=re.sub(r'\s+',' ',s).strip()
        pre=s.split(':')[0]
        for tok in re.split(r'[,;]', pre):
            tok=tok.strip().strip('.')
            if re.fullmatch(r'[A-Za-z]{3,20}', tok): out.append(tok.lower())
    return out
def msu_names():
    raw=open('mm/ci_toc.html',encoding='utf-8',errors='replace').read()
    t=re.sub(r'<[^>]+>',' ',raw); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
    return [m.group(1).strip().lower() for m in re.finditer(r'\bDe ([a-z][a-z ]{2,40}?)(?= [A-Z]|\d)', t)]

lemmas=sorted(set(celt_names())|set(msu_names()))
print('lemma list: %d names (%d CELT + %d MSU ToC, union)'%(len(lemmas),len(set(celt_names())),len(set(msu_names()))))

def norm_permissive(w):
    w=w.lower().replace('u','o').replace('c','k')
    return ''.join(c for c in w if c in EVA)
VOW=set('aeiouy')
def skel(w): return ''.join(c for c in w if c not in VOW)

def forms(w):
    return {'S1_strict':w.lower(), 'S2_perm':norm_permissive(w), 'S3_skel':skel(norm_permissive(w))}

# ---------- jar words, two witnesses ----------
def jars(path):
    pages,loci=parse(path)
    d={}
    for l in loci:
        if l['ltype']=='L' and l['subtype']=='c' and len(l['tokens'])==1:
            d[(l['page'],l['locus'])]=l['tokens'][0]
    return d
zl=jars('voynich-open-lab/data/ZL3b-n.txt'); it=jars('voynich-open-lab/data/IT2a-n.txt')
print('jar loci: ZL %d, IT %d'%(len(zl),len(it)))
stable={};
for k,v in zl.items():
    stable[k]= (it.get(k)==v)
print('identical reading in both witnesses: %d/%d'%(sum(stable.values()),len(stable)))

usable={k:v for k,v in zl.items() if '?' not in v}
print('usable jar words (no uncertain glyph): %d'%len(usable))

# ---------- matching ----------
def matches(words, lemmas, scheme, prefix=None):
    L=set()
    for w in lemmas:
        f=forms(w)[scheme]
        if f: L.add(f[:prefix] if prefix else f)
    hits=[]
    for k,w in words.items():
        f=forms(w)[scheme]
        if not f: continue
        key=f[:prefix] if prefix else f
        if key in L: hits.append((k,w,key))
    return hits

results={}
for scheme in ('S1_strict','S2_perm','S3_skel'):
    h=matches(usable, lemmas, scheme)
    results[scheme]={'hits':h,'n':len(h)}
    print('\n%s: %d hits'%(scheme,len(h)))
    for x in h[:10]: print('   ',x)

# ---------- nulls ----------
def shuffle_letters(ws):
    out=[]
    for w in ws:
        ch=list(w); random.shuffle(ch); out.append(''.join(ch))
    return out
def random_vocab(ws):
    alpha=Counter(c for w in ws for c in w)
    chars=list(alpha); wt=[alpha[c] for c in chars]
    out=[]
    for w in ws:
        out.append(''.join(random.choices(chars,weights=wt,k=len(w))))
    return out

nulls={}
for scheme in ('S1_strict','S2_perm','S3_skel'):
    for name,gen in (('shuffle',shuffle_letters),('random_vocab',random_vocab)):
        cnt=[]
        for _ in range(300):
            cnt.append(len(matches(usable, gen(lemmas), scheme)))
        nulls['%s|%s'%(scheme,name)]={'mean':round(statistics.mean(cnt),3),'p95':sorted(cnt)[285],'max':max(cnt)}
        print('null %-10s %-13s mean %.2f  p95 %d  max %d'%(scheme,name,statistics.mean(cnt),sorted(cnt)[285],max(cnt)))

json.dump({'lemma_count':len(lemmas),'lemmas':lemmas,'results':results,'nulls':nulls,
           'stable':{f'{k[0]}.{k[1]}':v for k,v in stable.items()},
           'jar_words':{f'{k[0]}.{k[1]}':v for k,v in zl.items()},
           'it_jar_words':{f'{k[0]}.{k[1]}':v for k,v in it.items()}},
          open('lane_labels/jar_mm_results.json','w'),indent=1)
open('lane_labels/tables/materia_medica_lemmas.txt','w').write('\n'.join(lemmas))
print('\nwrote jar_mm_results.json and tables/materia_medica_lemmas.txt')

# ---------- added after seeing that exact matching has no power (null = 0) ----------
def lev1(a,b):
    if a==b: return True
    la,lb=len(a),len(b)
    if abs(la-lb)>1: return False
    if la==lb:
        return sum(1 for x,y in zip(a,b) if x!=y)==1
    if la>lb: a,b=b,a; la,lb=lb,la
    i=j=0; diff=0
    while i<la and j<lb:
        if a[i]==b[j]: i+=1; j+=1
        else:
            diff+=1; j+=1
            if diff>1: return False
    return True

def fuzzy_hits(words, lemmas, prefix=None):
    L=[]
    for w in lemmas:
        f=forms(w)['S2_perm']
        if not f: continue
        L.append(f[:prefix] if prefix else f)
    out=[]
    for k,w in words.items():
        f=forms(w)['S2_perm']
        if not f: continue
        if prefix:
            if len(f)>=prefix and f[:prefix] in L: out.append((k,w,f[:prefix]))
        else:
            for x in L:
                if lev1(f,x): out.append((k,w,x)); break
    return out

print('\n--- fuzzy extensions (reported with their own nulls) ---')
for label,kw in (('S4_lev1',{}),('S5_prefix4',{'prefix':4})):
    h=fuzzy_hits(usable,lemmas,**kw)
    print('%s: %d hits'%(label,len(h)))
    for x in h[:12]: print('   ',x)
    for name,gen in (('shuffle',shuffle_letters),('random_vocab',random_vocab)):
        cnt=[len(fuzzy_hits(usable,gen(lemmas),**kw)) for _ in range(200)]
        print('   null %-13s mean %.2f  p95 %d  max %d'%(name,statistics.mean(cnt),sorted(cnt)[189],max(cnt)))
    results[label]={'hits':h,'n':len(h)}
    nulls[label+'|shuffle']={'mean':round(statistics.mean([len(fuzzy_hits(usable,shuffle_letters(lemmas),**kw)) for _ in range(100)]),2)}
json.dump({'lemma_count':len(lemmas),'lemmas':lemmas,'results':results,'nulls':nulls,
           'stable':{f'{k[0]}.{k[1]}':v for k,v in stable.items()},
           'jar_words':{f'{k[0]}.{k[1]}':v for k,v in zl.items()},
           'it_jar_words':{f'{k[0]}.{k[1]}':v for k,v in it.items()}},
          open('lane_labels/jar_mm_results.json','w'),indent=1)
print('rewrote jar_mm_results.json')
