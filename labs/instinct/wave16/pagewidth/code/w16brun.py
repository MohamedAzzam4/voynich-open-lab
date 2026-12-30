#!/usr/bin/env python3
"""Wave 16 lane B: the page-mean character width correlation, experiment by
experiment.  Each experiment writes one JSON to ../data and its table to
../tables, and prints its headline.
"""
import csv
import math
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w16blib as B                                     # noqa: E402
import w15lib as W                                      # noqa: E402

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


def r3(x):
    return None if x is None else round(x, 4)


# ---------------------------------------------------------------------------
def e01_instrument():
    """The corpus, the identity that makes the decomposition exact, and wave
    15's number reproduced by wave 15's own function."""
    out = {}
    for which, tag in (('ZL', 'ZL'), ('IT', 'IT2a')):
        c = B.corpus(which, 'B')
        pt = B.page_table(c)
        order = c['pages']
        chars = B.series(pt, 'chars', order)
        words = B.series(pt, 'words', order)
        cpw = B.series(pt, 'cpw', order)
        w15 = B.wave15_null(c, 'chars')
        # the identity chars/line = words/line * cpw, per page
        ident = max(abs(pt[p]['chars'] - pt[p]['words'] * pt[p]['cpw']) for p in order)
        out[tag] = dict(
            pages=len(order), lines=len(c['lines']),
            tokens=sum(len(x) for x in c['lines']),
            sections=len(set(B.block_labels(c, 'section'))),
            quires=len(set(B.block_labels(c, 'quire'))),
            layout={k: B.layout(c, k) for k in ('section', 'quire', 'hand')},
            page_chars=dict(mean=statistics.mean(chars), sd=statistics.pstdev(chars),
                            min=min(chars), max=max(chars)),
            wave15=dict(r=w15['r'], null_mean=w15['null_mean'],
                        null_sd=w15['null_sd'], z=w15['z'], n=w15['n']),
            identity_max_error=ident,
            var_share={k: B.var_share(chars, B.block_labels(c, k))
                       for k in ('section', 'quire', 'hand')},
            var_share_words={k: B.var_share(words, B.block_labels(c, k))
                             for k in ('section', 'quire', 'hand')},
            var_share_cpw={k: B.var_share(cpw, B.block_labels(c, k))
                           for k in ('section', 'quire', 'hand')},
            section_means=B.block_means(chars, B.block_labels(c, 'section')),
            section_means_words=B.block_means(words, B.block_labels(c, 'section')),
            section_means_cpw=B.block_means(cpw, B.block_labels(c, 'section')),
        )
        # the lag-1 of the section-mean sequence: replace every page by its
        # section's mean and correlate.  This is what the mixture alone predicts.
        lab = B.block_labels(c, 'section')

        def seq_mean(v):
            mu = {s: statistics.mean([v[i] for i in range(len(order)) if lab[i] == s])
                  for s in set(lab)}
            return [mu[s] for s in lab]
        out[tag]['section_seq_lag1'] = dict(chars=B.lag1(seq_mean(chars)),
                                            words=B.lag1(seq_mean(words)),
                                            cpw=B.lag1(seq_mean(cpw)))
        print('e01 %-5s pages %d lines %d | wave15 r %.3f null %.3f sd %.3f z %.2f'
              ' | between-section share chars %.3f words %.3f'
              % (tag, len(order), len(c['lines']), w15['r'], w15['null_mean'],
                 w15['null_sd'], w15['z'],
                 out[tag]['var_share']['section']['share'],
                 out[tag]['var_share_words']['section']['share']))
        print('e01 %-5s layout section %s' % (tag, out[tag]['layout']['section']))
        print('e01 %-5s section means %s' % (tag,
              {k: round(v['mean'], 2) for k, v in out[tag]['section_means'].items()}))
        print('e01 %-5s section-mean-sequence lag1 chars %.3f words %.3f cpw %.3f'
              % (tag, out[tag]['section_seq_lag1']['chars'],
                 out[tag]['section_seq_lag1']['words'],
                 out[tag]['section_seq_lag1']['cpw']))
    B.save('e01_instrument', out)


# ---------------------------------------------------------------------------
def e02_nulls():
    """Every page-level series this lane tests, against both nulls."""
    out, rows = {}, []
    for which, tag in (('ZL', 'ZL'), ('IT', 'IT2a')):
        c = B.corpus(which, 'B')
        pt = B.page_table(c)
        order = c['pages']
        out[tag] = {}
        for key in B.SERIES:
            vals = B.series(pt, key, order)
            d = dict(global_=B.perm(vals, None, reps=4000, seed=7))
            for k in ('section', 'quire', 'hand'):
                d[k] = B.perm(vals, B.block_labels(c, k), reps=4000, seed=7)
            out[tag][key] = d
            rows.append([tag, key, r3(d['global_']['r']),
                         r3(d['global_']['null_mean']), r3(d['global_']['z']),
                         r3(d['global_']['p']),
                         r3(d['section']['null_mean']), r3(d['section']['z']),
                         r3(d['section']['p']),
                         r3(d['quire']['null_mean']), r3(d['quire']['z']),
                         r3(d['quire']['p']),
                         r3(d['hand']['null_mean']), r3(d['hand']['z'])])
            print('e02 %-5s %-6s r %+.3f | global null %+.3f z %+.1f | '
                  'section null %+.3f z %+.1f p %.3f | quire null %+.3f z %+.1f'
                  % (tag, key, d['global_']['r'], d['global_']['null_mean'],
                     d['global_']['z'], d['section']['null_mean'],
                     d['section']['z'], d['section']['p'],
                     d['quire']['null_mean'], d['quire']['z']))
    B.save('e02_nulls', out)
    csv_write('t01_page_nulls.csv', rows,
              ['transcription', 'series', 'r',
               'null_global', 'z_global', 'p_global',
               'null_section', 'z_section', 'p_section',
               'null_quire', 'z_quire', 'p_quire',
               'null_hand', 'z_hand'])


# ---------------------------------------------------------------------------
def e03_within():
    """What is left of the width correlation once the section means are gone,
    and how large a within-section component this n could have hidden."""
    out = {}
    for which, tag in (('ZL', 'ZL'), ('IT', 'IT2a')):
        c = B.corpus(which, 'B')
        pt = B.page_table(c)
        order = c['pages']
        lab = B.block_labels(c, 'section')
        out[tag] = {}
        for key in ('chars', 'glyphs', 'words', 'cpw', 'gpw', 'lines'):
            vals = B.series(pt, key, order)
            cen = B.centred(vals, lab)
            same = [i for i in range(len(vals) - 1) if lab[i] == lab[i + 1]]
            r_cen = statistics.correlation([cen[i] for i in same],
                                           [cen[i + 1] for i in same])
            nl = B.perm(vals, lab, reps=4000, seed=7)
            excess = nl['r'] - nl['null_mean']
            out[tag][key] = dict(
                centred_same_block=r_cen, n_pairs=len(same),
                raw_same_block=statistics.correlation(
                    [vals[i] for i in same], [vals[i + 1] for i in same]),
                null=nl, excess=excess,
                excess_ci=[excess - 1.96 * nl['null_sd'],
                           excess + 1.96 * nl['null_sd']])
            print('e03 %-5s %-6s centred(same-block) %+.3f | mixture null %+.3f '
                  '+/- %.3f | excess %+.3f, 95%% CI [%+.3f, %+.3f], p %.3f'
                  % (tag, key, r_cen, nl['null_mean'], nl['null_sd'], excess,
                     excess - 1.96 * nl['null_sd'], excess + 1.96 * nl['null_sd'],
                     nl['p']))
        sec = {}
        for s in sorted(set(lab)):
            idx = [i for i in range(len(order)) if lab[i] == s]
            v = [pt[order[i]]['chars'] for i in idx]
            sec[s] = dict(pages=len(idx), mean=statistics.mean(v),
                          sd=statistics.pstdev(v) if len(v) > 1 else None,
                          lag1=B.lag1(v) if len(v) > 2 else None)
        out[tag]['sections'] = sec
    B.save('e03_within', out)


# ---------------------------------------------------------------------------
def e04_decompose():
    """The page mean of characters per line splits exactly into words per line
    and characters per word.  Which factor carries the section difference, and
    which carries anything that is left?  Then the composition artefacts."""
    out = {}
    for which, tag in (('ZL', 'ZL'), ('IT', 'IT2a')):
        c = B.corpus(which, 'B')
        pt = B.page_table(c)
        order = c['pages']
        lab = B.block_labels(c, 'section')
        chars = B.series(pt, 'chars', order)
        words = B.series(pt, 'words', order)
        cpw = B.series(pt, 'cpw', order)
        lc = [math_log(x) for x in chars]
        lw = [math_log(x) for x in words]
        lp = [math_log(x) for x in cpw]
        v_lc, v_lw, v_lp = (statistics.pvariance(lc), statistics.pvariance(lw),
                            statistics.pvariance(lp))
        cov = statistics.covariance(lw, lp)
        out[tag] = dict(
            log_var_chars=v_lc, log_var_words=v_lw, log_var_cpw=v_lp,
            log_cov=2 * cov, log_share_words=(v_lw + cov) / v_lc,
            log_share_cpw=(v_lp + cov) / v_lc,
            share_words=B.var_share(words, lab),
            share_cpw=B.var_share(cpw, lab),
            null_words=B.perm(words, lab, reps=4000, seed=7),
            null_cpw=B.perm(cpw, lab, reps=4000, seed=7))
        # composition artefacts: does the width correlation need the paragraph
        # final lines, the long pages, or a handful of extreme lines?
        nf = [pt[p]['chars_nonfinal'] for p in order]
        med = [pt[p]['chars_median'] for p in order]
        big = [(i, p) for i, p in enumerate(order) if pt[p]['lines'] >= 20]
        res = within_block_residual(chars, [pt[p]['lines'] for p in order], lab)
        resp = within_block_residual(chars, [pt[p]['pfin'] for p in order], lab)
        out[tag]['artefacts'] = dict(
            nonfinal=dict(lag1=B.lag1(nf),
                          null=B.perm(nf, lab, reps=4000, seed=7)),
            median=dict(lag1=B.lag1(med),
                        null=B.perm(med, lab, reps=4000, seed=7)),
            big_pages=dict(
                n=len(big),
                lag1=B.lag1([chars[i] for i, _ in big]),
                null=B.perm([chars[i] for i, _ in big], [lab[i] for i, _ in big],
                            reps=4000, seed=7)),
            resid_lines=dict(lag1=B.lag1(res),
                             null=B.perm(res, lab, reps=4000, seed=7)),
            resid_pfin=dict(lag1=B.lag1(resp),
                            null=B.perm(resp, lab, reps=4000, seed=7)),
            corr_chars_lines=statistics.correlation(chars, [pt[p]['lines'] for p in order]),
            corr_chars_pfin=statistics.correlation(chars, [pt[p]['pfin'] for p in order]))
        a = out[tag]['artefacts']
        print('e04 %-5s log-var chars %.4f = words %.4f + cpw %.4f + 2cov %.4f'
              % (tag, v_lc, v_lw, v_lp, 2 * cov))
        print('e04 %-5s within-section: words z %+.1f (p %.3f) cpw z %+.1f (p %.3f)'
              % (tag, out[tag]['null_words']['z'], out[tag]['null_words']['p'],
                 out[tag]['null_cpw']['z'], out[tag]['null_cpw']['p']))
        print('e04 %-5s artefacts: nonfinal %+.3f (null %+.3f z %+.1f) median %+.3f '
              '(null %+.3f z %+.1f) resid-lines %+.3f (z %+.1f) resid-pfin %+.3f (z %+.1f)'
              % (tag, a['nonfinal']['lag1'], a['nonfinal']['null']['null_mean'],
                 a['nonfinal']['null']['z'], a['median']['lag1'],
                 a['median']['null']['null_mean'], a['median']['null']['z'],
                 a['resid_lines']['lag1'], a['resid_lines']['null']['z'],
                 a['resid_pfin']['lag1'], a['resid_pfin']['null']['z']))
    B.save('e04_decompose', out)


def math_log(x):
    return math.log(x)


def within_block_residual(vals, covar, block):
    """Remove the block mean and the pooled within-block slope on covar."""
    cv = B.centred(covar, block)
    vv = B.centred(vals, block)
    num = sum(a * b for a, b in zip(cv, vv))
    den = sum(a * a for a in cv)
    b = num / den if den else 0.0
    return [v - b * x for v, x in zip(vv, cv)]


# ---------------------------------------------------------------------------
def e05_it2a():
    """Does the second transcription agree with the first page by page?  If the
    page mean is a property of the manuscript, it should."""
    a = B.corpus('ZL', 'B')
    b = B.corpus('IT', 'B')
    pa, pb = B.page_table(a), B.page_table(b)
    pages = [p for p in a['pages'] if p in pb]
    out = dict(pages=len(pages), only_zl=[p for p in a['pages'] if p not in pb],
               only_it=[p for p in b['pages'] if p not in pa])
    for key in ('chars', 'words', 'cpw', 'lines'):
        x = [pa[p][key] for p in pages]
        y = [pb[p][key] for p in pages]
        out[key] = dict(corr=statistics.correlation(x, y),
                        mean_abs_diff=statistics.mean([abs(u - v) for u, v in zip(x, y)]),
                        sd_diff=statistics.pstdev([u - v for u, v in zip(x, y)]))
        print('e05 %-6s ZL vs IT2a r %.3f  mean abs diff %.3f'
              % (key, out[key]['corr'], out[key]['mean_abs_diff']))
    B.save('e05_it2a', out)


# ---------------------------------------------------------------------------
def e06_currierA():
    """Currier A, where the section labels do not partition the pages: 95 of
    114 are labelled H, so the section null is nearly a global shuffle.  The
    width correlation is real there and is the page's line count."""
    out = {}
    for which, tag in (('ZL', 'ZL_A'), ('IT', 'IT2a_A')):
        c = B.corpus(which, 'A')
        pt = B.page_table(c)
        order = c['pages']
        lab = B.block_labels(c, 'section')
        q = B.block_labels(c, 'quire')
        h = B.block_labels(c, 'hand')
        chars = B.series(pt, 'chars', order)
        lines = [pt[p]['lines'] for p in order]
        out[tag] = dict(pages=len(order), lines=len(c['lines']),
                        layout={k: B.layout(c, k) for k in ('section', 'quire', 'hand')},
                        section_means=B.block_means(chars, lab),
                        section_lines=B.block_means(lines, lab))
        for key in ('chars', 'words', 'cpw', 'lines'):
            v = B.series(pt, key, order)
            out[tag][key] = dict(r=B.lag1(v), null=B.perm(v, lab, reps=4000, seed=7),
                                 quire=B.perm(v, q, reps=4000, seed=7),
                                 hand=B.perm(v, h, reps=4000, seed=7))
            print('e06 %-7s %-6s r %+.3f | section null %+.3f z %+.1f p %.3f | '
                  'quire null %+.3f z %+.1f | hand null %+.3f z %+.1f'
                  % (tag, key, out[tag][key]['r'],
                     out[tag][key]['null']['null_mean'], out[tag][key]['null']['z'],
                     out[tag][key]['null']['p'],
                     out[tag][key]['quire']['null_mean'], out[tag][key]['quire']['z'],
                     out[tag][key]['hand']['null_mean'], out[tag][key]['hand']['z']))
        # the line-count control, fitted inside each section
        res = per_section_residual(chars, lines, lab)
        out[tag]['resid_lines'] = dict(lag1=B.lag1(res),
                                       null=B.perm(res, lab, reps=4000, seed=7))
        pooled = within_block_residual(chars, lines, lab)
        out[tag]['resid_lines_pooled'] = dict(
            lag1=B.lag1(pooled), null=B.perm(pooled, lab, reps=4000, seed=7))
        out[tag]['corr_chars_lines'] = {
            s: statistics.correlation([chars[i] for i in range(len(order)) if lab[i] == s],
                                      [lines[i] for i in range(len(order)) if lab[i] == s])
            for s in set(lab)
            if sum(1 for i in range(len(order)) if lab[i] == s) > 5}
        big = [i for i in range(len(order)) if lines[i] >= 10]
        out[tag]['drop_short'] = dict(
            n=len(big), lag1=B.lag1([chars[i] for i in big]),
            null=B.perm([chars[i] for i in big], [lab[i] for i in big],
                        reps=4000, seed=7))
        print('e06 %-7s per-section slope residual lag1 %+.3f (null %+.3f z %+.1f) '
              '| corr(chars,lines) %s | drop <10 lines %+.3f z %+.1f'
              % (tag, out[tag]['resid_lines']['lag1'],
                 out[tag]['resid_lines']['null']['null_mean'],
                 out[tag]['resid_lines']['null']['z'],
                 {k: round(v, 2) for k, v in out[tag]['corr_chars_lines'].items()},
                 out[tag]['drop_short']['lag1'], out[tag]['drop_short']['null']['z']))
    B.save('e06_currierA', out)


def per_section_residual(vals, covar, block):
    """Remove each block's own regression of vals on covar."""
    out = [None] * len(vals)
    for b in set(block):
        idx = [i for i in range(len(vals)) if block[i] == b]
        x = [covar[i] for i in idx]
        y = [vals[i] for i in idx]
        mx, my = statistics.mean(x), statistics.mean(y)
        den = sum((a - mx) ** 2 for a in x)
        sl = (sum((a - mx) * (c2 - my) for a, c2 in zip(x, y)) / den) if den else 0.0
        for i in idx:
            out[i] = vals[i] - (my + sl * (covar[i] - mx))
    return out


# ---------------------------------------------------------------------------
def e07_cv():
    """Wave 14's open item: line character width cv 0.277 against 0.330."""
    c = B.corpus('ZL', 'B')
    ci = B.corpus('IT', 'B')
    out = dict(zl=B.line_cv(c), it2a=B.line_cv(ci),
               perm=B.cv_perm(c, reps=400),
               hazard=B.hazard_model(c, reps=60),
               arms=B.model_arms())
    secmap = {p: c['sec_of'][i] for i, p in enumerate(c['page_of'])}
    for s in sorted(set(secmap.values())):
        idx = [i for i, p in enumerate(c['page_of']) if secmap[p] == s]
        if len(idx) > 20:
            C = [W.measure(c, 'chars')[i] for i in idx]
            N = [W.measure(c, 'words')[i] for i in idx]
            X = [a / b for a, b in zip(C, N)]
            out.setdefault('sections', {})[s] = dict(
                n=len(idx), cv=statistics.pstdev(C) / statistics.mean(C),
                corr_words_x=statistics.correlation(N, X))
    print('e07 real cv %.4f (words cv %.4f) corr(words, meanlen) %+.3f'
          % (out['zl']['cv'], out['zl']['words_cv'], out['zl']['corr_words_x']))
    print('e07 break the covariance: shuffle x %.4f, shuffle words %.4f'
          % (out['perm']['shuffle_x_mean'], out['perm']['shuffle_n_mean']))
    print('e07 wave 12 width hazard model: cv %.4f corr %+.3f'
          % (out['hazard']['cv'], out['hazard']['corr_words_x']))
    for k, v in out['arms'].items():
        print('e07 arm %-12s cv %.4f' % (k, v['char_cv']))
    B.save('e07_cv', out)


# ---------------------------------------------------------------------------
def tables():
    """The per-page and per-block tables the README's claims rest on."""
    c = B.corpus('ZL', 'B')
    pt = B.page_table(c)
    order = c['pages']
    lab = B.block_labels(c, 'section')
    q = B.block_labels(c, 'quire')
    h = B.block_labels(c, 'hand')
    rows = []
    for i, p in enumerate(order):
        d = pt[p]
        rows.append([p, lab[i], q[i], h[i], d['lines'], d['nwords'],
                     round(d['chars'], 3), round(d['words'], 3),
                     round(d['cpw'], 4), round(d['glyphs'], 3),
                     round(d['gpw'], 4), round(d['pfin'], 3),
                     round(d['chars_nonfinal'], 3) if d['chars_nonfinal'] else '',
                     round(d['chars_median'], 2), round(d['ttr'], 3),
                     round(d['hapax'], 3), round(d['lfm'], 3), d['paras']])
    csv_write('t02_pages.csv', rows,
              ['page', 'section', 'quire', 'hand', 'lines', 'words_total',
               'chars_per_line', 'words_per_line', 'chars_per_word',
               'glyphs_per_line', 'glyphs_per_word', 'para_final_share',
               'chars_nonfinal', 'chars_median', 'ttr', 'hapax_share',
               'lf_m_share', 'paragraphs'])
    rows = []
    for kind, lab_k in (('section', lab), ('quire', q), ('hand', h)):
        for b in sorted(set(lab_k), key=lambda x: (x is None, x)):
            idx = [i for i in range(len(order)) if lab_k[i] == b]
            if not idx:
                continue
            v = [pt[order[i]]['chars'] for i in idx]
            w = [pt[order[i]]['words'] for i in idx]
            x = [pt[order[i]]['cpw'] for i in idx]
            L = [pt[order[i]]['lines'] for i in idx]
            rows.append([kind, b, len(idx), round(statistics.mean(v), 2),
                         round(statistics.pstdev(v), 2) if len(v) > 1 else '',
                         round(statistics.mean(w), 3), round(statistics.mean(x), 4),
                         round(statistics.mean(L), 1)])
    csv_write('t03_blocks.csv', rows,
              ['block_kind', 'block', 'pages', 'chars_mean', 'chars_sd',
               'words_mean', 'cpw_mean', 'lines_mean'])
    print('tables written: t02_pages.csv (%d pages), t03_blocks.csv' % len(order))


# ---------------------------------------------------------------------------
def main(argv):
    want = argv[1:] or ['e01', 'e02', 'e03', 'e04', 'e05', 'e06', 'e07', 'tables']
    fns = dict(e01=e01_instrument, e02=e02_nulls, e03=e03_within,
               e04=e04_decompose, e05=e05_it2a, e06=e06_currierA,
               e07=e07_cv, tables=tables)
    for w in want:
        print('--- %s' % w)
        fns[w]()


if __name__ == '__main__':
    main(sys.argv)
