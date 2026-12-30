"""Wave 4, lane B: widen the label net.

Every number in the report comes from this script. Run:

    python3 labels_widen.py all ZL3b-n.txt IT2a-n.txt

Sub-experiments (each writes json/<name>.json):
  e1  widened counts: every label subtype x section, with form and vocabulary metrics
  e2  does the jar (Lc) vocabulary effect generalise? Fisher tests + three nulls
  e3  label-vs-prose or section-specific vocabulary? n-matched containment matrix
  e4  section and register: o- / ot-ok- / qo- shares, label vs prose, page-clustered
  e5  position tests: within-page ordinal, zodiac cross-page ordinal, pharma rows,
      subtype-vs-string classification, preceding-context (sandhi) check
  e6  cross-transcription replication on IT2a
"""
import json
import os
import re
import sys
from collections import Counter, defaultdict

import numpy as np
from scipy.stats import fisher_exact, spearmanr, chi2_contingency

import ivtff

RNG = np.random.default_rng(20261230)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'json')
os.makedirs(OUT, exist_ok=True)

SUBS = ['c', 'f', 's', 't', 'n', 'z', '0', 'a', 'p', 'x']
SECTIONS = ['H', 'P', 'A', 'Z', 'B', 'C', 'T', 'S']


def dump(name, obj):
    p = os.path.join(OUT, name + '.json')
    with open(p, 'w') as fh:
        json.dump(obj, fh, indent=1, sort_keys=True, default=float)
    print('wrote', p)


# ---------------------------------------------------------------- corpus model
class Corpus:
    def __init__(self, path):
        self.path = path
        self.pages, self.loci = ivtff.parse(path)
        self.prose_loci = [l for l in self.loci if l['ltype'] == 'P']
        self.label_loci = [l for l in self.loci if l['ltype'] == 'L']
        self.prose_tokens = [t for l in self.prose_loci for t in l['tokens']]
        self.prose_types = set(self.prose_tokens)
        self.prose_freq = Counter(self.prose_tokens)
        # section index per locus
        for l in self.loci:
            l['section'] = ivtff.section_of(self.pages, l['page'])
            l['hand'] = ivtff.hand_of(self.pages, l['page'])
            l['currier'] = ivtff.currier_of(self.pages, l['page'])
        # page order as in the file, for ordinal work
        self.page_order = list(self.pages.keys())

    def labels(self, sub=None, section=None, page=None):
        out = []
        for l in self.label_loci:
            if sub is not None and l['subtype'] != sub:
                continue
            if section is not None and l['section'] != section:
                continue
            if page is not None and l['page'] != page:
                continue
            out.append(l)
        return out

    def label_tokens(self, **kw):
        return [t for l in self.labels(**kw) for t in l['tokens']]

    def prose_tokens_in(self, section=None, page=None, folio=None):
        out = []
        for l in self.prose_loci:
            if section is not None and l['section'] != section:
                continue
            if page is not None and l['page'] != page:
                continue
            if folio is not None and ivtff.folio_of(l['page']) != folio:
                continue
            out.extend(l['tokens'])
        return out


def form(tokens):
    n = len(tokens)
    ty = set(tokens)
    if n == 0:
        return {}
    return dict(
        tokens=n, types=len(ty), ttr=round(len(ty) / n, 4),
        repeats=n - len(ty),
        mean_len=round(sum(len(t) for t in tokens) / n, 3),
        o_share=round(sum(t.startswith('o') for t in tokens) / n, 4),
        otok_share=round(sum(t.startswith(('ot', 'ok')) for t in tokens) / n, 4),
        qo_share=round(sum(t.startswith('qo') for t in tokens) / n, 4),
        q_share=round(sum(t.startswith('q') for t in tokens) / n, 4),
        y_final=round(sum(t.endswith('y') for t in tokens) / n, 4),
        dy_final=round(sum(t.endswith('dy') for t in tokens) / n, 4),
        single_glyph=sum(len(t) == 1 for t in tokens),
    )


def prose_overlap(tokens, prose_types):
    ty = set(tokens)
    hit = sum(1 for t in ty if t in prose_types)
    return dict(types=len(ty), in_prose=hit,
                type_rate=round(hit / len(ty), 4) if ty else None,
                token_in_prose=sum(1 for t in tokens if t in prose_types),
                token_rate=round(sum(1 for t in tokens if t in prose_types) / len(tokens), 4) if tokens else None)


# ---------------------------------------------------------------- e1
def e1(C):
    """Widened counts: every label subtype, split by section and by page group."""
    res = {'source': C.path, 'n_label_loci': len(C.label_loci),
           'n_label_tokens': len(C.prose_tokens and [t for l in C.label_loci for t in l['tokens']]),
           'n_prose_tokens': len(C.prose_tokens),
           'n_prose_types': len(C.prose_types)}
    cells = {}
    for sub in SUBS:
        for sec in SECTIONS:
            toks = C.label_tokens(sub=sub, section=sec)
            if not toks:
                continue
            loci = C.labels(sub=sub, section=sec)
            d = form(toks)
            d.update(prose_overlap(toks, C.prose_types))
            d['loci'] = len(loci)
            d['pages'] = sorted(set(l['page'] for l in loci))
            d['class'] = ivtff.LABEL_CLASS.get(sub, sub)
            cells[f'L{sub}|{sec}'] = d
    res['cells'] = cells
    # L0 is a mixture: split by page group
    l0 = {}
    for page in sorted(set(l['page'] for l in C.labels(sub='0'))):
        toks = C.label_tokens(sub='0', page=page)
        d = form(toks)
        d.update(prose_overlap(toks, C.prose_types))
        d['section'] = ivtff.section_of(C.pages, page)
        l0[page] = d
    res['L0_by_page'] = l0
    # Single-glyph tokens: Roman-alphabet key columns and stray letters. Every single
    # letter is also a prose word, so they inflate any prose-overlap rate. Counted, not hidden.
    allt_all = [t for l in C.label_loci for t in l['tokens']]
    sg = [t for t in allt_all if len(t) == 1]
    res['single_glyph'] = dict(
        tokens=len(sg), of_all=len(allt_all), share=round(len(sg) / len(allt_all), 4),
        in_prose=sum(1 for t in sg if t in C.prose_types),
        pages=dict(Counter(l['page'] for l in C.label_loci for t in l['tokens'] if len(t) == 1)))
    # the same class rates on multi-glyph tokens only
    res['class_rate_multiglyph'] = {}
    for sub in SUBS:
        toks = [t for t in C.label_tokens(sub=sub) if len(t) > 1]
        if not toks:
            continue
        ty = set(toks)
        hit = sum(1 for t in ty if t in C.prose_types)
        res['class_rate_multiglyph'][f'L{sub}'] = dict(
            tokens=len(toks), types=len(ty), in_prose=hit, rate=round(hit / len(ty), 4))
    for t in ['C', 'R']:
        pass
    # whole-manuscript label pool, and the word-only version (drop 1-glyph tokens)
    allt = [t for l in C.label_loci for t in l['tokens']]
    wordt = [t for t in allt if len(t) > 1]
    res['all_labels'] = dict(form(allt), **prose_overlap(allt, C.prose_types))
    res['labels_multiglyph'] = dict(form(wordt), **prose_overlap(wordt, C.prose_types))
    res['prose'] = form(C.prose_tokens)
    # circular and radial text, for the contrast the earlier lane mentioned
    for t in ['C', 'R']:
        toks = [x for l in C.loci if l['ltype'] == t for x in l['tokens']]
        res[f'type_{t}'] = dict(form(toks), **prose_overlap(toks, C.prose_types))
    return res


# ---------------------------------------------------------------- e2
def _rate(tokens, prose_types):
    ty = set(tokens)
    return sum(1 for t in ty if t in prose_types) / len(ty)


def e2(C):
    """Does the jar vocabulary effect generalise past Lc?"""
    lc = C.label_tokens(sub='c')
    lc_pages = sorted(set(l['page'] for l in C.labels(sub='c')))
    lc_folios = sorted(set(ivtff.folio_of(p) for p in lc_pages))
    res = {'lc_pages': lc_pages, 'lc_folios': lc_folios,
           'lc_loci': len(C.labels(sub='c')), 'lc_tokens': len(lc), 'lc_types': len(set(lc)),
           'lc_in_prose': sorted(t for t in set(lc) if t in C.prose_types),
           'lc_absent_from_prose': sorted(t for t in set(lc) if t not in C.prose_types)}

    # 1. per-class rate and Fisher against Lc
    table = {}
    a = sum(1 for t in set(lc) if t in C.prose_types)
    b = len(set(lc)) - a
    for sub in SUBS:
        toks = C.label_tokens(sub=sub)
        if not toks:
            continue
        ty = set(toks)
        c = sum(1 for t in ty if t in C.prose_types)
        d = len(ty) - c
        odds, p = fisher_exact([[a, b], [c, d]])
        table[f'L{sub}'] = dict(types=len(ty), in_prose=c, rate=round(c / len(ty), 4),
                                odds_ratio=round(float(odds), 4) if np.isfinite(odds) else None,
                                fisher_p_vs_Lc=float(p))
    res['class_vs_lc'] = table

    # 2. within-pharma, within-page contrast: Lc vs Lf on the same pages
    lf_same = [t for l in C.label_loci if l['subtype'] == 'f' and l['page'] in lc_pages for t in l['tokens']]
    ty = set(lf_same)
    c = sum(1 for t in ty if t in C.prose_types)
    odds, p = fisher_exact([[a, b], [c, len(ty) - c]])
    res['lc_vs_lf_same_pages'] = dict(lf_types=len(ty), lf_in_prose=c,
                                      lf_rate=round(c / len(ty), 4),
                                      fisher_p=float(p),
                                      odds_ratio=round(float(odds), 4) if np.isfinite(odds) else None)

    # 3. nulls for the Lc rate (40 types, observed 3)
    def boot(pool_tokens, k=40, reps=20000, length_match_against=None):
        pool = sorted(set(pool_tokens))
        obs = _rate(lc, C.prose_types)
        vals = []
        if length_match_against is not None:
            by_len = defaultdict(list)
            for t in pool:
                by_len[len(t)].append(t)
            lens = [len(t) for t in length_match_against]
            for _ in range(reps):
                draw = []
                for L in lens:
                    cand = by_len.get(L)
                    if not cand:
                        cand = pool
                    draw.append(cand[RNG.integers(len(cand))])
                vals.append(_rate(draw, C.prose_types))
        else:
            idx = RNG.integers(0, len(pool), size=(reps, k))
            for row in idx:
                vals.append(_rate([pool[i] for i in row], C.prose_types))
        vals = np.array(vals)
        return dict(observed=obs, null_mean=float(vals.mean()), null_sd=float(vals.std()),
                    p_le_observed=float((vals <= obs).mean()),
                    p_two_sided=float(min(1.0, 2 * min((vals <= obs).mean(), (vals >= obs).mean()))),
                    null_q05=float(np.quantile(vals, 0.05)), null_q95=float(np.quantile(vals, 0.95)))

    nonlc = [t for l in C.label_loci if l['subtype'] != 'c' for t in l['tokens']]
    res['null_all_non_lc_labels'] = boot(nonlc, k=40)
    res['null_lf_same_pages_length_matched'] = boot(lf_same, length_match_against=lc)
    res['null_all_non_lc_length_matched'] = boot(nonlc, length_match_against=lc)

    # length profile of the Lc words vs everything else
    def lenprof(tokens):
        c = Counter(len(t) for t in tokens)
        n = len(tokens)
        return {k: round(v / n, 3) for k, v in sorted(c.items())}
    res['length_profile'] = {'Lc': lenprof(lc), 'Lf': lenprof(C.label_tokens(sub='f')),
                             'Lz': lenprof(C.label_tokens(sub='z')),
                             'prose': lenprof(C.prose_tokens)}

    # 4. folio-stratified permutation, the verifier's null: shuffle c/f inside each folio
    pair = [(l['subtype'], t) for l in C.label_loci
            if l['subtype'] in ('c', 'f') and l['page'] in lc_pages for t in l['tokens']]
    obs_diff = _rate([t for s, t in pair if s == 'c'], C.prose_types) - \
               _rate([t for s, t in pair if s == 'f'], C.prose_types)
    labels_arr = np.array([s for s, t in pair])
    toks_arr = np.array([t for s, t in pair])
    vals = []
    for _ in range(5000):
        perm = RNG.permutation(len(pair))
        lab = labels_arr[perm]
        vals.append(_rate(list(toks_arr[lab == 'c']), C.prose_types) -
                    _rate(list(toks_arr[lab == 'f']), C.prose_types))
    vals = np.array(vals)
    res['within_page_permutation'] = dict(observed_diff=round(obs_diff, 4),
                                          null_mean=float(vals.mean()), null_sd=float(vals.std()),
                                          p_ge=float((vals >= obs_diff).mean()))

    # 5. morphological transparency: is the Lc word a prose stem plus an odd ending?
    prose_prefixes = set()
    for t in C.prose_types:
        for i in range(3, len(t) + 1):
            prose_prefixes.add(t[:i])
    SUFFIXES = ['eedy', 'edy', 'aiin', 'ain', 'dy', 'am', 'an', 'ar', 'al', 'ol', 'or',
                'om', 'on', 'ry', 'ly', 'ls', 'y', 'n', 'l', 'm', 'r', 's', 'd']

    def stem_probe(tok):
        """Longest proper prefix that is itself a prose word, else longest prefix of len>=3
        that occurs as a prefix of any prose type."""
        best_word = None
        for i in range(len(tok) - 1, 2, -1):
            if tok[:i] in C.prose_types:
                best_word = tok[:i]
                break
        best_pref = None
        for i in range(len(tok) - 1, 2, -1):
            if tok[:i] in prose_prefixes:
                best_pref = tok[:i]
                break
        return best_word, best_pref

    def stem_stats(tokens):
        w = [bool(stem_probe(t)[0]) for t in tokens]
        p = [bool(stem_probe(t)[1]) for t in tokens]
        return dict(n=len(tokens), prose_word_stem=round(float(np.mean(w)), 4),
                    prose_prefix_stem=round(float(np.mean(p)), 4))

    res['stem_transparency'] = {f'L{sub}': stem_stats(C.label_tokens(sub=sub)) for sub in SUBS
                                if C.label_tokens(sub=sub)}
    res['stem_transparency']['prose_sample'] = stem_stats(
        [C.prose_tokens[i] for i in RNG.integers(0, len(C.prose_tokens), 5000)])
    # null: same procedure on random non-Lc label types of matched length
    by_len = defaultdict(list)
    for t in set(nonlc):
        by_len[len(t)].append(t)
    vals = []
    for _ in range(2000):
        draw = [by_len[len(t)][RNG.integers(len(by_len[len(t)]))]
                if by_len.get(len(t)) else nonlc[RNG.integers(len(nonlc))] for t in lc]
        vals.append(stem_stats(draw)['prose_word_stem'])
    vals = np.array(vals)
    res['stem_transparency']['Lc_null_length_matched_non_lc'] = dict(
        observed=stem_stats(lc)['prose_word_stem'], null_mean=float(vals.mean()),
        null_sd=float(vals.std()), p_le=float((vals <= stem_stats(lc)['prose_word_stem']).mean()))
    return res


# ---------------------------------------------------------------- e3
def _containment(a, b):
    A, B = set(a), set(b)
    if not A or not B:
        return None
    return len(A & B) / min(len(A), len(B))


def e3(C):
    """Is the split label-versus-prose, or section-specific?

    All comparisons are at a FIXED number of tokens per side, so a containment
    value is not a sample-size artefact. Two passes: k=100 for groups with at
    least 100 tokens, k=30 for everything (the small groups are the degenerate
    single-glyph label pages, and they are flagged as such).
    """
    groups = {}
    for sec in SECTIONS:
        lt = [t for l in C.label_loci if l['section'] == sec for t in l['tokens']]
        pt = C.prose_tokens_in(section=sec)
        if len(lt) >= 25:
            groups['lab_' + sec] = lt
        if len(pt) >= 150:
            groups['pro_' + sec] = pt

    def matrix(names, k, reps=400):
        mat = {}
        for i, g1 in enumerate(names):
            for g2 in names[i:]:
                t1, t2 = groups[g1], groups[g2]
                vals = []
                for _ in range(reps):
                    s1 = [t1[j] for j in RNG.integers(0, len(t1), k)]
                    s2 = [t2[j] for j in RNG.integers(0, len(t2), k)]
                    vals.append(_containment(s1, s2))
                mat[f'{g1}|{g2}'] = dict(k=k, mean=round(float(np.mean(vals)), 4),
                                         sd=round(float(np.std(vals)), 4))
        return mat

    big = sorted(g for g in groups if len(groups[g]) >= 100)
    small = sorted(groups)
    res = {'groups': {k: dict(tokens=len(v), types=len(set(v))) for k, v in groups.items()},
           'containment_k100': matrix(big, 100),
           'containment_k30': matrix(small, 30),
           'groups_k100': big}

    # split-half: two disjoint samples of k tokens from the same group.
    # Comparable to the off-diagonal cells of containment_k<k>, same k on both sides.
    def split_half(tokens, k, reps=600):
        vals = []
        for _ in range(reps):
            idx = RNG.permutation(len(tokens))[:2 * k]
            s = [tokens[j] for j in idx]
            vals.append(_containment(s[:k], s[k:]))
        return round(float(np.mean(vals)), 4), round(float(np.std(vals)), 4)

    sh = {}
    for k, sel in ((100, big), (30, small)):
        for g in sel:
            if g in sh or len(groups[g]) < 2 * k:
                continue
            mean, sd = split_half(groups[g], k)
            sh[g] = dict(k=k, mean=mean, sd=sd)
    res['split_half_within_group'] = sh

    # rarefaction: expected number of distinct types in a sample of n tokens.
    # This is size-unbiased, unlike containment between samples of unequal coverage.
    def rarefaction(tokens, ns=(20, 30, 60, 100)):
        from math import lgamma, exp
        counts = list(Counter(tokens).values())
        N = sum(counts)
        out = {}
        for n in ns:
            if n > N:
                continue
            # P(type absent) = C(N-k, n)/C(N, n)
            tot = 0.0
            for k in counts:
                if N - k < n:
                    continue
                tot += 1 - exp(lgamma(N - k + 1) - lgamma(N - k - n + 1)
                               - lgamma(N + 1) + lgamma(N - n + 1))
            out[str(n)] = round(tot, 2)
        out['N'] = N
        out['types_observed'] = len(counts)
        return out
    res['rarefaction'] = {g: rarefaction(v) for g, v in groups.items()}

    # prose frequency profile of label tokens vs two controls
    lab_tokens = [t for l in C.label_loci for t in l['tokens'] if len(t) > 1]
    top100_thr = C.prose_freq.most_common(100)[-1][1]

    def freq_profile(tokens):
        f = [C.prose_freq.get(t, 0) for t in tokens]
        return dict(n=len(tokens), median=float(np.median(f)),
                    mean=round(float(np.mean(f)), 2),
                    zero_share=round(float(np.mean([x == 0 for x in f])), 4),
                    top100_share=round(float(np.mean([x >= top100_thr for x in f])), 4))
    res['prose_frequency_profile'] = {'labels': freq_profile(lab_tokens)}
    by_len = defaultdict(list)
    for t, f in C.prose_freq.items():
        by_len[len(t)].append((t, f))
    vals = []
    for _ in range(500):
        draw = []
        for t in lab_tokens:
            cand = by_len.get(len(t))
            if cand:
                draw.append(cand[RNG.integers(len(cand))][0])
        vals.append(freq_profile(draw))
    res['prose_frequency_profile']['prose_types_length_matched'] = {
        k: round(float(np.mean([v[k] for v in vals])), 4) for k in ['median', 'mean', 'zero_share', 'top100_share']}
    res['prose_frequency_profile']['prose_tokens_unmatched'] = freq_profile(C.prose_tokens)

    # label-only vocabulary: types absent from prose -- do they recur in other sections?
    lab_types = defaultdict(set)
    for l in C.label_loci:
        for t in l['tokens']:
            lab_types[t].add(l['section'])
    absent = {t: s for t, s in lab_types.items() if t not in C.prose_types}
    present = {t: s for t, s in lab_types.items() if t in C.prose_types}
    def nsec(d):
        v = [len(s) for s in d.values()]
        return dict(types=len(v), mean_sections=round(float(np.mean(v)), 3),
                    multi_section_share=round(float(np.mean([x > 1 for x in v])), 3),
                    by_n=dict(Counter(v)))
    res['label_only_types'] = {'absent_from_prose': nsec(absent), 'present_in_prose': nsec(present)}

    # within-page vs across-page similarity, per class: does the page predict the string?
    cl = {}
    for sub in SUBS:
        by_page = defaultdict(list)
        for l in C.labels(sub=sub):
            by_page[l['page']].extend(t for t in l['tokens'])
        pages = [p for p, v in by_page.items() if len(v) >= 5]
        if len(pages) < 3:
            continue
        def within(assign):
            vals = []
            for p in pages:
                v = assign[p]
                if len(v) < 2:
                    continue
                vals.extend(_cos(v[i], v[j]) for i in range(len(v)) for j in range(i + 1, len(v)))
            return float(np.mean(vals))
        obs = within(by_page)
        pool = [t for p in pages for t in by_page[p]]
        vals = []
        for _ in range(500):
            sh2 = list(RNG.permutation(pool))
            a, i = {}, 0
            for p in pages:
                a[p] = sh2[i:i + len(by_page[p])]
                i += len(by_page[p])
            vals.append(within(a))
        vals = np.array(vals)
        cl[f'L{sub}'] = dict(pages=len(pages), tokens=len(pool),
                             within_page_cos=round(obs, 4),
                             null_mean=round(float(vals.mean()), 4),
                             p=float((vals >= obs).mean()))
    res['within_page_clustering'] = cl
    return res


# ---------------------------------------------------------------- e4
def e4(C):
    """Section and register: where the o-/ot-/qo- skew lives."""
    res = {}
    # o- share: labels vs prose, by section
    rows = {}
    for sec in SECTIONS:
        lt = [t for l in C.label_loci if l['section'] == sec for t in l['tokens']]
        pt = C.prose_tokens_in(section=sec)
        d = {}
        if lt:
            d['labels'] = dict(n=len(lt), o=sum(t.startswith('o') for t in lt),
                               otok=sum(t.startswith(('ot', 'ok')) for t in lt),
                               qo=sum(t.startswith('qo') for t in lt))
        if pt:
            d['prose'] = dict(n=len(pt), o=sum(t.startswith('o') for t in pt),
                              otok=sum(t.startswith(('ot', 'ok')) for t in pt),
                              qo=sum(t.startswith('qo') for t in pt))
        rows[sec] = d
    res['o_by_section'] = rows

    # zodiac vs pharma labels: Fisher on o- share
    lz = C.label_tokens(sub='z')
    lf = C.label_tokens(sub='f')
    a = sum(t.startswith('o') for t in lz)
    b = len(lz) - a
    c = sum(t.startswith('o') for t in lf)
    d = len(lf) - c
    res['zodiac_vs_fragment_o'] = dict(zodiac=f'{a}/{len(lz)}', fragment=f'{c}/{len(lf)}',
                                       fisher_p=float(fisher_exact([[a, b], [c, d]])[1]))
    # zodiac labels vs zodiac prose
    pz = C.prose_tokens_in(section='Z')
    e = sum(t.startswith('o') for t in pz)
    res['zodiac_labels_vs_zodiac_prose_o'] = dict(
        labels=f'{a}/{len(lz)}', prose=f'{e}/{len(pz)}',
        fisher_p=float(fisher_exact([[a, b], [e, len(pz) - e]])[1]))

    # page-clustered chi-square across label sections
    secs = [s for s in ['P', 'A', 'Z', 'B', 'C'] if C.label_tokens(section=s)]
    tab = []
    for s in secs:
        toks = C.label_tokens(section=s)
        tab.append([sum(t.startswith('o') for t in toks), sum(not t.startswith('o') for t in toks)])
    chi2, chi_p, dof, _ = chi2_contingency(np.array(tab))
    # page bootstrap
    page_toks = defaultdict(list)
    for l in C.label_loci:
        page_toks[l['page']].extend(l['tokens'])
    pages = [pg for pg in page_toks if ivtff.section_of(C.pages, pg) in secs]
    vals = []
    for _ in range(2000):
        pick = [pages[j] for j in RNG.integers(0, len(pages), len(pages))]
        per = defaultdict(lambda: [0, 0])
        for pg in pick:
            s = ivtff.section_of(C.pages, pg)
            for t in page_toks[pg]:
                per[s][0 if t.startswith('o') else 1] += 1
        bt = [v for v in per.values() if sum(v) > 0 and v[0] + v[1] > 4]
        if len(bt) < 2:
            vals.append(np.nan)
            continue
        try:
            vals.append(chi2_contingency(np.array(bt))[0])
        except Exception:
            vals.append(np.nan)
    vals = np.array([v for v in vals if not np.isnan(v)])
    res['label_sections_chi2_o'] = dict(sections=secs, chi2=round(float(chi2), 2), dof=int(dof),
                                        asymptotic_p=float(chi_p),
                                        page_bootstrap_mean=round(float(vals.mean()), 2),
                                        page_bootstrap_q95=round(float(np.quantile(vals, .95)), 2),
                                        page_bootstrap_p=float((vals >= chi2).mean()))
    # prose sections for contrast (zodiac pages carry no prose at all, so Z drops out)
    psecs = [s for s in secs if C.prose_tokens_in(section=s)]
    tab = []
    for s in psecs:
        pt = C.prose_tokens_in(section=s)
        tab.append([sum(t.startswith('o') for t in pt), sum(not t.startswith('o') for t in pt)])
    chi2p, pp, dofp, _ = chi2_contingency(np.array(tab))
    res['prose_sections_chi2_o'] = dict(sections=psecs, chi2=round(float(chi2p), 2), dof=int(dofp),
                                        asymptotic_p=float(pp),
                                        o_share={s: round(sum(t.startswith('o') for t in C.prose_tokens_in(section=s)) /
                                                          len(C.prose_tokens_in(section=s)), 4) for s in psecs},
                                        sections_with_no_prose=[s for s in secs if s not in psecs])
    # the label effect within each section, in points
    res['label_minus_prose_o_points'] = {
        s: round(100 * (rows[s]['labels']['o'] / rows[s]['labels']['n'] -
                        rows[s]['prose']['o'] / rows[s]['prose']['n']), 1)
        for s in SECTIONS if rows[s].get('labels') and rows[s].get('prose')}
    # zodiac pages individually: is the o- skew uniform across the 12 pages?
    per_page = {}
    for page in sorted(set(l['page'] for l in C.labels(sub='z'))):
        toks = C.label_tokens(sub='z', page=page)
        per_page[page] = dict(n=len(toks), o=sum(t.startswith('o') for t in toks),
                              share=round(sum(t.startswith('o') for t in toks) / len(toks), 3))
    res['zodiac_pages_o'] = per_page
    # page-level o- shares: the clustered test the asymptotic chi-square cannot do
    from scipy.stats import mannwhitneyu
    pp = defaultdict(list)
    for l in C.label_loci:
        pp[l['page']].extend(l['tokens'])
    prows = [dict(page=pg, section=ivtff.section_of(C.pages, pg),
                  tokens=len(v), o_share=round(sum(t.startswith('o') for t in v) / len(v), 3))
             for pg, v in pp.items() if len(v) >= 5]
    res['page_o_shares'] = sorted(prows, key=lambda r: -r['o_share'])
    z = [r['o_share'] for r in prows if r['section'] == 'Z']
    nz = [r['o_share'] for r in prows if r['section'] != 'Z']
    ph = [r['o_share'] for r in prows if r['section'] == 'P']
    res['page_level_mwu'] = dict(
        zodiac_pages=len(z), zodiac_mean=round(float(np.mean(z)), 3),
        other_label_pages=len(nz), other_mean=round(float(np.mean(nz)), 3),
        p_zodiac_gt_other=float(mannwhitneyu(z, nz, alternative='greater').pvalue),
        pharma_pages=len(ph), pharma_mean=round(float(np.mean(ph)), 3),
        p_zodiac_gt_pharma=float(mannwhitneyu(z, ph, alternative='greater').pvalue))

    # astro labels: star labels vs the L0 labels on the same pages
    res['astro_classes'] = {f'L{s}': form(C.label_tokens(sub=s, section='A')) for s in ['s', '0', 'a']
                            if C.label_tokens(sub=s, section='A')}
    # herbal: how much label material exists at all
    res['herbal_labels'] = {f'L{s}': dict(tokens=C.label_tokens(sub=s, section='H'),
                                          pages=sorted(set(l['page'] for l in C.labels(sub=s, section='H'))))
                            for s in SUBS if C.label_tokens(sub=s, section='H')}
    return res


# ---------------------------------------------------------------- e5
def _bigrams(s):
    s = '^' + s + '$'
    return Counter(s[i:i + 2] for i in range(len(s) - 1))


def _cos(a, b):
    A, B = _bigrams(a), _bigrams(b)
    num = sum(v * B.get(k, 0) for k, v in A.items())
    da = sum(v * v for v in A.values()) ** .5
    db = sum(v * v for v in B.values()) ** .5
    return num / (da * db) if da and db else 0.0


def e5(C):
    """Position and relation-to-drawing tests, each against a shuffle null."""
    res = {}

    # (1) within-page ordinal -> string features
    rows = []
    for page in C.page_order:
        labs = [l for l in C.loci if l['page'] == page and l['ltype'] == 'L' and l['tokens']]
        toks = [l['tokens'][0] for l in labs]
        if len(toks) < 6:
            continue
        rows.append((page, toks))
    def stat(rows, feat):
        rhos = []
        for page, toks in rows:
            x = np.arange(len(toks))
            if feat == 'len':
                y = np.array([len(t) for t in toks])
            elif feat == 'o':
                y = np.array([1 if t.startswith('o') else 0 for t in toks])
            elif feat == 'otok':
                y = np.array([1 if t.startswith(('ot', 'ok')) else 0 for t in toks])
            if len(set(y)) < 2:
                continue
            rhos.append(spearmanr(x, y).statistic)
        return float(np.mean(rhos)), len(rhos)
    out = {}
    for feat in ['len', 'o', 'otok']:
        obs, k = stat(rows, feat)
        vals = []
        for _ in range(2000):
            sh = [(p, list(RNG.permutation(t))) for p, t in rows]
            vals.append(stat(sh, feat)[0])
        vals = np.array(vals)
        out[feat] = dict(observed_mean_rho=round(obs, 4), pages=k,
                         null_mean=round(float(vals.mean()), 4), null_sd=round(float(vals.std()), 4),
                         p_two_sided=float(min(1, 2 * min((vals <= obs).mean(), (vals >= obs).mean()))))
    res['within_page_ordinal'] = out

    # (2) zodiac: does the k-th label on one page resemble the k-th on another?
    zpages = sorted(set(l['page'] for l in C.labels(sub='z')))
    zl = {p: [l['tokens'][0] for l in C.labels(sub='z', page=p) if l['tokens']] for p in zpages}
    res['zodiac_label_counts'] = {p: len(v) for p, v in zl.items()}
    pair_obs, pair_null = [], []
    for i in range(len(zpages)):
        for j in range(i + 1, len(zpages)):
            A, B = zl[zpages[i]], zl[zpages[j]]
            k = min(len(A), len(B))
            if k < 10:
                continue
            obs = float(np.mean([_cos(A[m], B[m]) for m in range(k)]))
            vals = []
            for _ in range(300):
                perm = RNG.permutation(len(B))[:k]
                vals.append(float(np.mean([_cos(A[m], B[perm[m]]) for m in range(k)])))
            vals = np.array(vals)
            pair_obs.append(obs)
            pair_null.append(vals.mean())
    if pair_obs:
        res['zodiac_cross_page_ordinal'] = dict(
            pairs=len(pair_obs), observed_mean=round(float(np.mean(pair_obs)), 4),
            null_mean=round(float(np.mean(pair_null)), 4),
            per_pair=[dict(observed=round(o, 4), null=round(n, 4)) for o, n in zip(pair_obs, pair_null)],
            p=float(np.mean(np.array(pair_obs) <= np.array(pair_null))))

    # (3) pharma rows: jar label vs its own row's fragments, and row grouping
    rows_ph = []
    cur = None
    for l in C.loci:
        if l['page'] not in set(x['page'] for x in C.labels(sub='c')):
            continue
        if l['ltype'] != 'L':
            continue
        if l['subtype'] == 'c':
            cur = dict(page=l['page'], jar=l['tokens'][0] if l['tokens'] else '', frags=[])
            rows_ph.append(cur)
        elif l['subtype'] == 'f' and cur is not None:
            cur['frags'].extend(l['tokens'])
    rows_ph = [r for r in rows_ph if r['frags']]
    if rows_ph:
        own = [np.mean([_cos(r['jar'], f) for f in r['frags']]) for r in rows_ph]
        vals = []
        for _ in range(2000):
            v = []
            for r in rows_ph:
                other = [x for x in rows_ph if x is not r]
                o = other[RNG.integers(len(other))]
                v.append(np.mean([_cos(r['jar'], f) for f in o['frags']]))
            vals.append(np.mean(v))
        vals = np.array(vals)
        res['pharma_row_jar_vs_fragments'] = dict(
            rows=len(rows_ph), observed_mean_cos=round(float(np.mean(own)), 4),
            null_mean=round(float(vals.mean()), 4), null_sd=round(float(vals.std()), 4),
            p=float((vals >= np.mean(own)).mean()))
        # are fragments within a row more alike than fragments across rows?
        within = [np.mean([_cos(a, b) for i, a in enumerate(r['frags']) for b in r['frags'][i + 1:]])
                  for r in rows_ph if len(r['frags']) > 1]
        vals = []
        for _ in range(2000):
            v = []
            for r in rows_ph:
                if len(r['frags']) < 2:
                    continue
                other = [x for x in rows_ph if x is not r]
                o = other[RNG.integers(len(other))]
                k = len(r['frags'])
                pool = list(dict.fromkeys(o['frags']))
                if len(pool) < k:
                    continue
                pick = [pool[j] for j in RNG.permutation(len(pool))[:k]]
                v.append(np.mean([_cos(a, b) for i, a in enumerate(pick) for b in pick[i + 1:]]))
            vals.append(np.mean(v))
        vals = np.array(vals)
        res['pharma_row_within_row_similarity'] = dict(
            rows=len(within), observed_mean_cos=round(float(np.mean(within)), 4),
            null_mean=round(float(vals.mean()), 4), p=float((vals >= np.mean(within)).mean()))
        # row index -> string feature
        idx = np.arange(len(rows_ph))
        lens = np.array([len(r['jar']) for r in rows_ph])
        res['pharma_row_index_vs_length'] = dict(rho=round(float(spearmanr(idx, lens).statistic), 4),
                                                 p=float(spearmanr(idx, lens).pvalue))

    # (4) subtype vs string, within page: does the drawn-object class predict the string?
    #     nearest-centroid on character bigrams, within pharma pages, Lc vs Lf
    items = []
    for l in C.label_loci:
        if l['subtype'] in ('c', 'f') and l['tokens'] and l['page'] in set(x['page'] for x in C.labels(sub='c')):
            for t in l['tokens']:
                items.append((l['subtype'], t, l['page']))
    if items:
        vocab = sorted({g for _, t, _ in items for g in _bigrams(t)})
        vidx = {g: i for i, g in enumerate(vocab)}
        X = np.zeros((len(items), len(vocab)))
        for i, (_, t, _) in enumerate(items):
            for g, c in _bigrams(t).items():
                X[i, vidx[g]] = c
        X /= np.linalg.norm(X, axis=1, keepdims=True)
        y = np.array([1 if s == 'c' else 0 for s, _, _ in items])
        S = X @ X.T
        diag = np.diag(S).copy()

        def acc(yy, XX=None, S=S, diag=diag):
            # leave-one-out nearest centroid, computed from the Gram matrix
            m1 = (yy == 1)
            m0 = (yy == 0)
            n1, n0 = m1.sum(), m0.sum()
            s1 = S[:, m1].sum(1)
            s0 = S[:, m0].sum(1)
            sc1 = np.where(m1, (s1 - diag) / max(n1 - 1, 1), s1 / max(n1, 1))
            sc0 = np.where(m0, (s0 - diag) / max(n0 - 1, 1), s0 / max(n0, 1))
            return float(((sc1 > sc0) == m1).mean())
        obs = acc(y)
        vals = []
        for _ in range(2000):
            vals.append(acc(RNG.permutation(y)))
        vals = np.array(vals)
        res['subtype_classifier'] = dict(n=len(items), n_lc=int(y.sum()), accuracy=round(obs, 4),
                                         null_mean=round(float(vals.mean()), 4),
                                         null_sd=round(float(vals.std()), 4),
                                         p=float((vals >= obs).mean()))
        # simpler: mean within-class vs across-class cosine
        Sc, Sf = X[y == 1], X[y == 0]
        wc = float((Sc @ Sc.T)[np.triu_indices(len(Sc), 1)].mean()) if len(Sc) > 1 else None
        wf = float((Sf @ Sf.T)[np.triu_indices(len(Sf), 1)].mean())
        ac = float((Sc @ Sf.T).mean())
        res['subtype_similarity'] = dict(within_lc=round(wc, 4), within_lf=round(wf, 4),
                                         across=round(ac, 4))

    # (4a) within-page subtype discrimination, pooled over every page that carries
    #      two label subtypes. This is the "does the drawn element predict the string" test
    #      at the only level the transcription can support: inside one page.
    from scipy.stats import combine_pvalues
    per_page = []
    for page in C.page_order:
        items = [(l['subtype'], t) for l in C.loci
                 if l['page'] == page and l['ltype'] == 'L' for t in l['tokens'] if len(t) > 1]
        subs = Counter(s for s, t in items)
        if len(subs) < 2 or sum(subs.values()) < 8:
            continue
        big = [s for s, k in subs.most_common(2)]
        items = [(s, t) for s, t in items if s in big]
        if min(sum(1 for s, t in items if s == b) for b in big) < 2:
            continue
        def stat(lab):
            w, a = [], []
            for i in range(len(items)):
                for j in range(i + 1, len(items)):
                    (w if lab[i] == lab[j] else a).append(_cos(items[i][1], items[j][1]))
            return (np.mean(w) - np.mean(a)) if w and a else 0.0
        lab = [s for s, t in items]
        obs = stat(lab)
        vals = [stat(list(RNG.permutation(lab))) for _ in range(2000)]
        vals = np.array(vals)
        per_page.append(dict(page=page, classes=big, n=len(items), obs=round(float(obs), 4),
                             null_mean=round(float(vals.mean()), 4),
                             p=float((vals >= obs).mean())))
    if per_page:
        ps = [max(x['p'], 1e-6) for x in per_page]
        res['within_page_subtype'] = dict(
            pages=len(per_page), pages_positive=sum(1 for x in per_page if x['obs'] > x['null_mean']),
            fisher_combined_p=float(combine_pvalues(ps, method='fisher')[1]),
            detail=per_page)

    # (4b) adjacent labels in reading order: are neighbours more alike than chance?
    adj = {}
    for sub in [None, 'z', 'f', 'c', '0']:
        obs_v, null_v = [], []
        for page in C.page_order:
            toks = [l['tokens'][0] for l in C.loci
                    if l['page'] == page and l['ltype'] == 'L' and l['tokens']
                    and (sub is None or l['subtype'] == sub)]
            if len(toks) < 4:
                continue
            obs_v.append(np.mean([_cos(toks[i], toks[i + 1]) for i in range(len(toks) - 1)]))
            vals = []
            for _ in range(300):
                sh2 = list(RNG.permutation(toks))
                vals.append(np.mean([_cos(sh2[i], sh2[i + 1]) for i in range(len(sh2) - 1)]))
            null_v.append(np.mean(vals))
        if obs_v:
            adj['L' + (sub or 'any')] = dict(pages=len(obs_v),
                                             observed=round(float(np.mean(obs_v)), 4),
                                             null_mean=round(float(np.mean(null_v)), 4),
                                             p=float(np.mean(np.array(obs_v) <= np.array(null_v))))
    res['adjacent_label_similarity'] = adj

    # (4c) Lc within-page clustering, all pages that carry at least two jar labels
    by_page = defaultdict(list)
    for l in C.labels(sub='c'):
        by_page[l['page']].extend(l['tokens'])
    if len(by_page) >= 3:
        within = [_cos(v[i], v[j]) for v in by_page.values()
                  for i in range(len(v)) for j in range(i + 1, len(v))]
        allt = [t for v in by_page.values() for t in v]
        pg_of = [pg for pg, v in by_page.items() for t in v]
        across = [_cos(allt[i], allt[j]) for i in range(len(allt)) for j in range(i + 1, len(allt))
                  if pg_of[i] != pg_of[j]]
        sizes = [len(v) for v in by_page.values()]
        vals = []
        for _ in range(5000):
            perm = list(RNG.permutation(allt))
            i, w = 0, []
            for k in sizes:
                seg = perm[i:i + k]
                i += k
                w += [_cos(seg[a], seg[b]) for a in range(len(seg)) for b in range(a + 1, len(seg))]
            vals.append(np.mean(w))
        vals = np.array(vals)
        res['lc_within_page_clustering'] = dict(
            pages=len(by_page), within_page_cos=round(float(np.mean(within)), 4),
            across_page_cos=round(float(np.mean(across)), 4),
            null_mean=round(float(vals.mean()), 4), null_sd=round(float(vals.std()), 4),
            p=float((vals >= np.mean(within)).mean()))

    # (5) preceding context: the sandhi prediction for labels
    prose_qo_after = defaultdict(lambda: [0, 0])
    for l in C.prose_loci:
        toks = l['tokens']
        for i in range(1, len(toks)):
            prev, cur = toks[i - 1], toks[i]
            key = 'y' if prev.endswith('y') else 'not_y'
            prose_qo_after[key][0] += int(cur.startswith('qo'))
            prose_qo_after[key][1] += 1
    lab = [t for l in C.label_loci for t in l['tokens'] if len(t) > 1]
    res['qo_context'] = dict(
        prose_after_y=dict(qo=prose_qo_after['y'][0], n=prose_qo_after['y'][1],
                           rate=round(prose_qo_after['y'][0] / prose_qo_after['y'][1], 4)),
        prose_after_not_y=dict(qo=prose_qo_after['not_y'][0], n=prose_qo_after['not_y'][1],
                               rate=round(prose_qo_after['not_y'][0] / prose_qo_after['not_y'][1], 4)),
        labels=dict(qo=sum(t.startswith('qo') for t in lab), n=len(lab),
                    rate=round(sum(t.startswith('qo') for t in lab) / len(lab), 4)))
    # does the last prose word before a label block predict the label's first glyph?
    pairs = []
    prev_tok = None
    for l in C.loci:
        if l['ltype'] == 'P' and l['tokens']:
            prev_tok = l['tokens'][-1]
        elif l['ltype'] == 'L' and l['tokens'] and prev_tok:
            pairs.append((prev_tok, l['tokens'][0]))
            prev_tok = None
    if pairs:
        a = [c for p, c in pairs if p.endswith('y')]
        b = [c for p, c in pairs if not p.endswith('y')]
        res['preceding_word_vs_label'] = dict(
            pairs=len(pairs), after_y=len(a), after_not_y=len(b),
            qo_after_y=sum(t.startswith('qo') for t in a),
            qo_after_not_y=sum(t.startswith('qo') for t in b),
            y_share_prev=round(len(a) / len(pairs), 3))
    return res


# ---------------------------------------------------------------- e6
def e6(C, C2):
    """Cross-transcription replication on IT2a."""
    res = {'primary': C.path, 'second': C2.path}
    # locus matching
    key1 = {(l['page'], l['locus']): l for l in C.label_loci}
    key2 = {(l['page'], l['locus']): l for l in C2.label_loci}
    shared = sorted(set(key1) & set(key2))
    same, diff = 0, []
    for k in shared:
        t1 = ' '.join(key1[k]['tokens'])
        t2 = ' '.join(key2[k]['tokens'])
        if t1 == t2:
            same += 1
        else:
            diff.append(dict(page=k[0], locus=k[1], zl=t1, it=t2))
    res['label_loci_shared'] = len(shared)
    res['label_loci_identical'] = same
    res['label_loci_differ'] = len(diff)
    res['differ_share'] = round(len(diff) / len(shared), 4) if shared else None
    res['differ_examples'] = diff[:15]
    # per class, the key rates recomputed on IT2a
    table = {}
    for sub in SUBS:
        t1 = C.label_tokens(sub=sub)
        t2 = C2.label_tokens(sub=sub)
        if not t1 or not t2:
            continue
        r1 = prose_overlap(t1, C.prose_types)
        r2 = prose_overlap(t2, C2.prose_types)
        table[f'L{sub}'] = dict(zl=dict(loci=len(C.labels(sub=sub)), **r1),
                                it=dict(loci=len(C2.labels(sub=sub)), **r2))
    res['class_replication'] = table
    # the jar test on IT2a, with IT2a's own prose
    lc2 = C2.label_tokens(sub='c')
    a = sum(1 for t in set(lc2) if t in C2.prose_types)
    b = len(set(lc2)) - a
    lf2 = [t for l in C2.label_loci if l['subtype'] == 'f' and l['page'] in
           set(x['page'] for x in C2.labels(sub='c')) for t in l['tokens']]
    c = sum(1 for t in set(lf2) if t in C2.prose_types)
    res['jar_test_it2a'] = dict(lc_types=len(set(lc2)), lc_in_prose=a,
                                lc_rate=round(a / len(set(lc2)), 4),
                                lf_types=len(set(lf2)), lf_in_prose=c,
                                lf_rate=round(c / len(set(lf2)), 4),
                                fisher_p=float(fisher_exact([[a, b], [c, len(set(lf2)) - c]])[1]))
    # o- shares on IT2a
    res['o_share_replication'] = {}
    for sub in SUBS:
        t1, t2 = C.label_tokens(sub=sub), C2.label_tokens(sub=sub)
        if not t1 or not t2:
            continue
        res['o_share_replication'][f'L{sub}'] = dict(
            zl=round(sum(t.startswith('o') for t in t1) / len(t1), 4),
            it=round(sum(t.startswith('o') for t in t2) / len(t2), 4))
    # prose-level constants, so the reader can see the two corpora agree on the base rates
    res['corpus_constants'] = {}
    for name, CC in (('zl', C), ('it', C2)):
        pt = CC.prose_tokens
        res['corpus_constants'][name] = dict(
            prose_tokens=len(pt), prose_types=len(set(pt)),
            prose_o_share=round(sum(t.startswith('o') for t in pt) / len(pt), 4),
            prose_qo_share=round(sum(t.startswith('qo') for t in pt) / len(pt), 4),
            labels=len(CC.label_loci))
    return res


# ---------------------------------------------------------------- e7
def _lm_counts(tokens, alpha=0.1):
    from collections import Counter as C2
    bi = C2()
    uni = C2()
    for t in tokens:
        s = '^' + t + '$'
        for i in range(len(s) - 1):
            bi[(s[i], s[i + 1])] += 1
            uni[s[i]] += 1
    return bi, uni


def _lm_score(tok, bi, uni, chars, alpha=0.1):
    s = '^' + tok + '$'
    V = len(chars)
    tot = 0.0
    for i in range(len(s) - 1):
        prev, cur = s[i], s[i + 1]
        tot += np.log((bi.get((prev, cur), 0) + alpha) / (uni.get(prev, 0) + alpha * V))
    return tot / max(len(s) - 1, 1)   # mean log prob per character


def e7(C):
    """Two model-based tests.

    (a) character-bigram prose LM: per-character log-likelihood of every label class
        against held-out prose matched on length distribution (the branch's 2.1-2.2x metric,
        widened to all classes).
    (b) per-section prose LM: does a label's own section's prose predict its string better
        than other sections' prose? Equal-size section models, so size cannot drive the answer.
    """
    res = {}
    # (a) held-out prose split by locus parity
    train = [t for i, l in enumerate(C.prose_loci) if i % 2 == 0 for t in l['tokens']]
    test = [t for i, l in enumerate(C.prose_loci) if i % 2 == 1 for t in l['tokens']]
    bi, uni = _lm_counts(train)
    chars = set(uni)
    by_len = defaultdict(list)
    for t in test:
        by_len[len(t)].append(t)

    def score_class(tokens, reps=40):
        vals = []
        for _ in range(reps):
            draw = []
            for t in tokens:
                cand = by_len.get(len(t))
                if cand:
                    draw.append(cand[RNG.integers(len(cand))])
            if draw:
                vals.append(np.mean([_lm_score(t, bi, uni, chars) for t in draw]))
        return float(np.mean(vals)) if vals else None

    prose_ref = score_class([test[i] for i in RNG.integers(0, len(test), 1000)])
    ppl_ref = float(np.exp(-prose_ref))
    out = {'heldout_prose_length_matched': dict(mean_logprob_per_char=round(prose_ref, 4),
                                               perplexity=round(ppl_ref, 3))}
    for sub in SUBS:
        toks = [t for t in C.label_tokens(sub=sub) if len(t) > 1]
        if len(toks) < 3:
            continue
        mlp = float(np.mean([_lm_score(t, bi, uni, chars) for t in toks]))
        out[f'L{sub}'] = dict(tokens=len(toks), mean_logprob_per_char=round(mlp, 4),
                              perplexity=round(float(np.exp(-mlp)), 3),
                              ratio_to_prose=round(float(np.exp(-mlp) / ppl_ref), 2))
    res['prose_lm_by_class'] = out
    # the Lc words individually, so the reader can see which ones carry the signal
    res['lc_lm_detail'] = sorted(
        [dict(word=t, logprob=round(float(_lm_score(t, bi, uni, chars)), 3),
              ppl=round(float(np.exp(-_lm_score(t, bi, uni, chars))), 2),
              in_prose=t in C.prose_types) for t in C.label_tokens(sub='c')],
        key=lambda d: d['logprob'])

    # (b) per-section prose LMs, equal training size
    secs = [s for s in ['H', 'P', 'A', 'B', 'C', 'T', 'S'] if len(C.prose_tokens_in(section=s)) >= 700]
    size = 700
    reps = 20
    models = []
    for _ in range(reps):
        m = {}
        for s in secs:
            pool = C.prose_tokens_in(section=s)
            idx = RNG.permutation(len(pool))[:size]
            bi_s, uni_s = _lm_counts([pool[i] for i in idx])
            m[s] = (bi_s, uni_s, set(uni_s))
        models.append(m)
    # score every label type under every section model
    lab_by_sec = defaultdict(list)
    for l in C.label_loci:
        if l['tokens'] and l['section'] in secs:
            lab_by_sec[l['section']].extend(t for t in l['tokens'] if len(t) > 1)
    scores = defaultdict(lambda: defaultdict(list))
    for sec, toks in lab_by_sec.items():
        for t in set(toks):
            for m in models:
                for s in secs:
                    bi_s, uni_s, ch = m[s]
                    scores[sec][t].append((s, _lm_score(t, bi_s, uni_s, ch)))
    # argmax per model, then majority vote
    vote = {}
    for sec, d in scores.items():
        for t, lst in d.items():
            per_model = defaultdict(float)
            for s, v in lst:
                per_model[s] += v
            best = max(per_model, key=per_model.get)
            vote[t] = (sec, best)
    if vote:
        own = sum(1 for t, (sec, best) in vote.items() if best == sec)
        # null: permute which section each label token belongs to
        secs_of = [sec for t, (sec, b) in vote.items()]
        vals = []
        for _ in range(2000):
            perm = list(RNG.permutation(secs_of))
            vals.append(sum(1 for (t, (sec, best)), ps in zip(vote.items(), perm) if best == ps) / len(vote))
        vals = np.array(vals)
        # chance level = share of the largest section prior among label tokens
        prior = Counter(secs_of)
        res['section_lm_classification'] = dict(
            types=len(vote), own_section=own, own_share=round(own / len(vote), 4),
            null_mean=round(float(vals.mean()), 4), null_sd=round(float(vals.std()), 4),
            p=float((vals >= own / len(vote)).mean()),
            label_section_prior={k: round(v / len(vote), 3) for k, v in prior.most_common()},
            confusion={s: dict(Counter(best for t, (sec, best) in vote.items() if sec == s))
                       for s in sorted(set(secs_of))})
        # control: the same procedure on prose types of each section
        pv = {}
        for s in secs:
            pool = list(dict.fromkeys(C.prose_tokens_in(section=s)))
            pick = [pool[i] for i in RNG.integers(0, len(pool), min(120, len(pool)))]
            pv[s] = pick
        pvote = {}
        for s, toks in pv.items():
            for t in toks:
                per_model = defaultdict(float)
                for m in models:
                    for s2 in secs:
                        bi_s, uni_s, ch = m[s2]
                        per_model[s2] += _lm_score(t, bi_s, uni_s, ch)
                pvote[(s, t)] = (s, max(per_model, key=per_model.get))
        praw = sum(1 for (s, t), (sec, best) in pvote.items() if best == sec)
        res['section_lm_classification']['prose_control'] = dict(
            types=len(pvote), own_section=praw, own_share=round(praw / len(pvote), 4))
    return res


# ---------------------------------------------------------------- main
def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    zl = sys.argv[2] if len(sys.argv) > 2 else '/workspace/repo/data/ZL3b-n.txt'
    it = sys.argv[3] if len(sys.argv) > 3 else '/workspace/repo/data/IT2a-n.txt'
    C = Corpus(zl)
    if cmd in ('e1', 'all'):
        dump('e1_widened_counts', e1(C))
    if cmd in ('e2', 'all'):
        dump('e2_jar_generalisation', e2(C))
    if cmd in ('e3', 'all'):
        dump('e3_vocabulary_split', e3(C))
    if cmd in ('e4', 'all'):
        dump('e4_section_register', e4(C))
    if cmd in ('e5', 'all'):
        dump('e5_position_tests', e5(C))
    if cmd in ('e6', 'all'):
        dump('e6_cross_transcription', e6(C, Corpus(it)))
    if cmd in ('e7', 'all'):
        dump('e7_prose_lm', e7(C))


if __name__ == '__main__':
    main()
