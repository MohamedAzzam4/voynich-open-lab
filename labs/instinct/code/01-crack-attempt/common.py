"""Common utilities: EVA transcription parsing, corpora loading, glyph stats, LMs."""
import re, json, math, collections, unicodedata

# ---------------- EVA parsing ----------------
# EVA 2.0 glyph inventory (multi-character glyphs first for greedy matching)
GLYPHS = ['cth','ckh','cph','cfh','sch','tsh','sh','ch',
          'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','v','x','y','z']
_G = sorted(GLYPHS, key=len, reverse=True)

def tokenize_glyphs(w):
    out=[]; i=0
    while i < len(w):
        for g in _G:
            if w.startswith(g, i):
                out.append(g); i += len(g); break
        else:
            i += 1   # skip unknown char
    return out

def parse_eva(path):
    """Return list of dicts: folio, line, code, raw text (tags stripped), words(list of glyph tuples)."""
    recs=[]
    for L in open(path, encoding='utf-8', errors='replace'):
        L=L.rstrip('\n')
        m=re.match(r'^<([^>]*)>(.*)$', L)
        if not m: continue
        tag, body = m.group(1), m.group(2)
        parts=tag.split(',')
        if len(parts)<2: continue
        loc, code = parts[0], parts[1]
        folio = loc.split('.')[0]
        body = re.sub(r'<[^>]*>', '', body)          # drop inline tags <%> <$> <-> <!..>
        body = body.replace('?','').replace('!','')  # drop uncertain/unusual markers
        body = body.strip()
        if not body: continue
        words=[]
        for w in re.split(r'[.,;=\s]+', body):
            g=tokenize_glyphs(w)
            if g: words.append(g)
        recs.append(dict(folio=folio, loc=loc, code=code, text=body, words=words))
    return recs

def text_type(code):
    """IVTFF code like @P0, +P0, =Pt, &Lz  -> letter giving text type"""
    for ch in code:
        if ch.isalpha(): return ch.upper()
    return '?'

# ---------------- corpora ----------------
def _strip_accents(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c)!='Mn')

def words_from_text(s, lower=True):
    s=_strip_accents(s)
    if lower: s=s.lower()
    return [w for w in re.findall(r"[^\W\d_]+", s, flags=re.UNICODE)]

def load_getbible(path):
    d=json.load(open(path, encoding='utf-8'))
    out=[]
    for b in d['books']:
        for c in b['chapters']:
            for v in c['verses']:
                out.append(v['text'])
    return words_from_text(' '.join(out))

HEB_VOWELS = re.compile('[\u0591-\u05c7\u05b0-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7]')
def load_sefaria(paths):
    out=[]
    for p in paths:
        d=json.load(open(p, encoding='utf-8'))
        if 'versions' in d: d=d['versions'][0]
        def walk(x):
            if isinstance(x,str): out.append(re.sub(r'<[^>]+>','',x))
            elif isinstance(x,list):
                for y in x: walk(y)
        walk(d.get('text') if 'versions' in open(p).read(200) else d.get('he'))
    txt=' '.join(out)
    txt=HEB_VOWELS.sub('', txt)
    txt=txt.replace('\u05be',' ')  # maqaf
    return words_from_text(txt, lower=False)

AR_DIAC = re.compile('[\u064b-\u0652\u0670\u0640\u06d6-\u06ed\u0610-\u061a\u0653-\u0655]')
def load_arabic(path):
    txt=open(path, encoding='utf-8').read()
    txt=AR_DIAC.sub('', txt)
    txt=re.sub(r'[\u06dd\u06de\u06e9]','',txt)
    return words_from_text(txt, lower=False)

# ---------------- statistics ----------------
def char_stream(words, sep=' '):
    return sep.join(words)

def h_entropy(counts):
    n=sum(counts.values())
    return -sum((c/n)*math.log2(c/n) for c in counts.values()) if n else 0.0

def h_conditional(seq, order=1):
    """conditional entropy H(x_i | previous `order` symbols)"""
    ctx=collections.defaultdict(collections.Counter)
    for i in range(order, len(seq)):
        ctx[tuple(seq[i-order:i])][seq[i]]+=1
    n=sum(sum(c.values()) for c in ctx.values())
    tot=0.0
    for c in ctx.values():
        m=sum(c.values())
        for v in c.values():
            tot += (v/n)*math.log2(m/v)
    return tot

def ic(seq):
    c=collections.Counter(seq); n=len(seq)
    if n<2: return 0
    return sum(v*(v-1) for v in c.values())/(n*(n-1))

def zipf_slope(freqs):
    import numpy as np
    f=sorted(freqs, reverse=True)
    f=[x for x in f if x>0]
    if len(f)<10: return 0.0
    x=np.log10(np.arange(1,len(f)+1)); y=np.log10(np.array(f,dtype=float))
    return float(np.polyfit(x,y,1)[0])

def word_stats(words):
    n=len(words); types=collections.Counter(words)
    lens=[len(w) for w in words]
    hapax=sum(1 for w,c in types.items() if c==1)
    return dict(tokens=n, types=len(types), ttr=len(types)/n if n else 0,
                mean_len=sum(lens)/len(lens) if lens else 0,
                med_len=sorted(lens)[len(lens)//2] if lens else 0,
                hapax_frac=hapax/len(types) if types else 0,
                zipf=zipf_slope(list(types.values())),
                top10=types.most_common(10))


def to_symbol_strings(words):
    """words: list of glyph lists -> list of strings where each symbol is one char (PUA)."""
    alpha=sorted({g for w in words for g in w})
    m={g:chr(0xE000+i) for i,g in enumerate(alpha)}
    back={v:k for k,v in m.items()}
    return [''.join(m[g] for g in w) for w in words], back
