import json, collections, math, sys
import numpy as np
from common import *

def glyph_position_profile(words, G):
    """For each glyph: distribution of within-word positions and parity preference."""
    pos=collections.defaultdict(collections.Counter)   # glyph -> position index (0=first)
    par=collections.defaultdict(lambda: [0,0])         # glyph -> [even,odd] counts
    for w in words:
        n=len(w)
        for i,g in enumerate(w):
            pos[g][i if i<4 else 4]+=1
            par[g][i%2]+=1
    return pos,par

def parity_score(words, glyphs):
    """Two-class (even/odd preference) separability of glyphs. Returns 0..1
    (1 = every glyph is used exclusively on even or exclusively on odd positions)."""
    _,par=glyph_position_profile(words, glyphs)
    tot=0; pure=0
    for g,(e,o) in par.items():
        n=e+o; tot+=n
        pure+=max(e,o)
    return pure/tot if tot else 0

def cv_alternation(words):
    """Given explicit vowels, fraction of within-word adjacent pairs that are C-V or V-C."""
    V=set('aeiouy')
    ok=0; tot=0
    for w in words:
        cls=[c in V for c in w]
        for i in range(len(cls)-1):
            tot+=1
            if cls[i]!=cls[i+1]: ok+=1
    return ok/tot if tot else 0

def prefix_rigidity(words, k=2):
    types=collections.Counter(tuple(w) for w in words)
    pre=collections.Counter(t[:k] for t in types for _ in range(types[t]))
    suf=collections.Counter(t[-k:] for t in types for _ in range(types[t]))
    n=sum(types.values())
    return dict(prefix_types=len(pre), prefix_top5_cov=sum(c for _,c in pre.most_common(5))/n,
                suffix_types=len(suf), suffix_top5_cov=sum(c for _,c in suf.most_common(5))/n)

def core_stats(words, label):
    stream=list(''.join(words))
    spaced=list(' '.join(words))
    s=dict(name=label)
    s.update(word_stats([''.join(w) for w in words]))
    s['h1']=h_entropy(collections.Counter(stream))
    s['h2']=h_conditional(stream,1)
    s['h3']=h_conditional(stream,2)
    s['h2_spaced']=h_conditional(spaced,1)
    s['h3_spaced']=h_conditional(spaced,2)
    s['ic']=ic(stream)
    s['alphabet']=len(set(stream))
    c=collections.Counter(stream); n=len(stream)
    s['top10_letters']=[(k,round(v/n,3)) for k,v in c.most_common(10)]
    # 90% coverage alphabet size
    acc=0; k90=0
    for k,v in c.most_common():
        acc+=v/n; k90+=1
        if acc>=0.9: break
    s['glyphs_for_90pct']=k90
    s['top10']=[(w,c2) for w,c2 in s['top10']]
    return s

def main():
    recs=parse_eva('IT2a-n.txt')
    body=[r for r in recs if text_type(r['code'])=='P']
    labels=[r for r in recs if text_type(r['code'])=='L']
    other=[r for r in recs if text_type(r['code']) not in ('P','L')]
    print("records: total %d  body-lines %d  label-lines %d  other %d"%(len(recs),len(body),len(labels),len(other)))
    bw_raw=[w for r in body for w in r['words']]
    lw_raw=[w for r in labels for w in r['words']]
    bw,BACK=to_symbol_strings(bw_raw)
    lw,_=to_symbol_strings(lw_raw)
    print("body words %d  label words %d"%(len(bw),len(lw)))

    out={}
    out['voynich_body']=core_stats(bw,'voynich_body')
    out['voynich_labels']=core_stats(lw,'voynich_labels') if lw else None
    # extra voynich-only measures
    types=collections.Counter(tuple(w) for w in bw)
    BACKM=BACK
    out['voynich_body']['parity_score']=parity_score(bw,None)
    out['voynich_body'].update(prefix_rigidity(bw,2))
    adj=sum(1 for w in bw for i in range(len(w)-1) if w[i]==w[i+1]); tot=sum(len(w)-1 for w in bw)
    out['voynich_body']['adjacent_repeat_rate']=adj/tot
    distinct=sum(1 for w in bw if len(set(w))==len(w))
    out['voynich_body']['all_distinct_glyph_words']=distinct/len(bw)

    # corpora
    lat=load_getbible('vbooks.json'); print("latin words",len(lat))
    ger=load_getbible('luther1545.json'); print("german words",len(ger))
    ita=load_getbible('giovanni.json'); print("italian words",len(ita))
    heb=load_sefaria(['hv_%s.json'%b for b in ['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Isaiah','Jeremiah','Ezekiel','Psalms','Proverbs','Job']])
    print("hebrew words",len(heb))
    ara=load_arabic('quran.txt'); print("arabic words",len(ara))

    for name,ws in [('latin',lat),('german',ger),('italian',ita),('hebrew_unvocalized',heb),('arabic_unvocalized',ara)]:
        out[name]=core_stats(ws,name)
        out[name]['cv_alternation']=cv_alternation(ws)
        out[name]['parity_score']=None
        out[name].update(prefix_rigidity(ws,2))
        # vowel-less version of European languages (abjad emulation)
        if name in ('latin','german','italian'):
            nov=[''.join(c for c in w if c not in 'aeiouy') for w in ws]
            nov=[w for w in nov if w]
            st=core_stats(nov,name+'_vowelless')
            out[name+'_vowelless']=st
            out[name+'_vowelless']['cv_alternation']=None
    # parity score for letter sequences (works for any alphabet)
    for name,ws in [('latin',lat),('german',ger),('italian',ita),('hebrew_unvocalized',heb),('arabic_unvocalized',ara)]:
        out[name]['parity_score']=parity_score([[c] for w in ws for c in w],None) if False else None
        out[name]['parity_score']=parity_score(ws,None)
        if name+'_vowelless' in out:
            nov=[''.join(c for c in w if c not in 'aeiouy') for w in ws]; nov=[w for w in nov if w]
            out[name+'_vowelless']['parity_score']=parity_score(nov,None)

    json.dump(out,open('stats.json','w'),indent=1,default=str)
    # compact print
    keys=['name','tokens','types','ttr','mean_len','med_len','hapax_frac','zipf','h1','h2','h3','h2_spaced','ic','alphabet','glyphs_for_90pct','parity_score','cv_alternation','prefix_types','prefix_top5_cov','suffix_types','suffix_top5_cov']
    for k,v in out.items():
        if not v: continue
        print({kk:(round(v[kk],3) if isinstance(v[kk],float) else v[kk]) for kk in keys if kk in v})

if __name__=='__main__':
    main()
