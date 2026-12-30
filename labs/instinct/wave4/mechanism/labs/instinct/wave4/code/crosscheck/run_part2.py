import json, numpy as np
import part2 as P

res={}
# A. f49v
for tag,path in (('ZL3b',P.ZL),('IT2a',P.IT)):
    col=P.margin_column(path)
    res.setdefault('f49v',{})[tag]=dict(col=col, **{k:v for k,v in P.period_test(col).items() if k!='col'})
print(json.dumps(res['f49v'],indent=1))

# B. bifolio
for tag,path in (('ZL3b',P.ZL),('IT2a',P.IT)):
    for core in (False,True):
        b=P.bifolio_quires(path, core)
        res.setdefault('bifolio_'+('core' if core else 'raw'),{})[tag]=b
        print(tag,'core' if core else 'raw')
        for q,v in sorted(b.items()):
            print('  Q=%s sheets=%d obs=%.4f null=%.4f sd=%.4f rank=%d/%d z=%.2f adj=%.4f'%(
                q,v['sheets'],v['obs'],v['null_mean'],v['null_sd'],v['rank'],v['total'],v['z'] or 0,v['adjacent']))

# C. features + split-half AUC band
for tag,path in (('ZL3b',P.ZL),('IT2a',P.IT)):
    pages=P.pages_tags(path); pgs,recs=P.parse2(path)
    recsB=[r for r in recs if pages.get(r['page'],{}).get('L')=='B']
    rows=P.page_features(recsB)
    print(tag,'Currier B pages >=40 tokens:',len(rows))
    feats=['len_mean','len_sd','H1','H2','ioc','bmi','yqo_gap','lag1','linefill','top10','q_init','final_m']
    print('  page features computed for %d pages (see data/part2b.json for the AUC null)'%len(rows))
    res.setdefault('page_features',{})[tag]=dict(
        n=len(rows),
        mean={f:float(np.mean([r[f] for r in rows])) for f in feats},
        median={f:float(np.median([r[f] for r in rows])) for f in feats})
json.dump(res,open('part2.json','w'),indent=1,default=str)
