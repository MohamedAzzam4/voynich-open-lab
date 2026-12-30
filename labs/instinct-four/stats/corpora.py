#!/usr/bin/env python3
"""Build every corpus used in the battery as a plain token list, plus the
character/glyph streams derived from it.

Token = word.  Char stream = letters only, word spaces removed (so cross-word
letter transitions are included, as in the standard character-entropy work).
"""
import re, json, unicodedata, collections

DATA = '/workspace/voy/data/'
NONLETTER = re.compile(r'[^a-zà-öø-ÿœç]', re.I)

# ---------------------------------------------------------------- Voynich
def load_vms(path='/workspace/voy/vms.words.tsv'):
    rows = [l.rstrip('\n').split('\t') for l in open(path, encoding='utf-8')][1:]
    rec = dict(all=[], A=[], B=[], none=[], glyph_all=[], glyph_A=[], glyph_B=[],
               pages=[], lines=[], meta=[])
    by_line = collections.OrderedDict()
    for r in rows:
        page, line, pos, nline, para, cur, ill, kind, trans, body, word, glyphs = r
        if body != '1':
            continue
        rec['all'].append(word); rec['glyph_all'].extend(glyphs.split())
        if cur == 'A':
            rec['A'].append(word); rec['glyph_A'].extend(glyphs.split())
        elif cur == 'B':
            rec['B'].append(word); rec['glyph_B'].extend(glyphs.split())
        else:
            rec['none'].append(word)
        rec['meta'].append((page, int(line), int(pos), int(nline), int(para), cur, ill))
        by_line.setdefault((page, int(line)), []).append(word)
    rec['lines'] = [v for v in by_line.values()]
    rec['pages'] = sorted({m[0] for m in rec['meta']})
    return rec

# ---------------------------------------------------------------- plain text
def load_plain(path, lower=True):
    out = []
    for line in open(path, encoding='utf-8', errors='replace'):
        for w in line.split():
            w = w.strip(".,;:!?()[]{}<>\"'«»—–-*·0123456789")
            if lower:
                w = w.lower()
            w = ''.join(ch for ch in w if ch.isalpha() or ch in "'’")
            if w:
                out.append(w)
    return out

# ---------------------------------------------------------------- Arabic
AR_DIAC = re.compile('[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640\u06df-\u06e8]')
def load_quran(path=DATA + 'dl_9899c7bc.out'):
    toks = []
    for line in open(path, encoding='utf-8'):
        parts = line.strip().split('|', 2)
        if len(parts) < 3:
            continue
        for w in parts[2].split():
            w = AR_DIAC.sub('', w)
            w = ''.join(ch for ch in w if '\u0621' <= ch <= '\u064a' or ch in 'ٱ')
            if w:
                toks.append(w)
    return toks

# ---------------------------------------------------------------- Hebrew
HEB_DIAC = re.compile('[\u0591-\u05c7\u05f0-\u05f4]')
def load_hebrew(path=DATA + 'dl_032d241c.out', vowels=False):
    d = json.load(open(path, encoding='utf-8'))
    text = d['versions'][0]['text']
    toks = []
    for chap in text:
        for verse in chap:
            verse = re.sub(r'<[^>]+>', '', verse)
            for w in verse.split():
                if not vowels:
                    w = HEB_DIAC.sub('', w)
                w = ''.join(ch for ch in w if '\u05d0' <= ch <= '\u05ea' or ch in '־')
                if w:
                    toks.append(w)
    return toks

# ---------------------------------------------------------------- Old Occitan
def load_occitan(path=DATA + 'bartsch_chrestomathiepro00bart.txt', cut=26139):
    toks = []
    for i, line in enumerate(open(path, encoding='utf-8', errors='replace')):
        if i > cut:
            break
        s = line.strip()
        if not s or re.search(r'\d', s):
            continue
        letters = [c for c in s if c.isalpha()]
        if len(letters) < 4:
            continue
        upper = sum(1 for c in letters if c.isupper()) / len(letters)
        if upper > 0.4:
            continue
        for w in s.split():
            w = w.lower().strip(".,;:!?()[]{}<>\"'«»—–*·")
            w = ''.join(ch for ch in w if ch.isalpha() or ch in "'’")
            if w:
                toks.append(w)
    return toks

# ---------------------------------------------------------------- ciphers
import random
LAT = 'abcdefghijklmnopqrstuvwxyz'
def cipher_substitution(tokens, seed=1):
    perm = list(LAT); random.Random(seed).shuffle(perm)
    m = dict(zip(LAT, perm))
    return [''.join(m.get(c, c) for c in w) for w in tokens]

def cipher_vigenere(tokens, key='voynichx', seed=2):
    key = [ord(c) - 97 for c in key]
    out, i = [], 0
    for w in tokens:
        nw = []
        for c in w:
            if c in LAT:
                nw.append(chr(97 + (ord(c) - 97 + key[i % len(key)]) % 26)); i += 1
            else:
                nw.append(c)
        out.append(''.join(nw))
    return out

def cipher_homophonic(tokens, seed=3, homophones=60):
    rng = random.Random(seed)
    freq = collections.Counter(''.join(tokens))
    total = sum(freq.values())
    # allocate homophones proportional to frequency, min 1
    alloc = {c: max(1, round(homophones * freq[c] / total)) for c in freq}
    syms = [chr(0x4E00 + i) for i in range(2000)]
    rng.shuffle(syms)
    table, k = {}, 0
    for c in freq:
        table[c] = syms[k:k + alloc[c]]; k += alloc[c]
    return [''.join(rng.choice(table[c]) for c in w if c in table) for w in tokens]

def cipher_transposition(tokens, seed=4, cols=7):
    s = ''.join(tokens)
    out = []
    for i in range(0, len(s) - cols + 1, cols):
        block = s[i:i + cols]
        order = list(range(cols)); random.Random(seed + i).shuffle(order)
        out.append(''.join(block[j] for j in order))
    s2 = ''.join(out)
    return [s2[i:i + 5] for i in range(0, len(s2), 5)]

def cipher_bigram_expansion(tokens, seed=5):
    """Each plaintext letter becomes one of a few fixed 2-letter codes: the
    'verbose cipher' family. Produces rigid digraph structure by construction."""
    rng = random.Random(seed)
    freq = collections.Counter(''.join(tokens))
    codes = {}
    pool = [a + b for a in LAT for b in LAT]
    rng.shuffle(pool)
    k = 0
    for c in freq:
        n = 3 if c in 'aeiou' else 2
        codes[c] = pool[k:k + n]; k += n
    return [''.join(rng.choice(codes[c]) for c in w if c in codes) for w in tokens]

# ---------------------------------------------------------------- helpers
def chars_of(tokens, keep_space=False):
    s = ' '.join(tokens) if keep_space else ''.join(tokens)
    return list(s)

def info(tokens):
    return dict(tokens=len(tokens), types=len(set(tokens)),
                chars=sum(len(t) for t in tokens))
