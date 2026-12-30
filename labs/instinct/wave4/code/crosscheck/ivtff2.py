"""Parser that keeps the separator that preceded each word."""
import re
TAG = re.compile(r'^<([^>]*)>')

def parse2(path):
    pages = {}; recs = []; cur = None
    for raw in open(path, encoding='utf-8', errors='replace'):
        line = raw.rstrip('\n')
        if line.startswith('#') or not line.startswith('<'): continue
        m = TAG.match(line)
        if not m: continue
        tag = m.group(1); head = tag.split(',')[0]
        if '.' not in head:
            pages[head] = dict(re.findall(r'\$([A-Z])=([^ >]*)', line)); cur = head; continue
        if cur is None: continue
        fol, ln = head.split('.', 1)
        rest = tag[len(head):]
        lm = re.match(r'[,]([@+=*&])([A-Za-z])', rest)
        ltype = lm.group(2) if lm else '?'; mark = lm.group(1) if lm else '?'
        body = line[m.end():]
        body = body.replace('<->', ' \x01 ').replace('<~>', ' \x01 ')
        body = re.sub(r'<[^>]*>', '', body)
        body = re.sub(r'\[([^\]]*)\]', lambda mm: mm.group(1).split(':')[0], body)
        body = body.replace('{', '').replace('}', '')
        body = re.sub(r'@\d+;?', '', body); body = re.sub(r'\d', '', body)
        body = body.replace('.', ' \x02 ').replace(',', ' \x03 ')
        body = body.replace('*', ' ')
        toks = body.split()
        words = []; seps = []
        for t in toks:
            if t in ('\x01', '\x02', '\x03'):
                pending = {'\x01': 'gap', '\x02': 'space', '\x03': 'comma'}[t]; continue
            w = re.sub(r'[^a-z]', '', t)
            if not w: continue
            words.append(w); seps.append('start' if not words[:-1] else pending)
        # fix: first word of line is 'start'
        if words: seps[0] = 'start'
        if words: recs.append(dict(page=cur, line=ln, ltype=ltype, mark=mark, words=words, seps=seps))
    return pages, recs
