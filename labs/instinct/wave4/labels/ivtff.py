"""Shared IVTFF parser for wave 4 label analysis.

Independent re-implementation: does not import or reuse any earlier lane's code.

Cleaning conventions (stated so every number is traceable):
  * <->  drawing intrusion  -> word separator   (README pitfall: never delete)
  * <~>  -> word separator
  * <...>  other inline tags (comments <!...>, <%> start-of-para, <$> end-of-line) -> removed
  * [a:b]  editorial alternative -> keep "a" (the reading of this transcription)
  * {...}  inline comment/ligature note -> unwrapped (content kept)
  * @NNN;  non-Voynich symbol codes -> removed
  * word separators: . , whitespace ;  apostrophe stays inside the word
"""
import re
import os

PAGE_RE = re.compile(r'^<([^>.\s]+)>\s*(?:<!\s*(.*)>)?\s*$')
LOCUS_RE = re.compile(r'^<([^>.\s]+)\.([^,>]+),([^>]*)>\s*(.*)$')
META_RE = re.compile(r'\$([A-Z])=([^\s>]+)')

TAG_RE = re.compile(r'<[^>]*>')
BRACKET_RE = re.compile(r'\[([^\]]*)\]')
ATCODE_RE = re.compile(r'@\d+;')
BRACE_RE = re.compile(r'\{([^}]*)\}')
SPLIT_RE = re.compile(r'[.,\s]+')


def clean_text(raw):
    s = raw
    s = s.replace('<->', ' ').replace('<~>', ' ')
    s = TAG_RE.sub(' ', s)
    s = BRACKET_RE.sub(lambda m: m.group(1).split(':')[0], s)
    s = ATCODE_RE.sub('', s)
    s = BRACE_RE.sub(lambda m: m.group(1), s)
    s = s.replace('\u2019', "'")
    return s


def tokens_of(raw):
    s = clean_text(raw)
    out = []
    for tok in SPLIT_RE.split(s):
        tok = tok.strip("'`^\"!()[]{}:;<>~-*")
        if tok:
            out.append(tok)
    return out


def parse(path):
    """Return (pages, loci).

    pages: page id -> dict(section=$I, hand=$H, currier=$L, quire=$Q, illus=$P, page_no=$P? )
    loci:  list of dict(page, locus, qual, ltype, sub, subtype, raw, tokens)
    """
    pages = {}
    loci = []
    cur_page = None
    with open(path, encoding='latin-1') as fh:
        for line in fh:
            line = line.rstrip('\n')
            if not line.strip():
                continue
            if line.startswith('#'):
                continue
            m = LOCUS_RE.match(line)
            if m:
                page, loc, tag, raw = m.groups()
                tag = tag.strip()
                qual = tag[0] if tag and not tag[0].isalnum() else ''
                rest = tag[1:] if qual else tag
                ltype = rest[0] if rest else ''
                subtype = rest[1:] if len(rest) > 1 else ''
                loci.append(dict(page=page, locus=loc, qual=qual, ltype=ltype,
                                 subtype=subtype, tag=tag, raw=raw,
                                 tokens=tokens_of(raw)))
                continue
            m = PAGE_RE.match(line)
            if m:
                page, meta = m.groups()
                d = dict(META_RE.findall(meta or ''))
                pages[page] = d
                cur_page = page
                continue
    return pages, loci


def section_of(pages, page):
    return pages.get(page, {}).get('I', '?')


def hand_of(pages, page):
    return pages.get(page, {}).get('H', '?')


def currier_of(pages, page):
    return pages.get(page, {}).get('L', '?')


def folio_of(page):
    """Base folio id, stripping recto/verso digits: f88r, f89r1, f89r2 -> f88r, f89r, f89r."""
    m = re.match(r'^(f[^rv]*[rv])', page)
    return m.group(1) if m else page


SECTION_NAMES = {
    'H': 'herbal', 'P': 'pharmaceutical', 'A': 'astronomical', 'Z': 'zodiac',
    'B': 'balneological', 'C': 'cosmological', 'T': 'text-only', 'S': 'starred-recipes',
}

LABEL_CLASS = {
    'c': 'jar/container', 'f': 'plant fragment', 's': 'star', 't': 'tube',
    'n': 'nymph', 'z': 'zodiac figure', 'a': 'a-class', 'p': 'p-class',
    'x': 'x-class', '': 'untyped label',
}


if __name__ == '__main__':
    import sys
    p = sys.argv[1] if len(sys.argv) > 1 else 'data/ZL3b-n.txt'
    pages, loci = parse(p)
    print('pages', len(pages), 'loci', len(loci))
    from collections import Counter
    print('types', Counter(l['ltype'] for l in loci))
    print('label subtypes', Counter(l['subtype'] for l in loci if l['ltype'] == 'L'))
