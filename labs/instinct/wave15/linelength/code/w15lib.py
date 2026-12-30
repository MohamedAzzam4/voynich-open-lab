#!/usr/bin/env python3
"""Wave 15 lane B: the serial correlation of line lengths.

Wave 11 measured corr(length[i], length[i+1]) = 0.344 within a page against a
within-page shuffle null of 0.221, z 7.8, and no generator in the branch
produces it.  This library characterises that number properly before anything
is explained: it decomposes it into a between-page part and a within-page part,
it measures the lag profile, it separates the paragraph from the line, and it
builds the candidate procedures as generators over the real token stream.

Nothing here is a decipherment.  No number here says what a word means.
"""
import json
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ROOT = os.path.abspath(os.path.join(LAB, '..', '..'))
W10 = os.path.join(LAB, 'wave10', 'linebreak', 'code')
if W10 not in sys.path:
    sys.path.insert(0, W10)
import w10lib as L                                   # noqa: E402

DATA = os.path.join(HERE, '..', 'data')
TAB = os.path.join(HERE, '..', 'tables')


def save(name, obj):
    p = os.path.join(DATA, name + '.json')
    os.makedirs(DATA, exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=1, default=float)
    return p


# ---------------------------------------------------------------------------
# 1. the corpus, with language filter and paragraph bookkeeping
# ---------------------------------------------------------------------------

def corpus_lang(which='ZL', lang='B'):
    """Wave 10's parse, filtered to one Currier language, with paragraph ids.

    ZL carries the language labels; IT2a is filtered on ZL's labels for the same
    page, which is how every lane in the branch scopes IT2a.
    """
    zpages, zorder = L.parse_marks(L.ZL)
    meta = {k: dict(lang=p['lang'], section=p['illus'], quire=p['quire'],
                    hand=p['hand']) for k, p in zpages.items()}
    if which == 'ZL':
        pages, order = zpages, zorder
    else:
        pages, order = L.parse_marks(L.IT)
    lines, marks, page_of, sec_of, quire_of = [], [], [], [], []
    endp_of, startp_of = [], []
    for k in order:
        p = pages[k]
        m = meta.get(k, {})
        if lang is not None and m.get('lang') != lang:
            continue
        for Ln in p['lines']:
            if Ln['typ'] != 'P' or not Ln['words']:
                continue
            lines.append(list(Ln['words']))
            marks.append(list(Ln['marks']))
            page_of.append(k)
            sec_of.append(m.get('section'))
            quire_of.append(m.get('quire'))
            endp_of.append(Ln['endp'])
            startp_of.append(Ln['startp'])
    n = len(lines)
    para_of, pos_of = [], []
    cur, cnt = -1, 0
    for i in range(n):
        if startp_of[i] or i == 0 or page_of[i] != page_of[i - 1]:
            cur += 1
            cnt = 0
        para_of.append(cur)
        pos_of.append(cnt)
        cnt += 1
    para_len = Counter(para_of)
    return dict(lines=lines, marks=marks, page_of=page_of, sec_of=sec_of,
                quire_of=quire_of, endp_of=endp_of, startp_of=startp_of,
                para_of=para_of, pos_of=pos_of,
                para_len={p: para_len[p] for p in para_len},
                pages=[p for p in dict.fromkeys(page_of)])


def measure(c, kind='words'):
    if kind == 'words':
        return [len(Ln) for Ln in c['lines']]
    if kind == 'chars':
        return [sum(len(w) for w in Ln) for Ln in c['lines']]
    if kind == 'glyphs':
        return [sum(L.glen(w) for w in Ln) for Ln in c['lines']]
    raise ValueError(kind)


# ---------------------------------------------------------------------------
# 2. serial statistics
# ---------------------------------------------------------------------------

def page_centred(vals, page_of):
    agg = defaultdict(list)
    for i, p in enumerate(page_of):
        agg[p].append(vals[i])
    mu = {p: statistics.mean(v) for p, v in agg.items()}
    return [vals[i] - mu[page_of[i]] for i in range(len(vals))]


def group_centred(vals, gid):
    agg = defaultdict(list)
    for i, g in enumerate(gid):
        agg[g].append(vals[i])
    mu = {g: statistics.mean(v) for g, v in agg.items()}
    return [vals[i] - mu[gid[i]] for i in range(len(vals))]


def acf(x, lag, gid=None):
    """Correlation of x[i] with x[i+lag], optionally restricted to pairs in the
    same group.  Returns (r, n)."""
    a, b = [], []
    for i in range(len(x) - lag):
        if gid is not None and gid[i] != gid[i + lag]:
            continue
        a.append(x[i])
        b.append(x[i + lag])
    if len(a) < 8:
        return None, len(a)
    return statistics.correlation(a, b), len(a)


def acf_null(x, lag, gid, reps=400, seed=1, shuffle_gid=None):
    """Shuffle x within its group and recompute the same statistic.  This is the
    null for a centred acf: centring forces a small negative value, so the null
    is not zero and must be simulated."""
    rng = random.Random(seed)
    sg = shuffle_gid if shuffle_gid is not None else gid
    groups = defaultdict(list)
    for i, g in enumerate(sg):
        groups[g].append(i)
    out = []
    for _ in range(reps):
        sh = list(x)
        for g, idx in groups.items():
            vals = [x[i] for i in idx]
            rng.shuffle(vals)
            for i, v in zip(idx, vals):
                sh[i] = v
        out.append(acf(sh, lag, gid)[0])
    return dict(mean=statistics.mean(out), sd=statistics.pstdev(out), reps=reps)


def rho_diff(x, lag, gid):
    """Successive-difference estimator of the autocorrelation, unbiased at zero
    for a stationary process:  rho = 1 - E[(x[i+lag]-x[i])^2] / (2 var_w).

    var_w is the within-group variance.  Unlike a centred correlation it carries
    no centring bias, so it is the estimator to quote for the within-group
    autocorrelation itself."""
    agg = defaultdict(list)
    for i, g in enumerate(gid):
        agg[g].append(i)
    num = den = 0
    for g, v in agg.items():
        if len(v) < 2:
            continue
        m = statistics.mean([x[i] for i in v])
        num += sum((x[i] - m) ** 2 for i in v)
        den += len(v) - 1
    var_w = num / den
    tot, k = 0.0, 0
    for i in range(len(x) - lag):
        if gid[i] != gid[i + lag]:
            continue
        tot += (x[i + lag] - x[i]) ** 2
        k += 1
    return dict(rho=1 - (tot / k) / (2 * var_w), n=k, var_within=var_w)


def var_decomp(vals, page_of, para_of):
    n = len(vals)
    grand = statistics.mean(vals)
    pg = defaultdict(list)
    pa = defaultdict(list)
    for i in range(n):
        pg[page_of[i]].append(i)
        pa[para_of[i]].append(i)
    pm = {p: statistics.mean([vals[i] for i in v]) for p, v in pg.items()}
    am = {p: statistics.mean([vals[i] for i in v]) for p, v in pa.items()}
    ss_tot = sum((v - grand) ** 2 for v in vals)
    ss_page = sum(len(v) * (pm[p] - grand) ** 2 for p, v in pg.items())
    ss_para = sum(len(v) * (am[p] - pm[page_of[v[0]]]) ** 2 for p, v in pa.items())
    ss_within = ss_tot - ss_page - ss_para
    # is the paragraph-mean spread bigger than sampling noise?
    obs_var = statistics.pvariance([am[p] for p in pa])
    exp_var = statistics.mean([statistics.pvariance([vals[i] for i in v]) / len(v)
                               for p, v in pa.items()])
    obs_var_p = statistics.pvariance([pm[p] for p in pg])
    exp_var_p = statistics.mean([statistics.pvariance([vals[i] for i in v]) / len(v)
                                 for p, v in pg.items()])
    return dict(n=n, grand=grand, var_total=ss_tot / n,
                var_page=ss_page / n, var_para=ss_para / n,
                var_within=ss_within / n,
                frac_page=ss_page / ss_tot, frac_para=ss_para / ss_tot,
                frac_within=ss_within / ss_tot,
                para_mean_var=obs_var, para_mean_var_noise=exp_var,
                page_mean_var=obs_var_p, page_mean_var_noise=exp_var_p)


def profile(vals, pos_of, cap=7):
    agg = defaultdict(list)
    for i, p in enumerate(pos_of):
        agg[min(p, cap)].append(vals[i])
    return {k: dict(n=len(v), mean=statistics.mean(v), sd=statistics.pstdev(v))
            for k, v in sorted(agg.items())}


def page_order(page_of):
    return list(dict.fromkeys(page_of))


def cross_page(x, page_of, reps=2000):
    """Last line of a page against the first line of the next, both taken from a
    page-centred series.  Null: pair the same last lines with the first lines of
    random other pages."""
    order = page_order(page_of)
    idx = defaultdict(list)
    for i, p in enumerate(page_of):
        idx[p].append(i)
    a = [idx[p][-1] for p in order[:-1]]
    b = [idx[p][0] for p in order[1:]]
    xs = [x[i] for i in a]
    ys = [x[j] for j in b]
    r = statistics.correlation(xs, ys)
    rng = random.Random(17)
    null = []
    for _ in range(reps):
        bb = [idx[rng.choice([q for q in order if q != p])][0]
              for p in order[:-1]]
        null.append(statistics.correlation(xs, [x[j] for j in bb]))
    if not null:
        return dict(r=r, n=len(a))
    return dict(r=r, n=len(a), null_mean=statistics.mean(null),
                null_sd=statistics.pstdev(null),
                z=(r - statistics.mean(null)) / statistics.pstdev(null))


def page_mean_serial(vals, page_of, reps=2000, seed=19):
    order = page_order(page_of)
    idx = defaultdict(list)
    for i, p in enumerate(page_of):
        idx[p].append(i)
    m = [statistics.mean([vals[i] for i in idx[p]]) for p in order]
    r = statistics.correlation(m[:-1], m[1:])
    rng = random.Random(seed)
    null = []
    for _ in range(reps):
        sh = list(m)
        rng.shuffle(sh)
        null.append(statistics.correlation(sh[:-1], sh[1:]))
    return dict(r=r, n=len(m) - 1, null_mean=statistics.mean(null),
                null_sd=statistics.pstdev(null),
                z=(r - statistics.mean(null)) / statistics.pstdev(null),
                means=m, pages=order)


# ---------------------------------------------------------------------------
# 3. the model ladder: page, paragraph, position-in-paragraph, line memory
# ---------------------------------------------------------------------------

def ladder_fit(c, kind='words', reps=300, seed=23):
    """Simulate four models of the length sequence and score each on the same
    statistics as the corpus.  The models differ only in what they put in.

    M0  page mean + iid noise
    M1  M0 + a paragraph mean drawn from the observed paragraph-mean spread
    M2  M1 + the observed position-in-paragraph profile
    M3  M2 + AR(1) within paragraph, phi fitted to the observed page-centred acf1
    """
    vals = measure(c, kind)
    page_of, para_of, pos_of = c['page_of'], c['para_of'], c['pos_of']
    vd = var_decomp(vals, page_of, para_of)
    prof = {k: v['mean'] for k, v in profile(vals, pos_of).items()}
    grand = statistics.mean(vals)
    pm = {}
    agg = defaultdict(list)
    for i, p in enumerate(page_of):
        agg[p].append(vals[i])
    pm = {p: statistics.mean(v) for p, v in agg.items()}
    # paragraph mean deviations, and residual sd after page + paragraph + profile
    am = {}
    agg2 = defaultdict(list)
    for i, p in enumerate(para_of):
        agg2[p].append(vals[i] - prof[min(pos_of[i], 7)])
    am = {p: statistics.mean(v) for p, v in agg2.items()}
    resid = [vals[i] - prof[min(pos_of[i], 7)] - am[para_of[i]] for i in range(len(vals))]
    sd_res = statistics.pstdev(resid)
    # paragraph mean deviation sd, after removing the page mean
    dev = [am[para_of[i]] - pm[page_of[i]] for i in range(len(vals))]
    sd_para = statistics.pstdev(dev)
    sd_page = statistics.pstdev([pm[p] for p in pm])

    def gen(level, phi, rng):
        out = []
        prev = {}
        for i in range(len(vals)):
            p, q = page_of[i], para_of[i]
            v = pm[p] if level >= 0 else grand
            if level >= 1:
                v += rng.gauss(0, sd_para)
            if level >= 2:
                v += prof[min(pos_of[i], 7)] - statistics.mean(prof.values())
            e = rng.gauss(0, sd_res * math.sqrt(1 - phi ** 2))
            if level >= 3:
                e += phi * prev.get(q, 0.0)
                prev[q] = e
            out.append(v + e)
        return out

    def stats(x):
        xc = page_centred(x, page_of)
        d = {}
        for lag in (1, 2, 3):
            d['acf%d' % lag] = acf(xc, lag, None)[0]
            d['rho%d' % lag] = rho_diff(x, lag, page_of)['rho']
        d['pooled1'] = acf(x, 1, page_of)[0]
        d['xp'] = cross_page(xc, page_of, reps=0)['r']
        d['para_acf1'] = acf(group_centred(x, para_of), 1, para_of)[0]
        d['sd'] = statistics.pstdev(x)
        return d

    obs = stats(vals)
    # fit phi for M3 by matching the page-centred acf1
    target = obs['acf1']
    rng = random.Random(seed)
    best, bestd = 0.0, 1e9
    for phi in [x / 100 for x in range(0, 61, 5)]:
        acc = []
        for _ in range(30):
            acc.append(stats(gen(3, phi, rng))['acf1'])
        d = abs(statistics.mean(acc) - target)
        if d < bestd:
            best, bestd = phi, d
    out = dict(observed=obs, phi_fit=best,
               var=vd, sd_res=sd_res, sd_para=sd_para, sd_page=sd_page,
               profile=prof, models={})
    for level, name in ((0, 'M0_page'), (1, 'M1_para'), (2, 'M2_profile'),
                        (3, 'M3_ar1')):
        acc = defaultdict(list)
        for _ in range(reps):
            s = stats(gen(level, best if level == 3 else 0.0, rng))
            for k, v in s.items():
                acc[k].append(v)
        out['models'][name] = {k: dict(mean=statistics.mean(v), sd=statistics.pstdev(v))
                               for k, v in acc.items()}
    return out


# ---------------------------------------------------------------------------
# 4. the mechanisms, as generators over the real token stream
# ---------------------------------------------------------------------------

def paragraphs(c):
    """Each paragraph as one token list, with its page and id."""
    out = []
    for i, Ln in enumerate(c['lines']):
        q = c['para_of'][i]
        if not out or out[-1]['para'] != q:
            out.append(dict(para=q, page=c['page_of'][i], toks=[]))
        out[-1]['toks'].extend(Ln)
    return out


def _cut(tokens, caps, mpref=0):
    """Break a token list into lines of the given word capacities, moving each
    cut back to the nearest -m word within mpref positions (the writer's form
    preference), never below one word."""
    lines, i, t = [], 0, 0
    while i < len(tokens):
        k = int(round(caps[t])) if t < len(caps) else int(round(caps[-1]))
        k = max(1, k)
        j = min(len(tokens), i + k)
        if j < len(tokens) and mpref:
            for back in range(1, mpref + 1):
                if j - back > i and tokens[j - back].endswith('m'):
                    j = j - back
                    break
        lines.append(tokens[i:j])
        i = j
        t += 1
    return lines


def gen_iid(c, rng):
    """Exchangeable breaks: keep every page's own line lengths in place and
    permute which words get them (shuffled inside each paragraph, so the
    paragraph structure is untouched).  The length sequence is identical to the
    corpus by construction, so this is the control for the word-level statistics,
    not for the acf."""
    out, meta = [], []
    pos = collections.defaultdict(int) if False else defaultdict(int)
    for par in paragraphs(c):
        q = par['para']
        lens = [len(c['lines'][i]) for i in range(len(c['lines'])) if c['para_of'][i] == q]
        toks = list(par['toks'])
        rng.shuffle(toks)
        i = 0
        for k in lens:
            out.append(toks[i:i + k])
            meta.append((par['page'], q))
            i += k
        if i < len(toks):
            out.append(toks[i:])
            meta.append((par['page'], q))
    return out, meta


def gen_fill(c, rng, noise=0.0, kind='chars', scale=1.0):
    """Fill to a capacity set once per page and not re-estimated."""
    out, meta = [], []
    caps = {}
    agg = defaultdict(list)
    for i, p in enumerate(c['page_of']):
        agg[p].append(measure(c, kind)[i])
    for p, v in agg.items():
        caps[p] = statistics.mean(v)
    for par in paragraphs(c):
        p = par['page']
        cap = caps[p] * scale * (1 + (rng.gauss(0, noise) if noise else 0))
        lines, cur, cl = [], [], 0
        for w in par['toks']:
            wl = len(w) if kind == 'chars' else L.glen(w)
            if cur and cl + 1 + wl > cap:
                lines.append(cur)
                cur, cl = [w], wl
            else:
                cur.append(w)
                cl += wl + (1 if cur[:-1] else 0)
        if cur:
            lines.append(cur)
        for Ln in lines:
            out.append(Ln)
            meta.append((p, par['para']))
    return out, meta


def gen_budget(c, rng, phi=0.0, sigma=1.0, mode='prev', delta=0.0, scale=1.0):
    """A capacity the writer re-estimates after every line.

    mode 'prev'    capacity_t = the length of the line just written + noise
    mode 'ar'      capacity_t = page target + AR(1) deviation, parameter phi
    mode 'squeeze' capacity_t = page target * (1 - delta * position/n) + noise
    """
    out, meta = [], []
    w = measure(c, 'words')
    agg = defaultdict(list)
    for i, p in enumerate(c['page_of']):
        agg[p].append(w[i])
    target = {p: statistics.mean(v) * scale for p, v in agg.items()}
    for par in paragraphs(c):
        p = par['page']
        toks = list(par['toks'])
        caps, last, dev, t = [], None, 0.0, 0
        npar = max(1, len(toks) // max(1.0, target[p]))
        while toks:
            if mode == 'prev':
                cap = target[p] if last is None else last
            elif mode == 'ar':
                dev = phi * dev + rng.gauss(0, sigma)
                cap = target[p] + dev
            else:
                cap = target[p] * (1.0 - delta * (t / npar))
            if sigma and mode != 'ar':
                cap += rng.gauss(0, sigma)
            cap = min(max(cap, 3.0), 18.0)
            caps.append(cap)
            k = max(1, int(round(cap)))
            Ln = toks[:k]
            toks = toks[k:]
            last = len(Ln)
            t += 1
        for Ln in _cut(par['toks'], caps, mpref=0):
            out.append(Ln)
            meta.append((p, par['para']))
    return out, meta


def gen_source(c, rng, source_lengths, scale=1.0):
    """Break at line lengths taken from a real text with its own breaks."""
    out, meta = [], []
    si = 0
    for par in paragraphs(c):
        toks = list(par['toks'])
        i = 0
        while i < len(toks):
            k = max(1, int(round(source_lengths[si % len(source_lengths)] * scale)))
            si += 1
            out.append(toks[i:i + k])
            meta.append((par['page'], par['para']))
            i += k
    return out, meta


def gen_para_target(c, rng, sigma=0.0, scale=1.0, mpref=0):
    """A capacity planned once per paragraph, held for its lines."""
    out, meta = [], []
    w = measure(c, 'words')
    agg = defaultdict(list)
    for i, q in enumerate(c['para_of']):
        agg[q].append(w[i])
    for par in paragraphs(c):
        cap = statistics.mean(agg[par['para']]) * scale
        toks = par['toks']
        lines, i = [], 0
        while i < len(toks):
            k = max(1, int(round(cap + (rng.gauss(0, sigma) if sigma else 0))))
            j = min(len(toks), i + k)
            if mpref and j < len(toks):
                for back in range(1, mpref + 1):
                    if j - back > i and toks[j - back].endswith('m'):
                        j = j - back
                        break
            lines.append(toks[i:j])
            i = j
        for Ln in lines:
            out.append(Ln)
            meta.append((par['page'], par['para']))
    return out, meta


def score_gen(lines, meta, c_ref):
    """The branch's standard scoreboard plus the serial statistics."""
    page_of = [m[0] for m in meta]
    para_of = [m[1] for m in meta]
    pos_of, cnt = [], Counter()
    for q in para_of:
        pos_of.append(cnt[q])
        cnt[q] += 1
    s = L.score([Ln for Ln in lines if Ln])
    vals = [len(Ln) for Ln in lines if Ln]
    keep = [i for i, Ln in enumerate(lines) if Ln]
    page_of = [page_of[i] for i in keep]
    para_of = [para_of[i] for i in keep]
    pos_of = [pos_of[i] for i in keep]
    xc = page_centred(vals, page_of)
    s['acf1'] = acf(xc, 1, None)[0]
    s['acf2'] = acf(xc, 2, None)[0]
    s['acf3'] = acf(xc, 3, None)[0]
    s['rho1'] = rho_diff(vals, 1, page_of)['rho']
    s['rho2'] = rho_diff(vals, 2, page_of)['rho']
    s['rho3'] = rho_diff(vals, 3, page_of)['rho']
    s['pooled1'] = acf(vals, 1, page_of)[0]
    s['xp'] = cross_page(xc, page_of)['r']
    s['tok_mean'] = statistics.mean(vals)
    s['tok_sd'] = statistics.pstdev(vals)
    s['char_mean'] = statistics.mean([sum(len(w) for w in Ln) for Ln in lines if Ln])
    s['char_sd'] = statistics.pstdev([sum(len(w) for w in Ln) for Ln in lines if Ln])
    s['char_cv'] = s['char_sd'] / s['char_mean']
    s['para_final_mean'] = statistics.mean(
        [vals[i] for i in range(len(vals)) if cnt[para_of[i]] == pos_of[i] + 1] or [0])
    s['n_lines'] = len(vals)
    return s
