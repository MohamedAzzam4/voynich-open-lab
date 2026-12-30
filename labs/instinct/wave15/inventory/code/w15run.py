#!/usr/bin/env python3
"""Wave 15 lane A: the type inventory gap.  The experiments.

    python3 w15run.py e01                 # localise the excess on ZL3b
    python3 w15run.py e02 [tag ...]       # the 24 real corpora, same instrument
    python3 w15run.py e03                 # the three candidates
    python3 w15run.py e04                 # IT2a replication
    python3 w15run.py e05                 # nulls and controls

Each stage writes its own JSON under ../data and its own CSV under ../tables, so
a reader can run one and read one.  e02 is resumable: it appends to its JSON, so
it can be run in chunks.
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w15lib as X                                                    # noqa: E402
import w10lib as L                                                    # noqa: E402
import w12lib as W12                                                  # noqa: E402
import w11lib as W11                                                  # noqa: E402
import corpus_disc as CD                                              # noqa: E402

DATA = os.path.join(os.path.dirname(HERE), 'data')
TAB = os.path.join(os.path.dirname(HERE), 'tables')
os.makedirs(DATA, exist_ok=True)
os.makedirs(TAB, exist_ok=True)

REPS = 3
SEED = 15


def r4(x):
    if isinstance(x, dict):
        return {str(k): r4(v) for k, v in x.items()}
    if isinstance(x, list):
        return [r4(v) for v in x]
    if isinstance(x, float):
        return None if (math.isnan(x) or math.isinf(x)) else round(x, 5)
    if isinstance(x, (np.floating,)):
        return r4(float(x))
    if isinstance(x, (np.integer,)):
        return int(x)
    return x


def save(name, obj):
    with open(os.path.join(DATA, name + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(r4(obj), fh, indent=1, sort_keys=True)
    return obj


def load(name):
    p = os.path.join(DATA, name + '.json')
    if os.path.exists(p):
        return json.load(open(p, encoding='utf-8'))
    return None


def csv(name, header, rows):
    with open(os.path.join(TAB, name + '.csv'), 'w', encoding='utf-8') as fh:
        fh.write(','.join(header) + '\n')
        for r in rows:
            fh.write(','.join('' if v is None else str(v) for v in r) + '\n')


def mean(v):
    v = [x for x in v if x is not None]
    return statistics.mean(v) if v else None


def sd(v):
    v = [x for x in v if x is not None]
    return statistics.pstdev(v) if len(v) > 1 else 0.0


def zscores(rows):
    """For each key, mean and sd over replications."""
    out = {}
    for k in rows[0]:
        vals = [r[k] for r in rows if isinstance(r.get(k), (int, float))]
        if vals:
            out[k] = dict(mean=mean(vals), sd=sd(vals), n=len(vals))
    return out


def line_layer(lines):
    """The cheap half of the branch's line measurements, so a candidate can show
    it did not disturb the line."""
    cs = L.class_stat(lines)
    lasts = [Ln[-1] for Ln in lines if Ln]
    firsts = [Ln[0] for Ln in lines if Ln]
    toks, chars, _ = L.widths(lines)
    return dict(lines=len(lines), lf_m=sum(1 for w in lasts if w.endswith('m')) / len(lasts),
                lf_y=sum(1 for w in lasts if w.endswith('y')) / len(lasts),
                li_gallows=sum(1 for w in firsts if L.onset(w) == 'G') / len(firsts),
                tok_sd=statistics.pstdev(toks), tok_mean=statistics.mean(toks),
                cls=cs['cls'], coverage=cs['coverage'],
                p_final_given_m=W11.m_law(lines)['p_final_given_m'])


def page_section(page_of, sec_of):
    out = {}
    for p, s in zip(page_of, sec_of):
        out[p] = s
    return out


def section_excess(real_lines, real_page, real_sec, gen_lines, gen_page):
    """Types per section, real against generated, with the generated lines
    assigned to the section of the page they were generated on."""
    def by(rows, po, se):
        t = defaultdict(list)
        for Ln, p in zip(rows, po):
            t[se[p]].append(Ln)
        return {s: len(set(w for Ln in v for w in Ln)) for s, v in t.items()}
    r = by(real_lines, real_page, real_sec)
    g = by(gen_lines, gen_page, real_sec)
    out = {}
    for s in sorted(r, key=str):
        out[str(s)] = dict(real=r[s], gen=g.get(s), diff=(g.get(s, 0) - r[s]))
    return out


# ---------------------------------------------------------------------------
# e01: where the excess sits
# ---------------------------------------------------------------------------

def e01(which='ZL', tag='e01_localise'):
    c = L.corpus(which)
    lines = c['lines']
    M = X.fit_instrument(lines)
    budgets = X.budgets_from(lines, c['page_of'])
    ctypes = set(w for Ln in lines for w in Ln)
    big = X.bigram_table(lines)

    real = dict(
        profile=X.count_profile(lines),
        forms=X.form_bins(lines),
        rare=X.rare_bigram_bins(lines, big),
        hapax_forms=X.hapax_form_bins(lines),
        roles=X.role_vocab(lines),
        section=X.section_profile(lines, c['sec_of']),
        page=X.page_profile(lines, c['page_of']),
        line=line_layer(lines),
        tokens=sum(len(x) for x in lines), lines=len(lines))

    reps, novels, nbins, secx = [], [], [], []
    for r in range(REPS):
        rng = random.Random(SEED + 101 * r)
        g, po = X.gen_s2(M, budgets, rng)
        reps.append(dict(
            profile=X.count_profile(g), forms=X.form_bins(g),
            rare=X.rare_bigram_bins(g, big), hapax_forms=X.hapax_form_bins(g),
            roles=X.role_vocab(g), page=X.page_profile(g, po),
            line=line_layer(g),
            tokens=sum(len(x) for x in g), lines=len(g)))
        novels.append(X.novel_share(g, ctypes))
        nbins.append(X.novel_bins(g, ctypes, big))
        secx.append(section_excess(lines, c['page_of'], page_section(c['page_of'], c['sec_of']),
                                   g, po))

    single = []
    for r in range(REPS):
        rng = random.Random(SEED + 977 * r)
        g, po = X.gen_single(M, budgets, rng)
        single.append(dict(profile=X.count_profile(g), roles=X.role_vocab(g)))

    iid = []
    for r in range(REPS):
        rng = random.Random(SEED + 313 * r)
        g = X.iid_resample(lines, rng)
        iid.append(dict(profile=X.count_profile(g)))

    out = dict(
        corpus=dict(tokens=real['tokens'], lines=real['lines'],
                    types=real['profile']['types'], pages=len(set(c['page_of']))),
        real=real,
        s2=dict(
            profile=zscores([r['profile'] for r in reps]),
            novel=zscores(novels),
            roles=zscores([r['roles'] for r in reps]),
            page=zscores([r['page'] for r in reps]),
            line=zscores([r['line'] for r in reps]),
            forms={k: zscores([r['forms'][k] for r in reps if k in r['forms']])
                   for k in real['forms']},
            rare={k: zscores([r['rare'][k] for r in reps if k in r['rare']])
                  for k in real['rare']},
            novel_bins={k: zscores([{'v': d.get(k, 0)} for d in nbins])
                        for k in sorted(set().union(*[set(d) for d in nbins]))},
            section={s: zscores([{'v': d[s]['gen']} for d in secx])
                     for s in secx[0]},
        ),
        single_vocab=dict(profile=zscores([r['profile'] for r in single]),
                          roles=zscores([r['roles'] for r in single])),
        iid=dict(profile=zscores([r['profile'] for r in iid])),
    )
    ex = {}
    for group, ref in (('forms', real['forms']), ('rare', real['rare'])):
        for k, v in ref.items():
            cell = out['s2'][group].get(k)
            g = cell['types']['mean'] if cell else None
            if g is None:
                continue
            ex[k] = dict(real=v['types'], gen=g, diff=g - v['types'],
                         ratio=(g / v['types']) if v['types'] else None,
                         sd=cell['types']['sd'])
    out['excess_by_bin'] = ex
    save(tag, out)

    rows = []
    for k in sorted(ex, key=lambda s: (s.split('=')[0], s)):
        rows.append([k, ex[k]['real'], round(ex[k]['gen'], 1), round(ex[k]['diff'], 1),
                     round(ex[k]['sd'], 1),
                     None if ex[k]['ratio'] is None else round(ex[k]['ratio'], 3)])
    csv(tag.replace('e01_localise', 'e01_excess_by_bin') if which == 'ZL'
        else tag + '_excess_by_bin',
        ['bin', 'real_types', 'gen_types', 'diff', 'gen_sd', 'ratio'], rows)

    print('%s real types %d hapax %.4f  s2 types %.1f (sd %.1f) hapax %.4f  single %.1f  iid %.1f'
          % (which, real['profile']['types'], real['profile']['hapax_share'],
             out['s2']['profile']['types']['mean'], out['s2']['profile']['types']['sd'],
             out['s2']['profile']['hapax_share']['mean'],
             out['single_vocab']['profile']['types']['mean'],
             out['iid']['profile']['types']['mean']))
    print('  novel', {k: round(v['mean'], 4) for k, v in out['s2']['novel'].items()})
    for k in (1, 2, 3, 4, '13+'):
        print('  k=%-4s real %5d  s2 %7.1f  single %7.1f  iid %7.1f'
              % (k, real['profile'][k], out['s2']['profile'][k]['mean'],
                 out['single_vocab']['profile'][k]['mean'], out['iid']['profile'][k]['mean']))
    print('  section', {s: (real['section'][s]['types'], round(d['v']['mean'], 1))
                        for s, d in out['s2']['section'].items()})
    return out


# ---------------------------------------------------------------------------
# e02: the same instrument on 24 real corpora
# ---------------------------------------------------------------------------

def len_bins(lines):
    cnt = Counter(w for Ln in lines for w in Ln)
    out = Counter()
    for w, c in cnt.items():
        out[min(L.glen(w), 12)] += 1
    return {k: out.get(k, 0) for k in range(1, 13)}


def e02(tags=None, reps=1):
    out = load('e02_real') or dict(corpora={})
    allc = X.real_corpora()
    if 'voynich' not in allc:
        allc['voynich'] = L.corpus('ZL')['lines']
    tags = tags or list(allc)
    for t in tags:
        if t in out['corpora']:
            continue
        lines = allc[t]
        M = X.fit_instrument(lines)
        if t == 'voynich':
            page_of = L.corpus('ZL')['page_of']
        else:
            lines, page_of = X.paginate(lines)
        budgets = X.budgets_from(lines, page_of)
        real = X.count_profile(lines)
        ctypes = set(w for Ln in lines for w in Ln)
        gens, iids = [], []
        for r in range(reps):
            rng = random.Random(SEED + 7919 * r)
            g, gp = X.gen_s2(M, budgets, rng)
            gens.append(dict(profile=X.count_profile(g), novel=X.novel_share(g, ctypes),
                             lb=len_bins(g),
                             ml=statistics.mean(L.glen(w) for Ln in g for w in Ln)))
            rng2 = random.Random(SEED + 13 * r)
            gi = X.iid_resample(lines, rng2)
            iids.append(dict(profile=X.count_profile(gi)))
        rec = dict(
            tokens=real['tokens'], lines=len(lines), types=real['types'],
            hapax=real['hapax_share'], doubleton=real['doubleton_share'],
            r21=real['r21'], top100=real['top100_share'],
            alphabet=len(set(ch for Ln in lines for w in Ln for ch in w)),
            mean_len=statistics.mean(L.glen(w) for Ln in lines for w in Ln),
            gen_mean_len=mean([x['ml'] for x in gens]),
            len_bins=len_bins(lines),
            gen=zscores([x['profile'] for x in gens]),
            gen_len=zscores([x['lb'] for x in gens]),
            novel=zscores([x['novel'] for x in gens]),
            iid=zscores([x['profile'] for x in iids]),
        )
        rec['ratio_types'] = rec['gen']['types']['mean'] / rec['types']
        rec['ratio_hapax'] = rec['gen']['hapax_share']['mean'] / rec['hapax']
        rec['iid_ratio'] = rec['iid']['types']['mean'] / rec['types']
        out['corpora'][t] = rec
        save('e02_real', out)
        print('e02 %-16s tok %5d types %5d gen %7.1f ratio %.3f  hapax %.3f gen %.3f  iid %.3f'
              % (t, rec['tokens'], rec['types'], rec['gen']['types']['mean'],
                 rec['ratio_types'], rec['hapax'], rec['gen']['hapax_share']['mean'],
                 rec['iid_ratio']), flush=True)
    write_e02_table(out)
    return out


def write_e02_table(out):
    rows = []
    for t, r in sorted(out['corpora'].items()):
        rows.append([t, r['tokens'], r['types'], round(r['gen']['types']['mean'], 1),
                     round(r['ratio_types'], 4), round(r['hapax'], 4),
                     round(r['gen']['hapax_share']['mean'], 4),
                     round(r['iid_ratio'], 4), r['alphabet']])
    csv('e02_real', ['corpus', 'tokens', 'types', 'gen_types', 'ratio_types',
                     'hapax', 'gen_hapax', 'iid_ratio', 'alphabet'], rows)


# ---------------------------------------------------------------------------
# e03: the three candidates
# ---------------------------------------------------------------------------

def candidate_scores(lines, page_of, real_feat, band):
    p = X.count_profile(lines)
    feat = W12.features13(lines, page_of)
    sep = []
    for f in CD.CORPUS_LEVEL:
        gap = feat[f] - real_feat[f]
        if abs(gap) > 3.0 * band[f]['median']:
            sep.append(f)
    lb = Counter()
    cnt = Counter(w for Ln in lines for w in Ln)
    for w in cnt:
        lb[min(L.glen(w), 12)] += 1
    lens = [L.glen(w) for Ln in lines for w in Ln]
    return dict(types=p['types'], hapax=p['hapax_share'], doubleton=p['doubleton_share'],
                len_sd=statistics.pstdev(lens), len_mean=statistics.mean(lens),
                len7=sum(v for k, v in lb.items() if k >= 7),
                len12=lb.get(12, 0),
                tripleton=p['tripleton_share'], r21=p['r21'], top100=p['top100_share'],
                k1=p[1], k2=p[2], k3=p[3], ktail=p['13+'],
                n_separated=len(sep), separated=sep,
                types_vs_corpus=p['types'] / 4823.0,
                line=line_layer(lines))


def e03():
    c = L.corpus('ZL')
    lines = c['lines']
    M = X.fit_instrument(lines)
    budgets = X.budgets_from(lines, c['page_of'])
    psec = page_section(c['page_of'], c['sec_of'])
    pages = W12.pages_of(lines, c['page_of'])
    order = list(dict.fromkeys(c['page_of']))
    band = CD.split_half_band(pages, order, n_splits=20)
    real_feat = W12.features13(lines, c['page_of'])

    freq = Counter(w for Ln in lines for w in Ln)
    ranked = [w for w, _ in freq.most_common()]
    tabs = X.stem_tables(lines)

    runs = []

    def add(name, params, lines_g, po_g):
        s = candidate_scores(lines_g, po_g, real_feat, band)
        s['name'] = name
        s['params'] = params
        runs.append(s)
        print('e03 %-28s types %5d (%.3f) hapax %.3f dbl %.3f top100 %.3f sep %2d %s'
              % (name, s['types'], s['types_vs_corpus'], s['hapax'], s['doubleton'],
                 s['top100'], s['n_separated'], ','.join(s['separated'][:4])), flush=True)

    # the base, for reference
    g, po = X.gen_s2(M, budgets, random.Random(SEED))
    add('S2 base', {}, g, po)

    # A: restricted working vocabulary
    for K in (1000, 1500, 2000, 2500):
        core = ranked[:K]
        for mix in (0.5, 0.6, 0.7):
            g, po = X.gen_restricted_vocab(M, budgets, random.Random(SEED + 7), core, mix)
            add('A vocab K=%d mix=%.1f' % (K, mix), dict(K=K, mix=mix), g, po)

    # B: narrower productive morphology
    for q in (0.02, 0.05, 0.10, 0.20):
        g, po = X.gen_morphology(M, budgets, random.Random(SEED + 11), tabs, q)
        add('B morphology q=%.2f' % q, dict(q_novel=q), g, po)

    # D: the length control.  Not a candidate for a small inventory: the test of
    # whether the excess is the character model's word-length tail.
    ld = X.length_dist(lines)
    for r in range(2):
        g, po = X.gen_len_controlled(M, budgets, random.Random(SEED + 23 * r), ld)
        add('D length-matched rep%d' % r, dict(control='length'), g, po)

    # C: rare types concentrated in a few sections
    for rate in (0.05, 0.10, 0.20, 0.30):
        g, po = X.gen_section_cite(M, budgets, random.Random(SEED + 13), c['sec_of'], rate)
        add('C section cite r=%.2f' % rate, dict(rate=rate), g, po)
    for rate, twice in ((0.10, 0.05), (0.15, 0.05)):
        g, po = X.gen_section_cite(M, budgets, random.Random(SEED + 17), c['sec_of'],
                                   rate, twice=twice)
        add('C cite r=%.2f +twice %.2f' % (rate, twice),
            dict(rate=rate, twice=twice), g, po)

    out = dict(corpus=dict(types=4823, hapax=0.68173, doubleton=0.10906,
                           top100=0.4887),
               base_line=line_layer(lines), runs=runs)
    save('e03_candidates', out)
    rows = []
    for s in runs:
        rows.append([s['name'], s['types'], round(s['types_vs_corpus'], 3),
                     round(s['hapax'], 4), round(s['doubleton'], 4),
                     round(s['top100'], 4), s['k1'], s['k2'], s['k3'], s['ktail'],
                     round(s['line']['lf_m'], 3), round(s['line']['p_final_given_m'], 3),
                     s['n_separated'], ' '.join(s['separated'])])
    csv('e03_candidates', ['model', 'types', 'vs_corpus', 'hapax', 'doubleton', 'top100',
                           'k1', 'k2', 'k3', 'ktail', 'lf_m', 'p_final_m',
                           'n_separated', 'separated'], rows)
    return out


# ---------------------------------------------------------------------------
# e04: IT2a
# ---------------------------------------------------------------------------

def e04():
    out = e01(which='IT', tag='e04_it2a')
    return out


# ---------------------------------------------------------------------------
# e05: nulls and controls
# ---------------------------------------------------------------------------

def e05():
    """Two controls the localisation needs.

    1. Held-out character model: train on the even pages, generate the odd
       pages' budgets.  If the in-sample ratio were an artefact of fitting the
       character model to the corpus being explained, this is where it would
       show.
    2. Does the over-production track the alphabet or the model's own fit?  The
       ratio against the number of characters and against the character model's
       held-out log-loss per word, over the 24 real corpora.
    """
    c = L.corpus('ZL')
    lines, page_of = c['lines'], c['page_of']
    pages = list(dict.fromkeys(page_of))
    even = set(pages[::2])
    tr = [Ln for Ln, p in zip(lines, page_of) if p in even]
    te = [Ln for Ln, p in zip(lines, page_of) if p not in even]
    M = X.fit_instrument(tr)
    budgets = []
    for p in pages:
        if p in even:
            continue
        n = sum(len(Ln) for Ln, q in zip(lines, page_of) if q == p)
        budgets.append((p, n))
    reps = []
    for r in range(REPS):
        g, po = X.gen_s2(M, budgets, random.Random(SEED + 41 * r))
        reps.append(X.count_profile(g))
    heldout = dict(train_pages=len(even), test_pages=len(pages) - len(even),
                   test_tokens=sum(len(x) for x in te),
                   test_types=X.count_profile(te)['types'],
                   gen=zscores(reps))
    heldout['ratio'] = heldout['gen']['types']['mean'] / heldout['test_types']
    print('e05 held-out: test types %d gen %.1f ratio %.3f'
          % (heldout['test_types'], heldout['gen']['types']['mean'], heldout['ratio']))

    # 2: the cross-corpus relation
    e2 = load('e02_real')
    rel = []
    if e2:
        for t, r in sorted(e2['corpora'].items()):
            if r['tokens'] < 23143:
                continue          # Apicius is shorter than the manuscript
            rel.append(dict(corpus=t, ratio=r['ratio_types'], alphabet=r['alphabet'],
                            types=r['types'], hapax=r['hapax'],
                            mean_len=r['mean_len'], iid=r['iid_ratio'],
                            tokens=r['tokens']))
    def corr(a, b):
        ma, mb = statistics.mean(a), statistics.mean(b)
        num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
        den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
        return num / den if den else None
    cors = {}
    if rel:
        cors['ratio_vs_alphabet'] = corr([r['ratio'] for r in rel], [r['alphabet'] for r in rel])
        cors['ratio_vs_types'] = corr([r['ratio'] for r in rel], [r['types'] for r in rel])
        cors['ratio_vs_hapax'] = corr([r['ratio'] for r in rel], [r['hapax'] for r in rel])
        cors['ratio_vs_meanlen'] = corr([r['ratio'] for r in rel], [r['mean_len'] for r in rel])
    out = dict(heldout=heldout, relation=rel, corr=cors)
    save('e05_controls', out)
    print('e05 corr', {k: round(v, 3) for k, v in cors.items()})
    return out


def e06():
    """The section localisation: real, S2 and the length-matched control, section
    by section, on both transcriptions."""
    out = {}
    for which in ('ZL', 'IT'):
        c = L.corpus(which)
        lines = c['lines']
        M = X.fit_instrument(lines)
        budgets = X.budgets_from(lines, c['page_of'])
        psec = page_section(c['page_of'], c['sec_of'])
        ld = X.length_dist(lines)
        rec = dict(real=X.section_profile(lines, c['sec_of']))
        s2, dd = [], []
        for r in range(1):
            g, po = X.gen_s2(M, budgets, random.Random(SEED + 61 * r))
            s2.append(section_excess(lines, c['page_of'], psec, g, po))
            g, po = X.gen_len_controlled(M, budgets, random.Random(SEED + 71 * r), ld)
            dd.append(section_excess(lines, c['page_of'], psec, g, po))
        rec['s2'] = {s: zscores([{'v': d[s]['gen']} for d in s2]) for s in s2[0]}
        rec['length_matched'] = {s: zscores([{'v': d[s]['gen']} for d in dd]) for s in dd[0]}
        rec['real_types'] = {s: d['real'] for s, d in s2[0].items()}
        out[which] = rec
        print('e06', which, {s: (rec['real_types'][s],
                                 round(rec['s2'][s]['v']['mean'], 1),
                                 round(rec['length_matched'][s]['v']['mean'], 1))
                             for s in sorted(rec['real_types'])})
    save('e06_sections', out)
    return out


if __name__ == '__main__':
    stage = sys.argv[1] if len(sys.argv) > 1 else 'e01'
    if stage == 'e01':
        e01()
    elif stage == 'e02':
        e02(sys.argv[2:] or None)
    elif stage == 'e03':
        e03()
    elif stage == 'e04':
        e04()
    elif stage == 'e05':
        e05()
    elif stage == 'e06':
        e06()
    elif stage == 'e02table':
        write_e02_table(load('e02_real'))
