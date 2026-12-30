"""Is the line break a linguistic boundary or a visual one? And the 2x2 constraint test."""
import os, json
from collections import Counter, defaultdict
from ivtff2 import parse2

HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,'..','..','..','..','..'))
ZL=os.path.join(ROOT,'data','ZL3b-n.txt')
IT=os.path.join(ROOT,'data','IT2a-n.txt')
PROSE=('P','C','R'); GAL=('p','t','k','f')

def load(path,lang='B'):
    pages,recs=parse2(path)
    return [r for r in recs if r['ltype'] in PROSE and pages.get(r['page'],{}).get('L')==lang]

def main():
    res={}
    for tag,path in (('ZL3b',ZL),('IT2a',IT)):
        recs=load(path); R={}
        # 1. onset distribution by separator before the word
        bys=defaultdict(Counter); n=Counter()
        for r in recs:
            for w,s in zip(r['words'],r['seps']):
                n[s]+=1; bys[s][w[0]]+=1
        R['onset_by_sep']={s:{g:bys[s][g]/n[s] for g in 'otpkfdycs'} for s in bys}
        R['n_by_sep']=dict(n)
        R['gallows_by_sep']={s:sum(bys[s][g] for g in GAL)/n[s] for s in bys}
        # 2. sandhi within line, split by separator before the next word
        for sepname in ('space','comma','gap'):
            d=Counter()
            for r in recs:
                for a,b,s in zip(r['words'],r['words'][1:],r['seps'][1:]):
                    if s!=sepname: continue
                    if b.startswith('qo'): d['qo']+=1; d['yqo']+=a.endswith('y')
                    elif b.startswith('o'): d['o']+=1; d['yo']+=a.endswith('y')
            R['sandhi_by_sep_'+sepname]=dict(n_qo=d['qo'], p_y_given_qo=d['yqo']/d['qo'] if d['qo'] else None,
                                             n_o=d['o'], p_y_given_o=d['yo']/d['o'] if d['o'] else None)
        # 3. 2x2: constraint on prev (line-final) vs next (line-final)
        W_both_free=[]; W_next_final=[]; X=[]
        prev=None
        for r in recs:
            w=r['words']
            for i in range(len(w)-1):
                a,b=w[i],w[i+1]
                (W_next_final if i+1==len(w)-1 else W_both_free).append((a,b))
            if prev is not None and prev['page']==r['page']:
                X.append((prev['words'][-1],w[0]))
            prev=r
        def gap(ps):
            q=o=yq=yo=0
            for a,b in ps:
                if b.startswith('qo'): q+=1; yq+=a.endswith('y')
                elif b.startswith('o'): o+=1; yo+=a.endswith('y')
            return dict(n_qo=q,p_y_given_qo=yq/q if q else None,n_o=o,p_y_given_o=yo/o if o else None,
                        gap=((yq/q)-(yo/o))*100 if q and o else None)
        R['twobytwo']=dict(both_free=gap(W_both_free), next_is_line_final=gap(W_next_final), crossing=gap(X))
        # 4. page-stratified heterogeneity among -y types (n>=20)
        bytype=defaultdict(lambda:[0,0])
        bypage=defaultdict(lambda: defaultdict(lambda:[0,0]))
        for r in recs:
            for a,b in zip(r['words'],r['words'][1:]):
                if a.endswith('y'):
                    bytype[a][0]+=1; bytype[a][1]+=b.startswith('qo')
                    bypage[r['page']][a][0]+=1; bypage[r['page']][a][1]+=b.startswith('qo')
        # within-page deviation of each type's rate from its page rate
        obs=0.0; exp=0.0; toks=0
        for pg,types in bypage.items():
            tot=sum(v[0] for v in types.values()); hit=sum(v[1] for v in types.values())
            if tot<20: continue
            p=hit/tot
            for t,(nn,k) in types.items():
                if nn<5: continue
                obs+=nn*((k/nn)-p)**2; exp+=nn*p*(1-p); toks+=nn
        R['page_stratified_heterogeneity']=dict(obs_var=obs/toks, binom_var=exp/toks, ratio=obs/exp if exp else None, tokens=toks)
        res[tag]=R
    print(json.dumps(res,indent=1,default=str))

main()
