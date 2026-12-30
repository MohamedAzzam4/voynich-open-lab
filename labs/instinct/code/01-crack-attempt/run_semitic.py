import json, collections
from common import *
import sa2

recs=parse_eva('IT2a-n.txt')
body=[r for r in recs if text_type(r['code'])=='P']
bw=[w for r in body for w in r['words']]
freq=sorted({g for w in bw for g in w}, key=lambda g:-sum(1 for w in bw for x in w if x==g))

HE='אבגדהוזחטיכלמנסעפצקרשת'
FIN={'ך':'כ','ם':'מ','ן':'נ','ף':'פ','ץ':'צ'}
def fix_he(ws):
    return [''.join(FIN.get(c,c) for c in w) for w in ws]

heb=load_sefaria(['hv_%s.json'%b for b in ['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Isaiah','Psalms','Proverbs','Job','Jeremiah','Ezekiel']])
heb=[w for w in fix_he(heb) if all(c in HE for c in w)]
print("hebrew words", len(heb), "unique letters", len(set(''.join(heb))))

AR='ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
NORM={'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ئ':'ي','ؤ':'و','ة':'ه'}
ara=[w for w in load_arabic('quran.txt')]
ara=[''.join(NORM.get(c,c) for c in w) for w in ara]
ara=[w for w in ara if all(c in AR for c in w)]
print("arabic words", len(ara), "unique letters", len(set(''.join(ara))))

sa2.run('hebrew', heb, bw, freq[:len(HE)], ALPHA=HE, control=True)
sa2.run('arabic', ara, bw, freq[:len(AR)], ALPHA=AR, control=True)
