"""Corrected IVTFF 2.0 parse for ZL3b-n.txt / IT2a-n.txt.

Separator rules per IVTFF 2.0: comma, period, '<->' (drawing intrusion) and
'<~>' all imply a word space. Inline tags are dropped AFTER the separator
tags are turned into spaces, which is the fix the branch documents.
"""
import re, json
from collections import Counter, defaultdict

FULLTAG = re.compile(r'^<([^>]*)>')
ALT = re.compile(r'\[([^\]]*)\]')

def clean_body(s):
    # separator tags first
    s = s.replace('<->', ' ').replace('<~>', ' ')
    # then drop remaining inline tags
    s = re.sub(r'<[^>]*>', '', s)
    # alternate readings: take the preferred one before ':'
    s = ALT.sub(lambda m: m.group(1).split(':')[0], s)
    s = s.replace('{', '').replace('}', '')
    s = re.sub(r'@\d+;?', '', s)
    for ch in '?!*':
        s = s.replace(ch, '')
    s = re.sub(r'\d', '', s)
    return s

def parse(path):
    pages = {}
    cur = None
    order = []
    for raw in open(path, encoding='utf-8', errors='replace'):
        line = raw.rstrip('\n')
        if line.startswith('<') and not line.startswith('<!'):
            tag = FULLTAG.match(line)
            if tag is None:
                continue
            t = tag.group(1)
            head = t.split(',')[0]
            if '.' not in head:
                # page header line
                cur = head
                pages[cur] = dict(page=cur, quire=None, illus=None, lang=None,
                                  hand=None, lines=[])
                order.append(cur)
                m = re.search(r'\$Q=([A-Za-z])', line)
                if m: pages[cur]['quire'] = m.group(1)
                m = re.search(r'\$I=([A-Za-z])', line)
                if m: pages[cur]['illus'] = m.group(1)
                continue
        if line.startswith('#'):
            if cur:
                m = re.search(r"language\s+([AB])", line, re.I)
                if m and pages[cur]['lang'] is None: pages[cur]['lang'] = m.group(1)
                m = re.search(r"hand\s+(\w)", line, re.I)
                if m and pages[cur]['hand'] is None: pages[cur]['hand'] = m.group(1)
            continue
        if not line.startswith('<') or cur is None:
            continue
        tag = FULLTAG.match(line)
        if tag is None:
            continue
        t = tag.group(1)
        parts = t.split(',')
        folio = parts[0]
        locus = parts[1] if len(parts) > 1 else ''
        mm = re.match(r'^([@+=*&])([A-Za-z])', locus)
        cont, typ = (mm.group(1), mm.group(2)) if mm else ('', '?')
        body = clean_body(line[tag.end():])
        body = body.replace('.', ' ').replace(',', ' ').replace('-', ' ')
        words = []
        for w in body.split():
            w = re.sub(r'[^a-z]', '', w)
            if w:
                words.append(w)
        pages[cur]['lines'].append(dict(folio=folio, locus=locus, cont=cont,
                                        typ=typ, words=words))
    return pages, order

def folio_of(page):
    return page.split('.')[0]

if __name__ == '__main__':
    import sys
    pages, order = parse(sys.argv[1])
    allw = [w for p in pages.values() for L in p['lines'] for w in L['words']]
    print('pages', len(pages), 'tokens', len(allw), 'types', len(set(allw)))
    print('daiin all', allw.count('daiin'))
    by = Counter()
    for p in pages.values():
        for L in p['lines']:
            by[L['typ']] += len(L['words'])
    print('by locus type', by.most_common(8))
    P = [w for p in pages.values() for L in p['lines'] if L['typ'] == 'P' for w in L['words']]
    print('P tokens', len(P), 'types', len(set(P)), 'daiin P', P.count('daiin'))
    B = [w for p in pages.values() if p['lang'] == 'B' for L in p['lines'] if L['typ'] == 'P' for w in L['words']]
    Blines = [L for p in pages.values() if p['lang'] == 'B' for L in p['lines'] if L['typ'] == 'P' and L['words']]
    print('B para tokens', len(B), 'types', len(set(B)), 'daiin', B.count('daiin'),
          'lines', len(Blines), 'mean words/line', round(len(B)/max(1,len(Blines)), 3))
    langs = Counter(p['lang'] for p in pages.values())
    print('langs', langs)
    illus = Counter(p['illus'] for p in pages.values())
    print('illus', illus)
    quires = Counter(p['quire'] for p in pages.values())
    print('quires', len(quires), quires.most_common(5))
    print('currier B pages', sum(1 for p in pages.values() if p['lang']=='B'))
