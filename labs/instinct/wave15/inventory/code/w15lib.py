#!/usr/bin/env python3
"""Wave 15 lane A: the type inventory gap.

Every arm of the character machine generates about 19 per cent too many types:
5,746 against 4,823, with hapax share 0.735 against 0.682.  This lane localises
the excess, asks whether real corpora of the same size also come out over, and
tests three candidates for a genuinely small inventory.

Everything is imported, not re-implemented: the parse, the corpus, the class cut
and the width statistics from `wave10/linebreak/code/w10lib.py`; the `-m` law and
MI from `wave11/lookahead/code/w11lib.py`; the character model, the width hazard,
the joint generators and the measurement battery from
`wave12/joint/code/w12lib.py`; the 13 corpus-level features from
`wave5/discriminator/corpus_disc.py`.

Nothing here is a decipherment.  No number here says what a word means.
"""
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))          # labs/instinct
ROOT = os.path.abspath(os.path.join(LAB, '..', '..'))
W10 = os.path.join(LAB, 'wave10', 'linebreak', 'code')
W11 = os.path.join(LAB, 'wave11', 'lookahead', 'code')
W12 = os.path.join(LAB, 'wave12', 'joint', 'code')
W5D = os.path.join(LAB, 'wave5', 'discriminator')
for _p in (W10, W11, W12, W5D):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import w10lib as L                                                   # noqa: E402
import w11lib as W11                                                 # noqa: E402
import w12lib as W12                                                 # noqa: E402
import corpus_disc as CD                                             # noqa: E402

N_TOK = 23143
LAM = [0.0, 0.2, 0.2, 0.4, 0.2]      # wave 12 e01, from held-out likelihood
MERGE = {'cth': 'T', 'ckh': 'K', 'cph': 'P', 'cfh': 'F', 'ch': 'C', 'sh': 'S'}
MERGE_ORDER = sorted(MERGE, key=len, reverse=True)


# ---------------------------------------------------------------------------
# the instrument: wave 12's S2, fitted on a corpus
# ---------------------------------------------------------------------------

def fit_instrument(lines, lam=LAM):
    """The three position vocabularies, the width hazard and the sandhi table,
    exactly as wave 12 fits them."""
    w_fin = W12.WordModel(4, lam).train(W12.word_stream(lines, 'fin'))
    w_int = W12.WordModel(4, lam).train(W12.word_stream(lines, 'int'))
    w_ini = W12.WordModel(4, lam).train(W12.word_stream(lines, 'ini'))
    w_all = W12.WordModel(4, lam).train(W12.word_stream(lines))
    hz2 = W12.fit_width_hazard(lines, 2)
    return dict(w_fin=w_fin, w_int=w_int, w_ini=w_ini, w_all=w_all,
                hz=W12.hazard_fn(hz2['theta']), theta=hz2['theta'],
                sandhi=W12.onset_table(lines))


def budgets_from(lines, page_of=None):
    """Page token budgets.  With a real page_of, the real page structure; without
    one, one page of the whole corpus."""
    if page_of is None:
        return [(0, sum(len(x) for x in lines))]
    out = []
    i = 0
    while i < len(page_of):
        j = i
        while j + 1 < len(page_of) and page_of[j + 1] == page_of[i]:
            j += 1
        out.append((page_of[i], sum(len(x) for x in lines[i:j + 1])))
        i = j + 1
    return out


def gen_s2(M, budgets, rng, sandhi=False):
    """S2: three position vocabularies plus the width hazard, emitting words and
    breaks in one step (wave 12's gen_states, with the budgets given)."""
    lines, page_of = [], []
    for page, ntoks in budgets:
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            prev = cur[-1] if cur else None
            if rng.random() < M['hz'](k):
                cur.append(W12.draw_word(M['w_fin'], M['w_int'], M['w_ini'], 'fin',
                                         rng, sandhi=(M['sandhi'] if sandhi else None),
                                         prev=prev))
                lines.append(cur)
                page_of.append(page)
                made += 1
                cur = []
            else:
                role = 'ini' if k == 1 else 'int'
                cur.append(W12.draw_word(M['w_fin'], M['w_int'], M['w_ini'], role,
                                         rng, sandhi=(M['sandhi'] if sandhi else None),
                                         prev=prev))
                made += 1
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


def gen_single(M, budgets, rng):
    """Ablation: one position-free vocabulary (the character model trained on all
    words) plus the width hazard.  Separates the character model from the
    three-vocabulary position split."""
    lines, page_of = [], []
    for page, ntoks in budgets:
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            if rng.random() < M['hz'](k):
                cur.append(M['w_all'].word(rng))
                lines.append(cur)
                page_of.append(page)
                made += 1
                cur = []
            else:
                cur.append(M['w_all'].word(rng))
                made += 1
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


# ---------------------------------------------------------------------------
# the count profile, and the localisation of the excess
# ---------------------------------------------------------------------------

def count_profile(lines):
    """Types at every count 1..12, plus the tail, plus the shares."""
    cnt = Counter(w for Ln in lines for w in Ln)
    nk = Counter(cnt.values())
    T = len(cnt)
    prof = {k: nk.get(k, 0) for k in range(1, 13)}
    prof['13+'] = sum(v for k, v in nk.items() if k >= 13)
    prof['types'] = T
    prof['tokens'] = sum(cnt.values())
    prof['hapax_share'] = nk.get(1, 0) / T if T else None
    prof['doubleton_share'] = nk.get(2, 0) / T if T else None
    prof['tripleton_share'] = nk.get(3, 0) / T if T else None
    prof['r21'] = nk.get(2, 0) / nk.get(1, 1)
    prof['top10_share'] = sum(c for _, c in cnt.most_common(10)) / prof['tokens']
    prof['top100_share'] = sum(c for _, c in cnt.most_common(100)) / prof['tokens']
    return prof


def form_bins(lines):
    """Where in form space the types sit.  Each bin holds types and tokens."""
    cnt = Counter(w for Ln in lines for w in Ln)
    out = defaultdict(lambda: [0, 0])
    for w, c in cnt.items():
        for key in ('len=%d' % min(L.glen(w), 12), 'on=' + L.onset(w),
                    'fin=' + L.lastg(w), 'first=' + L.firstg(w)):
            out[key][0] += 1
            out[key][1] += c
    return {k: dict(types=v[0], tokens=v[1]) for k, v in out.items()}


def bigram_table(lines):
    """Token-weighted bigram counts over the merged digraph string."""
    c = Counter()
    for Ln in lines:
        for w in Ln:
            d = L.digraph(w)
            for i in range(len(d) - 1):
                c[d[i:i + 2]] += 1
    return c


def rare_bigram_bins(lines, big):
    """Types binned by the frequency of their rarest bigram in the reference
    corpus: where 'rare glyph combinations' live."""
    cnt = Counter(w for Ln in lines for w in Ln)
    out = defaultdict(lambda: [0, 0])
    for w, c in cnt.items():
        d = L.digraph(w)
        if len(d) < 2:
            k = '0'
        else:
            m = min(big.get(d[i:i + 2], 0) for i in range(len(d) - 1))
            k = '1' if m <= 1 else ('2-4' if m <= 4 else ('5-19' if m <= 19 else '20+'))
        out['rb=' + k][0] += 1
        out['rb=' + k][1] += c
    return {k: dict(types=v[0], tokens=v[1]) for k, v in out.items()}


def novel_bins(gen_lines, corpus_types, ref_big):
    """Only the generated types the corpus never uses, binned by length, onset
    and rarest bigram, so the invented forms can be compared with the corpus's
    own hapaxes."""
    cnt = Counter(w for Ln in gen_lines for w in Ln)
    out = defaultdict(int)
    for w, c in cnt.items():
        if w in corpus_types:
            continue
        d = L.digraph(w)
        out['len=%d' % min(L.glen(w), 12)] += 1
        out['on=' + L.onset(w)] += 1
        m = min([ref_big.get(d[i:i + 2], 0) for i in range(len(d) - 1)] or [0])
        out['rb=' + ('1' if m <= 1 else ('2-4' if m <= 4 else ('5-19' if m <= 19 else '20+')))] += 1
    return dict(out)


def hapax_form_bins(lines):
    """Only the hapaxes, binned the same way: where the singleton tail lives."""
    cnt = Counter(w for Ln in lines for w in Ln)
    out = defaultdict(int)
    for w, c in cnt.items():
        if c != 1:
            continue
        out['len=%d' % min(L.glen(w), 12)] += 1
        out['on=' + L.onset(w)] += 1
        out['fin=' + L.lastg(w)] += 1
    return dict(out)


def role_vocab(lines):
    """Distinct types used in each position role, and how many are exclusive."""
    ini = {Ln[0] for Ln in lines if Ln}
    fin = {Ln[-1] for Ln in lines if Ln}
    body = {w for Ln in lines for w in Ln[1:-1]}
    allt = {w for Ln in lines for w in Ln}
    return dict(ini=len(ini), fin=len(fin), body=len(body), all=len(allt),
                fin_only=len(fin - body - ini), ini_only=len(ini - body - fin),
                body_only=len(body - ini - fin))


def section_profile(lines, sec_of):
    """Types per section and the share of types that live in one section only."""
    by = defaultdict(list)
    for Ln, s in zip(lines, sec_of):
        by[s] += Ln
    seen = defaultdict(set)
    for s, toks in by.items():
        for w in toks:
            seen[w].add(s)
    single = sum(1 for w, ss in seen.items() if len(ss) == 1)
    out = {str(s): dict(tokens=len(t), types=len(set(t)))
           for s, t in sorted(by.items(), key=lambda kv: str(kv[0]))}
    out['_single_section_types'] = single
    out['_types'] = len(seen)
    out['_single_share'] = single / len(seen) if seen else None
    return out


def page_profile(lines, page_of):
    """Types per page and the single-page type share (wave 6's feature)."""
    by = defaultdict(set)
    for Ln, p in zip(lines, page_of):
        for w in Ln:
            by[p].add(w)
    allt = set().union(*by.values()) if by else set()
    seen = defaultdict(set)
    for p, ts in by.items():
        for w in ts:
            seen[w].add(p)
    single = sum(1 for w, ss in seen.items() if len(ss) == 1)
    return dict(pages=len(by), types=len(allt), single_page_types=single,
                single_page_share=single / len(allt) if allt else None,
                mean_types_per_page=statistics.mean(len(t) for t in by.values()) if by else None)


def novel_share(gen_lines, corpus_types):
    """How much of the generated stream is forms the corpus never uses."""
    toks = [w for Ln in gen_lines for w in Ln]
    cnt = Counter(toks)
    nov = {w: c for w, c in cnt.items() if w not in corpus_types}
    nov1 = sum(1 for c in nov.values() if c == 1)
    return dict(tokens=len(toks), novel_tokens=sum(nov.values()),
                novel_token_share=sum(nov.values()) / len(toks),
                novel_types=len(nov), novel_hapax=nov1, types=len(cnt),
                novel_type_share=len(nov) / len(cnt),
                known_types=len(cnt) - len(nov),
                corpus_types_hit=len(corpus_types & set(cnt)),
                corpus_types=len(corpus_types),
                corpus_type_hit_share=len(corpus_types & set(cnt)) / len(corpus_types))


def word_logprob(model, w):
    s = '^' * model.order + w + '$'
    lp = 0.0
    for i in range(model.order, len(s)):
        p = model.prob(s[i - model.order:i], s[i])
        lp += math.log(max(p, 1e-12))
    return lp


# ---------------------------------------------------------------------------
# the 24 real corpora, at the manuscript's size
# ---------------------------------------------------------------------------

def caesar_lines(n=N_TOK):
    """The wave-4/5 Latin control, from wave 5's corpus loader."""
    c = CD.corpora()
    lines = [Ln for p in c['lat_order'] for Ln in c['lat'][p]]
    out, acc = [], 0
    for Ln in lines:
        if acc + len(Ln) <= n:
            out.append(list(Ln))
            acc += len(Ln)
        else:
            k = n - acc
            if k > 0:
                out.append(list(Ln[:k]))
            break
        if acc >= n:
            break
    return out


def real_corpora():
    """The branch's 24 real corpora at the manuscript's token count: wave 6's
    eight narrative ones, wave 7's fifteen non-narrative ones, and the wave-4/5
    Latin control."""
    tags = L.all_real() + ['latin_caesar']
    out = {}
    for t in tags:
        try:
            out[t] = caesar_lines() if t == 'latin_caesar' else L.load_real(t)
        except Exception as e:                      # pragma: no cover
            sys.stderr.write('skip %s: %s\n' % (t, e))
    return out


def paginate(lines, npages=82):
    """Cut a line list into npages contiguous groups of about equal tokens."""
    n = sum(len(x) for x in lines)
    out, page_of, acc, cur = [], [], 0, 0
    per = n / npages
    for Ln in lines:
        out.append(Ln)
        page_of.append(cur)
        acc += len(Ln)
        if acc >= per * (cur + 1) and cur < npages - 1:
            cur += 1
    return out, page_of


def iid_resample(lines, rng, n=None, keep_lines=True):
    """The model-free endpoint: tokens i.i.d. from the corpus's own unigram."""
    freq = Counter(w for Ln in lines for w in Ln)
    keys = list(freq)
    p = np.array([freq[k] for k in keys], float)
    cdf = np.cumsum(p / p.sum())
    n = n or sum(freq.values())
    draw = np.searchsorted(cdf, np.random.default_rng(rng.randrange(1 << 30)).random(n) * cdf[-1])
    toks = [keys[i] for i in draw]
    if not keep_lines:
        return [toks]
    lens = [len(Ln) for Ln in lines]
    out, i = [], 0
    for k in lens:
        if i >= n:
            break
        out.append(toks[i:i + k])
        i += k
    return out


# ---------------------------------------------------------------------------
# the three candidates for a genuinely small inventory
# ---------------------------------------------------------------------------

def gen_restricted_vocab(M, budgets, rng, core, mix):
    """Candidate A: a restricted working vocabulary.

    `core` is a list of word forms.  A non-closing token is taken from the core
    with probability `mix`, and otherwise drawn from the character model.  The
    line layer is untouched: the closing word is always generated, so the `-m`
    law and the width stay S2's.
    """
    lines, page_of = [], []
    for page, ntoks in budgets:
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            if rng.random() < M['hz'](k):
                cur.append(W12.draw_word(M['w_fin'], M['w_int'], M['w_ini'], 'fin', rng))
                lines.append(cur)
                page_of.append(page)
                made += 1
                cur = []
            else:
                role = 'ini' if k == 1 else 'int'
                if rng.random() < mix:
                    cur.append(core[rng.randrange(len(core))])
                else:
                    cur.append(W12.draw_word(M['w_fin'], M['w_int'], M['w_ini'], role, rng))
                made += 1
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


def length_dist(lines):
    """Token-weighted glyph-length distribution of the corpus."""
    c = Counter(L.glen(w) for Ln in lines for w in Ln)
    tot = sum(c.values())
    ks = sorted(c)
    p = np.array([c[k] / tot for k in ks], float)
    return ks, np.cumsum(p)


def gen_len_controlled(M, budgets, rng, len_cdf, tries=300):
    """Control: the character model with the corpus's own word-length
    distribution imposed by rejection.  Everything else is S2."""
    ks, cdf = len_cdf
    lines, page_of = [], []
    for page, ntoks in budgets:
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            target = ks[int(np.searchsorted(cdf, rng.random() * cdf[-1]))]
            ok = (lambda w, t=target: L.glen(w) == t)
            if rng.random() < M['hz'](k):
                cur.append(M['w_fin'].word(rng, '', ok))
                lines.append(cur)
                page_of.append(page)
                made += 1
                cur = []
            else:
                wm = M['w_ini'] if k == 1 else M['w_int']
                cur.append(wm.word(rng, '', ok))
                made += 1
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


def split_stem(w):
    """Split a word into (stem, final glyph) on the EVA string, honouring the
    merged digraphs, so that stem+ending reconstructs the word exactly."""
    for d in MERGE_ORDER:
        if w.endswith(d) and len(w) > len(d):
            return w[:-len(d)], d
    if len(w) <= 1:
        return '', w
    return w[:-1], w[-1]


def stem_tables(lines):
    """Stem frequencies, per-stem ending counts, and the global ending counts."""
    stemc = Counter()
    endc = Counter()
    per = defaultdict(Counter)
    for Ln in lines:
        for w in Ln:
            s, e = split_stem(w)
            stemc[s] += 1
            endc[e] += 1
            per[s][e] += 1
    return stemc, endc, per


def gen_morphology(M, budgets, rng, tabs, q_novel, closing='s2'):
    """Candidate B: narrower productive morphology.

    A word is a stem plus a final glyph.  With probability `q_novel` the stem is
    fresh, produced by the character model; otherwise the stem comes from the
    corpus's own stem inventory and the ending from that stem's own endings, so
    only attested stem-ending combinations are produced.  The number of endings a
    stem takes is therefore exactly the corpus's, and the productive space is the
    corpus's own rather than the character model's.
    """
    stemc, endc, per = tabs
    sk = list(stemc)
    sp = np.array([stemc[s] for s in sk], float)
    scdf = np.cumsum(sp / sp.sum())
    ek = list(endc)
    ep = np.array([endc[e] for e in ek], float)
    ecdf = np.cumsum(ep / ep.sum())
    lines, page_of = [], []
    for page, ntoks in budgets:
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            if rng.random() < M['hz'](k):
                cur.append(W12.draw_word(M['w_fin'], M['w_int'], M['w_ini'], 'fin', rng))
                lines.append(cur)
                page_of.append(page)
                made += 1
                cur = []
            else:
                if rng.random() < q_novel:
                    w = W12.draw_word(M['w_fin'], M['w_int'], M['w_ini'],
                                      'ini' if k == 1 else 'int', rng)
                    s, _ = split_stem(w)
                    e = ek[int(np.searchsorted(ecdf, rng.random() * ecdf[-1]))]
                    w = s + e
                else:
                    s = sk[int(np.searchsorted(scdf, rng.random() * scdf[-1]))]
                    c = per[s]
                    ks = list(c)
                    p = np.array([c[x] for x in ks], float)
                    ccdf = np.cumsum(p / p.sum())
                    e = ks[int(np.searchsorted(ccdf, rng.random() * ccdf[-1]))]
                    w = s + e
                cur.append(w)
                made += 1
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


def gen_section_cite(M, budgets, rng, sec_of, rate, twice=0.0):
    """Candidate C: rare types concentrated in a few sections.

    A section-scale self-citation on top of S2: with probability `rate` a
    non-closing word is replaced by one already used in the same section, and
    with probability `twice` the replacement is used twice in a row (the writer
    reuses the form immediately rather than once).  Sections are the manuscript's
    own, so the mechanism is not given the answer to the section question.
    """
    lines, page_of = [], []
    used = defaultdict(list)
    si = 0
    nsec = len(set(sec_of))
    secs = list(dict.fromkeys(sec_of))
    per_sec = Counter(sec_of)
    # how many tokens each section holds, from the real section sizes
    for page, ntoks in budgets:
        made, cur = 0, []
        while made < ntoks:
            k = len(cur) + 1
            s = secs[min(si, nsec - 1)]
            if rng.random() < M['hz'](k):
                cur.append(W12.draw_word(M['w_fin'], M['w_int'], M['w_ini'], 'fin', rng))
                lines.append(cur)
                page_of.append(page)
                made += 1
                cur = []
            else:
                if used[s] and rng.random() < rate:
                    w = used[s][rng.randrange(len(used[s]))]
                else:
                    w = W12.draw_word(M['w_fin'], M['w_int'], M['w_ini'],
                                      'ini' if k == 1 else 'int', rng)
                used[s].append(w)
                cur.append(w)
                made += 1
                if twice and rng.random() < twice:
                    cur.append(w)
                    used[s].append(w)
                    made += 1
        if cur:
            lines.append(cur)
            page_of.append(page)
        si += 1
    return lines, page_of


# ---------------------------------------------------------------------------
# scoring a candidate on everything the branch has established
# ---------------------------------------------------------------------------

def score_counts(lines):
    p = count_profile(lines)
    return dict(types=p['types'], tokens=p['tokens'], hapax=p['hapax_share'],
                doubleton=p['doubleton_share'], tripleton=p['tripleton_share'],
                r21=p['r21'], top10=p['top10_share'], top100=p['top100_share'],
                k1=p[1], k2=p[2], k3=p[3], k4=p[4], ktail=p['13+'])
