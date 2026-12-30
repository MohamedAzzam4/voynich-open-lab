"""Forward conditionals at different boundary types, plus a proper stratified heterogeneity test."""
import os, json
from collections import Counter, defaultdict
from ivtff2 import parse2

HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,'..','..','..','..','..'))
ZL=os.path.join(ROOT,'data','ZL3b-n.txt')
IT=os.path.join(ROOT,'data','IT2a-n.txt')
PROSE=('P','C','R')

def load(path,lang='B'):
    pages,recs=parse2(path)
    return [r for r in recs if r['ltype'] in PROSE and pages.get(r['page'],{}).get('L')==lang]

def main():
    res={}
    for tag,path in (('ZL3b',ZL),('IT2a',IT)):
        recs=load(path); R={}
        within=[]; cross_mid=[]; cross_end=[]; after_comma=[]; after_gap=[]
        prev=None
        for r in recs:
            for i in range(len(r['words'])-1):
                a,b=r['words'][i],r['words'][i+1]; s=r['seps'][i+1]
                within.append((a,b))
                if s=='comma': after_comma.append((a,b))
                elif s=='gap': after_gap.append((a,b))
            if prev is not None and prev['page']==r['page']:
                (cross_mid if prev['mark'] in '+&' else cross_end).append((prev['words'][-1],r['words'][0]))
            prev=r
        def fwd(ps, endings=('y','d','n','r','l','m','s','o')):
            out={}
            if not ps: return dict(base_qo=None,base_o=None,n=0,by_ending={})
            base_q=sum(1 for a,b in ps if b.startswith('qo'))/len(ps)
            base_o=sum(1 for a,b in ps if b.startswith('o') and not b.startswith('qo'))/len(ps)
            for e in endings:
                d=sum(1 for a,b in ps if a.endswith(e)); q=sum(1 for a,b in ps if a.endswith(e) and b.startswith('qo'))
                o=sum(1 for a,b in ps if a.endswith(e) and b.startswith('o') and not b.startswith('qo'))
                out[e]=dict(n=d,p_qo=q/d if d else None,lift_qo=(q/d)/base_q if d else None,p_o=o/d if d else None)
            return dict(base_qo=base_q,base_o=base_o,n=len(ps),by_ending=out)
        R['within']=fwd(within)
        R['cross_mid']=fwd(cross_mid)
        R['cross_end']=fwd(cross_end)
        R['after_comma']=fwd(after_comma)
        R['after_gap']=fwd(after_gap)
        # reverse direction: P(next ends -y | prev starts qo-) vs P(prev ends -y | next starts qo-)
        def back(ps):
            q=[b for a,b in ps if b.startswith('qo')]
            o=[b for a,b in ps if b.startswith('o') and not b.startswith('qo')]
            return dict(n_qo=len(q),py_qo=sum(a.endswith('y') for a,b in ps if b.startswith('qo'))/max(1,len(q)),
                        n_o=len(o),py_o=sum(a.endswith('y') for a,b in ps if b.startswith('o') and not b.startswith('qo'))/max(1,len(o)))
        def back2(ps):
            q=[a for a,b in ps if a.startswith('qo')]
            o=[a for a,b in ps if a.startswith('o') and not a.startswith('qo')]
            return dict(n_qo=len(q),py_qo=sum(b.endswith('y') for a,b in ps if a.startswith('qo'))/max(1,len(q)),
                        n_o=len(o),py_o=sum(b.endswith('y') for a,b in ps if a.startswith('o') and not a.startswith('qo'))/max(1,len(o)))
        R['direction']=dict(prev_ends_y_given_next_qo=back(within), next_ends_y_given_prev_qo=back2(within))
        # page-stratified heterogeneity of P(qo|prev=-y) across -y word types
        bypage=defaultdict(lambda: defaultdict(lambda:[0,0]))
        for r in recs:
            for a,b in zip(r['words'],r['words'][1:]):
                if a.endswith('y'):
                    cell=bypage[r['page']][a]; cell[0]+=1; cell[1]+=b.startswith('qo')
        chi2=0.0; df=0; ntok=0
        for pg,types in bypage.items():
            tot=sum(v[0] for v in types.values()); hit=sum(v[1] for v in types.values())
            if tot<20 or hit in (0,tot): continue
            p=hit/tot
            used=0
            for t,(nn,k) in types.items():
                if nn<3: continue
                chi2+=(k-nn*p)**2/(nn*p*(1-p)); used+=1; ntok+=nn
            df+=max(0,used-1)
        R['stratified_chi2']=dict(chi2=chi2,df=df,ratio=chi2/df if df else None,tokens=ntok)
        res[tag]=R
    print(json.dumps(res,indent=1,default=str))
main()
