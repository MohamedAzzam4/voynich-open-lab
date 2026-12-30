"""How much of the boundary state survives each kind of interruption?"""
import os, json
from collections import Counter
from ivtff2 import parse2

HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,'..','..','..','..','..'))
ZL=os.path.join(ROOT,'data','ZL3b-n.txt')
IT=os.path.join(ROOT,'data','IT2a-n.txt')
PROSE=('P','C','R')

def load(path,lang='B'):
    pages,recs=parse2(path)
    return pages,[r for r in recs if r['ltype'] in PROSE and pages.get(r['page'],{}).get('L')==lang]

def main():
    out={}
    for tag,path in (('ZL3b',ZL),('IT2a',IT)):
        pages,recs=load(path); R={}
        buckets={}
        prev=None
        for r in recs:
            for i,w in enumerate(r['words']):
                if i==0:
                    b='page' if prev is None or prev['page']!=r['page'] else 'linebreak'
                    p=prev['words'][-1] if (prev is not None and prev['page']==r['page']) else None
                else:
                    b=r['seps'][i]; p=r['words'][i-1]
                if p is not None:
                    buckets.setdefault(b,[]).append((p,w))
            prev=r
        def stat(ps):
            n=len(ps); bq=sum(1 for a,b in ps if b.startswith('qo'))/n
            d=sum(1 for a,b in ps if a.endswith('y')); q=sum(1 for a,b in ps if a.endswith('y') and b.startswith('qo'))
            return dict(n=n,base_qo=bq,p_qo_given_y=q/d if d else None,lift=(q/d)/bq if d and bq else None)
        base=stat(buckets['space'])
        R['space']=base
        for b in ('linebreak','page','comma','gap'):
            if b in buckets:
                s=stat(buckets[b]); s['survival']=((s['lift']-1)/(base['lift']-1)) if s.get('lift') and base['lift']!=1 else None
                R[b]=s
        # ligature check: does any transcription write y and q inside one token?
        allw=[w for r in recs for w in r['words']]
        R['yq_inside_token']=sum(1 for w in allw if 'yq' in w)
        R['qy_inside_token']=sum(1 for w in allw if 'qy' in w)
        # same check on the whole manuscript, every locus type
        pages2,recs2=parse2(path)
        allw2=[w for r in recs2 for w in r['words']]
        R['yq_inside_token_all_loci']=sum(1 for w in allw2 if 'yq' in w)
        R['tokens_all']=len(allw2)
        out[tag]=R
    print(json.dumps(out,indent=1))
main()
