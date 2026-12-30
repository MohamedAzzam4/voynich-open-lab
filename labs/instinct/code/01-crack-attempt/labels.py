"""Label leverage test: zodiac-page labels, repetition, overlap with body text."""
import json, collections, re
from common import *

ZODIAC = ['f70v2','f70v1','f71r','f71v','f72r1','f72r2','f72r3','f72v3','f72v2','f72v1','f73r','f73v']

recs=parse_eva('IT2a-n.txt')
body=[r for r in recs if text_type(r['code'])=='P']
labels=[r for r in recs if text_type(r['code'])=='L']
bw=[''.join(w) for r in body for w in r['words']]
btypes=collections.Counter(bw)
bvocab=set(bw)

print("label records: %d, label tokens: %d"%(len(labels), sum(len(r['words']) for r in labels)))
zrec=[r for r in labels if r['folio'] in ZODIAC]
zl=[''.join(w) for r in zrec for w in r['words']]
print("zodiac label records: %d, tokens: %d, types: %d"%(len(zrec), len(zl), len(set(zl))))
print("labels per zodiac folio:", collections.Counter(r['folio'] for r in zrec))

print("\n-- zodiac label tokens (first 60, in page order) --")
seq=[]
for r in zrec:
    for w in r['words']:
        seq.append((r['folio'],''.join(w)))
print(' '.join('%s:%s'%(f[1:4],w) for f,w in seq[:60]))

c=collections.Counter(zl)
print("\ntop zodiac label words:", c.most_common(15))
rep=[(w,n) for w,n in c.items() if n>=2]
print("words repeated within zodiac labels: %d of %d types"%(len(rep), len(c)))
# cross-page repetition
pages=collections.defaultdict(set)
for f,w in seq: pages[w].add(f)
multi=[(w,sorted(s)) for w,s in pages.items() if len(s)>=2]
print("label words appearing on >=2 zodiac pages: %d"%len(multi))
for w,s in sorted(multi,key=lambda x:-len(x[1]))[:12]: print("   ",w,len(s),s)

# overlap with body vocabulary
hit=sum(1 for w in zl if w in bvocab)
print("\nzodiac label tokens found in body vocabulary: %d/%d = %.1f%%"%(hit,len(zl),100*hit/len(zl)))
# baseline: random words drawn from body distribution
import random
rng=random.Random(1)
base=[rng.choice(bw) for _ in range(len(zl))]
print("baseline (random body words in body vocab): 100%%")

# are label words unusually short/long?
import statistics
print("mean label word length %.2f vs body %.2f"%(statistics.mean(len(w) for w in zl), statistics.mean(len(w) for w in bw)))
# how many label types are hapax across the whole manuscript (labels+body)?
alltypes=collections.Counter(bw+[''.join(w) for r in labels for w in r['words']])
print("zodiac label types that are hapax in the whole manuscript: %d/%d"%(sum(1 for w in c if alltypes[w]==1),len(c)))

# per-folio: do the 12 signs share label vocabulary?
print("\n-- per-folio label vocabulary --")
for f in ZODIAC:
    ws=[''.join(w) for r in zrec if r['folio']==f for w in r['words']]
    cc=collections.Counter(ws)
    print(f, len(ws), cc.most_common(6))

json.dump(dict(n_labels=len(zl), n_types=len(set(zl)), top=c.most_common(20),
               multi_page=[(w,s) for w,s in multi], body_overlap=hit/len(zl)),
          open('labels.json','w'), indent=1, default=str)
