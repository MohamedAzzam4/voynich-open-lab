#!/usr/bin/env python3
"""Wave 7 lane B: is the manuscript's low phrase repetition a genre effect?

Wave 6 lane B compared the manuscript's corpus fingerprint against eleven real
corpora and found one departure no real text shared: phrase repetition, 110
repeated trigram types against a real range of 242 to 1,239.  Every corpus in
that comparison was narrative prose (novels, an epic, scripture, a memoir, a
confession).  Narrative repeats dialogue tags, names and formulaic openings.  A
herbal, a recipe collection, a technical manual or a dictionary does not.

This lane re-runs the same instrument on fifteen size-matched non-narrative
corpora in four languages, then asks whether 110 is inside the envelope of real
non-narrative text, and re-tests the two other features that fell outside the
wave-6 envelope (hapax share, doubleton share).

Stages:
  build   parse the raw sources into token streams, one line per source line
  e1      the 13-feature table, natural lines, 23,143 tokens, 82 pages
  e2      repetition under four line definitions (natural, 7, 9, 20 tokens)
  e3      the envelope tests: rep3, rep3 share, hapax, doubleton, tripleton
  e4      the order-information null: rep3 against a within-corpus shuffle
  e5      sensitivity: window, size-matched at the shortest corpus, transcription

Construction is wave 6's, imported rather than re-written: `fingerprint.py`
supplies the tokenizer, the sentence splitter, the 23,143-token cut, the
82-page pagination and the mid-text sampling, and `corpus_disc.features` is the
instrument itself.

    python3 genre.py build
    python3 genre.py e1 e2 e3 e4 e5
"""
import csv
import json
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.abspath(os.path.join(HERE, '..'))
DATA = os.path.join(G, 'data')
TAB = os.path.join(G, 'tables')
SRC = os.path.join(DATA, 'sources')
RAW = os.path.join(DATA, 'raw')


def find_root(start):
    d = start
    for _ in range(8):
        if os.path.exists(os.path.join(d, 'data', 'ZL3b-n.txt')):
            return d
        d = os.path.dirname(d)
    raise RuntimeError('transcriptions not found above %s' % start)


ROOT = find_root(HERE)
sys.path.insert(0, os.path.join(ROOT, 'labs', 'instinct', 'wave5', 'discriminator'))
import corpus_disc as CD           # the wave-5 instrument
sys.path.insert(0, os.path.join(ROOT, 'labs', 'instinct', 'wave6', 'fingerprint', 'code'))
import fingerprint as F6           # wave 6's construction, imported not copied
sys.path.insert(0, os.path.join(ROOT, 'labs', 'instinct', 'wave4', 'generator', 'code'))
import wave4 as W                  # the Latin Library reader the Caesar control uses

N_TOKENS = F6.N_TOKENS             # 23,143
N_PAGES = F6.N_PAGES               # 82
FEATS = CD.CORPUS_LEVEL            # the 13 features that carry a verdict

# ---------------------------------------------------------------------------
# the corpora
# ---------------------------------------------------------------------------
# Existing wave-6 corpora, reused unchanged through wave 6's own code path.
NARRATIVE = [
    ('latin_caesar',    'Latin',   'narrative',     'commentary',      'Caesar, De Bello Gallico 1-8'),
    ('latin_conf',      'Latin',   'narrative',     'confession',      'Augustine, Confessiones'),
    ('italian',         'Italian', 'narrative',     'novel',           'Manzoni, I promessi sposi'),
    ('german_effi',     'German',  'narrative',     'novel',           'Fontane, Effi Briest'),
    ('german_prozess',  'German',  'narrative',     'novel',           'Kafka, Der Prozess'),
    ('spanish',         'Spanish', 'narrative',     'novel',           'Cervantes, Don Quijote'),
    ('english_pp',      'English', 'narrative',     'novel',           'Austen, Pride and Prejudice'),
    ('arabic',          'Arabic',  'narrative',     'scripture',       'Quran, unpointed'),
    ('hebrew',          'Hebrew',  'narrative',     'scripture',       'Genesis + Exodus, unpointed'),
]

# New non-narrative corpora built by this lane.
NONNARRATIVE = [
    ('english_recipes',  'English', 'non-narrative', 'recipe collection', 'Farmer, Boston Cooking-School Cook Book (1896)'),
    ('english_recipes2', 'English', 'non-narrative', 'recipe / household manual', 'Beeton, Book of Household Management (1861)'),
    ('english_herbal',   'English', 'non-narrative', 'herbal',           'Culpeper, The Complete Herbal (1653)'),
    ('english_law',      'English', 'non-narrative', 'legal treatise',   'Blackstone, Commentaries, Book I (1765)'),
    ('english_tech',     'English', 'non-narrative', 'technical manual', 'Bourne, A Catechism of the Steam Engine (1850)'),
    ('english_index',    'English', 'non-narrative', 'dictionary / index', 'Nuttall, The Nuttall Encyclopaedia (1900)'),
    ('english_med',      'English', 'non-narrative', 'medical manual',   'Buchan, Domestic Medicine (1769)'),
    ('italian_recipes',  'Italian', 'non-narrative', 'recipe collection', 'Artusi, La scienza in cucina (1891)'),
    ('german_recipes',   'German',  'non-narrative', 'recipe collection', 'Heyl, Volks-Kochbuch (1905)'),
    ('german_pharm',     'German',  'non-narrative', 'pharmacognosy manual', 'Tschirch, Handbuch der Pharmakognosie II (1912)'),
    ('latin_recipes',    'Latin',   'non-narrative', 'recipe collection', 'Apicius, De Re Coquinaria'),
    ('latin_law',        'Latin',   'non-narrative', 'legal textbook',   'Gaius, Institutiones'),
    ('latin_agri',       'Latin',   'non-narrative', 'agricultural manual', 'Columella, De Re Rustica'),
    ('latin_arch',       'Latin',   'non-narrative', 'technical manual', 'Vitruvius, De Architectura'),
    ('latin_nat',        'Latin',   'non-narrative', 'natural history',  'Pliny, Naturalis Historia 2-5'),
]

# Which raw reader each new corpus uses, and its file layout.
KIND = {}
for _t in ['english_recipes', 'english_recipes2', 'english_herbal', 'english_law',
           'english_tech', 'english_index', 'english_med', 'italian_recipes',
           'german_recipes', 'german_pharm']:
    KIND[_t] = ('gutenberg', _t + '.txt')
LAT_PAGES = {
    'latin_recipes': ['apicius/apicius%d.shtml' % i for i in range(1, 6)],
    'latin_law':     ['gaius%d.html' % i for i in range(1, 5)],
    'latin_agri':    ['columella/columella.rr%d.shtml' % i for i in range(1, 13)],
    'latin_arch':    ['vitruvius/vitruvius%d.html' % i for i in range(1, 11)],
    'latin_nat':     ['pliny.nh%d.html' % i for i in range(2, 6)],
}
for _t, _p in LAT_PAGES.items():
    KIND[_t] = ('thelatinlibrary', _p)

NEW = [t for t, *_ in NONNARRATIVE]
NARR = [t for t, *_ in NARRATIVE]
ALL = ['voynich'] + NARR + NEW
META = {t: dict(language=l, family=f, register=r, note=n) for t, l, f, r, n in
        [('voynich', '—', 'the object', 'Currier B prose', 'the manuscript')] + NARRATIVE + NONNARRATIVE}


# ---------------------------------------------------------------------------
# build: raw sources -> token streams, one line per source line
# ---------------------------------------------------------------------------

def stream_of(tag):
    kind, payload = KIND[tag]
    if kind == 'gutenberg':
        return F6.sentences(F6.gutenberg_body(os.path.join(RAW, payload)))
    pages = W.latin_corpus([os.path.join(RAW, tag, p.replace('/', '_')) for p in payload])
    return [L for p in pages.values() for L in p['lines']]


def build():
    os.makedirs(SRC, exist_ok=True)
    info = {}
    for tag in NEW:
        s = stream_of(tag)
        path = os.path.join(SRC, tag + '.txt')
        with open(path, 'w', encoding='utf-8') as fh:
            for L in s:
                fh.write(' '.join(L) + '\n')
        info[tag] = dict(lines=len(s), tokens=sum(len(L) for L in s),
                         mean_line=sum(len(L) for L in s) / max(1, len(s)),
                         file=os.path.relpath(path, G))
        print('%-16s %7d lines %8d tokens  mean line %5.2f' % (
            tag, info[tag]['lines'], info[tag]['tokens'], info[tag]['mean_line']))
    json.dump(info, open(os.path.join(DATA, 'streams.json'), 'w'), indent=1)
    short = [t for t, v in info.items() if v['tokens'] < N_TOKENS]
    print('\ntotal %d tokens needed; short of it: %s' % (N_TOKENS, short or 'none'))


def load_stream(tag):
    return [ln.split() for ln in open(os.path.join(SRC, tag + '.txt'), encoding='utf-8') if ln.strip()]


# ---------------------------------------------------------------------------
# corpus construction: wave 6's cut/paginate, applied to the new streams
# ---------------------------------------------------------------------------

def line_index_for(lines, tokoff):
    acc = 0
    for i, L in enumerate(lines):
        if acc >= tokoff:
            return i
        acc += len(L)
    return len(lines)


def make_new(tag, offset=None, n=N_TOKENS, npages=N_PAGES, line='natural'):
    s = load_stream(tag)
    tot = sum(len(L) for L in s)
    if offset is None:
        offset = 0 if tot <= n else (tot - n) // 2
    s = s[line_index_for(s, offset):]
    if line == 'natural':
        lines, _ = F6.cut(s, n)
        return F6.to_pages(F6.paginate(lines, npages), tag[:2])
    toks = [w for L in s for w in L][:n]
    return F6.to_pages(F6.paginate(F6.chunk(toks, int(line)), npages), tag[:2])


def corpus(tag, **kw):
    """(pages, order) for any corpus, in the manuscript's size and page shape."""
    if tag == 'voynich':
        c = CD.corpora()
        if kw.get('line', 'natural') == 'natural' and kw.get('offset') is None \
                and kw.get('npages', N_PAGES) == N_PAGES and kw.get('n', N_TOKENS) == N_TOKENS:
            return c['real'], c['order']
        lines = [L for p in c['order'] for L in c['real'][p]]
        n = kw.get('n', N_TOKENS)
        npages = kw.get('npages', N_PAGES)
        if kw.get('line', 'natural') == 'natural':
            return F6.to_pages(F6.paginate(F6.cut(lines, n)[0], npages), 'v'), None
        toks = [w for L in lines for w in L][:n]
        return F6.to_pages(F6.paginate(F6.chunk(toks, int(kw['line'])), npages), 'v'), None
    if tag in NEW:
        return make_new(tag, **kw), None
    return F6.make_corpus(tag, **kw)


def feats(tag, **kw):
    pages, order = corpus(tag, **kw)
    return CD.features(pages, order or list(pages))


def lines_of(tag, **kw):
    pages, order = corpus(tag, **kw)
    return [L for p in (order or list(pages)) for L in pages[p]]


# ---------------------------------------------------------------------------
# the repetition statistics, at the same definitions the instrument uses
# ---------------------------------------------------------------------------

def rep3_stats(lines):
    """Identical definitions to corpus_disc.features: a repeated trigram is a
    trigram type occurring at least twice within a line; the share is the
    fraction of trigram positions that start one."""
    tri = Counter()
    for L in lines:
        for i in range(len(L) - 2):
            tri[(L[i], L[i + 1], L[i + 2])] += 1
    rep = {k for k, v in tri.items() if v >= 2}
    tot3 = sum(max(0, len(L) - 2) for L in lines)
    starts = 0
    for L in lines:
        for i in range(len(L) - 2):
            if (L[i], L[i + 1], L[i + 2]) in rep:
                starts += 1
    n = sum(len(L) for L in lines)
    return dict(rep3=len(rep), rep3_token_share=starts / tot3 if tot3 else float('nan'),
                distinct3_per_token=len(tri) / n, trigram_positions=tot3)


def hapax_stats(pages, order):
    toks = [w for p in order for L in pages[p] for w in L]
    cnt = Counter(toks)
    types = len(cnt)
    c1 = sum(1 for v in cnt.values() if v == 1)
    c2 = sum(1 for v in cnt.values() if v == 2)
    c3 = sum(1 for v in cnt.values() if v == 3)
    return dict(tokens=len(toks), types=types, ttr=types / len(toks),
                hapax_share=c1 / types, doubleton_share=c2 / types,
                tripleton_share=c3 / types,
                mean_len=float(np.mean([len(w) for w in toks])))


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def save(name, obj):
    path = os.path.join(DATA, name)
    json.dump(obj, open(path, 'w'), indent=1, default=float)
    print('  wrote data/%s' % name)


def load(name):
    return json.load(open(os.path.join(DATA, name)))


def csvout(name, header, rows):
    with open(os.path.join(TAB, name), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
    print('  wrote tables/%s' % name)


def r6(x):
    return round(float(x), 6)


# ---------------------------------------------------------------------------
# e1: the 13-feature table
# ---------------------------------------------------------------------------

def e1():
    F = {}
    for tag in ALL:
        F[tag] = feats(tag)
        print('  %-17s types %5d  hapax %.4f  rep3 %5d  breadth %5.3f' % (
            tag, F[tag]['types'], F[tag]['hapax_share'], F[tag]['rep3'], F[tag]['type_page_breadth']))
    save('e01_features.json', dict(features=F, meta=META,
                                   design=dict(tokens=N_TOKENS, pages=N_PAGES, lines='natural')))
    rows = [['tokens', 'size'] + [F[t]['tokens'] for t in ALL]]
    rows += [[f, CD.FAMILY_OF[f]] + [r6(F[t][f]) for t in ALL] for f in FEATS]
    csvout('features.csv', ['feature', 'family'] + ALL, rows)


# ---------------------------------------------------------------------------
# e2: repetition under four line definitions
# ---------------------------------------------------------------------------

LINE_DEFS = ['natural', '7', '9', '20']


def e2():
    out = {}
    rows = []
    for tag in ALL:
        out[tag] = {}
        for ld in LINE_DEFS:
            lines = lines_of(tag, line=ld)
            s = rep3_stats(lines)
            s['mean_line'] = sum(len(L) for L in lines) / max(1, len(lines))
            out[tag][ld] = s
        r = [tag]
        for ld in LINE_DEFS:
            r += [out[tag][ld]['rep3'], r6(out[tag][ld]['rep3_token_share']),
                  r6(out[tag][ld]['distinct3_per_token']), round(out[tag][ld]['mean_line'], 2)]
        rows.append(r)
        print('  %-17s rep3 nat %5d  7 %5d  9 %5d  20 %5d' % (
            tag, out[tag]['natural']['rep3'], out[tag]['7']['rep3'],
            out[tag]['9']['rep3'], out[tag]['20']['rep3']))
    save('e02_lines.json', out)
    header = ['corpus']
    for ld in LINE_DEFS:
        header += ['rep3_%s' % ld, 'share_%s' % ld, 'distinct3_%s' % ld, 'meanline_%s' % ld]
    csvout('repetition_lines.csv', header, rows)


# ---------------------------------------------------------------------------
# e3: the envelope tests
# ---------------------------------------------------------------------------

def e3():
    F = load('e01_features.json')['features']
    L = load('e02_lines.json')
    P = {}
    for tag in ALL:
        pages, order = corpus(tag)
        P[tag] = hapax_stats(pages, order or list(pages))
    # validate the local statistic functions against the instrument, on every corpus
    chk = dict(rep3={}, rep3_token_share={}, distinct3_per_token={}, hapax_share={}, types={})
    for tag in ALL:
        s = rep3_stats(lines_of(tag))
        for k in ('rep3', 'rep3_token_share', 'distinct3_per_token'):
            chk[k][tag] = abs(s[k] - F[tag][k])
        chk['hapax_share'][tag] = abs(P[tag]['hapax_share'] - F[tag]['hapax_share'])
        chk['types'][tag] = abs(P[tag]['types'] - F[tag]['types'])
    worst = {k: max(v.items(), key=lambda kv: kv[1]) for k, v in chk.items()}
    print('  self-check against corpus_disc.features, worst absolute difference:')
    for k, (tag, d) in worst.items():
        print('    %-22s %.3g  (%s)' % (k, d, tag))
    chk = dict(worst_abs={k: dict(corpus=t, diff=d) for k, (t, d) in worst.items()})
    save('e03_hapax.json', dict(stats=P, check=chk))

    STATS = ['rep3', 'rep3_token_share', 'distinct3_per_token']
    ENV = {}
    for ld in LINE_DEFS:
        for s in STATS:
            nar = [L[t][ld][s] for t in NARR]
            non = [L[t][ld][s] for t in NEW]
            v = L['voynich'][ld][s]
            ENV['%s|%s' % (s, ld)] = dict(
                voynich=v, narrative_lo=min(nar), narrative_hi=max(nar),
                nonnarrative_lo=min(non), nonnarrative_hi=max(non),
                all_lo=min(nar + non), all_hi=max(nar + non),
                inside_narrative=bool(min(nar) <= v <= max(nar)),
                inside_nonnarrative=bool(min(non) <= v <= max(non)),
                inside_all=bool(min(nar + non) <= v <= max(nar + non)),
                below_nonnarrative=bool(v < min(non)),
                ratio_to_nonnarrative_min=v / min(non) if min(non) else float('nan'),
                nonnarrative=[(t, L[t][ld][s]) for t in NEW],
                narrative=[(t, L[t][ld][s]) for t in NARR])
    for s in ['hapax_share', 'doubleton_share', 'tripleton_share', 'ttr']:
        nar = [P[t][s] for t in NARR]
        non = [P[t][s] for t in NEW]
        v = P['voynich'][s]
        ENV[s] = dict(voynich=v, narrative_lo=min(nar), narrative_hi=max(nar),
                      nonnarrative_lo=min(non), nonnarrative_hi=max(non),
                      all_lo=min(nar + non), all_hi=max(nar + non),
                      inside_narrative=bool(min(nar) <= v <= max(nar)),
                      inside_nonnarrative=bool(min(non) <= v <= max(non)),
                      inside_all=bool(min(nar + non) <= v <= max(nar + non)),
                      above_nonnarrative=bool(v > max(non)),
                      below_nonnarrative=bool(v < min(non)),
                      nonnarrative=[(t, P[t][s]) for t in NEW],
                      narrative=[(t, P[t][s]) for t in NARR])
    save('e03_envelope.json', ENV)

    rows = []
    for k, e in ENV.items():
        rows.append([k, r6(e['voynich']), r6(e['narrative_lo']), r6(e['narrative_hi']),
                     r6(e['nonnarrative_lo']), r6(e['nonnarrative_hi']),
                     'inside' if e['inside_all'] else 'OUTSIDE'])
    csvout('envelope.csv', ['statistic', 'voynich', 'narr_lo', 'narr_hi', 'nonnarr_lo', 'nonnarr_hi', 'verdict'], rows)

    print('\n  envelope, natural lines:')
    for k, e in ENV.items():
        print('    %-28s voynich %10.4f  narrative [%9.4f,%9.4f]  non-narrative [%9.4f,%9.4f]  %s' % (
            k, e['voynich'], e['narrative_lo'], e['narrative_hi'],
            e['nonnarrative_lo'], e['nonnarrative_hi'], 'inside' if e['inside_all'] else 'OUTSIDE'))


# ---------------------------------------------------------------------------
# e4: the order-information null
# ---------------------------------------------------------------------------

def shuffle_null(lines, draws=60, seed=17):
    """Repetition expected from the corpus's own unigram profile and its own
    line lengths when word order carries no information at all."""
    lens = [len(L) for L in lines]
    toks = [w for L in lines for w in L]
    rng = random.Random(seed)
    rep, share = [], []
    for _ in range(draws):
        perm = toks[:]
        rng.shuffle(perm)
        cut, i = [], 0
        for L in lens:
            cut.append(perm[i:i + L])
            i += L
        s = rep3_stats(cut)
        rep.append(s['rep3'])
        share.append(s['rep3_token_share'])
    return dict(mean=float(np.mean(rep)), sd=float(np.std(rep)),
                p5=float(np.percentile(rep, 5)), p95=float(np.percentile(rep, 95)),
                share_mean=float(np.mean(share)), draws=draws)


def e4():
    L = load('e02_lines.json')
    out = {}
    rows = []
    for tag in ALL:
        out[tag] = {}
        for ld in ('natural', '9'):
            n = shuffle_null(lines_of(tag, line=ld))
            obs = L[tag][ld]['rep3']
            n.update(observed=obs, excess=obs / n['mean'] if n['mean'] else float('nan'),
                     above_p95=bool(obs > n['p95']))
            out[tag][ld] = n
            print('  %-17s lines %-7s observed %5d  shuffle %8.2f  excess %7.1fx  %s' % (
                tag, ld, obs, n['mean'], n['excess'], 'above p95' if n['above_p95'] else 'at chance'))
        rows.append([tag] + [x for ld in ('natural', '9') for x in
                             (L[tag][ld]['rep3'], r6(out[tag][ld]['mean']), round(out[tag][ld]['excess'], 2),
                              r6(out[tag][ld]['p95']))])
    save('e04_shuffle.json', out)
    csvout('shuffle_null.csv', ['corpus', 'rep3_nat', 'null_mean_nat', 'excess_nat', 'null_p95_nat',
                                'rep3_9', 'null_mean_9', 'excess_9', 'null_p95_9'], rows)


# ---------------------------------------------------------------------------
# e5: sensitivity
# ---------------------------------------------------------------------------

def full_lines(tag):
    """Every line of a corpus, before any size cut, so a window can be taken."""
    if tag == 'voynich':
        c = CD.corpora()
        return [L for p in c['order'] for L in c['real'][p]]
    if tag == 'latin_caesar':
        c = CD.corpora()
        return [L for p in c['lat_order'] for L in c['lat'][p]]
    if tag in NEW:
        return load_stream(tag)
    return F6.load_stream(tag)


def window(lines, offset, n=N_TOKENS):
    return F6.cut(lines[line_index_for(lines, offset):], n)[0]


def e5():
    out = {}
    # (a) windows: the same text, three different 23,143-token stretches
    win = {}
    for tag in ALL:
        lines = full_lines(tag)
        tot = sum(len(L) for L in lines)
        if tot < N_TOKENS:
            win[tag] = dict(short=True, total=tot)
            continue
        offs = (0, (tot - N_TOKENS) // 2, tot - N_TOKENS)
        rows = []
        for off in offs:
            L = window(lines, off)
            s = rep3_stats(L)
            rows.append(dict(offset=off, tokens=sum(len(x) for x in L), rep3=s['rep3'],
                             rep3_line9=rep3_stats(F6.chunk([w for x in L for w in x], 9))['rep3']))
        win[tag] = dict(short=False, rows=rows,
                        spread=max(r['rep3'] for r in rows) - min(r['rep3'] for r in rows),
                        spread9=max(r['rep3_line9'] for r in rows) - min(r['rep3_line9'] for r in rows))
        print('  %-17s rep3 over 3 windows %s   (9-token: %s)' % (
            tag, [r['rep3'] for r in rows], [r['rep3_line9'] for r in rows]))
    out['windows'] = win
    # (b) size-matched at the shortest corpus
    short_n = load('streams.json')['latin_recipes']['tokens']
    short_pages = max(4, int(round(N_PAGES * short_n / N_TOKENS)))
    size = {}
    for tag in ALL:
        f = feats(tag, n=short_n, npages=short_pages)
        s9 = rep3_stats(lines_of(tag, n=short_n, npages=short_pages, line='9'))
        size[tag] = dict(tokens=f['tokens'], types=f['types'], hapax_share=f['hapax_share'],
                         rep3=f['rep3'], rep3_token_share=f['rep3_token_share'],
                         distinct3_per_token=f['distinct3_per_token'], rep3_line9=s9['rep3'])
        print('  %-17s at %d tokens: types %5d  rep3 %4d  rep3(9) %4d' % (
            tag, f['tokens'], f['types'], size[tag]['rep3'], size[tag]['rep3_line9']))
    out['size_matched'] = dict(tokens=short_n, pages=short_pages, features=size)
    # (c) transcription: the same instrument on the second reading
    c = CD.corpora()
    zl = [L for p in c['order'] for L in c['real'][p]]
    it = [L for p in c['it_order'] for L in c['it'][p]]
    zl9 = rep3_stats(F6.chunk([w for L in zl for w in L], 9))
    it9 = rep3_stats(F6.chunk([w for L in it for w in L], 9))
    zln, itn = rep3_stats(zl), rep3_stats(it)
    out['transcription'] = dict(
        tokens=dict(zl=sum(len(L) for L in zl), it=sum(len(L) for L in it)),
        natural=dict(zl=zln, it=itn, gap=itn['rep3'] - zln['rep3']),
        line9=dict(zl=zl9, it=it9, gap=it9['rep3'] - zl9['rep3']))
    print('\n  transcription: natural lines ZL %d / IT %d (gap %d); 9-token lines ZL %d / IT %d (gap %d)' % (
        zln['rep3'], itn['rep3'], itn['rep3'] - zln['rep3'], zl9['rep3'], it9['rep3'], it9['rep3'] - zl9['rep3']))
    save('e05_sensitivity.json', out)
    rows = []
    for tag, w in win.items():
        if w['short']:
            rows.append([tag, 'window', 'rep3_natural', '', '', ''])
            continue
        v = [r['rep3'] for r in w['rows']]
        v9 = [r['rep3_line9'] for r in w['rows']]
        rows.append([tag, 'window', 'rep3_natural', min(v), max(v), w['spread']])
        rows.append([tag, 'window', 'rep3_line9', min(v9), max(v9), w['spread9']])
    for tag in ALL:
        rows.append([tag, 'size_%d' % short_n, 'rep3', size[tag]['rep3'], '', ''])
        rows.append([tag, 'size_%d' % short_n, 'rep3_line9', size[tag]['rep3_line9'], '', ''])
    csvout('sensitivity.csv', ['corpus', 'perturbation', 'statistic', 'min', 'max', 'range'], rows)


# ---------------------------------------------------------------------------
# e6: how big is a gap?  noise floors for the two features still outside
# ---------------------------------------------------------------------------

def e6():
    out = {}
    # (a) within-text spread of the inventory-shape statistics, three windows
    win = {}
    for tag in ALL:
        lines = full_lines(tag)
        tot = sum(len(L) for L in lines)
        if tot < N_TOKENS:
            win[tag] = dict(short=True)
            continue
        rows = []
        for off in (0, (tot - N_TOKENS) // 2, tot - N_TOKENS):
            L = window(lines, off)
            pages = F6.to_pages(F6.paginate(L, N_PAGES), 'w')
            h = hapax_stats(pages, list(pages))
            rows.append(dict(offset=off, types=h['types'], hapax_share=h['hapax_share'],
                             doubleton_share=h['doubleton_share'], tripleton_share=h['tripleton_share']))
        win[tag] = dict(short=False, rows=rows,
                        spread={k: max(r[k] for r in rows) - min(r[k] for r in rows)
                                for k in ('types', 'hapax_share', 'doubleton_share', 'tripleton_share')})
        print('  %-17s hapax %.4f-%.4f  doubleton %.4f-%.4f' % (
            tag, min(r['hapax_share'] for r in rows), max(r['hapax_share'] for r in rows),
            min(r['doubleton_share'] for r in rows), max(r['doubleton_share'] for r in rows)))
    out['windows'] = win
    # (b) transcription gap on the same statistics
    c = CD.corpora()
    zl = F6.to_pages(F6.paginate([L for p in c['order'] for L in c['real'][p]], N_PAGES), 'z')
    it = F6.to_pages(F6.paginate([L for p in c['it_order'] for L in c['it'][p]], N_PAGES), 'i')
    hz, hi = hapax_stats(zl, list(zl)), hapax_stats(it, list(it))
    out['transcription'] = {k: dict(zl=hz[k], it=hi[k], gap=hi[k] - hz[k])
                            for k in ('types', 'hapax_share', 'doubleton_share', 'tripleton_share')}
    print('\n  transcription: hapax %.4f -> %.4f  doubleton %.4f -> %.4f' % (
        hz['hapax_share'], hi['hapax_share'], hz['doubleton_share'], hi['doubleton_share']))
    # (c) the manuscript's gap to its nearest non-narrative corpus, in units of
    # the median gap between two non-narrative corpora
    F = load('e01_features.json')['features']
    L = load('e02_lines.json')
    H = load('e03_hapax.json')['stats']
    gaps = {}
    for stat in ('rep3|natural', 'rep3|7', 'rep3|9', 'rep3|20',
                 'rep3_token_share|natural', 'rep3_token_share|9',
                 'hapax_share', 'doubleton_share', 'tripleton_share'):
        if '|' in stat:
            k, ld = stat.split('|')
            vals = {t: L[t][ld][k] for t in NEW}
            v = L['voynich'][ld][k]
        else:
            vals = {t: H[t][stat] for t in NEW}
            v = H['voynich'][stat]
        pairs = [abs(vals[a] - vals[b]) for i, a in enumerate(NEW) for b in NEW[i + 1:]]
        med = float(np.median(pairs))
        nearest = min(NEW, key=lambda t: abs(vals[t] - v))
        gaps[stat] = dict(voynich=v, nearest=nearest, nearest_value=vals[nearest],
                          gap=abs(vals[nearest] - v), between_median=med,
                          between_min=float(min(pairs)), between_max=float(max(pairs)),
                          fraction_of_between_median=abs(vals[nearest] - v) / med if med else None,
                          inside_nonnarrative=bool(min(vals.values()) <= v <= max(vals.values())),
                          below_min=bool(v < min(vals.values())))
        print('  %-26s gap to nearest %-16s %10.4f   median gap between two non-narrative corpora %10.4f  = %.3f x' % (
            stat, nearest, gaps[stat]['gap'], med, gaps[stat]['fraction_of_between_median']))
    out['gaps'] = gaps
    save('e06_noise.json', out)
    rows = [[k, r6(v['voynich']), v['nearest'], r6(v['nearest_value']), r6(v['gap']),
             r6(v['between_median']), round(v['fraction_of_between_median'], 3),
             'inside' if v['inside_nonnarrative'] else 'outside'] for k, v in gaps.items()]
    csvout('noise.csv', ['statistic', 'voynich', 'nearest_nonnarrative', 'nearest_value', 'gap',
                         'between_median', 'gap_over_between', 'verdict'], rows)


STAGES = dict(build=build, e1=e1, e2=e2, e3=e3, e4=e4, e5=e5, e6=e6)

if __name__ == '__main__':
    for a in (sys.argv[1:] or ['e1']):
        print('\n=== %s ===' % a)
        STAGES[a]()
