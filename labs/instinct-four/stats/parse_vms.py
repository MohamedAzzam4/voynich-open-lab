#!/usr/bin/env python3
"""Parse Takahashi's EVA interlinear transcription (IT2a-n.txt, IVTFF) into a
structured corpus: words in reading order with page / line / paragraph / Currier
language metadata, plus a glyph-level tokenisation (EVA digraphs collapsed).

Usage: python3 parse_vms.py IT2a-n.txt out_prefix
Writes out_prefix.words.tsv  (one row per word)
       out_prefix.pages.tsv  (one row per page)
"""
import re, sys, json, collections

# EVA multi-character glyphs, longest first. 'ch','sh' digraphs; gallows cth/ckh/cph/cfh.
DIGRAPHS = ['ckh', 'cph', 'cfh', 'cth', 'ch', 'sh']

def to_glyphs(w):
    out, i, n = [], 0, len(w)
    while i < n:
        for d in DIGRAPHS:
            if w.startswith(d, i):
                out.append(d); i += len(d); break
        else:
            out.append(w[i]); i += 1
    return out

PAGE_RE = re.compile(r'^<(f\d+[rv]\d*)>\s*<! (.*)>\s*$')
LOC_RE  = re.compile(r'^<(f\d+[rv]\d*)\.(\d+),([^>]+)>\s*(.*)$')

def main(path, prefix):
    pages, words = [], []
    cur = None
    para = 0
    for raw in open(path, encoding='utf-8'):
        line = raw.rstrip('\n')
        m = PAGE_RE.match(line)
        if m:
            tags = dict(re.findall(r'\$(\w)=(\S+)', m.group(2)))
            cur = {'page': m.group(1), 'currier': tags.get('L', ''),
                   'ill': tags.get('I', ''), 'quire': tags.get('Q', ''),
                   'folio_section': tags.get('F', ''), 'hand': tags.get('H', '')}
            pages.append(cur)
            para += 1
            continue
        m = LOC_RE.match(line)
        if not m:
            continue
        page, lineno, code, text = m.group(1), int(m.group(2)), m.group(3), m.group(4)
        kind = code[0]                    # @ + = * & ~ !
        trans = code[1:]
        if '<%>' in text:
            para += 1
        text = text.replace('<->', '')     # word broken across lines: join
        text = text.replace('<%>', ' ').replace('<$>', ' ')
        text = re.sub(r'<[^>]*>', '', text)
        text = text.replace('?', '')       # uncertain character
        body = kind in '@+=*'              # body text (labels/marginalia excluded)
        toks = [t.strip() for t in text.split('.') if t.strip()]
        for pos, w in enumerate(toks):
            words.append({'page': page, 'line': lineno, 'pos': pos, 'nline': len(toks),
                          'para': para, 'currier': cur['currier'] if cur else '',
                          'ill': cur['ill'] if cur else '', 'kind': kind,
                          'trans': trans, 'body': int(body), 'word': w,
                          'glyphs': ' '.join(to_glyphs(w))})
    with open(prefix + '.words.tsv', 'w', encoding='utf-8') as f:
        f.write('page\tline\tpos\tnline\tpara\tcurrier\till\tkind\ttrans\tbody\tword\tglyphs\n')
        for w in words:
            f.write('\t'.join(str(w[k]) for k in
                    ('page','line','pos','nline','para','currier','ill','kind','trans','body','word','glyphs')) + '\n')
    with open(prefix + '.pages.tsv', 'w', encoding='utf-8') as f:
        f.write('page\tcurrier\till\tquire\tfolio_section\thand\n')
        for p in pages:
            f.write('\t'.join([p['page'], p['currier'], p['ill'], p['quire'], p['folio_section'], p['hand']]) + '\n')
    # diagnostics
    body = [w for w in words if w['body']]
    print('pages', len(pages), 'words', len(words), 'body words', len(body))
    print('currier page counts', collections.Counter(p['currier'] for p in pages))
    print('ill page counts', collections.Counter(p['ill'] for p in pages))
    print('body words by currier', collections.Counter(w['currier'] for w in body))
    chars = collections.Counter(''.join(w['word'] for w in body))
    print('non-alnum chars in words:', {c: n for c, n in chars.items() if not c.isalpha()})
    print('rare letters:', {c: n for c, n in chars.items() if c.isalpha() and n < 200})
    gl = collections.Counter(g for w in body for g in w['glyphs'].split())
    print('glyph inventory', len(gl), gl.most_common())
    print('words with empty glyphs', sum(1 for w in body if not w['word']))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
