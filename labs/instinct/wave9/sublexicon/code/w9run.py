#!/usr/bin/env python3
"""Wave 9 lane A driver: the 803-type line-final sub-lexicon.

  python3 w9run.py class   # e01: rebuild the class, decompose it by frequency band
  python3 w9run.py form    # e02: is the class a form class? nested form models
  python3 w9run.py props   # e03: properties against a frequency-matched null
  python3 w9run.py closed  # e04: is the class closed? recurrence and sections
  python3 w9run.py nulls   # e05: what the class is under four line-break nulls
  python3 w9run.py real    # e06: the same statistic on the branch's real corpora
  python3 w9run.py all
"""
import csv
import json
import math
import os
import random
import statistics
import sys
import time
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w9lib as X                        # noqa: E402

OUT = os.path.abspath(os.path.join(HERE, '..', 'data'))
TAB = os.path.abspath(os.path.join(HERE, '..', 'tables'))
os.makedirs(OUT, exist_ok=True)
os.makedirs(TAB, exist_ok=True)


def jnum(x):
    if isinstance(x, (np.floating, np.integer)):
        x = float(x)
    if isinstance(x, float) and (x != x or x in (float('inf'), float('-inf'))):
        return None
    if isinstance(x, float):
        return round(x, 6)
    return x


def jsonable(o):
    if isinstance(o, dict):
        return {str(k): jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [jsonable(v) for v in o]
    if isinstance(o, (np.floating, np.integer)):
        return jnum(float(o))
    if isinstance(o, (np.bool_,)):
        return bool(o)
    return jnum(o)


def save(name, obj):
    with open(os.path.join(OUT, name), 'w') as fh:
        json.dump(jsonable(obj), fh, indent=1)
    print('  wrote data/%s' % name)


def write_csv(name, header, rows):
    with open(os.path.join(TAB, name), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for r in rows:
            w.writerow([jnum(x) for x in r])
    print('  wrote tables/%s' % name)


# ---------------------------------------------------------------------------
# e01: the class, decomposed
# ---------------------------------------------------------------------------

def diversity(lines):
    """Type-token diversity of the line-final slot against the interior: how
    many distinct types a slot draws from, the repeat rate (share of tokens that
    are a repeat of an earlier token), and the hapax share of the slot."""
    n, k = X.type_table(lines)
    fin = [L[-1] for L in lines if L]
    intc = [w for L in lines for w in L[:-1]]
    seen, rep_f = set(), 0
    for w in fin:
        if w in seen:
            rep_f += 1
        seen.add(w)
    seen, rep_i = set(), 0
    for w in intc:
        if w in seen:
            rep_i += 1
        seen.add(w)
    return dict(
        final_slots=len(fin), final_types=len(set(fin)),
        final_ttr=len(set(fin)) / len(fin),
        interior_slots=len(intc), interior_types=len(set(intc)),
        interior_ttr=len(set(intc)) / len(intc),
        final_repeat=rep_f / len(fin), interior_repeat=rep_i / len(intc),
        final_hapax_share=sum(1 for w in fin if n[w] == 1) / len(fin),
        interior_hapax_share=sum(1 for w in intc if n[w] == 1) / len(intc),
        final_mean_len=statistics.mean(len(w) for w in fin),
        interior_mean_len=statistics.mean(len(w) for w in intc))


def exp_class():
    print('e01 class')
    out = {}
    for tag, which in (('ZL3b', 'ZL'), ('IT2a', 'IT')):
        m = X.manuscript(which)
        L = m['lines']
        n, k = X.type_table(L)
        st = X.class_stat(L, n=n, k=k)
        st['bands'] = X.band_decomp(L)
        st['bands'].append(dict(
            lo=0, hi=0, types=len(n), tokens=sum(n.values()),
            members=sum(b['members'] for b in st['bands']),
            expected=sum(b['expected'] for b in st['bands']),
            member_tokens=sum(b['member_tokens'] for b in st['bands']),
            final_tokens=sum(b['final_tokens'] for b in st['bands']),
            share_of_band=0))
        st['diversity'] = diversity(L)
        st['null'] = X.null_exchangeable(L, reps=200)
        # the class's own frequency profile
        cls = [t for t in n if k[t] / n[t] >= X.CUT]
        st['cls_freq'] = dict(
            hapax=sum(1 for t in cls if n[t] == 1),
            n2=sum(1 for t in cls if n[t] == 2),
            n3_5=sum(1 for t in cls if 3 <= n[t] <= 5),
            n6plus=sum(1 for t in cls if n[t] >= 6),
            tokens_hapax=sum(n[t] for t in cls if n[t] == 1),
            tokens_rest=sum(n[t] for t in cls if n[t] > 1))
        st['never_freq'] = dict(
            hapax=sum(1 for t in n if k[t] == n[t] and n[t] == 1),
            n2=sum(1 for t in n if k[t] == n[t] and n[t] == 2),
            n3plus=sum(1 for t in n if k[t] == n[t] and n[t] >= 3))
        # how much of the coverage each band supplies
        st['coverage_by_band'] = []
        for lo, hi in X.bands():
            ts = [t for t in cls if lo <= n[t] <= hi]
            st['coverage_by_band'].append(dict(
                lo=lo, hi=hi, types=len(ts),
                final_tokens=sum(k[t] for t in ts),
                share=sum(k[t] for t in ts) / st['line_final']))
        out[tag] = st
        print('  %-5s types %d cls %d (%.1f%%) cov %.4f never %d null-cov %.4f'
              % (tag, st['types'], st['cls'], 100 * st['cls_share_types'],
                 100 * st['coverage'], st['never_interior'],
                 100 * st['null']['coverage_mean']))
    # the class's core (types used at least three times) and the per-suffix
    # decomposition of the excess
    L = X.manuscript('ZL')['lines']
    n, k = X.type_table(L)
    N, K = sum(n.values()), sum(k.values())
    core = sorted([t for t in n if n[t] >= 3 and k[t] / n[t] >= X.CUT],
                  key=lambda t: (-k[t], -n[t]))
    write_csv('class_core.csv', ['type', 'tokens', 'line_final', 'share'],
              [[t, n[t], k[t], round(k[t] / n[t], 4)] for t in core])
    from collections import defaultdict as _dd
    fam = _dd(list)
    for t in n:
        fam[t[-2:] if len(t) >= 2 else t].append(t)
    rows = []
    for key, ts in fam.items():
        tok = sum(n[t] for t in ts)
        if len(ts) < 15:
            continue
        obs = sum(1 for t in ts if k[t] / n[t] >= X.CUT)
        exp = sum(X.hyper_sf(N, K, n[t], int(math.ceil(X.CUT * n[t] - 1e-12)))
                  for t in ts)
        rows.append([key, len(ts), tok, round(sum(k[t] for t in ts) / tok, 4),
                     obs, round(exp, 2), round(obs - exp, 2)])
    rows.sort(key=lambda r: -r[6])
    write_csv('class_by_suffix.csv',
              ['suffix2', 'types', 'tokens', 'p_line_final', 'members',
               'expected', 'excess'], rows)
    save('e01_class.json', out)
    rows = []
    for tag in out:
        for b in out[tag]['bands']:
            if b['lo'] == 0:
                continue
            rows.append([tag, b['lo'], b['hi'], b['types'], b['tokens'],
                         b['members'], round(b['expected'], 2),
                         round(b['members'] - b['expected'], 2),
                         round(b['share_of_band'], 4),
                         round(b['final_tokens'] / out[tag]['line_final'], 4)])
    write_csv('class_by_band.csv',
              ['corpus', 'freq_lo', 'freq_hi', 'types', 'tokens', 'members',
               'expected', 'excess', 'share_of_band', 'share_of_line_ends'], rows)
    return out


# ---------------------------------------------------------------------------
# e02: is the class a form class?
# ---------------------------------------------------------------------------

FORM_MODELS = [
    ('global', lambda w: '*'),
    ('last_glyph', lambda w: w[-1]),
    ('suffix2', lambda w: w[-2:]),
    ('suffix3', lambda w: w[-3:]),
    ('length', lambda w: len(w)),
    ('length+suffix2', lambda w: (len(w), w[-2:])),
    ('length+suffix3', lambda w: (len(w), w[-3:])),
]


def form_model(lines, keyf, cut=X.CUT, min_group=40):
    """Expected class size and coverage when every type in a form group has the
    group's own line-final rate, i.e. when the type carries no information
    beyond its form.  Also the dispersion of the type rates inside each group:
    1.0 means the group is homogeneous and the class is entirely a form effect."""
    n, k = X.type_table(lines)
    N, K = sum(n.values()), sum(k.values())
    gt, gk = Counter(), Counter()
    for t in n:
        g = keyf(t)
        gt[g] += n[t]
        gk[g] += k[t]
    obs = exp = cov_exp = cov_obs = 0
    disp = df = 0.0
    groups = 0
    for g in gt:
        if gt[g] < min_group:
            continue
        groups += 1
        p = gk[g] / gt[g]
        for t in n:
            if keyf(t) != g:
                continue
            if k[t] / n[t] >= cut:
                obs += 1
                cov_obs += k[t]
            need = int(math.ceil(cut * n[t] - 1e-12))
            e = X.hyper_sf(N, K, n[t], need)
            exp += e
            cov_exp += X.hyper_ek(N, K, n[t], need)
            v = n[t] * p * (1 - p)
            if n[t] >= 2 and v > 0:
                disp += (k[t] - n[t] * p) ** 2 / v
                df += 1
    return dict(groups=groups, types=sum(1 for t in n if gt[keyf(t)] >= min_group),
                obs=obs, expected=exp, coverage_obs=cov_obs / K,
                coverage_expected=cov_exp / K,
                dispersion=disp / df if df else None, df=int(df))


def stem_test(lines, cut=X.CUT, reps=200, seed=13):
    """If the class were a positionally-conditioned allomorph, a class type's
    stem would exist as a type elsewhere.  For each class type, does the form
    minus its last one or two glyphs occur as a type in the corpus?  Compared
    with frequency-matched controls."""
    n, k = X.type_table(lines)
    types = set(n)
    cls = [t for t in n if k[t] / n[t] >= cut]
    never = [t for t in n if k[t] == n[t]]

    def has_stem(t):
        return (t[:-1] in types and len(t) > 2) or (t[:-2] in types and len(t) > 3)

    def prof(ts):
        return sum(has_stem(t) for t in ts) / len(ts) if ts else None

    rng = random.Random(seed)
    out = dict(cls=prof(cls), never=prof(never), all=prof(list(n)),
               cls_n=len(cls), never_n=len(never))
    for name, S in (('cls', set(cls)), ('never', set(never))):
        vals = []
        for pick in X.matched_control(n, S, rng, reps):
            vals.append(prof(pick))
        out[name + '_null_mean'] = statistics.mean(vals)
        out[name + '_null_sd'] = statistics.pstdev(vals)
        out[name + '_z'] = ((out[name] - statistics.mean(vals))
                            / statistics.pstdev(vals)) if statistics.pstdev(vals) else None
    return out


def exp_form():
    print('e02 form')
    out = {}
    for tag, which in (('ZL3b', 'ZL'), ('IT2a', 'IT')):
        m = X.manuscript(which)
        L = m['lines']
        st = X.class_stat(L)
        rows = {}
        for name, keyf in FORM_MODELS:
            r = form_model(L, keyf)
            r['excess'] = r['obs'] - r['expected']
            rows[name] = r
        # every type covered, finer keys backed off to coarser ones
        for name, keys in (('bo_suffix2', [lambda w: w[-2:]]),
                           ('bo_suffix3', [lambda w: w[-3:]]),
                           ('bo_len+suffix3', [lambda w: len(w), lambda w: w[-3:]]),
                           ('bo_len', [lambda w: len(w)])):
            r = X.backoff_model(L, keys)
            r['excess'] = r['obs'] - r['expected']
            rows[name] = r
        base = rows['global']
        for name in rows:
            rows[name]['excess_of_excess'] = (
                (rows[name]['obs'] - rows[name]['expected'])
                / (base['obs'] - base['expected']))
        out[tag] = dict(observed=dict(cls=st['cls'], coverage=st['coverage']),
                        models=rows, stem=stem_test(L),
                        stem_within=X.stem_within_suffix(L))
        print('  %-5s obs cls %d cov %.4f' % (tag, st['cls'], 100 * st['coverage']))
        for name in rows:
            r = rows[name]
            print('    %-16s exp %7.1f cov_exp %.4f disp %.2f'
                  % (name, r['expected'], 100 * r['coverage_expected'],
                     r.get('dispersion') or 0))
    save('e02_form.json', out)
    rows = []
    for tag in out:
        for name, r in out[tag]['models'].items():
            rows.append([tag, name, r.get('groups'), r['obs'], round(r['expected'], 2),
                         round(r['excess_of_excess'], 4),
                         round(r['coverage_expected'], 4),
                         round(r['dispersion'], 3) if r.get('dispersion') else None,
                         r.get('df')])
    write_csv('form_models.csv',
              ['corpus', 'model', 'groups', 'obs_types', 'expected',
               'share_of_excess', 'coverage_expected', 'dispersion', 'df'], rows)
    return out


# ---------------------------------------------------------------------------
# e03: properties
# ---------------------------------------------------------------------------

def exp_props():
    print('e03 props')
    out = {}
    for tag, which in (('ZL3b', 'ZL'), ('IT2a', 'IT')):
        m = X.manuscript(which)
        pt = X.property_test(m['lines'], reps=300)
        pt['fragment'] = X.fragment_test(m['lines'])
        pt['fill'] = X.fill_by_class(m['lines'])
        out[tag] = pt
        print('  %-5s' % tag)
        for key, v in out[tag]['summ'].items():
            print('    %-10s obs %.4f null %.4f (sd %.4f) z %s'
                  % (key, v['obs'], v['null_mean'], v['null_sd'],
                     ('%.2f' % v['z']) if v['z'] is not None else '-'))
    save('e03_props.json', out)
    rows = []
    for tag in out:
        for key, v in out[tag]['summ'].items():
            rows.append([tag, key, round(v['obs'], 4), round(v['null_mean'], 4),
                         round(v['null_sd'], 4),
                         round(v['z'], 3) if v['z'] is not None else None])
    write_csv('props.csv', ['corpus', 'property', 'obs', 'null_mean', 'null_sd', 'z'], rows)
    return out


# ---------------------------------------------------------------------------
# e04: is the class closed?
# ---------------------------------------------------------------------------

def exp_closed():
    print('e04 closed')
    out = {}
    for tag, which in (('ZL3b', 'ZL'), ('IT2a', 'IT')):
        m = X.manuscript(which)
        r = X.recurrence(m['lines'], m['page_of'], m['sec_of'], m['hand_of'],
                         reps=200)
        r['sections'] = X.section_consistency(m['lines'], m['page_of'], m['sec_of'])
        r['profile'] = X.section_profile(m['lines'], m['sec_of'])
        out[tag] = r
        print('  %-5s never %d  pages2 %d  secs2 %d  (null pages2 %.1f)'
              % (tag, r['never_counts']['n'], r['never_counts']['pages2'],
                 r['never_counts']['secs2'],
                 r['never_null']['pages_mean']['null_mean']))
    save('e04_closed.json', out)
    rows = []
    for tag in out:
        r = out[tag]
        for name in ('cls', 'never'):
            for key in ('pages_mean', 'pages_1', 'pages_3plus', 'sections_mean',
                        'sections_1', 'sections_3plus', 'hands_mean'):
                v = r[name + '_null'][key]
                rows.append([tag, name, key, round(v['obs'], 4),
                             round(v['null_mean'], 4), round(v['null_sd'], 4),
                             round(v['z'], 3) if v['z'] is not None else None])
    write_csv('recurrence.csv',
              ['corpus', 'set', 'measure', 'obs', 'null_mean', 'null_sd', 'z'], rows)
    rows = []
    for tag in out:
        for p in out[tag]['sections']['pairs']:
            rows.append([tag, p['a'], p['b'], p['shared_types'], p['cls_a'],
                         p['cls_b'], p['both'], round(p['expected'], 2),
                         round(p['ratio'], 3) if p['ratio'] else None])
    write_csv('sections.csv',
              ['corpus', 'section_a', 'section_b', 'shared_types', 'cls_a',
               'cls_b', 'both', 'expected', 'ratio'], rows)
    return out


# ---------------------------------------------------------------------------
# e05: line-break nulls
# ---------------------------------------------------------------------------

def exp_nulls():
    print('e05 nulls')
    out = {}
    for tag, which in (('ZL3b', 'ZL'), ('IT2a', 'IT')):
        m = X.manuscript(which)
        L = m['lines']
        tw = [len(x) for x in L]
        cw = X.char_widths(L)
        rec = dict(real=dict(stat=X.class_stat(L), am=X.am_lf(L)))
        # 1. break positions independent of word identity, i.i.d. token widths
        u = [X.uniform_recut(L, tw, seed=s) for s in range(5)]
        rec['uniform'] = dict(
            stat_mean={key: statistics.mean(X.class_stat(x)[key] for x in u)
                       for key in ('cls', 'coverage', 'cls_share_types')},
            am_mean=statistics.mean(X.am_lf(x) for x in u))
        # 2. greedy fill to random char widths, the branch's own null
        toks = [w for x in L for w in x]
        g = []
        for s in range(5):
            rng = random.Random(100 + s)
            g.append(X.greedy_fill(toks, [rng.choice(cw) for _ in range(len(L) + 50)]))
        rec['greedy'] = dict(
            stat_mean={key: statistics.mean(X.class_stat(x)[key] for x in g)
                       for key in ('cls', 'coverage', 'cls_share_types')},
            am_mean=statistics.mean(X.am_lf(x) for x in g))
        # 3. global shuffle of every token
        rng = random.Random(7)
        allt = list(toks)
        rng.shuffle(allt)
        rec['shuffle'] = dict(stat=X.class_stat(X.uniform_recut([allt], [len(x) for x in L], seed=3)),
                              am=None)
        # 4. length-only model: keep the length of the word at every line-final
        #    slot, replace the word with a random type of that length
        bylen = defaultdict(list)
        for w in toks:
            bylen[len(w)].append(w)
        rng = random.Random(17)
        LL = []
        for x in L:
            row = []
            for i, w in enumerate(x):
                if i == len(x) - 1:
                    row.append(rng.choice(bylen[len(w)]))
                else:
                    row.append(w)
            LL.append(row)
        rec['length_matched_lastword'] = dict(stat=X.class_stat(LL), am=X.am_lf(LL))
        out[tag] = rec
        print('  %-5s real cov %.4f cls %d | uniform %.4f | greedy %.4f | shuffle %.4f | lenmatch %.4f'
              % (tag, 100 * rec['real']['stat']['coverage'], rec['real']['stat']['cls'],
                 100 * rec['uniform']['stat_mean']['coverage'],
                 100 * rec['greedy']['stat_mean']['coverage'],
                 100 * rec['shuffle']['stat']['coverage'],
                 100 * rec['length_matched_lastword']['stat']['coverage']))
    save('e05_nulls.json', out)
    rows = []
    for tag in out:
        r = out[tag]
        rows.append([tag, 'real', r['real']['stat']['cls'], r['real']['stat']['coverage'],
                     r['real']['am']])
        for name in ('uniform', 'greedy'):
            rows.append([tag, name, r[name]['stat_mean']['cls'],
                         r[name]['stat_mean']['coverage'], r[name]['am_mean']])
        rows.append([tag, 'shuffle', r['shuffle']['stat']['cls'],
                     r['shuffle']['stat']['coverage'], None])
        rows.append([tag, 'length_matched_lastword',
                     r['length_matched_lastword']['stat']['cls'],
                     r['length_matched_lastword']['stat']['coverage'],
                     r['length_matched_lastword']['am']])
    write_csv('nulls.csv', ['corpus', 'variant', 'cls', 'coverage', 'am_at_line_end'], rows)
    return out


# ---------------------------------------------------------------------------
# e06: real corpora
# ---------------------------------------------------------------------------

def exp_real(a=None, b=None):
    print('e06 real')
    a = int(a or 0)
    b = int(b) if b is not None else None
    tags = X.all_real()[a:b]
    m = X.manuscript('ZL')
    tw = [len(x) for x in m['lines']]
    cw = X.char_widths(m['lines'])
    out = {'manuscript': dict(own=X.class_stat(m['lines']), tag='manuscript')}
    out['manuscript']['own_null'] = X.null_exchangeable(m['lines'], reps=200)
    out['manuscript']['rewrapped'] = None
    for tag in tags:
        t0 = time.time()
        lines = X.load_real(tag)
        own = X.class_stat(lines)
        own['null'] = X.null_exchangeable(lines, reps=150)
        rw = X.class_stat(X.rewrap(lines, tw, seed=1))
        rw['null'] = X.null_exchangeable(X.rewrap(lines, tw, seed=1), reps=150)
        out[tag] = dict(own=own, rewrapped=rw, tag=tag,
                        tokens=own['tokens'], types=own['types'])
        print('  %-18s own p_lf %.3f cov %.4f (null %.4f) | rewrap cov %.4f (null %.4f)  %.1fs'
              % (tag, own['baseline'], own['coverage'], own['null']['coverage_mean'],
                 rw['coverage'], rw['null']['coverage_mean'], time.time() - t0))
    save('e06_real_part%d.json' % a, out)
    rows = []
    for tag in out:
        r = out[tag]
        if r.get('own') is None:
            continue
        rows.append([tag, 'own', r['own']['types'], r['own']['baseline'],
                     r['own']['cls'], r['own']['coverage'],
                     (r['own'].get('null') or r.get('own_null') or {}).get('coverage_mean'),
                     r['own']['never_interior']])
        if r.get('rewrapped'):
            rows.append([tag, 'rewrapped', r['rewrapped']['types'],
                         r['rewrapped']['baseline'], r['rewrapped']['cls'],
                         r['rewrapped']['coverage'],
                         r['rewrapped']['null']['coverage_mean'],
                         r['rewrapped']['never_interior']])
    write_csv('real_corpora.csv',
              ['corpus', 'variant', 'types', 'p_line_final', 'cls', 'coverage',
               'null_coverage', 'never_interior'], rows)
    return out


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    t0 = time.time()
    todo = ['class', 'form', 'props', 'closed', 'nulls', 'realform', 'real'] if which == 'all' else [which]
    for name in todo:
        if name == 'real':
            exp_real(*sys.argv[2:4])
        else:
            globals()['exp_' + name]()
    print('done in %.1fs' % (time.time() - t0))




def merge_real():
    out = {}
    for f in sorted(os.listdir(OUT)):
        if f.startswith('e06_real_part'):
            out.update(json.load(open(os.path.join(OUT, f))))
    save('e06_real.json', out)
    rows = []
    order = ['manuscript'] + X.all_real()
    for tag in order:
        r = out.get(tag)
        if not r:
            continue
        rows.append([tag, 'own', r['own']['types'], r['own']['baseline'],
                     r['own']['cls'], r['own']['coverage'],
                     (r['own'].get('null') or r.get('own_null') or {}).get('coverage_mean'),
                     r['own']['never_interior']])
        if r.get('rewrapped'):
            rows.append([tag, 'rewrapped', r['rewrapped']['types'],
                         r['rewrapped']['baseline'], r['rewrapped']['cls'],
                         r['rewrapped']['coverage'],
                         r['rewrapped']['null']['coverage_mean'],
                         r['rewrapped']['never_interior']])
    write_csv('real_corpora.csv',
              ['corpus', 'variant', 'types', 'p_line_final', 'cls', 'coverage',
               'null_coverage', 'never_interior'], rows)
    print('merged %d corpora' % len(out))


# ---------------------------------------------------------------------------
# e07: the length channel, manuscript against the real corpora
# ---------------------------------------------------------------------------

def exp_realform():
    print('e07 realform')
    out = {}
    m = X.manuscript('ZL')
    L = m['lines']
    st = X.class_stat(L)
    ne = X.never_expected(L)
    out['manuscript'] = dict(class_stat=st, length_model=X.length_model(L),
                             never_expected=ne,
                             never_ratio=st['never_interior'] / ne,
                             length_position=X.length_position(L))
    m2 = X.manuscript('IT')
    L2 = m2['lines']
    s2 = X.class_stat(L2)
    ne2 = X.never_expected(L2)
    out['manuscript_IT2a'] = dict(class_stat=s2, length_model=X.length_model(L2),
                                  never_expected=ne2,
                                  never_ratio=s2['never_interior'] / ne2,
                                  length_position=X.length_position(L2))
    for tag in X.all_real():
        lines = X.load_real(tag)
        s = X.class_stat(lines)
        e = X.never_expected(lines)
        out[tag] = dict(class_stat=s, length_model=X.length_model(lines),
                        never_expected=e, never_ratio=s['never_interior'] / e,
                        length_position=X.length_position(lines))
        print('  %-18s obs %5d glob %6.1f len %6.1f  never %.3f vs %.3f (%.2fx)'
              % (tag, out[tag]['length_model']['obs'],
                 out[tag]['length_model']['expected'],
                 out[tag]['length_model']['length_expected'],
                 s['never_interior'] / s['types'], e / s['types'],
                 out[tag]['never_ratio']))
    save('e07_realform.json', out)
    rows = []
    for tag in ['manuscript', 'manuscript_IT2a'] + X.all_real():
        r = out[tag]
        lm = r['length_model']
        cs = r['class_stat']
        rows.append([tag, cs['types'], cs['tokens'], round(lm['hapax_share'], 4),
                     cs['baseline'], cs['cls'], round(lm['expected'], 1),
                     round(lm['length_expected'], 1),
                     round(cs['coverage'], 4), round(cs['never_interior'] / cs['types'], 4),
                     round(r['never_expected'] / cs['types'], 4),
                     round(r['never_ratio'], 3),
                     r['length_position']['p_lf_short'],
                     r['length_position']['p_lf_long'],
                     round(r['length_position']['ratio'], 3)])
    write_csv('real_form.csv',
              ['corpus', 'types', 'tokens', 'hapax_share', 'p_line_final', 'cls',
               'expected', 'length_expected', 'coverage', 'never_share',
               'never_expected_share', 'never_ratio', 'p_lf_short', 'p_lf_long',
               'short_over_long'], rows)
    return out


if __name__ == '__main__':
    main()
