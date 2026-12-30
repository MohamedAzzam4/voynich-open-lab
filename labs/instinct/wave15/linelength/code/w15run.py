#!/usr/bin/env python3
"""Wave 15 lane B: the serial correlation of line lengths, experiment by
experiment.  Each experiment writes one JSON to ../data and prints its headline.
"""
import collections
import csv
import os
import random
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w15lib as W                                     # noqa: E402

DATA = os.path.join(HERE, '..', 'data')
TAB = os.path.join(HERE, '..', 'tables')
os.makedirs(DATA, exist_ok=True)
os.makedirs(TAB, exist_ok=True)


def csv_write(name, rows, head):
    with open(os.path.join(TAB, name), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(head)
        for r in rows:
            w.writerow(r)


# ---------------------------------------------------------------------------
def e01_descriptives():
    out = {}
    for tag, which in (('ZL', 'ZL'), ('IT2a', 'IT')):
        c = W.corpus_lang(which, 'B')
        for kind in ('words', 'chars'):
            v = W.measure(c, kind)
            page_of, para_of = c['page_of'], c['para_of']
            xc = W.page_centred(v, page_of)
            pooled = W.acf(v, 1, page_of)[0]
            pnull = W.acf_null(v, 1, page_of, reps=400)
            cen = W.acf(xc, 1, None)[0]
            cnull = W.acf_null(xc, 1, None, reps=400, shuffle_gid=page_of)
            vd = W.var_decomp(v, page_of, para_of)
            out['%s_%s' % (tag, kind)] = dict(
                pages=len(c['pages']), lines=len(v), tokens=sum(
                    len(Ln) for Ln in c['lines']),
                paragraphs=len(c['para_len']),
                mean=statistics.mean(v), sd=statistics.pstdev(v),
                pooled_r1=pooled, pooled_null=pnull['mean'],
                pooled_null_sd=pnull['sd'],
                pooled_z=(pooled - pnull['mean']) / pnull['sd'],
                centred_r1=cen, centred_null=cnull['mean'],
                centred_null_sd=cnull['sd'],
                centred_z=(cen - cnull['mean']) / cnull['sd'],
                rho1=W.rho_diff(v, 1, page_of)['rho'],
                var=vd)
            print('e01 %s %-5s pooled %.3f (null %.3f, z %.1f)  within-page %.3f '
                  '(null %.3f, z %.1f)  page var %.1f%% para %.1f%%'
                  % (tag, kind, pooled, pnull['mean'],
                     (pooled - pnull['mean']) / pnull['sd'], cen, cnull['mean'],
                     (cen - cnull['mean']) / cnull['sd'],
                     100 * vd['frac_page'], 100 * vd['frac_para']))
    W.save('e01_descriptives', out)


# ---------------------------------------------------------------------------
def e02_lagprofile():
    out = {}
    rows = []
    for tag, which in (('ZL', 'ZL'), ('IT2a', 'IT')):
        c = W.corpus_lang(which, 'B')
        page_of = c['page_of']
        sec = {p: c['sec_of'][i] for i, p in enumerate(page_of)}
        for kind in ('words', 'chars'):
            v = W.measure(c, kind)
            xc = W.page_centred(v, page_of)
            prof = []
            for lag in range(1, 7):
                r = W.acf(xc, lag, None)[0]
                nl = W.acf_null(xc, lag, None, reps=300, shuffle_gid=page_of)
                prof.append(dict(lag=lag, r=r, null=nl['mean'], sd=nl['sd'],
                                 z=(r - nl['mean']) / nl['sd'],
                                 rho=W.rho_diff(v, lag, page_of)['rho']))
            out['%s_%s_pooled' % (tag, kind)] = prof
            rows.append([tag, kind, 'pooled', ''] +
                        ['%.3f' % p['r'] for p in prof])
            for s in sorted(set(sec.values())):
                keep = [i for i in range(len(v)) if sec[page_of[i]] == s]
                x = [xc[i] for i in keep]
                po = [page_of[i] for i in keep]
                pr = []
                for lag in range(1, 7):
                    r = W.acf(x, lag, po)[0]
                    nl = W.acf_null(x, lag, po, reps=200)
                    pr.append(dict(lag=lag, r=r, null=nl['mean'], sd=nl['sd'],
                                   z=(r - nl['mean']) / nl['sd']))
                out['%s_%s_sec%s' % (tag, kind, s)] = pr
                rows.append([tag, kind, 'sec ' + s, len(keep)] +
                            ['%.3f' % p['r'] for p in pr])
    W.save('e02_lagprofile', out)
    csv_write('lag_profile.csv', rows,
              ['transcription', 'measure', 'scope', 'n_lines',
               'lag1', 'lag2', 'lag3', 'lag4', 'lag5', 'lag6'])
    for tag in ('ZL', 'IT2a'):
        for s in ('pooled', 'sec B', 'sec S', 'sec H'):
            for r in rows:
                if r[0] == tag and r[1] == 'words' and r[2] == s:
                    print('e02 %s %-7s %s' % (tag, s, ' '.join(r[4:])))


# ---------------------------------------------------------------------------
def e03_paragraph():
    out = {}
    c = W.corpus_lang('ZL', 'B')
    page_of, para_of, pos_of = c['page_of'], c['para_of'], c['pos_of']
    w = W.measure(c, 'words')
    sec = {p: c['sec_of'][i] for i, p in enumerate(page_of)}
    idx = collections.defaultdict(list)
    for i, p in enumerate(page_of):
        idx[p].append(i)
    n = len(w)
    last = [1 if pos_of[i] == c['para_len'][para_of[i]] - 1 else 0 for i in range(n)]
    out['profile_pos'] = W.profile(w, pos_of, cap=7)
    out['para_final'] = dict(
        mean=statistics.mean([w[i] for i in range(n) if last[i]]),
        n=sum(last),
        other=statistics.mean([w[i] for i in range(n) if not last[i]]),
        n_other=n - sum(last))
    out['para_len_dist'] = dict(collections.Counter(c['para_len'].values()))
    out['sections'] = {}
    for s in sorted(set(sec.values())):
        keep = [i for i in range(n) if sec[page_of[i]] == s]
        pgs = sorted(set(para_of[i] for i in keep))
        pl = [c['para_len'][q] for q in pgs]
        # page-position decile, non-final lines only
        bins = collections.defaultdict(list)
        for p in set(page_of[i] for i in keep):
            v = idx[p]
            N = len(v)
            for k, i in enumerate(v):
                if last[i]:
                    continue
                bins[min(9, int(10 * k / N))].append(w[i])
        dec = [round(statistics.mean(bins[b]), 2) if bins[b] else None
               for b in range(10)]
        # within-paragraph slope
        slopes = []
        for q in pgs:
            ii = [i for i in range(n) if para_of[i] == q]
            if len(ii) < 4:
                continue
            xs = list(range(len(ii)))
            ys = [w[i] for i in ii]
            mx, my = statistics.mean(xs), statistics.mean(ys)
            den = sum((a - mx) ** 2 for a in xs)
            slopes.append(sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / den)
        fin = [w[i] for i in keep if last[i]]
        non = [w[i] for i in keep if not last[i]]
        out['sections'][s] = dict(
            pages=len(set(page_of[i] for i in keep)), lines=len(keep),
            mean=statistics.mean([w[i] for i in keep]),
            para_meanlen=statistics.mean(pl), paragraphs=len(pgs),
            decile=dec, slope_within_para=statistics.mean(slopes) if slopes else None,
            final_mean=statistics.mean(fin) if fin else None, n_final=len(fin),
            nonfinal_mean=statistics.mean(non) if non else None)
        print('e03 sec %s paras/page %.1f meanlen %.2f  decile %s  slope %.2f  final %.2f vs %.2f'
              % (s, len(pgs) / max(1, out['sections'][s]['pages']),
                 out['sections'][s]['para_meanlen'], dec,
                 out['sections'][s]['slope_within_para'] or 0,
                 out['sections'][s]['final_mean'] or 0,
                 out['sections'][s]['nonfinal_mean'] or 0))
    # paragraph-centred residual acf, pooled and by section
    res = W.group_centred(w, para_of)
    out['para_centred_acf'] = {}
    for s in ('ALL',) + tuple(sorted(set(sec.values()))):
        keep = [i for i in range(n) if s == 'ALL' or sec[page_of[i]] == s]
        x = [res[i] for i in keep]
        po = [para_of[i] for i in keep]
        nl = W.acf_null(x, 1, po, reps=300)
        r = W.acf(x, 1, po)[0]
        out['para_centred_acf'][s] = dict(r=r, null=nl['mean'], sd=nl['sd'],
                                          z=(r - nl['mean']) / nl['sd'],
                                          n=len(keep))
        print('e03 para-centred acf1 %-4s %+.3f (null %+.3f, z %+.1f)' %
              (s, r, nl['mean'], (r - nl['mean']) / nl['sd']))
    W.save('e03_paragraph', out)


# ---------------------------------------------------------------------------
def e04_crosspage():
    out = {}
    for tag, which in (('ZL', 'ZL'), ('IT2a', 'IT')):
        c = W.corpus_lang(which, 'B')
        page_of = c['page_of']
        sec = {p: c['sec_of'][i] for i, p in enumerate(page_of)}
        for kind in ('words', 'chars'):
            v = W.measure(c, kind)
            xc = W.page_centred(v, page_of)
            out['%s_%s' % (tag, kind)] = dict(
                all=W.cross_page(xc, page_of),
                page_mean=W.page_mean_serial(v, page_of))
            print('e04 %s %-5s cross-page r %+.3f (null %+.3f, z %+.1f)  '
                  'page-mean lag1 %+.3f (z %+.1f)'
                  % (tag, kind, out['%s_%s' % (tag, kind)]['all']['r'],
                     out['%s_%s' % (tag, kind)]['all']['null_mean'],
                     out['%s_%s' % (tag, kind)]['all']['z'],
                     out['%s_%s' % (tag, kind)]['page_mean']['r'],
                     out['%s_%s' % (tag, kind)]['page_mean']['z']))
    W.save('e04_crosspage', out)


# ---------------------------------------------------------------------------
def e05_ladder():
    c = W.corpus_lang('ZL', 'B')
    out = W.ladder_fit(c, 'words', reps=200)
    W.save('e05_ladder', out)
    print('e05 phi_fit %.2f' % out['phi_fit'])
    print('e05 observed', {k: round(v, 3) for k, v in out['observed'].items()})
    for m, v in out['models'].items():
        print('e05 %-11s' % m, {k: round(x['mean'], 3) for k, x in v.items()})


# ---------------------------------------------------------------------------
def e06_mechanisms():
    c = W.corpus_lang('ZL', 'B')
    page_of = c['page_of']
    w = W.measure(c, 'words')
    xc = W.page_centred(w, page_of)
    sec = {p: c['sec_of'][i] for i, p in enumerate(page_of)}
    target_chars = statistics.mean(W.measure(c, 'chars'))
    real = dict(acf1=W.acf(xc, 1, None)[0], acf2=W.acf(xc, 2, None)[0],
                acf3=W.acf(xc, 3, None)[0],
                xp=W.cross_page(xc, page_of, reps=200)['r'],
                chars=target_chars,
                char_cv=statistics.pstdev(W.measure(c, 'chars')) / target_chars,
                tok_sd=statistics.pstdev(w),
                lf_m=sum(1 for Ln in c['lines'] if Ln[-1].endswith('m')) / len(c['lines']))
    print('e06 REAL      acf %.3f %.3f %.3f xp %+.3f chars %.1f cv %.3f sd %.2f lf_m %.3f'
          % (real['acf1'], real['acf2'], real['acf3'], real['xp'],
             real['chars'], real['char_cv'], real['tok_sd'], real['lf_m']))
    # source lengths from real corpora
    src = {}
    for tag in ('latin_conf', 'english_pp', 'german_effi', 'italian'):
        lines = W.L.load_real(tag)
        src[tag] = [len(x) for x in lines]
    out = dict(real=real, generators={})

    def fit_scale(make, lo=0.4, hi=2.5, iters=14):
        """one scale parameter, tuned so the mean characters per line matches"""
        best = (1e9, 1.0)
        for _ in range(iters):
            mid = (lo + hi) / 2
            rng = random.Random(5)
            lines, meta = make(mid, rng)
            m = statistics.mean([sum(len(x) for x in Ln) for Ln in lines if Ln])
            d = m - target_chars
            if abs(d) < best[0]:
                best = (abs(d), mid)
            if d < 0:
                lo = mid
            else:
                hi = mid
        return best[1]

    defs = {}
    defs['exchangeable'] = lambda s, rng: W.gen_iid(c, rng)
    defs['fill_page'] = lambda s, rng: W.gen_fill(c, rng, noise=0.0, scale=s)
    defs['reestimate_prev'] = lambda s, rng: W.gen_budget(c, rng, sigma=1.0, mode='prev', scale=s)
    defs['ar_budget'] = lambda s, rng: W.gen_budget(c, rng, phi=0.5, sigma=1.0, mode='ar', scale=s)
    defs['squeeze_page'] = lambda s, rng: W.gen_budget(c, rng, sigma=0.8, mode='squeeze', delta=0.35, scale=s)
    defs['para_target'] = lambda s, rng: W.gen_para_target(c, rng, sigma=0.8, scale=s)
    defs['para_target_form'] = lambda s, rng: W.gen_para_target(c, rng, sigma=0.8, scale=s, mpref=3)
    for tag in ('latin_conf', 'english_pp'):
        defs['source_' + tag] = (lambda t: (lambda s, rng: W.gen_source(c, rng, src[t], scale=s)))(tag)
    for name, make in defs.items():
        if name == 'exchangeable':
            scale = None
        else:
            scale = fit_scale(make)
        acc = collections.defaultdict(list)
        for rep in range(2):
            rng = random.Random(100 + rep)
            lines, meta = make(scale if scale else 1.0, rng)
            sc = W.score_gen(lines, meta, c)
            for k in ('acf1', 'acf2', 'acf3', 'rho1', 'rho3', 'xp', 'char_mean',
                      'char_cv', 'tok_sd', 'lf_m', 'end_am', 'coverage', 'cls',
                      'n_lines', 'tok_mean', 'para_final_mean'):
                acc[k].append(sc[k])
        row = {k: statistics.mean(v) for k, v in acc.items()}
        row['scale'] = scale
        out['generators'][name] = row
        print('e06 %-16s acf %.3f %.3f %.3f xp %+.3f chars %.1f cv %.3f sd %.2f lf_m %.3f cls %d cov %.3f lines %d'
              % (name, row['acf1'], row['acf2'], row['acf3'], row['xp'],
                 row['char_mean'], row['char_cv'], row['tok_sd'], row['lf_m'],
                 row['cls'], row['coverage'], row['n_lines']))
    W.save('e06_mechanisms', out)
    rows = [['REAL', '', '%.3f' % real['acf1'], '%.3f' % real['acf2'],
             '%.3f' % real['acf3'], '%.3f' % real['xp'], '%.1f' % real['chars'],
             '%.3f' % real['char_cv'], '%.2f' % real['tok_sd'],
             '%.3f' % real['lf_m'], '', '']]
    for name, r in out['generators'].items():
        rows.append([name, '' if r['scale'] is None else '%.2f' % r['scale'],
                     '%.3f' % r['acf1'], '%.3f' % r['acf2'], '%.3f' % r['acf3'],
                     '%.3f' % r['xp'], '%.1f' % r['char_mean'],
                     '%.3f' % r['char_cv'], '%.2f' % r['tok_sd'],
                     '%.3f' % r['lf_m'], '%d' % r['cls'], '%.3f' % r['coverage']])
    csv_write('mechanisms.csv', rows,
              ['procedure', 'scale', 'acf1', 'acf2', 'acf3', 'cross_page',
               'char_mean', 'char_cv', 'tok_sd', 'lf_m', 'class', 'coverage'])


# ---------------------------------------------------------------------------
def e07_currierA():
    out = {}
    for tag, which in (('ZL', 'ZL'), ('IT2a', 'IT')):
        c = W.corpus_lang(which, 'A')
        page_of = c['page_of']
        v = W.measure(c, 'words')
        xc = W.page_centred(v, page_of)
        sec = {p: c['sec_of'][i] for i, p in enumerate(page_of)}
        r = W.acf(xc, 1, None)[0]
        nl = W.acf_null(xc, 1, None, reps=400, shuffle_gid=page_of)
        xp = W.cross_page(xc, page_of)
        vd = W.var_decomp(v, page_of, c['para_of'])
        out[tag] = dict(pages=len(c['pages']), lines=len(v),
                        tokens=sum(len(x) for x in c['lines']),
                        paragraphs=len(c['para_len']),
                        pooled=W.acf(v, 1, page_of)[0],
                        centred=r, null=nl['mean'], sd=nl['sd'],
                        z=(r - nl['mean']) / nl['sd'], cross=xp, var=vd,
                        sections={})
        for s in sorted(set(sec.values())):
            keep = [i for i in range(len(v)) if sec[page_of[i]] == s]
            if len(keep) < 60:
                continue
            x = [xc[i] for i in keep]
            po = [page_of[i] for i in keep]
            rr = W.acf(x, 1, po)[0]
            nn = W.acf_null(x, 1, po, reps=200)
            out[tag]['sections'][s] = dict(n=len(keep), r=rr, null=nn['mean'],
                                           z=(rr - nn['mean']) / nn['sd'])
        print('e07 %s A: lines %d pages %d centred %.3f (null %.3f, z %.1f) xp %+.3f  secs %s'
              % (tag, len(v), len(c['pages']), r, nl['mean'],
                 (r - nl['mean']) / nl['sd'], xp['r'],
                 {k: round(x['r'], 2) for k, x in out[tag]['sections'].items()}))
    W.save('e07_currierA', out)



# ---------------------------------------------------------------------------
def e05b_pulse():
    """Does the paragraph arithmetic alone reproduce the section signs?

    Model: page mean + a paragraph mean drawn from the observed spread + a short
    offset on the paragraph's last line + iid noise, run on the real page and
    paragraph structure of each section.  Nothing else is in it.
    """
    c = W.corpus_lang('ZL', 'B')
    page_of, para_of, pos_of = c['page_of'], c['para_of'], c['pos_of']
    w = W.measure(c, 'words')
    n = len(w)
    sec = {p: c['sec_of'][i] for i, p in enumerate(page_of)}
    last = [1 if pos_of[i] == c['para_len'][para_of[i]] - 1 else 0 for i in range(n)]
    pg = collections.defaultdict(list)
    for i, p in enumerate(page_of):
        pg[p].append(w[i])
    pm = {p: statistics.mean(v) for p, v in pg.items()}
    fin = [w[i] for i in range(n) if last[i]]
    non = [w[i] for i in range(n) if not last[i]]
    off = statistics.mean(fin) - statistics.mean(non)
    pa = collections.defaultdict(list)
    for i, q in enumerate(para_of):
        pa[q].append(i)
    dev = [statistics.mean([w[i] for i in v]) - pm[page_of[v[0]]] for q, v in pa.items()]
    sd_para = statistics.pstdev(dev)
    sd_res = statistics.pstdev([w[i] - pm[page_of[i]] - (off if last[i] else 0)
                                - (statistics.mean([w[j] for j in pa[para_of[i]]]) - pm[page_of[i]])
                                for i in range(n)])
    out = {}
    for s in ('ALL',) + tuple(sorted(set(sec.values()))):
        keep = [i for i in range(n) if s == 'ALL' or sec[page_of[i]] == s]
        xc = W.page_centred([w[i] for i in keep], [page_of[i] for i in keep])
        obs = W.acf(xc, 1, None)[0]
        rng = random.Random(41)
        sims = []
        for _ in range(200):
            x = []
            for i in keep:
                v = pm[page_of[i]] + rng.gauss(0, sd_para) + (off if last[i] else 0) \
                    + rng.gauss(0, sd_res)
                x.append(v)
            sims.append(W.acf(W.page_centred(x, [page_of[i] for i in keep]), 1, None)[0])
        out[s] = dict(n=len(keep), observed=obs, model=statistics.mean(sims),
                      sd=statistics.pstdev(sims))
        print('e05b %-4s n %4d observed %+.3f  paragraph model %+.3f (sd %.3f)'
              % (s, len(keep), obs, statistics.mean(sims), statistics.pstdev(sims)))
    W.save('e05b_pulse', out)


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    fns = dict(e01=e01_descriptives, e02=e02_lagprofile, e03=e03_paragraph,
               e04=e04_crosspage, e05=e05_ladder, e06=e06_mechanisms,
               e07=e07_currierA, e05b=e05b_pulse)
    for k, f in fns.items():
        if which in ('all', k):
            f()
