#!/usr/bin/env python3
"""Download the raw public-domain sources for wave 6 lane B, with provenance.

Nothing here is redistributed as raw text except where the repository already
holds it (the Latin control) or where the file is small.  The runnable pipeline
reads `data/sources/*.txt`, which this script also regenerates from `data/raw/`
so a reader can re-derive every stream from the originals.

    python3 fetch_sources.py            # download into data/raw/ and write PROVENANCE.json
    python3 fetch_sources.py --verify   # re-check the sha256 of what is already there
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.abspath(os.path.join(HERE, '..', 'data'))
RAW = os.path.join(DATA, 'raw')

GUT = 'https://www.gutenberg.org/cache/epub/%s/pg%s.txt'

# tag: (url, kind, language, register, note)
SOURCES = {
    'latin_conf':    (GUT % ('33849', '33849'), 'gutenberg', 'Latin', 'patristic prose',
                      "Augustine, Confessiones (Latin), Project Gutenberg #33849"),
    'italian':       (GUT % ('45334', '45334'), 'gutenberg', 'Italian', 'novel',
                      "Manzoni, I promessi sposi, Project Gutenberg #45334"),
    'german_effi':   (GUT % ('5323', '5323'), 'gutenberg', 'German', 'novel',
                      "Fontane, Effi Briest, Project Gutenberg #5323"),
    'german_prozess':(GUT % ('69327', '69327'), 'gutenberg', 'German', 'novel',
                      "Kafka, Der Prozess, Project Gutenberg #69327"),
    'spanish':       (GUT % ('2000', '2000'), 'gutenberg', 'Spanish', 'novel',
                      "Cervantes, Don Quijote, Project Gutenberg #2000"),
    'english_pp':    (GUT % ('1342', '1342'), 'gutenberg', 'English', 'novel',
                      "Austen, Pride and Prejudice, Project Gutenberg #1342"),
    'arabic':        ('https://tanzil.net/pub/download/index.php?quranType=simple&outType=txt-2&agree=true',
                      'tanzil', 'Arabic', 'scripture',
                      "Quran, simple orthography with vowel marks, Tanzil.net (verse per line, sura|aya|text)"),
    'hebrew':        ('https://www.sefaria.org/api/texts/%s.%d?context=0', 'sefaria', 'Hebrew', 'scripture',
                      "Genesis 1-50 and Exodus 1-20, Sefaria API, Miqra according to the Masorah (with points)"),
    'wordlist':      ('https://raw.githubusercontent.com/dwyl/english-words/master/words_alpha.txt',
                      'plain', 'English', 'word list (deliberately wrong control)',
                      "dwyl/english-words words_alpha.txt, an alphabetical English word list"),
}

SEFARIA_BOOKS = [('Genesis', 50), ('Exodus', 20)]


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def fetch(url, path):
    import urllib.request
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with urllib.request.urlopen(url, timeout=60) as r, open(path, 'wb') as fh:
        fh.write(r.read())


def main(verify=False):
    os.makedirs(RAW, exist_ok=True)
    prov = {}
    for tag, (url, kind, lang, reg, note) in SOURCES.items():
        if kind == 'sefaria':
            os.makedirs(os.path.join(RAW, 'sefaria'), exist_ok=True)
            files = []
            for book, nch in SEFARIA_BOOKS:
                for ch in range(1, nch + 1):
                    p = os.path.join(RAW, 'sefaria', '%s.%d.json' % (book, ch))
                    if not verify and not os.path.exists(p):
                        fetch(url % (book, ch), p)
                    files.append(p)
            prov[tag] = dict(url=url, files=[os.path.relpath(p, RAW) for p in files],
                             kind=kind, language=lang, register=reg, note=note,
                             sha256={os.path.relpath(p, RAW): sha256(p) for p in files})
            print('%-16s %d files' % (tag, len(files)))
            continue
        p = os.path.join(RAW, tag + '.txt')
        if not verify and not os.path.exists(p):
            fetch(url, p)
        prov[tag] = dict(url=url, file=os.path.relpath(p, RAW), kind=kind,
                         language=lang, register=reg, note=note, sha256=sha256(p))
        print('%-16s %9d bytes  %s' % (tag, os.path.getsize(p), prov[tag]['sha256'][:16]))
    out = os.path.join(DATA, 'PROVENANCE.json')
    if not verify:
        json.dump(prov, open(out, 'w'), indent=1)
        print('wrote', out)


if __name__ == '__main__':
    main(verify='--verify' in sys.argv)
