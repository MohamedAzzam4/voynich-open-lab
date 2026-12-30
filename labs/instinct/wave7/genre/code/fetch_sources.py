#!/usr/bin/env python3
"""Wave 7 lane B: fetch the non-narrative corpora and record provenance.

Every source is public domain (Project Gutenberg, or The Latin Library, which
carries out-of-copyright classical texts).  Raw downloads land in data/raw/ and
are not redistributed; data/sources/*.txt are the exact token streams the run
reads, and data/PROVENANCE.json carries the URL and sha256 of every raw file.

    python3 fetch_sources.py
"""
import hashlib
import json
import os
import re
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.abspath(os.path.join(HERE, '..'))
RAW = os.path.join(G, 'data', 'raw')
os.makedirs(RAW, exist_ok=True)

UA = {'User-Agent': 'Mozilla/5.0 (research; corpus construction)'}

# Project Gutenberg: one file per corpus.
GUTENBERG = [
    ('english_recipes',  65061, 'Farmer, The Boston Cooking-School Cook Book (1896)', 'English', 'recipe collection'),
    ('english_recipes2', 10136, 'Beeton, The Book of Household Management (1861)', 'English', 'recipe / household manual'),
    ('english_herbal',   49513, 'Culpeper, The Complete Herbal (1653)', 'English', 'herbal'),
    ('english_law',      30802, 'Blackstone, Commentaries on the Laws of England, Book I (1765)', 'English', 'legal treatise'),
    ('english_tech',     10998, 'Bourne, A Catechism of the Steam Engine (1850)', 'English', 'technical manual'),
    ('english_index',    12342, 'Nuttall, The Nuttall Encyclopaedia (1900)', 'English', 'dictionary / index'),
    ('english_med',      74359, 'Buchan, Domestic Medicine (1769)', 'English', 'medical manual'),
    ('italian_recipes',  59047, 'Artusi, La scienza in cucina e l\'arte di mangiar bene (1891)', 'Italian', 'recipe collection'),
    ('german_recipes',   13921, 'Heyl, Volks-Kochbuch (1905)', 'German', 'recipe collection'),
    ('german_pharm',     71452, 'Tschirch, Handbuch der Pharmakognosie, Bd. 2 (1912)', 'German', 'pharmacognosy manual'),
]

# The Latin Library: several HTML pages per work, parsed with the same reader
# wave 4 used for the Caesar control (paragraph = page, sentence = line).
LATIN = [
    ('latin_recipes', 'Apicius, De Re Coquinaria (books 1-5 as digitised)',
     ['apicius/apicius%d.shtml' % i for i in range(1, 6)], 'Latin', 'recipe collection'),
    ('latin_law', 'Gaius, Institutiones',
     ['gaius%d.html' % i for i in range(1, 5)], 'Latin', 'legal textbook'),
    ('latin_agri', 'Columella, De Re Rustica',
     ['columella/columella.rr%d.shtml' % i for i in range(1, 13)], 'Latin', 'agricultural manual'),
    ('latin_arch', 'Vitruvius, De Architectura',
     ['vitruvius/vitruvius%d.html' % i for i in range(1, 11)], 'Latin', 'technical manual'),
    ('latin_nat', 'Pliny the Elder, Naturalis Historia (books 2-5)',
     ['pliny.nh%d.html' % i for i in range(2, 6)], 'Latin', 'natural history'),
]

PG = 'https://www.gutenberg.org/cache/epub/%d/pg%d.txt'
LL = 'https://www.thelatinlibrary.com/%s'


def get(url, path, tries=3):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as fh:
                blob = fh.read()
            if len(blob) < 500:
                raise IOError('short body %d' % len(blob))
            with open(path, 'wb') as fh:
                fh.write(blob)
            return blob
        except Exception as e:                       # noqa: BLE001
            if k == tries - 1:
                raise
            time.sleep(2 + 3 * k)
    raise RuntimeError('unreachable')


def sha(blob):
    return hashlib.sha256(blob).hexdigest()


def main():
    prov = {}
    for tag, pid, note, lang, reg in GUTENBERG:
        url = PG % (pid, pid)
        path = os.path.join(RAW, tag + '.txt')
        blob = get(url, path)
        prov[tag] = dict(url=url, file=os.path.relpath(path, G), kind='gutenberg',
                         language=lang, register=reg, note=note, sha256=sha(blob),
                         bytes=len(blob))
        print('%-16s %8d bytes  %s' % (tag, len(blob), note))
    for tag, note, pages, lang, reg in LATIN:
        urls, hashes, total = [], [], 0
        for rel in pages:
            url = LL % rel
            path = os.path.join(RAW, tag, rel.replace('/', '_'))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            blob = get(url, path)
            urls.append(url)
            hashes.append(sha(blob))
            total += len(blob)
        prov[tag] = dict(url=urls, file=os.path.relpath(os.path.join(RAW, tag), G),
                         kind='thelatinlibrary', language=lang, register=reg,
                         note=note, sha256=hashes, bytes=total)
        print('%-16s %8d bytes  %s (%d pages)' % (tag, total, note, len(pages)))
    out = os.path.join(G, 'data', 'PROVENANCE.json')
    json.dump(prov, open(out, 'w'), indent=1, ensure_ascii=False)
    print('\nwrote data/PROVENANCE.json (%d corpora)' % len(prov))


if __name__ == '__main__':
    main()
