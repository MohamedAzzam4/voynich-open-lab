#!/usr/bin/env python3
"""Wave 6 lane B: does the manuscript's corpus fingerprint match a real language?

The branch now has a 13-feature corpus-level test (wave 5 lane B) that the
manuscript passes and every synthetic generator of the branch's family fails.
The question here is what that pass means.  It is answered by scoring real texts
of known languages on the same instrument, through the same code path
(`wave5/discriminator/corpus_disc.py`), and by building the null out of the
distances between those real corpora rather than out of the manuscript's own
split halves.

Stages (each writes its own JSON and CSV, so a reader can run one):
  build    parse the raw sources into token streams, one line per source line
  e1       the 13-feature table for every corpus
  e2       the nulls: same-text band, between-text band, per-corpus band
  e3       the distance matrix, in both band units, with a feature bootstrap
  e4       line-length sensitivity of the repetition features
  e5       the falsifiable prediction: word length, type-token curve, hapax
  e6       construction sensitivity: windows, page size, re-pagination, points
  e7       synthetic controls: word list, unigram resampler, substitution cipher

Every corpus is cut to the manuscript's size (23,143 tokens) and to its page
structure (82 pages of about 282 tokens) before it is scored, so the size-
dependent features mean the same thing in all of them.

    python3 fingerprint.py build
    python3 fingerprint.py e1 e2 e3 e4 e5 e6 e7
"""
import csv
import json
import math
import os
import random
import re
import statistics
import sys
import unicodedata
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FP = os.path.abspath(os.path.join(HERE, '..'))
DATA = os.path.join(FP, 'data')
TAB = os.path.join(FP, 'tables')
RAW = os.path.join(DATA, 'raw')
SRC = os.path.join(DATA, 'sources')


def find_root(start):
    d = start
    for _ in range(8):
        if os.path.exists(os.path.join(d, 'data', 'ZL3b-n.txt')):
            return d
        d = os.path.dirname(d)
    raise RuntimeError('transcriptions not found above %s' % start)


ROOT = find_root(HERE)
sys.path.insert(0, os.path.join(ROOT, 'labs', 'instinct', 'wave5', 'discriminator'))
import corpus_disc as CD           # the wave-5 instrument, not a re-implementation

N_TOKENS = 23143                   # the manuscript's Currier B prose token count
N_PAGES = 82                       # its page count
FEATS = CD.CORPUS_LEVEL            # the 13 features that carry a verdict

CORPORA = [
    ('voynich',      'Voynich',  'manuscript', 'Currier B prose',      'the object'),
    ('latin_caesar', 'Latin',    'classical',  'commentary',           'Caesar, De Bello Gallico 1-8 (the wave-4/5 control)'),
    ('latin_conf',   'Latin',    'patristic',  'confession',           'Augustine, Confessiones'),
    ('italian',      'Italian',  'modern',     'novel',                'Manzoni, I promessi sposi'),
    ('german_effi',  'German',   'modern',     'novel',                'Fontane, Effi Briest'),
    ('german_prozess', 'German', 'modern',     'novel',                'Kafka, Der Prozess'),
    ('spanish',      'Spanish',  'early modern', 'novel',              'Cervantes, Don Quijote'),
    ('english_pp',   'English',  'modern',     'novel',                'Austen, Pride and Prejudice'),
    ('arabic',       'Arabic',   'classical',  'scripture',            'Quran, unpointed'),
    ('hebrew',       'Hebrew',   'classical',  'scripture',            'Genesis + Exodus, unpointed'),
    ('wordlist',     'English',  'none',       'word list',            'control: alphabetical word list, no repetition'),
]
REAL = [t for t, *_ in CORPORA if t not in ('voynich', 'wordlist')]
META = {t: dict(language=l, period=p, register=r, note=n) for t, l, p, r, n in CORPORA}

WORD = re.compile(r'[^\W\d_]+', re.UNICODE)
# letters plus the combining marks that carry Arabic and Hebrew pointing, so a
# pointed word stays one token when the points are kept for the sensitivity run
MARKS = '\u0300-\u036f\u0483-\u0489\u0591-\u05bd\u05bf-\u05c7\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed'
TOKEN = re.compile(r'[^\W\d_](?:[^\W\d_]|[' + MARKS + r'])*', re.UNICODE)
SENT_END = re.compile(r'[.!?;:\u061f\u06d4\u2026\u05c3]+["\'\u201d\u2019)\]]*')


# ---------------------------------------------------------------------------
# parsing the sources into token streams
# ---------------------------------------------------------------------------

def nfc(t):
    return unicodedata.normalize('NFC', t)


def strip_marks(t):
    """Drop combining marks: the unpointed consonantal text of Arabic and
    Hebrew, which is the fair comparison for a script written without vowels."""
    return ''.join(c for c in nfc(t) if unicodedata.category(c) != 'Mn')


def tokens(text, marks=True):
    t = strip_marks(text) if marks else nfc(text)
    return [w.lower() for w in TOKEN.findall(t)]


def sentences(text, marks=True):
    t = strip_marks(text) if marks else nfc(text)
    t = t.replace('\u2014', ' ').replace('--', ' ')
    out = []
    for block in re.split(r'\n', t):
        block = ' '.join(block.split())
        if not block:
            continue
        for part in SENT_END.split(block):
            ws = tokens(part, marks)
            if ws:
                out.append(ws)
    return out


def gutenberg_body(path):
    raw = open(path, encoding='utf-8', errors='replace').read()
    m = re.search(r'\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*', raw, re.S | re.I)
    if m:
        raw = raw[m.end():]
    m = re.search(r'\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK', raw, re.S | re.I)
    if m:
        raw = raw[:m.start()]
    return raw


def stream_of(tag, marks=True):
    """Full token stream of a source, as a list of token-lines (sentences/verses)."""
    if tag == 'latin_conf':
        return sentences(gutenberg_body(os.path.join(RAW, 'latin_conf.txt')), marks)
    if tag == 'italian':
        return sentences(gutenberg_body(os.path.join(RAW, 'italian.txt')), marks)
    if tag == 'german_effi':
        return sentences(gutenberg_body(os.path.join(RAW, 'german_effi.txt')), marks)
    if tag == 'german_prozess':
        return sentences(gutenberg_body(os.path.join(RAW, 'german_prozess.txt')), marks)
    if tag == 'spanish':
        return sentences(gutenberg_body(os.path.join(RAW, 'spanish.txt')), marks)
    if tag == 'english_pp':
        return sentences(gutenberg_body(os.path.join(RAW, 'english_pp.txt')), marks)
    if tag.startswith('arabic'):
        out = []
        for ln in open(os.path.join(RAW, 'arabic.txt'), encoding='utf-8'):
            parts = ln.split('|', 2)
            if len(parts) == 3:
                ws = tokens(parts[2], marks)
                if ws:
                    out.append(ws)
        return out
    if tag.startswith('hebrew'):
        out = []
        for book, nch in [('Genesis', 50), ('Exodus', 20)]:
            for ch in range(1, nch + 1):
                p = os.path.join(RAW, 'sefaria', '%s.%d.json' % (book, ch))
                d = json.load(open(p, encoding='utf-8'))
                t = d.get('he')
                if isinstance(t, str):
                    t = [t]
                for v in (t or []):
                    if not v:
                        continue
                    v = re.sub(r'<[^>]+>', '', v)
                    ws = tokens(v, marks)
                    if ws:
                        out.append(ws)
        return out
    if tag == 'wordlist':
        wl = [w.strip().lower() for w in open(os.path.join(RAW, 'wordlist.txt'), encoding='utf-8') if w.strip()]
        wl = [w for w in wl if len(w) > 1][:N_TOKENS]
        return [wl[i:i + 7] for i in range(0, len(wl), 7)]
    raise KeyError(tag)


def build_streams():
    os.makedirs(SRC, exist_ok=True)
    info = {}
    for tag in ['latin_conf', 'italian', 'german_effi', 'german_prozess', 'spanish',
                'english_pp', 'arabic', 'hebrew', 'wordlist']:
        s = stream_of(tag)
        path = os.path.join(SRC, tag + '.txt')
        with open(path, 'w', encoding='utf-8') as fh:
            for L in s:
                fh.write(' '.join(L) + '\n')
        info[tag] = dict(lines=len(s), tokens=sum(len(L) for L in s), file=os.path.relpath(path, FP))
        print('%-16s %8d lines %9d tokens' % (tag, len(s), info[tag]['tokens']))
    # pointed variants, kept as sensitivity only
    for tag, out in (('arabic', 'arabic_pointed'), ('hebrew', 'hebrew_pointed')):
        s = stream_of(tag, marks=False)
        path = os.path.join(SRC, out + '.txt')
        with open(path, 'w', encoding='utf-8') as fh:
            for L in s:
                fh.write(' '.join(L) + '\n')
        info[out] = dict(lines=len(s), tokens=sum(len(L) for L in s), file=os.path.relpath(path, FP))
        print('%-16s %8d lines %9d tokens (sensitivity)' % (out, len(s), info[out]['tokens']))
    json.dump(info, open(os.path.join(DATA, 'streams.json'), 'w'), indent=1)


def load_stream(tag):
    path = os.path.join(SRC, tag + '.txt')
    return [ln.split() for ln in open(path, encoding='utf-8') if ln.strip()]


# ---------------------------------------------------------------------------
# corpus construction
# ---------------------------------------------------------------------------

def cut(lines, n):
    out, acc = [], 0
    for L in lines:
        if acc + len(L) <= n:
            out.append(list(L)); acc += len(L)
        else:
            k = n - acc
            if k > 0:
                out.append(list(L[:k])); acc = n
            break
        if acc >= n:
            break
    return out, acc


def paginate(lines, n_pages=N_PAGES):
    tot = sum(len(L) for L in lines)
    target = tot / n_pages
    pages, cur, acc = [], [], 0
    for L in lines:
        cur.append(L); acc += len(L)
        if acc >= target * (len(pages) + 1) and len(pages) < n_pages - 1:
            pages.append(cur); cur = []
    if cur:
        pages.append(cur)
    return pages


def to_pages(groups, prefix='p'):
    return {'%s%03d' % (prefix, i): g for i, g in enumerate(groups)}


def chunk(tokens_, k):
    return [tokens_[i:i + k] for i in range(0, len(tokens_), k)]


def mid_offset(tag, n=N_TOKENS):
    """Sample each text from its middle, in tokens, so that front matter,
    prefaces and end matter cannot decide the comparison."""
    if tag == 'latin_caesar':
        return 0
    s = load_stream(tag)
    tot = sum(len(L) for L in s)
    return 0 if tot <= n else (tot - n) // 2


def line_index_for(tag, tokoff):
    """First line index at or after a token offset."""
    if tag == 'latin_caesar' or tokoff <= 0:
        return 0
    s = load_stream(tag)
    acc = 0
    for i, L in enumerate(s):
        if acc >= tokoff:
            return i
        acc += len(L)
    return len(s)


def make_corpus(tag, offset=None, n=N_TOKENS, npages=N_PAGES, line='natural'):
    """One corpus, cut to n tokens and npages pages, the same way for all."""
    if tag == 'voynich':
        pages, order = CD.corpora()['real'], CD.corpora()['order']
        if line == 'natural' and offset is None and npages == N_PAGES:
            return pages, order
        lines = [L for p in order for L in pages[p]]
        if line == 'natural':
            lines2, _ = cut(lines, n)
            return to_pages(paginate(lines2, npages), 'v'), None
        toks = [w for L in lines for w in L][:n]
        return to_pages(paginate(chunk(toks, int(line)), npages), 'v'), None
    if tag == 'latin_caesar':
        c = CD.corpora()
        lines = [L for p in c['lat_order'] for L in c['lat'][p]]
        if line == 'natural':
            lines2, _ = cut(lines, n)
            return to_pages(paginate(lines2, npages), 'lc'), None
        toks = [w for L in lines for w in L][:n]
        return to_pages(paginate(chunk(toks, int(line)), npages), 'lc'), None
    s = load_stream(tag)
    if offset is None:
        offset = mid_offset(tag, n)
    s = s[line_index_for(tag, offset):]
    if line == 'natural':
        lines, got = cut(s, n)
        return to_pages(paginate(lines, npages), tag[:2]), None
    toks = [w for L in s for w in L][:n]
    return to_pages(paginate(chunk(toks, int(line)), npages), tag[:2]), None


def feats_of(tag, **kw):
    pages, order = make_corpus(tag, **kw)
    return CD.features(pages, order or list(pages))


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def save(name, obj):
    path = os.path.join(DATA, name)
    json.dump(obj, open(path, 'w'), indent=1, default=float)
    print('  wrote data/%s' % name)


def csvout(name, header, rows):
    path = os.path.join(TAB, name)
    with open(path, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
    print('  wrote tables/%s' % name)


def load(name):
    return json.load(open(os.path.join(DATA, name)))


def r6(x):
    return round(float(x), 6)


# ---------------------------------------------------------------------------
# e1: the feature table
# ---------------------------------------------------------------------------

def e1():
    F, meta = {}, {}
    for tag, *_ in CORPORA:
        F[tag] = feats_of(tag)
        meta[tag] = META[tag]
        print('  %-16s types %5d  rep3 %5d  breadth %5.3f' % (tag, F[tag]['types'], F[tag]['rep3'], F[tag]['type_page_breadth']))
    save('e01_features.json', dict(features=F, meta=meta,
                                   design=dict(tokens=N_TOKENS, pages=N_PAGES, lines='natural',
                                               source='wave5/discriminator/corpus_disc.features')))
    rows = []
    for f in FEATS:
        rows.append([f, CD.FAMILY_OF[f]] + [r6(F[t][f]) for t, *_ in CORPORA])
    csvout('features.csv', ['feature', 'family'] + [t for t, *_ in CORPORA], rows)
    # envelope: is the manuscript inside the real-language range?
    env = {}
    for f in FEATS:
        vals = [F[t][f] for t in REAL]
        v = F['voynich'][f]
        env[f] = dict(lo=min(vals), hi=max(vals), voynich=v,
                      inside=bool(min(vals) <= v <= max(vals)),
                      nearest=min(REAL, key=lambda t: abs(F[t][f] - v)))
    save('e01_envelope.json', env)
    print('\n  envelope:')
    for f in FEATS:
        e = env[f]
        print('    %-24s real [%10.4f, %10.4f]  voynich %10.4f  %s (nearest %s)' % (
            f, e['lo'], e['hi'], e['voynich'], 'inside' if e['inside'] else 'OUTSIDE', e['nearest']))


# ---------------------------------------------------------------------------
# e2: the nulls
# ---------------------------------------------------------------------------

def e2():
    F = load('e01_features.json')['features']
    c = CD.corpora()
    real, order = c['real'], c['order']
    sh = CD.split_half_band(real, order, n_splits=40)
    it = CD.features(c['it'], [p for p in order if p in c['it']])
    same = {}
    for f in FEATS:
        same[f] = dict(split_half=sh[f]['median'], transcription=abs(it[f] - F['voynich'][f]),
                       band=max(sh[f]['median'], abs(it[f] - F['voynich'][f])))
    # between-text band: the 36 pairs of real languages, same size, same structure
    between = {}
    for f in FEATS:
        vals = [abs(F[a][f] - F[b][f]) for i, a in enumerate(REAL) for b in REAL[i + 1:]]
        between[f] = dict(med=float(np.median(vals)), p90=float(np.percentile(vals, 90)),
                          mx=float(np.max(vals)), mn=float(np.min(vals)))
    own = {}
    for tag in ['voynich'] + REAL:
        pages, order2 = make_corpus(tag)
        b = CD.split_half_band(pages, order2 or list(pages), n_splits=8)
        own[tag] = {f: b[f]['median'] for f in FEATS}
        print('  own band %s done' % tag)
    save('e02_bands.json', dict(same_text=same, between_text=between, own=own))
    rows = []
    for f in FEATS:
        rows.append([f, r6(same[f]['split_half']), r6(same[f]['transcription']), r6(same[f]['band']),
                     r6(3 * same[f]['band']), r6(between[f]['med']), r6(between[f]['p90']),
                     r6(between[f]['mx']), round(between[f]['med'] / same[f]['band'], 2)])
    csvout('bands.csv', ['feature', 'same_text_split_half', 'same_text_transcription', 'same_text_band',
                         'wave5_tolerance_3x', 'between_text_median', 'between_text_p90',
                         'between_text_max', 'between_over_same'], rows)
    print('\n  feature                 same-text band   between-text med   ratio')
    for f in FEATS:
        print('  %-24s %12.4f %15.4f %8.1fx' % (f, same[f]['band'], between[f]['med'],
                                                 between[f]['med'] / same[f]['band']))


# ---------------------------------------------------------------------------
# e3: distances
# ---------------------------------------------------------------------------

def zs(a, b, unit):
    return np.array([abs(a[f] - b[f]) / unit[f] for f in FEATS], float)


def summarize(a, b, unit):
    z = zs(a, b, unit)
    return dict(rms=float(np.sqrt(np.mean(z ** 2))), med=float(np.median(z)), mx=float(z.max()),
                sep=int((z > 3).sum()), sep_feats=[f for f, v in zip(FEATS, z) if v > 3],
                z={f: float(v) for f, v in zip(FEATS, z)})


def e3():
    F = load('e01_features.json')['features']
    B = load('e02_bands.json')
    unit_same = {f: B['same_text'][f]['band'] for f in FEATS}
    unit_bt = {f: B['between_text'][f]['med'] for f in FEATS}
    tags = [t for t, *_ in CORPORA]
    out = dict(same_text={}, between_text={})
    for i, a in enumerate(tags):
        for b in tags[i + 1:]:
            out['same_text']['%s|%s' % (a, b)] = summarize(F[a], F[b], unit_same)
            out['between_text']['%s|%s' % (a, b)] = summarize(F[a], F[b], unit_bt)
    # bootstrap over the 13 features
    rng = random.Random(3)
    boot = []
    for _ in range(2000):
        idx = [rng.randrange(len(FEATS)) for _ in FEATS]
        def d(a, b):
            z = np.array([abs(F[a][FEATS[i]] - F[b][FEATS[i]]) / unit_same[FEATS[i]] for i in idx])
            return float(np.sqrt(np.mean(z ** 2)))
        dv = sorted((d('voynich', t), t) for t in REAL)
        pairs = [d(a, b) for i, a in enumerate(REAL) for b in REAL[i + 1:]]
        boot.append(dict(nearest=dv[0][0], which=dv[0][1], closest_pair=min(pairs),
                         rank=sum(1 for p in pairs if p < dv[0][0])))
    near = np.array([b['nearest'] for b in boot])
    cp = np.array([b['closest_pair'] for b in boot])
    rank = np.array([b['rank'] for b in boot])
    out['bootstrap'] = dict(
        n=len(boot), nearest_med=float(np.median(near)),
        nearest_p5=float(np.percentile(near, 5)), nearest_p95=float(np.percentile(near, 95)),
        closest_pair_med=float(np.median(cp)),
        closest_pair_p5=float(np.percentile(cp, 5)), closest_pair_p95=float(np.percentile(cp, 95)),
        p_voy_closer=float(np.mean(near < cp)), rank_med=int(np.median(rank)),
        p_rank_le1=float(np.mean(rank <= 1)), p_rank_le5=float(np.mean(rank <= 5)))
    # which language is nearest most often
    cnt = Counter(b['which'] for b in boot)
    out['bootstrap']['nearest_votes'] = dict(cnt)
    save('e03_distances.json', out)

    rows = []
    for t in tags:
        if t == 'voynich':
            continue
        for unit in ('same_text', 'between_text'):
            d = out[unit]['voynich|%s' % t] if 'voynich|%s' % t in out[unit] else out[unit]['%s|voynich' % t]
            rows.append(['voynich', t, unit, round(d['rms'], 2), round(d['med'], 2), d['sep'],
                         ','.join(d['sep_feats'])])
    for i, a in enumerate(REAL):
        for b in REAL[i + 1:]:
            for unit in ('same_text', 'between_text'):
                d = out[unit]['%s|%s' % (a, b)]
                rows.append([a, b, unit, round(d['rms'], 2), round(d['med'], 2), d['sep'],
                             ','.join(d['sep_feats'])])
    csvout('distances.csv', ['corpus_a', 'corpus_b', 'units', 'rms', 'median_z', 'features_separated', 'which'], rows)

    print('\n  distance from the manuscript (same-text bands):')
    for t in tags[1:]:
        d = out['same_text']['voynich|%s' % t]
        print('    %-16s rms %6.2f  sep %2d/13  %s' % (t, d['rms'], d['sep'], ','.join(d['sep_feats'])))
    print('\n  distance from the manuscript (between-text bands):')
    for t in tags[1:]:
        d = out['between_text']['voynich|%s' % t]
        print('    %-16s rms %6.2f  sep %2d/13' % (t, d['rms'], d['sep']))
    pairs = [out['same_text']['%s|%s' % (a, b)] for i, a in enumerate(REAL) for b in REAL[i + 1:]]
    seps = [p['sep'] for p in pairs]
    print('\n  between-language pairs under the wave-5 tolerance: sep min %d med %.1f max %d of 13' % (
        min(seps), statistics.median(seps), max(seps)))
    print('  bootstrap: nearest med %.2f [%.2f,%.2f]  closest pair med %.2f [%.2f,%.2f]  P(voy closer)=%.3f  rank med %d' % (
        out['bootstrap']['nearest_med'], out['bootstrap']['nearest_p5'], out['bootstrap']['nearest_p95'],
        out['bootstrap']['closest_pair_med'], out['bootstrap']['closest_pair_p5'], out['bootstrap']['closest_pair_p95'],
        out['bootstrap']['p_voy_closer'], out['bootstrap']['rank_med']))
    print('  nearest-neighbour votes: %s' % out['bootstrap']['nearest_votes'])


# ---------------------------------------------------------------------------
# e4: line length
# ---------------------------------------------------------------------------

def e4():
    rows = []
    for tag, *_ in CORPORA:
        nat = feats_of(tag)
        f7 = feats_of(tag, line='7')
        f20 = feats_of(tag, line='20')
        rows.append([tag, nat['rep3'], f7['rep3'], f20['rep3'],
                     r6(nat['rep3_token_share']), r6(f7['rep3_token_share']), r6(f20['rep3_token_share']),
                     nat['rep4'], f7['rep4'], f20['rep4']])
        print('  %-16s rep3 %5d / %5d / %5d' % (tag, nat['rep3'], f7['rep3'], f20['rep3']))
    csvout('line_length.csv', ['corpus', 'rep3_natural', 'rep3_line7', 'rep3_line20',
                               'rep3_share_natural', 'rep3_share_line7', 'rep3_share_line20',
                               'rep4_natural', 'rep4_line7', 'rep4_line20'], rows)


# ---------------------------------------------------------------------------
# e5: the prediction
# ---------------------------------------------------------------------------

def curve(tag):
    pages, order = make_corpus(tag)
    order = order or list(pages)
    toks = [w for p in order for L in pages[p] for w in L]
    cnt = Counter(toks)
    types = len(cnt)
    lens = [len(w) for w in toks]
    marks = (1000, 2500, 5000, 10000, 15000, 23143)
    seen, V = set(), {}
    for i, w in enumerate(toks, 1):
        seen.add(w)
        if i in marks:
            V[i] = len(seen)
    grid = [2000, 3000, 5000, 8000, 12000, 18000, 23000]
    seen, pts = set(), []
    for i, w in enumerate(toks, 1):
        seen.add(w)
        if i in grid:
            pts.append((math.log(i), math.log(len(seen))))
    mx = sum(x for x, _ in pts) / len(pts)
    my = sum(y for _, y in pts) / len(pts)
    beta = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)
    c1 = sum(1 for v in cnt.values() if v == 1)
    c2 = sum(1 for v in cnt.values() if v == 2)
    c3 = sum(1 for v in cnt.values() if v == 3)
    return dict(mean_len=float(np.mean(lens)), sd_len=float(np.std(lens)),
                p50_len=float(np.median(lens)), p90_len=float(np.percentile(lens, 90)),
                share_len1=sum(1 for l in lens if l == 1) / len(toks),
                share_len_ge12=sum(1 for l in lens if l >= 12) / len(toks),
                ttr=types / len(toks), heaps_beta=beta, V={str(k): v for k, v in V.items()},
                hapax_share=c1 / types, doubleton_share=c2 / types, tripleton_share=c3 / types,
                hapax3_token_share=sum(v for v in cnt.values() if v <= 3) / len(toks),
                mean_count=len(toks) / types, types=types)


def e5():
    P = {}
    for tag, *_ in CORPORA:
        P[tag] = curve(tag)
        print('  %-16s ttr %.3f beta %.3f mean_len %.2f' % (tag, P[tag]['ttr'], P[tag]['heaps_beta'], P[tag]['mean_len']))
    rows_stats = ['mean_len', 'sd_len', 'p50_len', 'p90_len', 'share_len1', 'share_len_ge12',
                  'ttr', 'heaps_beta', 'hapax_share', 'doubleton_share', 'tripleton_share',
                  'hapax3_token_share', 'mean_count', 'types']
    env = {}
    for s in rows_stats:
        vals = [P[t][s] for t in REAL]
        v = P['voynich'][s]
        env[s] = dict(lo=min(vals), hi=max(vals), voynich=v, inside=bool(min(vals) <= v <= max(vals)))
    save('e05_prediction.json', dict(stats=P, envelope=env))
    rows = [[s, r6(env[s]['lo']), r6(env[s]['hi']), r6(env[s]['voynich']),
             'inside' if env[s]['inside'] else 'OUTSIDE'] +
            [r6(P[t][s]) for t, *_ in CORPORA] for s in rows_stats]
    csvout('prediction.csv', ['statistic', 'real_min', 'real_max', 'voynich', 'verdict'] + [t for t, *_ in CORPORA], rows)
    print('\n  envelope:')
    for s in rows_stats:
        e = env[s]
        print('    %-20s real [%8.4f, %8.4f]  voynich %8.4f  %s' % (s, e['lo'], e['hi'], e['voynich'],
                                                                   'inside' if e['inside'] else 'OUTSIDE'))
    print('  V(N) at 1000/5000/23143:')
    for tag, *_ in CORPORA:
        print('    %-16s %6d %6d %6d' % (tag, P[tag]['V']['1000'], P[tag]['V']['5000'], P[tag]['V']['23143']))


# ---------------------------------------------------------------------------
# e6: construction sensitivity
# ---------------------------------------------------------------------------

def e6():
    out = {}
    # windows: same language, different 23,143-token stretch
    win = {}
    for tag in ['latin_conf', 'italian', 'german_effi', 'german_prozess', 'spanish', 'english_pp', 'arabic']:
        s = load_stream(tag)
        tot = sum(len(L) for L in s)
        rows = []
        mid = mid_offset(tag)
        top = max(0, tot - N_TOKENS)
        for off in (max(0, mid - 12000), mid, min(top, mid + 12000)):
            rows.append(dict(offset=off, **{f: feats_of(tag, offset=off)[f] for f in FEATS}))
        win[tag] = rows
        print('  %-16s %d windows  growth %s  types %s' % (tag, len(rows),
              [round(r['growth'], 3) for r in rows], [int(r['types']) for r in rows]))
    out['windows'] = win
    # page size: 58 / 82 / 116 pages at the same token count
    ps = {}
    for npages in (58, 82, 116):
        ps[npages] = {}
        for tag in ['voynich'] + REAL:
            f = feats_of(tag, npages=npages) if tag != 'voynich' else feats_of('voynich')
            ps[npages][tag] = {k: f[k] for k in ('types', 'type_page_breadth', 'single_page_type_share', 'rep3', 'growth')}
        print('  page size %d pages done' % npages)
    out['page_size'] = ps
    # re-pagination of the manuscript itself: its own tokens, 82 synthetic pages
    pages, order = CD.corpora()['real'], CD.corpora()['order']
    rep = to_pages(paginate([L for p in order for L in pages[p]], N_PAGES), 'r')
    fr = CD.features(rep, list(rep))
    real = CD.features(pages, order)
    B = load('e02_bands.json')
    out['repaginate'] = {f: dict(real=real[f], repaged=fr[f],
                                 gap=fr[f] - real[f],
                                 bands=(fr[f] - real[f]) / B['same_text'][f]['band']) for f in FEATS}
    print('\n  manuscript re-paginated (its own token stream, 82 synthetic pages):')
    for f in ('types', 'type_page_breadth', 'single_page_type_share', 'rep3', 'growth', 'hapax_share'):
        o = out['repaginate'][f]
        print('    %-24s real %10.4f synthetic %10.4f  %+6.2f bands' % (f, o['real'], o['repaged'], o['bands']))
    # pointed Arabic / Hebrew
    pt = {}
    for tag in ('arabic', 'hebrew'):
        a = feats_of(tag)
        b = feats_of(tag + '_pointed')
        pt[tag] = dict(unpointed={f: a[f] for f in FEATS}, pointed={f: b[f] for f in FEATS})
        print('  %-8s types %d -> %d pointed' % (tag, a['types'], b['types']))
    out['points'] = pt
    save('e06_sensitivity.json', out)
    rows = []
    for tag, rows2 in win.items():
        for f in ('growth', 'types', 'rep3', 'hapax_share'):
            vals = [r[f] for r in rows2]
            rows.append([tag, 'window', f, r6(min(vals)), r6(max(vals)), r6(max(vals) - min(vals))])
    for f in ('types', 'type_page_breadth', 'single_page_type_share', 'rep3', 'growth'):
        for tag in ['voynich'] + REAL:
            vals = [ps[n][tag][f] for n in (58, 82, 116)]
            rows.append([tag, 'page_size', f, r6(min(vals)), r6(max(vals)), r6(max(vals) - min(vals))])
    for f in FEATS:
        o = out['repaginate'][f]
        rows.append(['voynich', 'repaginate', f, r6(o['real']), r6(o['repaged']), r6(o['bands'])])
    csvout('sensitivity.csv', ['corpus', 'perturbation', 'feature', 'min', 'max', 'range_or_gap'], rows)


# ---------------------------------------------------------------------------
# e7: synthetic controls
# ---------------------------------------------------------------------------

def e7():
    F = load('e01_features.json')['features']
    out = {}
    # unigram resampler of Latin: same word frequencies, no order at all
    lat = load_stream('latin_conf') if False else None
    pages, order = make_corpus('latin_caesar')
    order = order or list(pages)
    toks = [w for p in order for L in pages[p] for w in L]
    rng = random.Random(11)
    uni = [rng.choice(toks) for _ in range(N_TOKENS)]
    pg = to_pages(paginate(chunk(uni, 7), N_PAGES), 'u')
    out['unigram_latin'] = CD.features(pg, list(pg))
    # bijective word substitution of the same corpus: a cipher of a real text
    uniq = sorted(set(toks))
    rng2 = random.Random(5)
    # a strict bijection: distinct strings of the same length, so the token
    # sequence, the type inventory and every count survive the substitution
    m, used = {}, set()
    for w in uniq:
        L = len(w)
        for _ in range(10000):
            c = ''.join(rng2.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(L))
            if c not in used:
                used.add(c); m[w] = c; break
    ct = [[m[w] for w in L] for p in order for L in pages[p]]
    pg2 = to_pages(paginate(ct, N_PAGES), 'c')
    out['cipher_latin'] = CD.features(pg2, list(pg2))
    B = load('e02_bands.json')
    unit = {f: B['same_text'][f]['band'] for f in FEATS}
    rows = []
    for name in ('wordlist', 'unigram_latin', 'cipher_latin'):
        src = F['wordlist'] if name == 'wordlist' else out[name]
        d = summarize(F['voynich'], src, unit)
        rows.append([name, round(d['rms'], 2), d['sep'], ','.join(d['sep_feats'])] + [r6(src[f]) for f in FEATS])
        print('  %-15s rms %6.2f sep %2d/13' % (name, d['rms'], d['sep']))
    csvout('controls.csv', ['control', 'rms', 'features_separated', 'which'] + FEATS, rows)
    save('e07_controls.json', {k: {f: v[f] for f in FEATS} for k, v in out.items()})


# ---------------------------------------------------------------------------
STAGES = dict(build=build_streams, e1=e1, e2=e2, e3=e3, e4=e4, e5=e5, e6=e6, e7=e7)

if __name__ == '__main__':
    args = sys.argv[1:] or ['e1']
    for a in args:
        print('\n=== %s ===' % a)
        STAGES[a]()
