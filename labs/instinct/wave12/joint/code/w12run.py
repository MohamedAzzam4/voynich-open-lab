#!/usr/bin/env python3
"""Wave 12 lane A: the joint word-and-break generators, and everything they are
scored on.

    python3 w12run.py instrument    # e01: corpus, width hazard, word model
    python3 w12run.py models        # e02: every joint model, scored
    python3 w12run.py ablate        # e03: the ablations that say what each part does
    python3 w12run.py nulls         # e04: exchangeable breaks and shuffled tokens
    python3 w12run.py it            # e05: the second transcription
    python3 w12run.py features      # e06: the 13-feature corpus verdict
    python3 w12run.py heldout       # e07: page-held-out vocabulary
    python3 w12run.py params        # e08: the parameter accounting
    python3 w12run.py all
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
import w12lib as W                                                    # noqa: E402
import w10lib as L                                                    # noqa: E402
import w11lib as W11                                                  # noqa: E402
import corpus_disc as CD                                              # noqa: E402

DATA = os.path.join(os.path.dirname(HERE), 'data')
TAB = os.path.join(os.path.dirname(HERE), 'tables')
os.makedirs(DATA, exist_ok=True)
os.makedirs(TAB, exist_ok=True)

REPS = 2
LAM = [0.0, 0.2, 0.2, 0.4, 0.2]      # e01 reproduces this from held-out likelihood


def r4(x):
    if isinstance(x, dict):
        return {k: r4(v) for k, v in x.items()}
    if isinstance(x, list):
        return [r4(v) for v in x]
    if isinstance(x, float):
        return None if (math.isnan(x) or math.isinf(x)) else round(x, 4)
    return x


def save(name, obj):
    with open(os.path.join(DATA, name + '.json'), 'w', encoding='utf-8') as fh:
        json.dump(r4(obj), fh, indent=1, sort_keys=True)
    return obj


def csv(name, header, rows):
    with open(os.path.join(TAB, name + '.csv'), 'w', encoding='utf-8') as fh:
        fh.write(','.join(header) + '\n')
        for r in rows:
            fh.write(','.join('' if v is None else str(v) for v in r) + '\n')


def corpus(which='ZL'):
    c = L.corpus(which)
    return c


# ---------------------------------------------------------------------------
# e01: the instrument
# ---------------------------------------------------------------------------

def e01():
    c = corpus('ZL')
    lines = c['lines']
    lam, ll = W.tune_lambdas(lines)
    h2 = W.fit_width_hazard(lines, 2)
    h3 = W.fit_width_hazard(lines, 3)
    real = W.score_all(lines)
    real['run'] = W.run_structure(lines, c['page_of'])
    hz = W.hazard_fn(h2['theta'])
    surv, dist = 1.0, []
    for k in range(1, 17):
        dist.append(surv * hz(k))
        surv *= (1 - hz(k))
    rc = Counter(len(x) for x in lines)
    out = dict(
        corpus=dict(lines=len(lines), tokens=sum(len(x) for x in lines),
                    types=real['types'], pages=len(set(c['page_of']))),
        lambdas=lam, heldout_ll=ll,
        hazard2=h2, hazard3=h3,
        width_model=dist,
        width_real=[rc[k] / len(lines) for k in range(1, 17)],
        real=real,
        word_model=dict(
            types=real['types'], hapax=real['count']['hapax'],
            doubleton=real['count']['doubleton']),
    )
    save('e01_instrument', out)
    print('e01 lambdas', lam, 'hazard2', [round(t, 4) for t in h2['theta']])
    print('e01 width model', [round(x, 3) for x in dist])
    print('e01 width real ', [round(x, 3) for x in out['width_real']])
    return out


# ---------------------------------------------------------------------------
# the models
# ---------------------------------------------------------------------------

def fit_models(c, lam=LAM):
    lines = c['lines']
    w_fin = W.WordModel(4, lam).train(W.word_stream(lines, 'fin'))
    w_int = W.WordModel(4, lam).train(W.word_stream(lines, 'int'))
    w_ini = W.WordModel(4, lam).train(W.word_stream(lines, 'ini'))
    w_all = W.WordModel(4, lam).train(W.word_stream(lines))
    hz = W.hazard_fn(W.fit_width_hazard(lines, 2)['theta'])
    st = L.class_stat(lines)
    lf = [Ln[-1] for Ln in lines]
    fi = [Ln[0] for Ln in lines]
    nlf = len(lf)
    m_lf = sum(1 for w in lf if w.endswith('m'))
    y_lf = sum(1 for w in lf if w.endswith('y') and not w.endswith('m'))
    sh_lf = sum(1 for w in lf if not (w.endswith('m') or w.endswith('y')) and L.glen(w) <= 5)
    form = dict(
        m=m_lf / nlf, y=y_lf / nlf, short=sh_lf / nlf,
        gallows=sum(1 for w in fi if L.onset(w) == 'G') / len(fi),
        body_m=sum(1 for Ln in lines for w in Ln[:-1] if w.endswith('m')) /
        sum(len(Ln) - 1 for Ln in lines),
    )
    return dict(w_fin=w_fin, w_int=w_int, w_ini=w_ini, w_all=w_all, hz=hz,
                form=form, sandhi=W.onset_table(lines))


def run_models(c, M, seed=7, which=('C0', 'S1', 'S2', 'S3a', 'S3b', 'S3c', 'S3d', 'S3e', 'S4', 'L1')):
    out = {}
    for name in which:
        reps = []
        for r in range(REPS):
            rng = random.Random(seed + 1000 * r)
            if name == 'C0':
                lines, po = W.gen_copy(c, M['hz'], rng)
            elif name == 'S1':
                lines, po = gen_split(c, M['hz'], rng)
            elif name == 'S2':
                lines, po = W.gen_states(c, M['hz'], rng, M['w_fin'], M['w_int'], M['w_ini'])
            elif name == 'S3a':
                lines, po = W.gen_states(c, M['hz'], rng, form=dict(m=M['form']['m']), wm_body=M['w_all'])
            elif name == 'S3b':
                lines, po = W.gen_states(c, M['hz'], rng, wm_body=M['w_all'],
                                         form=dict(m=M['form']['m'], y=M['form']['y']))
            elif name == 'S3c':
                lines, po = W.gen_states(c, M['hz'], rng, wm_body=M['w_all'],
                                         form=dict(m=M['form']['m'], y=M['form']['y'],
                                                   gallows=M['form']['gallows']))
            elif name == 'S3e':
                lines, po = W.gen_states(c, M['hz'], rng, wm_body=M['w_all'],
                                         form=dict(m=M['form']['m'], y=M['form']['y'],
                                                   short=M['form']['short'],
                                                   gallows=M['form']['gallows'],
                                                   body_m=M['form']['body_m']))
            elif name == 'S3d':
                lines, po = W.gen_states(c, M['hz'], rng, wm_body=M['w_all'],
                                         form=dict(m=M['form']['m'], y=M['form']['y'],
                                                   gallows=M['form']['gallows'],
                                                   body_m=M['form']['body_m']))
            elif name == 'S4':
                lines, po = W.gen_states(c, M['hz'], rng, M['w_fin'], M['w_int'],
                                         M['w_ini'], sandhi=M['sandhi'])
            elif name == 'L1':
                lines, po = W.gen_pool(c, M['hz'], rng, M['w_all'], 220, 0.35,
                                       sandhi=M['sandhi'], p_m=M['form']['m'])
            s = W.score_all(lines)
            s['run'] = W.run_structure(lines, po)
            reps.append(s)
        out[name] = dict(
            rep0=reps[0],
            mean={k: mean_of([r[k] for r in reps]) for k in
                  ('tok_sd', 'char_cv', 'lf_m', 'end_am', 'li_gallows', 'cls',
                   'coverage', 'len_pos_ratio', 'types', 'mi_in_raw',
                   'mi_cross_raw', 'lift_in', 'lift_cross')},
            m_mean={k: mean_of([r['m'][k] for r in reps]) for k in
                    ('p_final_given_m', 'single_m_rate', 'm_tokens', 'm_final')},
            count_mean={k: mean_of([r['count'][k] for r in reps]) for k in
                        ('types', 'hapax', 'doubleton', 'kink')},
            cluster_mean={k: mean_of([r['cluster'][k]['ratio'] for r in reps])
                          for k in ('page', 'section')},
            run_mean={k: mean_of([r['run'][k] for r in reps]) for k in ('r', 'null', 'z')},
            sandhi_in_mean=mean_of([r['sandhi']['inline']['gap'] for r in reps]),
            sandhi_cross_mean=mean_of([r['sandhi']['cross']['gap'] for r in reps]),
            sandhi_in_lift=mean_of([r['sandhi']['inline']['lift'] for r in reps]),
            sandhi_cross_lift=mean_of([r['sandhi']['cross']['lift'] for r in reps]),
        )
    return out


def mean_of(vals):
    vals = [v for v in vals if v is not None]
    return statistics.mean(vals) if vals else None


def gen_split(c, hz, rng):
    """S1: the categorical positional split.  Closing vocabulary = the `-m`
    types; every other position draws from the rest of the vocabulary."""
    keys, cdf = W.unigram(c)
    mkeys = [k for k in keys if k.endswith('m')]
    mfreq = Counter(w for Ln in c['lines'] for w in Ln if w.endswith('m'))
    mp = np.array([mfreq[k] for k in mkeys], float)
    mcdf = np.cumsum(mp / mp.sum())
    lines, page_of = [], []
    for page, ntoks in W.page_budgets(c):
        made, cur = 0, []
        while made < ntoks:
            if rng.random() < hz(len(cur) + 1):
                cur.append(W.pick(mkeys, mcdf, rng))
                lines.append(cur)
                page_of.append(page)
                made += 1
                cur = []
            else:
                w = W.pick(keys, cdf, rng)
                while w.endswith('m'):
                    w = W.pick(keys, cdf, rng)
                cur.append(w)
                made += 1
        if cur:
            lines.append(cur)
            page_of.append(page)
    return lines, page_of


# ---------------------------------------------------------------------------
# e02
# ---------------------------------------------------------------------------

def e02(names=None):
    c = corpus('ZL')
    M = fit_models(c)
    if names:
        out = run_models(c, M, which=tuple(names))
        for name, val in out.items():
            save('e02_' + name, val)
        print('wrote', list(out))
        return out
    real = W.score_all(c['lines'])
    real['run'] = W.run_structure(c['lines'], c['page_of'])
    out = {}
    for name in ('C0', 'S1', 'S2', 'S3a', 'S3b', 'S3c', 'S3d', 'S3e', 'S4', 'L1'):
        p = os.path.join(DATA, 'e02_%s.json' % name)
        if os.path.exists(p):
            out[name] = json.load(open(p, encoding='utf-8'))
    save('e02_models', dict(real=real, models=out, form=M['form']))
    hdr = ['model', 'tok_sd', 'char_cv', 'lf_m', 'end_am', 'li_gallows', 'cls',
           'coverage', 'len_pos', 'p_final|m', 'single_m', 'types', 'hapax',
           'doubleton', 'cluster_page', 'cluster_sec', 'mi_in', 'mi_cross',
           'sandhi_in', 'sandhi_cross', 'run_r', 'run_null']
    rows = [['REAL', r4(real['tok_sd']), r4(real['char_cv']), r4(real['lf_m']),
             r4(real['end_am']), r4(real['li_gallows']), real['cls'],
             r4(real['coverage']), r4(real['len_pos_ratio']),
             r4(real['m']['p_final_given_m']), r4(real['m']['single_m_rate']),
             real['types'], r4(real['count']['hapax']), r4(real['count']['doubleton']),
             r4(real['cluster']['page']['ratio']), r4(real['cluster']['section']['ratio']),
             r4(real['mi_in_raw']), r4(real['mi_cross_raw']),
             r4(real['sandhi']['inline']['gap']), r4(real['sandhi']['cross']['gap']),
             r4(real['run']['r']), r4(real['run']['null'])]]
    for name in ('C0', 'S1', 'S2', 'S3a', 'S3b', 'S3c', 'S3d', 'S3e', 'S4', 'L1'):
        if name not in out:
            continue
        o = out[name]
        rows.append([name, r4(o['mean']['tok_sd']), r4(o['mean']['char_cv']),
                     r4(o['mean']['lf_m']), r4(o['mean']['end_am']),
                     r4(o['mean']['li_gallows']), r4(o['mean']['cls']),
                     r4(o['mean']['coverage']), r4(o['mean']['len_pos_ratio']),
                     r4(o['m_mean']['p_final_given_m']), r4(o['m_mean']['single_m_rate']),
                     r4(o['count_mean']['types']), r4(o['count_mean']['hapax']),
                     r4(o['count_mean']['doubleton']), r4(o['cluster_mean']['page']),
                     r4(o['cluster_mean']['section']), r4(o['mean']['mi_in_raw']),
                     r4(o['mean']['mi_cross_raw']), r4(o['sandhi_in_mean']),
                     r4(o['sandhi_cross_mean']), r4(o['run_mean']['r']),
                     r4(o['run_mean']['null'])])
    csv('e02_models', hdr, rows)
    for r in rows:
        print(' | '.join(str(v) for v in r))
    return out


# ---------------------------------------------------------------------------
# e03: ablations
# ---------------------------------------------------------------------------

def e03():
    c = corpus('ZL')
    M = fit_models(c)
    out = {}
    # A1: no closing state - the closing word is drawn from the body vocabulary
    reps = []
    for r in range(REPS):
        rng = random.Random(31 + r)
        lines, po = W.gen_states(c, M['hz'], rng, M['w_int'], M['w_int'], M['w_ini'])
        s = W.score_all(lines)
        s['run'] = W.run_structure(lines, po)
        reps.append(s)
    out['A1_no_closing_vocab'] = summarise(reps)
    # A2: no opening state - the first word is drawn from the body vocabulary
    reps = []
    for r in range(REPS):
        rng = random.Random(41 + r)
        lines, po = W.gen_states(c, M['hz'], rng, M['w_fin'], M['w_int'], M['w_int'])
        s = W.score_all(lines)
        s['run'] = W.run_structure(lines, po)
        reps.append(s)
    out['A2_no_opening_vocab'] = summarise(reps)
    # A3: no state at all, but the same words - the hazard alone (C0 already),
    # so instead: real widths, real vocabulary, state only at the close
    reps = []
    for r in range(REPS):
        rng = random.Random(51 + r)
        lines, po = gen_realwidths(c, M, rng)
        s = W.score_all(lines)
        s['run'] = W.run_structure(lines, po)
        reps.append(s)
    out['A3_real_widths'] = summarise(reps)
    # A4: S2 without the width hazard - fixed length 9 words
    reps = []
    for r in range(REPS):
        rng = random.Random(61 + r)
        lines, po = W.gen_states(c, lambda k: 1.0 if k >= 9 else 0.0, rng,
                                 M['w_fin'], M['w_int'], M['w_ini'])
        s = W.score_all(lines)
        s['run'] = W.run_structure(lines, po)
        reps.append(s)
    out['A4_fixed_width'] = summarise(reps)
    save('e03_ablate', out)
    for k, v in out.items():
        print(k, {kk: r4(v['mean'][kk]) for kk in ('tok_sd', 'lf_m', 'li_gallows', 'coverage')},
              r4(v['m_mean']['p_final_given_m']), r4(v['count_mean']['types']))
    return out


def gen_realwidths(c, M, rng):
    """The joint model with the corpus's own line lengths, page by page, so the
    width distribution is given rather than generated."""
    lines, page_of = [], []
    i = 0
    for Ln in c['lines']:
        n = len(Ln)
        cur = []
        for k in range(1, n + 1):
            if k == n:
                cur.append(W.draw_word(M['w_fin'], M['w_int'], M['w_ini'], 'fin', rng))
            else:
                cur.append(W.draw_word(M['w_fin'], M['w_int'], M['w_ini'],
                                       'ini' if k == 1 else 'int', rng))
        lines.append(cur)
        page_of.append(c['page_of'][i])
        i += 1
    return lines, page_of


def summarise(reps):
    return dict(
        rep0=reps[0],
        mean={k: mean_of([r[k] for r in reps]) for k in
              ('tok_sd', 'char_cv', 'lf_m', 'end_am', 'li_gallows', 'cls',
               'coverage', 'len_pos_ratio', 'types', 'mi_in_raw', 'mi_cross_raw')},
        m_mean={k: mean_of([r['m'][k] for r in reps]) for k in
                ('p_final_given_m', 'single_m_rate')},
        count_mean={k: mean_of([r['count'][k] for r in reps]) for k in
                    ('types', 'hapax', 'doubleton')},
        cluster_mean={k: mean_of([r['cluster'][k]['ratio'] for r in reps])
                      for k in ('page', 'section')},
        run_mean={k: mean_of([r['run'][k] for r in reps]) for k in ('r', 'null', 'z')},
        sandhi_in_mean=mean_of([r['sandhi']['inline']['gap'] for r in reps]),
        sandhi_cross_mean=mean_of([r['sandhi']['cross']['gap'] for r in reps]),
    )


# ---------------------------------------------------------------------------
# e04: nulls
# ---------------------------------------------------------------------------

def e04():
    c = corpus('ZL')
    lines = c['lines']
    real = W.score_all(lines)
    out = dict(real=dict(
        cls=real['cls'], coverage=real['coverage'],
        p_final_given_m=real['m']['p_final_given_m'],
        single_m=real['m']['single_m_rate'], lf_m=real['lf_m'],
        end_am=real['end_am'], mi_in=real['mi_in_raw'],
        mi_cross=real['mi_cross_raw'],
        cluster_page=real['cluster']['page']['ratio'],
        doubleton=real['count']['doubleton']))
    # N1: exchangeable breaks, within page, 30 replications
    rng = random.Random(5)
    groups = defaultdict(list)
    for Ln, p in zip(lines, c['page_of']):
        groups[p].append(Ln)
    acc = defaultdict(list)
    for _ in range(30):
        gen, po = [], []
        for p, g in groups.items():
            flat = [w for Ln in g for w in Ln]
            rng.shuffle(flat)
            i = 0
            for Ln in g:
                gen.append(flat[i:i + len(Ln)])
                po.append(p)
                i += len(Ln)
        s = W.score_all(gen)
        for k, v in (('cls', s['cls']), ('coverage', s['coverage']),
                     ('p_final_given_m', s['m']['p_final_given_m']),
                     ('single_m', s['m']['single_m_rate']), ('lf_m', s['lf_m']),
                     ('end_am', s['end_am']), ('mi_in', s['mi_in_raw']),
                     ('mi_cross', s['mi_cross_raw']),
                     ('cluster_page', s['cluster']['page']['ratio']),
                     ('doubleton', s['count']['doubleton'])):
            acc[k].append(v)
    out['exchangeable_breaks'] = {k: dict(mean=mean_of(v),
                                          sd=statistics.pstdev([x for x in v if x is not None])
                                          if len([x for x in v if x is not None]) > 1 else None)
                                  for k, v in acc.items()}
    # N2: the whole token stream shuffled, real line lengths
    gen, po = [], []
    flat = [w for Ln in lines for w in Ln]
    rng2 = random.Random(9)
    rng2.shuffle(flat)
    i = 0
    for Ln, p in zip(lines, c['page_of']):
        gen.append(flat[i:i + len(Ln)])
        po.append(p)
        i += len(Ln)
    s = W.score_all(gen)
    out['shuffled_tokens'] = dict(
        cls=s['cls'], coverage=s['coverage'],
        p_final_given_m=s['m']['p_final_given_m'],
        single_m=s['m']['single_m_rate'], lf_m=s['lf_m'], end_am=s['end_am'],
        mi_in=s['mi_in_raw'], mi_cross=s['mi_cross_raw'],
        cluster_page=s['cluster']['page']['ratio'],
        doubleton=s['count']['doubleton'], types=s['types'])
    # N3: the class expectation under the exchangeable null (wave 9's floor)
    n, k = L.type_tables(lines)
    ntok, nfin = sum(n.values()), sum(k.values())
    p = nfin / ntok
    exp = sum(1 for t in n if 1 - (1 - p) ** n[t] >= 0.5)
    out['class_floor'] = dict(observed=real['cls'], expected=exp,
                              p_lf=p, tokens=ntok)
    save('e04_nulls', out)
    print(json.dumps(r4(out), indent=1)[:2000])
    return out


# ---------------------------------------------------------------------------
# e05: the second transcription
# ---------------------------------------------------------------------------

def e05():
    c = corpus('IT')
    lines = c['lines']
    lam, ll = W.tune_lambdas(lines)
    M = fit_models(c, lam)
    real = W.score_all(lines)
    out = run_models(c, M, which=('S2', 'S3c', 'S4'))
    out['real'] = real
    out['lambdas'] = lam
    save('e05_it2a', out)
    print('IT real', real['tokens'], real['types'], r4(real['m']['p_final_given_m']),
          r4(real['coverage']))
    for k in ('S2', 'S3c', 'S4'):
        print(k, r4(out[k]['m_mean']['p_final_given_m']), r4(out[k]['mean']['coverage']),
              r4(out[k]['mean']['tok_sd']), r4(out[k]['mean']['li_gallows']))
    return out


# ---------------------------------------------------------------------------
# e06: the 13-feature corpus verdict
# ---------------------------------------------------------------------------

def e06():
    """The 13-feature verdict, with wave 5's own null: the gap a real corpus pair
    of half this size shows, scaled to full size.  A model is rejected on a
    feature when its gap from the corpus is more than three times that band."""
    c = corpus('ZL')
    M = fit_models(c)
    pages = W.pages_of(c['lines'], c['page_of'])
    order = list(dict.fromkeys(c['page_of']))
    band = CD.split_half_band(pages, order, n_splits=20)
    real = W.features13(c['lines'], c['page_of'])
    models = {}
    for name, fn in (('C0', lambda rng: W.gen_copy(c, M['hz'], rng)),
                     ('S2', lambda rng: W.gen_states(c, M['hz'], rng, M['w_fin'],
                                                     M['w_int'], M['w_ini'])),
                     ('S4', lambda rng: W.gen_states(c, M['hz'], rng, M['w_fin'],
                                                     M['w_int'], M['w_ini'],
                                                     sandhi=M['sandhi'])),
                     ('L1', lambda rng: W.gen_pool(c, M['hz'], rng, M['w_all'],
                                                   220, 0.35, sandhi=M['sandhi'],
                                                   p_m=M['form']['m']))):
        lines, po = fn(random.Random(77))
        feat = W.features13(lines, po)
        rows, sep = {}, []
        for f in CD.CORPUS_LEVEL:
            gap = feat[f] - real[f]
            tol = 3.0 * band[f]['median']
            rows[f] = dict(real=real[f], cand=feat[f], gap=gap,
                           band=band[f]['median'], tol=tol,
                           ratio=(gap / band[f]['median']) if band[f]['median'] else None,
                           separated=bool(abs(gap) > tol))
            if rows[f]['separated']:
                sep.append(f)
        models[name] = dict(feat=feat, rows=rows, separated=sep,
                            n_separated=len(sep), of=len(CD.CORPUS_LEVEL),
                            verdict='rejected' if sep else 'not rejected')
    out = dict(band={k: v for k, v in band.items() if k in CD.CORPUS_LEVEL},
               real=real, models=models)
    save('e06_features', out)
    for name, v in models.items():
        print(name, v['n_separated'], '/', v['of'], v['separated'])
    return out


# ---------------------------------------------------------------------------
# e07: page-held-out vocabulary
# ---------------------------------------------------------------------------

def e07():
    c = corpus('ZL')
    lines = c['lines']
    hz = W.hazard_fn(W.fit_width_hazard(lines, 2)['theta'])
    tr = [Ln for i, Ln in enumerate(lines) if i % 2 == 0]
    te = [Ln for i, Ln in enumerate(lines) if i % 2 == 1]
    w_fin = W.WordModel(4, LAM).train(W.word_stream(tr, 'fin'))
    w_int = W.WordModel(4, LAM).train(W.word_stream(tr, 'int'))
    w_ini = W.WordModel(4, LAM).train(W.word_stream(tr, 'ini'))
    sandhi = W.onset_table(tr)
    c2 = dict(c)
    c2['lines'] = te
    c2['page_of'] = c['page_of'][1::2]
    reps = []
    for r in range(REPS):
        lines2, po = W.gen_states(c2, hz, random.Random(91 + r), w_fin, w_int, w_ini,
                                  sandhi=sandhi)
        s = W.score_all(lines2)
        s['run'] = W.run_structure(lines2, po)
        reps.append(s)
    held = summarise(reps)
    real = W.score_all(lines)
    save('e07_heldout', dict(heldout=held, real=real, train_tokens=sum(len(x) for x in tr),
                             test_tokens=sum(len(x) for x in te)))
    print('heldout', {k: r4(held['mean'][k]) for k in ('tok_sd', 'lf_m', 'coverage',
                                                      'li_gallows', 'mi_in_raw')},
          r4(held['m_mean']), r4(held['count_mean']))
    return dict(heldout=held, real=real)


# ---------------------------------------------------------------------------
# e08: the parameter accounting
# ---------------------------------------------------------------------------

def e08():
    c = corpus('ZL')
    M = fit_models(c)
    h2 = W.fit_width_hazard(c['lines'], 2)
    n_cells = {}
    for tag, wm in (('fin', M['w_fin']), ('int', M['w_int']), ('ini', M['w_ini']),
                    ('all', M['w_all'])):
        cells = 0
        for o in range(wm.order + 1):
            for key, tab in wm.tab[o].items():
                cells += max(0, len(tab) - 1)
        n_cells[tag] = cells
    rows = [
        dict(model='C0 copy', structural=1, fitted=0,
             estimated=['unigram (4,823 cells)'], width='2 params (MLE on widths)',
             restates=['types', 'hapax', 'doubleton'],
             predicts=['tok_sd', 'char_cv']),
        dict(model='S1 categorical split', structural=2, fitted=0,
             estimated=['unigram, split -m / not'], width='2 params',
             restates=['lf_m', 'end_am', 'm share of tokens'],
             predicts=['tok_sd', 'coverage']),
        dict(model='S2 three position vocabularies', structural=3, fitted=0,
             estimated=['3 character models (%d cells)' % (n_cells['fin'] + n_cells['int'] + n_cells['ini'])],
             width='2 params',
             restates=['lf_m', 'end_am', 'li_gallows', 'coverage', 'len_pos'],
             predicts=['tok_sd', 'p_final|m', 'single_m', 'mi_cross', 'cluster', 'types']),
        dict(model='S3c one vocabulary + 3 form rules', structural=4, fitted=3,
             estimated=['1 character model (%d cells)' % n_cells['all']],
             width='2 params', restates=['lf_m', 'li_gallows'],
             predicts=['p_final|m', 'coverage', 'len_pos', 'mi_cross', 'cluster', 'types']),
        dict(model='S4 S2 + boundary-glyph table', structural=4, fitted=0,
             estimated=['3 character models', 'onset table (8x8)'], width='2 params',
             restates=['lf_m', 'coverage', 'mi_in', 'sandhi'],
             predicts=['tok_sd', 'p_final|m', 'mi_cross', 'cluster', 'types', 'run']),
    ]
    save('e08_params', dict(rows=rows, n_cells=n_cells, lambdas=LAM,
                            hazard_theta=h2['theta']))
    for r in rows:
        print(r['model'], r['structural'], r['fitted'], r['estimated'])
    return rows


# ---------------------------------------------------------------------------

def main(argv):
    cmd = argv[1] if len(argv) > 1 else 'all'
    if cmd in ('instrument', 'all'):
        e01()
    if cmd == 'models':
        e02(sys.argv[2:] or None)
    if cmd == 'all':
        e02()
    if cmd in ('ablate', 'all'):
        e03()
    if cmd in ('nulls', 'all'):
        e04()
    if cmd in ('it', 'all'):
        e05()
    if cmd in ('features', 'all'):
        e06()
    if cmd in ('heldout', 'all'):
        e07()
    if cmd in ('params', 'all'):
        e08()


if __name__ == '__main__':
    main(sys.argv)
