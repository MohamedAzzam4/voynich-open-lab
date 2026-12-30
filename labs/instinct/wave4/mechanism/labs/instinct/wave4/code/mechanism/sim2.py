"""Rule-transplant simulations, second pass.

Flat token stream with a boundary label on every gap:
  'start'  first word of a line
  'space'  ordinary word space
  'comma'  word space that carries a comma
  'gap'    word space that carries a drawing intrusion (<->)
  'page'   first word of a new page
Base text = the real Currier B sequence with the q- prefix stripped from every qo- word.
Each mechanism decides, gap by gap, whether to re-insert the q. Every mechanism gets
two free parameters (rate after a word ending -y, rate elsewhere) fitted to the
within-line profile only; everything it predicts about line breaks, commas and drawing
gaps is out of sample.
"""
import os, json, math, random
from collections import Counter
from ivtff2 import parse2

HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,'..','..','..','..','..'))
ZL=os.path.join(ROOT,'data','ZL3b-n.txt')
PROSE=('P','C','R')

def load(path,lang='B'):
    pages,recs=parse2(path)
    return [r for r in recs if r['ltype'] in PROSE and pages.get(r['page'],{}).get('L')==lang]

def stream(recs):
    """[(prev, word, boundary)] over the whole corpus."""
    out=[]; prev=None; prevpage=None
    for r in recs:
        for i,w in enumerate(r['words']):
            if i==0:
                b='page' if r['page']!=prevpage else 'start'
            else:
                b=r['seps'][i]
            out.append((prev if b in ('space','comma','gap') else (None if b=='page' else prev), w, b))
            prev=w; prevpage=r['page']
    return out

def measure(st):
    within=[(p,w) for p,w,b in st if b in ('space','period')]
    cross=[(p,w) for p,w,b in st if b in ('start','page') and p]
    comma=[(p,w) for p,w,b in st if b=='comma']
    gap=[(p,w) for p,w,b in st if b=='gap']
    def stat(ps):
        n=len(ps)
        if n<5: return dict(n=n)
        bq=sum(1 for a,b in ps if b.startswith('qo'))/n
        d=sum(1 for a,b in ps if a.endswith('y')); q=sum(1 for a,b in ps if a.endswith('y') and b.startswith('qo'))
        nq=sum(1 for a,b in ps if b.startswith('qo')); yq=sum(1 for a,b in ps if b.startswith('qo') and a.endswith('y'))
        no=sum(1 for a,b in ps if b.startswith('o') and not b.startswith('qo')); yo=sum(1 for a,b in ps if b.startswith('o') and not b.startswith('qo') and a.endswith('y'))
        j=Counter((a[-1],b[0]) for a,b in ps); pa=Counter(a[-1] for a,b in ps); pb=Counter(b[0] for a,b in ps)
        m=sum((c/n)*math.log2((c/n)/((pa[x]/n)*(pb[y]/n))) for (x,y),c in j.items())
        return dict(n=n, base_qo=bq, p_qo_given_y=q/d if d else None,
                    lift=((q/d)/bq) if d and bq else None,
                    p_y_given_qo=yq/nq if nq else None, p_y_given_o=yo/no if no else None, bmi=m)
    return dict(within=stat(within), cross=stat(cross), comma=stat(comma), gap=stat(gap))

def main():
    recs=load(ZL,'B')
    obs=measure(stream(recs))
    attested=set('o'+x[2:] for r in recs for x in r['words'] if x.startswith('qo'))
    flat=[(p, ('o'+w[2:]) if w.startswith('qo') else w, b) for p,w,b in stream(recs)]
    targ_y=obs['within']['p_qo_given_y']
    # observed rate after a word not ending in -y, from the same corpus
    ny=sum(1 for p,w,b in stream(recs) if b=='space' and p and p.endswith('y'))
    nall=obs['within']['n']
    bq=obs['within']['base_qo']
    targ_other=(bq*nall - targ_y*ny)/(nall-ny)
    print('# observed within-line: base_qo %.4f  P(qo|y) %.4f  P(qo|not y) %.4f'%(bq,targ_y,targ_other))

    def apply(rule, seed=5):
        rng=random.Random(seed)
        out=[]
        for p,w,b in flat:
            ins=False
            if p is not None and w in attested:
                rate = rule(p,w,b,targ_y,targ_other)
                ins = rate is not None and rng.random()<rate
            out.append((p, ('q'+w) if ins else w, b))
        return out

    rules={
     'C0 no rule (q layer deleted)': lambda p,w,b,py,po: None,
     'C1 phonological sandhi (final segment, applies at every gap)':
        lambda p,w,b,py,po: py if p.endswith('y') else po,
     'C2 cipher state, reset at every line start':
        lambda p,w,b,py,po: None if b in ('start','page') else (py if p.endswith('y') else po),
     'C4 writing-act state, reset at line start and drawing gap':
        lambda p,w,b,py,po: None if b in ('start','page','gap') else (py if p.endswith('y') else po),
     'C5 lexical trigger (word identity), no line scope':
        lambda p,w,b,py,po: py if p.endswith('y') else po,     # same scope as C1, different trigger
    }
    rows=[]
    for name,rule in rules.items():
        m=measure(apply(rule)); m['name']=name; rows.append(m)
    print(json.dumps(dict(observed=obs, params=dict(targ_y=targ_y,targ_other=targ_other), simulations=rows), indent=1))

main()
