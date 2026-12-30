import collections, itertools
from common import *
recs=parse_eva('IT2a-n.txt'); body=[r for r in recs if text_type(r['code'])=='P']
bwt=[tuple(w) for r in body for w in r['words']]; bw=[''.join(w) for w in bwt]
N=len(bw)
lat=load_getbible('vbooks.json'); ita=load_getbible('giovanni.json'); ger=load_getbible('luther1545.json')
heb=load_sefaria(['hv_%s.json'%b for b in ['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Isaiah','Psalms','Proverbs','Job','Jeremiah','Ezekiel']])
ara=load_arabic('quran.txt')
def skel(ws, vow):
    t=collections.Counter(ws); s=collections.Counter(''.join(c for c in w if c not in vow) for w in ws)
    return len(s)/len(t)
print("%-8s %-6s %-9s %-9s %-9s"%("text","top5mass","skel|truev","skel|best5","best5"))
for nm,ws,truev in [('voynich',bw,None),('latin',lat[:N],'aeiouy'),('italian',ita[:N],'aeiou'),('german',ger[:N],'aeiouy'),('hebrew',heb[:N],'אעהאוי'),('arabic',ara[:N],'اويع')]:
    c=collections.Counter(''.join(ws)); tot=sum(c.values())
    top=[s for s,_ in c.most_common(8)]
    mass5=sum(v for _,v in c.most_common(5))/tot
    r_true=skel(ws,set(truev)) if truev else 1.0
    best=None
    for vs in itertools.combinations(top,5):
        r=skel(ws,set(vs))
        if best is None or r<best[0]: best=(r,vs)
    print("%-8s %-6.2f %-9.3f %-9.3f %s"%(nm,mass5,r_true,best[0],''.join(best[1])))
    # also: ratio for dropping 5 symbols of equal token mass as voynich's top5
