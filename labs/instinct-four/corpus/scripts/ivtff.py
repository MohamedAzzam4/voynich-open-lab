"""Minimal, strict IVTFF 2.0 parser (per IVTFF_format.pdf v2.0.2, July 2025)."""
import re, sys, json

HEADER_RE = re.compile(r'^#=IVTFF\s+(\S+)\s+(\S+)\s+(\S)\s+(\d+)')
PAGE_RE = re.compile(r'^<([^.<>]+)>\s*(.*)$')
LOCUS_RE = re.compile(r'^<([^.<>]+)\.(\d+),([^\s>]*)>[ \t]*(.*)$')
TAG_RE = re.compile(r'<@([A-Z])=([^>]*)>')
VAR_RE = re.compile(r'\$([A-Z])=(\S)')

class Locus:
    __slots__ = ('page','num','locator','ltype','transcriber','raw','text','tokens',
                 'flags','line','comments','tags','seps')
    def __init__(self):
        self.comments=[]; self.tags={}; self.flags={}; self.tokens=[]

def _flush(cur, tokens, seps, sep):
    if cur:
        tokens.append(''.join(cur)); cur.clear()
    if sep: seps.append(sep)

def tokenize(text, keep_uncertain_space=True):
    """Return (tokens, seps, flags). Separators: '.' certain, ',' uncertain,
    <-> / <~> drawing intrusion (certain space). Alternatives -> first option."""
    tokens=[]; seps=[]; cur=[]
    flags={'alt':0,'unread':0,'unread_any':0,'lig':0,'high':0,'uspace':0,
           'comment':0,'tag':0,'draw':0,'para_start':0,'para_end':0}
    i=0; n=len(text); pending_sep=None
    while i<n:
        if text.startswith('<!', i):
            j=text.find('>', i)
            if j<0: j=n-1
            flags['comment']+=1; i=j+1; continue
        if text.startswith('<@', i):
            j=text.find('>', i)
            if j<0: j=n-1
            flags['tag']+=1; i=j+1; continue
        if text.startswith('<%>', i):
            flags['para_start']+=1; i+=3; continue
        if text.startswith('<$>', i):
            flags['para_end']+=1; i+=3; continue
        if text.startswith('<->', i) or text.startswith('<~>', i):
            flags['draw']+=1
            if cur: tokens.append(''.join(cur)); cur.clear()
            seps.append('<->'); pending_sep=None
            i+=3; continue
        c=text[i]
        if c=='@':
            m=re.match(r'@(\d{3});', text[i:])
            if m:
                cur.append(m.group(0)); flags['high']+=1; i+=len(m.group(0)); continue
            cur.append(c); i+=1; continue
        if c=='{':
            j=text.find('}', i)
            if j<0: j=n-1
            inner=text[i+1:j]
            cur.append(inner); flags['lig']+=1; i=j+1; continue
        if c=='[':
            j=text.find(']', i)
            if j<0: j=n-1
            inner=text[i+1:j]
            opts=inner.split(':')
            cur.append(opts[0]); flags['alt']+=1; i=j+1; continue
        if c in '.,':
            if cur: tokens.append(''.join(cur)); cur.clear()
            if c==',': flags['uspace']+=1
            seps.append(c); i+=1; continue
        if c=='?':
            if text.startswith('???', i):
                cur.append('???'); flags['unread']+=1; i+=3; continue
            cur.append('?'); flags['unread_any']+=1; i+=1; continue
        cur.append(c); i+=1
    if cur: tokens.append(''.join(cur))
    if not keep_uncertain_space:
        pass
    return tokens, seps, flags

def parse(path):
    header=None; pages=[]; loci=[]
    cur_page=None; page_vars={}; page_comments=[]
    pending=None  # locus being built (continuation)
    buf=[]
    with open(path, encoding='latin-1') as f:
        lines=f.read().split('\n')
    for ln_no, line in enumerate(lines, 1):
        line=line.rstrip('\r')
        if line=='' :
            continue
        if line.startswith('#'):
            if header is None and line.startswith('#=IVTFF'):
                m=HEADER_RE.match(line)
                header={'alphabet':m.group(1),'version':m.group(2),'type':m.group(3),'vnum':m.group(4)} if m else {'raw':line}
            elif cur_page:
                page_comments.append(line.lstrip('# ').strip())
            continue
        if line.startswith('/'):
            buf.append(line[1:])
            continue
        if line.startswith('<'):
            if pending is not None:
                _close(pending, buf, loci)
                pending=None; buf=[]
            m=PAGE_RE.match(line)
            if m and '.' not in m.group(1):
                cur_page=m.group(1)
                rest=m.group(2)
                page_vars={}
                for k,v in VAR_RE.findall(rest):
                    page_vars[k]=v
                pages.append({'page':cur_page,'vars':page_vars,'comments':[]})
                continue
            m=LOCUS_RE.match(line)
            if not m:
                raise ValueError('unparsed line %d: %r'%(ln_no,line[:80]))
            loc=Locus()
            loc.page=m.group(1); loc.num=int(m.group(2)); loc.line=ln_no
            code=m.group(3)
            if ';' in code:
                code,tid=code.split(';',1); loc.transcriber=tid
            else:
                loc.transcriber=None
            loc.locator=code[0] if code else '?'
            loc.ltype=code[1:] if len(code)>1 else '?'
            loc.raw=m.group(4)
            buf=[loc.raw]
            pending=loc
            continue
        else:
            raise ValueError('bad first char line %d: %r'%(ln_no,line[:80]))
    if pending is not None:
        _close(pending, buf, loci)
    # attach page comments
    pmap={p['page']:p for p in pages}
    for p in pages:
        pass
    return header, pages, loci

def _close(loc, buf, loci):
    raw=''.join(buf)
    toks, seps, flags = tokenize(raw)
    loc.raw=raw.rstrip()
    for k,v in TAG_RE.findall(raw):
        loc.tags[k]=v
    loc.tokens=toks
    loc.seps=seps
    loc.flags=flags
    loc.text=' '.join(toks)
    loci.append(loc)

def assign_page_comments(pages, path):
    """Re-read to attach the '# section' style comments that precede each page header."""
    cur=None
    with open(path, encoding='latin-1') as f:
        for line in f:
            line=line.rstrip('\r\n')
            if line.startswith('<') and '.' not in line.split('>')[0]:
                m=PAGE_RE.match(line)
                if m:
                    cur=m.group(1)
                    continue
            if line.startswith('#') and cur:
                for p in pages:
                    if p['page']==cur:
                        p['comments'].append(line.lstrip('# ').strip()); break
    return pages
