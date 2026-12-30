"""Transcription robustness sweep: recompute a fixed set of statistics on every independent
IVTFF transcription at voynich.nu/data and see which laws survive."""
import re, math, collections, random, json
import numpy as np

FILES={'IT2a':'IT2a-n.txt','ZL3b':'t_ZL3b-n.txt','RF1b':'tr_RF1b-e.txt','VT0e':'tr_VT0e-n.txt',
       'CD2a':'tr_CD2a-n.txt','FG2a':'tr_FG2a-n.txt','GC2a':'tr_GC2a-n.txt'}
GL=['cth','ckh','cph','cfh','sch','tsh','sh','ch','a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','v','x','y','z']
GL=sorted(GL,key=len,reverse=True)
def tok(w):
    out=[];i=0
    while i<len(w):
        for g in GL:
            if w.startswith(g,i): out.append(g); i+=len(g); break
        else: i+=1
    return out
def load(path):
    folios=collections.OrderedDict()
    for L in open(path,encoding='utf-8',errors='replace'):
        m=re.match(r'^<([^>]*)>(.*)$',L.rstrip('\n'))
        if not m: continue
        tag,body=m.group(1),m.group(2)
        parts=tag.split(',')
        if len(parts)<2: continue
        code=parts[1]
        if not any(c in code for c in 'PCR'): continue
        body=re.sub(r'<[^>]*>','',body)
        body=re.sub(r'@\d+;','',body); body=re.sub(r'\{[^}]*\}','',body)
        body=body.replace('?','').replace('!','').strip()
        if not body: continue
        ws=[]
        for w in re.split(r'[.,;=\s]+',body):
            g=tok(w)
            if g: ws.append(tuple(g))
        if ws: folios.setdefault(parts[0].split('.')[0],[]).append(ws)
    return folios

def mi(xs,ys):
    n=len(xs); cx=collections.Counter(xs); cy=collections.Counter(ys); cxy=collections.Counter(zip(xs,ys))
    s=0.0
    for (a,b),c in cxy.items():
        s+= (c/n)*math.log2((c*n)/(cx[a]*cy[b]))
    return s

def stats(F):
    lines=[[w for w in line if w] for fl in F.values() for line in fl]
    lines=[l for l in lines if len(l)>1]
    pairs=[(a[-1],b[0]) for l in lines for a,b in zip(l,l[1:])]
    last=[p[0] for p in pairs]; first=[p[1] for p in pairs]
    obs=mi(last,first)
    rng=random.Random(1); null=[]
    for _ in range(60):
        sh=[]
        for l in lines:
            l2=l[:]; rng.shuffle(l2)
            sh+= [(a[-1],b[0]) for a,b in zip(l2,l2[1:])]
        null.append(mi([p[0] for p in sh],[p[1] for p in sh]))
    null=np.array(null)
    r={}
    r['n_tokens']=sum(len(l) for l in lines)
    r['boundary_MI']=obs; r['boundary_MI_null']=float(null.mean())
    r['boundary_MI_z']=float((obs-null.mean())/null.std()) if null.std()>0 else float('nan')
    # sandhi: KL(P(next initial | prev final) || P(next initial))
    ci=collections.Counter(first); n=len(first)
    cond=collections.defaultdict(collections.Counter)
    for a,b in pairs: cond[a][b]+=1
    kl=0.0; tot=0
    for a,cc in cond.items():
        m=sum(cc.values()); tot+=m
        for b,c in cc.items():
            p=c/m; q=ci[b]/n
            kl+=(m/tot)*p*math.log2(p/q)
    r['sandhi_KL']=kl
    # -y before qo-
    yw=[(a,b) for l in lines for a,b in zip(l,l[1:]) if a[-1]=='y']
    r['y_then_qo_within']=sum(1 for a,b in yw if b[0]=='q' and len(b)>1 and b[1]=='o')
    r['y_total_within']=len(yw)
    cross=0; crossq=0
    for fl in F.values():
        for i in range(len(fl)-1):
            if fl[i] and fl[i][-1] and fl[i][-1][-1]=='y':
                cross+=1
                if fl[i+1] and fl[i+1][0][0]=='q' and len(fl[i+1][0])>1 and fl[i+1][0][1]=='o': crossq+=1
    r['y_then_qo_cross']=crossq; r['y_total_cross']=cross
    # lag-1 self repeats
    allp=[(a,b) for l in lines for a,b in zip(l,l[1:])]
    r['selfrepeat']=sum(1 for a,b in allp if a==b)/len(allp)
    # repeated 4-grams
    g4=collections.Counter(tuple(l[i:i+4]) for l in lines for i in range(len(l)-3))
    r['repeated_4grams']=sum(1 for v in g4.values() if v>1)
    r['total_4grams']=sum(g4.values())
    # line-final endings
    ends=['am','ry','om','ly','an','ls']
    fin=[l[-1] for l in lines if l]; non=[w for l in lines for w in l[:-1]]
    r['linefinal_n']=len(fin)
    for e in ends:
        a=sum(1 for w in fin if ''.join(w).endswith(e))/len(fin)
        b=sum(1 for w in non if ''.join(w).endswith(e))/max(1,len(non))
        r['lf_'+e]=(a,b)
    # morphology: stems carrying >=2 distinct endings
    suf=['aiin','ain','dy','ol','or','y','ey','al','ar']
    stems=collections.defaultdict(set)
    for l in lines:
        for w in l:
            s=''.join(w)
            for x in suf:
                if s.endswith(x) and len(s)>len(x):
                    stems[s[:-len(x)]].add(x); break
    r['stems_multi']=sum(1 for v in stems.values() if len(v)>=2)/max(1,len(stems))
    r['n_stems']=len(stems)
    # page dialect: between-page variance of 'e' share vs binomial
    sh=[]
    for fl in F.values():
        ws=[w for l in fl for w in l]
        if len(ws)<100: continue
        c=sum(1 for w in ws for g in w if g=='e'); n=sum(len(w) for w in ws)
        sh.append((c,n))
    p=sum(c for c,n in sh)/sum(n for c,n in sh)
    obs_sd=np.std([c/n for c,n in sh])
    exp_sd=math.sqrt(p*(1-p)/np.mean([n for c,n in sh]))
    r['page_e_share']=p; r['page_e_sd']=float(obs_sd); r['page_e_sd_binomial']=float(exp_sd)
    return r

out={}
for k,f in FILES.items():
    try:
        F=load(f); r=stats(F); out[k]=r
        print("%-5s tokens %6d  MI %.4f (null %.4f, z %.1f)  sandhiKL %.4f  y>qo %d/%d within, %d/%d cross  selfrep %.4f  rep4 %d/%d  stems_multi %.3f  page_e %.3f (sd %.4f vs bin %.4f)"%(
            k,r['n_tokens'],r['boundary_MI'],r['boundary_MI_null'],r['boundary_MI_z'],r['sandhi_KL'],
            r['y_then_qo_within'],r['y_total_within'],r['y_then_qo_cross'],r['y_total_cross'],
            r['selfrepeat'],r['repeated_4grams'],r['total_4grams'],r['stems_multi'],r['page_e_share'],r['page_e_sd'],r['page_e_sd_binomial']))
        print("      line-final (share at line end vs elsewhere): "+"  ".join("%s %.2f/%.2f"%(e,r['lf_'+e][0],r['lf_'+e][1]) for e in ['am','ry','om','ly','an','ls']))
    except Exception as ex:
        print(k,"FAILED",ex)
json.dump(out,open('robust.json','w'),indent=1,default=str)
