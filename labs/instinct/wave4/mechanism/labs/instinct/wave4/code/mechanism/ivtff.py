"""Independent IVTFF EVA parser (own implementation, IVTFF 2.0 separator rules).

Separators per IVTFF 2.0: comma, period, <->, <~>  (and whitespace).
Inline tags <...> removed; <-> and <~> become word breaks.
[x:y] -> first reading x.  {..} -> contents kept, braces removed (unwrap).
@nnn; glyph refs removed.  Digits removed.
"""
import re
from collections import Counter, defaultdict

TAG = re.compile(r'^<([^>]*)>')


def parse(path):
    pages = {}          # page -> dict(tags)
    cur = None
    recs = []
    for raw in open(path, encoding='utf-8', errors='replace'):
        line = raw.rstrip('\n')
        if line.startswith('#'):
            continue
        if not line.startswith('<'):
            continue
        m = TAG.match(line)
        if not m:
            continue
        tag = m.group(1)
        head = tag.split(',')[0]
        if '.' not in head:                       # page header line
            pg = head
            tags = {}
            for k, v in re.findall(r'\$([A-Z])=([^ >]*)', line):
                tags[k] = v
            pages[pg] = tags
            cur = pg
            continue
        if cur is None:
            continue
        fol, ln = head.split('.', 1)
        rest = tag[len(head):]
        lm = re.match(r'[,]([@+=*&])([A-Za-z])', rest)
        ltype = lm.group(2) if lm else '?'
        mark = lm.group(1) if lm else '?'
        body = line[m.end():]
        body = body.replace('<->', ' ').replace('<~>', ' ')
        body = re.sub(r'<[^>]*>', '', body)
        body = re.sub(r'\[([^\]]*)\]', lambda mm: mm.group(1).split(':')[0], body)
        body = body.replace('{', '').replace('}', '')
        body = re.sub(r'@\d+;?', '', body)
        body = re.sub(r'\d', '', body)
        for sep in ('.', ',', '-', '~'):
            body = body.replace(sep, ' ')
        body = body.replace('*', ' ')
        words = [w for w in (re.sub(r"[^a-z]", '', t) for t in body.split()) if w]
        if words:
            recs.append(dict(page=cur, line=ln, ltype=ltype, mark=mark, words=words))
    return pages, recs


def page_tags(pages, page):
    return pages.get(page, {})


if __name__ == '__main__':
    import sys
    for p in ('ZL3b', 'IT2a'):
        path = '/workspace/voy/voynich-open-lab-Instinct/data/%s-n.txt' % p
        pages, recs = parse(path)
        allw = [w for r in recs for w in r['words']]
        print(p, 'pages', len(pages), 'lines', len(recs), 'tokens', len(allw),
              'types', len(set(allw)), 'daiin', allw.count('daiin'))
        print('  locus types', Counter(r['ltype'] for r in recs).most_common())
        print('  $L', Counter(v.get('L') for v in pages.values()).most_common())
        print('  $H', Counter(v.get('H') for v in pages.values()).most_common())
        print('  $Q', Counter(v.get('Q') for v in pages.values()).most_common())
