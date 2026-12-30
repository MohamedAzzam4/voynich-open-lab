#!/usr/bin/env python3
"""Wave 17 lane A: fetch the four registers the branch did not have, and build
their token streams.

Wave 7's fifteen non-narrative corpora cover recipe, herbal, law, technical,
dictionary, medical, pharmacognosy, agricultural and natural-history registers.
The question this lane was given names four more: catalogue or inventory,
devotional, correspondence and list.  This script adds one corpus for each of the
first three and keeps the branch's dictionary as the list.

Every source is public domain: Project Gutenberg, or The Latin Library, which
carries out-of-copyright classical texts.  Raw downloads land in `data/raw/` and
are not redistributed; `data/sources/*.txt` are the exact token streams the run
reads, one source line per line, and `data/PROVENANCE.json` carries the URL and
the sha256 of every raw file.

Construction is wave 6's, imported not re-written: `fingerprint.gutenberg_body`
and `fingerprint.sentences` for the Gutenberg texts, `wave4.latin_corpus` for the
Latin Library pages (paragraph = page, sentence = line, ASCII letters only), the
same readers that built the wave 6 and wave 7 corpora.

    python3 fetch_sources.py
"""
import hashlib
import json
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.abspath(os.path.join(HERE, '..'))
LAB = os.path.abspath(os.path.join(G, '..', '..'))
RAW = os.path.join(G, 'data', 'raw')
SRC = os.path.join(G, 'data', 'sources')
for _p in (os.path.join(LAB, 'wave6', 'fingerprint', 'code'),
           os.path.join(LAB, 'wave4', 'generator', 'code')):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import fingerprint as F6                                             # noqa: E402
import wave4 as W4                                                   # noqa: E402

UA = {'User-Agent': 'Mozilla/5.0 (research; corpus construction)'}
PG = 'https://www.gutenberg.org/cache/epub/%d/pg%d.txt'
LL = 'https://www.thelatinlibrary.com/%s'

# tag, Gutenberg id, note, language, register
GUTENBERG = [
    ('english_catalogue', 46543,
     'The Franklin Bookshop, Nature Books Popular and Scientific (1910)',
     'English', 'bookseller catalogue'),
    ('english_prayer', 29622,
     'The Book of Common Prayer (Episcopal Church in Scotland)',
     'English', 'liturgy'),
    ('english_imitation', 1653,
     'Thomas a Kempis, The Imitation of Christ (English translation)',
     'English', 'devotional treatise'),
]

# tag, note, pages, language, register
LATIN = [
    ('latin_plin_ep', 'Pliny the Younger, Epistulae (books 1-10)',
     ['pliny.ep%d.html' % i for i in range(1, 11)], 'Latin', 'correspondence'),
]


def get(url, path, tries=3):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as fh:
                blob = fh.read()
            if len(blob) < 500:
                raise IOError('short body %d' % len(blob))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'wb') as fh:
                fh.write(blob)
            return blob
        except Exception:                                        # noqa: BLE001
            if k == tries - 1:
                raise
            time.sleep(2 + 3 * k)
    raise RuntimeError('unreachable')


def sha(blob):
    return hashlib.sha256(blob).hexdigest()


def natural(key):
    """`lib1.ch04` sorts by book then chapter, not alphabetically."""
    lib, ch = key.split('.')
    return (int(lib[3:]), int(ch[2:]))


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(SRC, exist_ok=True)
    prov = {}
    streams = {}
    for tag, pid, note, lang, reg in GUTENBERG:
        url = PG % (pid, pid)
        path = os.path.join(RAW, tag + '.txt')
        blob = get(url, path)
        prov[tag] = dict(url=url, file=os.path.relpath(path, G), kind='gutenberg',
                         language=lang, register=reg, note=note,
                         sha256=sha(blob), bytes=len(blob))
        streams[tag] = F6.sentences(F6.gutenberg_body(path))
        print('%-18s %8d bytes  %s' % (tag, len(blob), note))
    for tag, note, pages, lang, reg in LATIN:
        urls, hashes, total = [], [], 0
        paths = []
        for rel in pages:
            url = LL % rel
            path = os.path.join(RAW, tag, rel.replace('/', '_'))
            blob = get(url, path)
            urls.append(url)
            hashes.append(sha(blob))
            total += len(blob)
            paths.append(path)
        prov[tag] = dict(url=urls, file=os.path.relpath(os.path.join(RAW, tag), G),
                         kind='thelatinlibrary', language=lang, register=reg,
                         note=note, sha256=hashes, bytes=total)
        parsed = W4.latin_corpus(paths)
        streams[tag] = [L for k in sorted(parsed, key=natural) for L in parsed[k]['lines']]
        print('%-18s %8d bytes  %s (%d pages)' % (tag, total, note, len(pages)))
    info = {}
    for tag, s in streams.items():
        path = os.path.join(SRC, tag + '.txt')
        with open(path, 'w', encoding='utf-8') as fh:
            for L in s:
                fh.write(' '.join(L) + '\n')
        info[tag] = dict(lines=len(s), tokens=sum(len(L) for L in s),
                         mean_line=sum(len(L) for L in s) / max(1, len(s)),
                         file=os.path.relpath(path, G))
        print('%-18s %7d lines %8d tokens  mean line %5.2f' % (
            tag, info[tag]['lines'], info[tag]['tokens'], info[tag]['mean_line']))
    json.dump(prov, open(os.path.join(G, 'data', 'PROVENANCE.json'), 'w'),
              indent=1, ensure_ascii=False)
    json.dump(info, open(os.path.join(G, 'data', 'streams.json'), 'w'), indent=1)
    short = [t for t, v in info.items() if v['tokens'] < 23143]
    print('\ntotal 23143 tokens needed; short of it: %s' % (short or 'none'))


if __name__ == '__main__':
    main()
