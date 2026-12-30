"""Extra constraints: position-2 recovery, glyph-vs-word decomposition control, section stability, ending gradient."""
import os, json, math, random
from collections import Counter, defaultdict
from ivtff2 import parse2

HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,'..','..','..','..','..'))
ZL=os.path.join(ROOT,'data','ZL3b-n.txt')
IT=os.path.join(ROOT,'data','IT2a-n.txt')
PROSE=('P','C','R')

def load(path,lang='B'):
    pages,recs=parse2(path)
    return pages,[r for r in recs if r['ltype'] in PROSE and pages.get(r['page'],{}).get('L')==lang]

def fwd(ps):
    n=len(ps); bq=sum(1 for a,b in ps if b.startswith('qo'))/n
    d=sum(1 for a,b in ps if a.endswith('y')); q=sum(1 for a,b in ps if a.endswith('y') and b.startswith('qo'))
    return dict(n=n,base_qo=bq,p_qo_given_y=q/d if d else None,lift=(q/d)/bq if d and bq else None,n_y=d)

def mi(xs,ys):
    n=len(xs); j=Counter(zip(xs,ys)); px=Counter(xs); py=Counter(ys)
    return sum((c/n)*math.log2((c/n)/((px[x]/n)*(py[y]/n))) for (x,y),c in j.items())

def main():
    res={}
    for tag,path in (('ZL3b',ZL),('IT2a',IT)):
        pages,recs=load(path); R={}
        # 1. pair 2->3 of line, forward
        p23=[(r['words'][1],r['words'][2]) for r in recs if len(r['words'])>=3]
        R['pair23']=fwd(p23)
        # 2. first pair of line for reference
        p12=[(r['words'][0],r['words'][1]) for r in recs if len(r['words'])>=2]
        R['pair12']=fwd(p12)
        # 3. decomposition: is the word-level dependence generic bigram structure?
        within=[(a,b) for r in recs for a,b in zip(r['words'],r['words'][1:]) if len(a)>=3]
        rng=random.Random(3)
        last=[(a[-1],b) for a,b in within]
        other=[(a[rng.randrange(len(a)-1)],b) for a,b in within]   # a non-final glyph of the same word
        m_last=mi([x for x,_ in last],[y for _,y in last])
        m_other=mi([x for x,_ in other],[y for _,y in other])
        m_last_onset=mi([x for x,_ in last],[y[0] for _,y in last])
        m_other_onset=mi([x for x,_ in other],[y[0] for _,y in other])
        R['mi_control']=dict(lastglyph_to_word=m_last, otherglyph_to_word=m_other,
                             lastglyph_to_onset=m_last_onset, otherglyph_to_onset=m_other_onset,
                             beyond_onset_last=m_last-m_last_onset, beyond_onset_other=m_other-m_other_onset)
        # 4. crossing MI for comparison
        cross=[(p['words'][-1],r['words'][0]) for p,r in zip(recs,recs[1:]) if p['page']==r['page']]
        R['mi_crossing']=dict(word=mi([a for a,_ in cross],[b for _,b in cross]),
                              onset=mi([a[-1] for a,_ in cross],[b[0] for _,b in cross]), n=len(cross))
        # 5. section stability of the crossing collapse
        bysec=defaultdict(lambda: dict(win=[], cross=[]))
        prev=None
        for r in recs:
            sec=pages[r['page']].get('I','?')
            for a,b in zip(r['words'],r['words'][1:]): bysec[sec]['win'].append((a,b))
            if prev is not None and prev['page']==r['page']: bysec[sec]['cross'].append((prev['words'][-1],r['words'][0]))
            prev=r
        R['by_section']={s:dict(within=fwd(v['win']),cross=fwd(v['cross'])) for s,v in bysec.items() if len(v['win'])>300}
        # 6. ending gradient: P(qo | prev ends with e) for e in edy,dy,y,eey,ey,chey
        grad={}
        for e in ('edy','eedy','dy','ey','eey','y','chey','shey'):
            d=[(a,b) for a,b in within if a.endswith(e)]
            q=sum(1 for a,b in d if b.startswith('qo'))
            grad[e]=dict(n=len(d),p_qo=q/len(d) if d else None)
        R['ending_gradient']=grad
        # 7. is the same -y word's following-onset rate stable when it sits at line end?
        R['y_at_line_end']=dict(
            n=sum(1 for r in recs if r['words'][-1].endswith('y')),
            share=sum(1 for r in recs if r['words'][-1].endswith('y'))/len(recs))
        res[tag]=R
    print(json.dumps(res,indent=1,default=str))
main()
