"""Metric implementations for the Voynich open lab, wave 4.

Every definition follows the branch's own reports (labs/instinct/README.md,
generator/reports/FINAL_REPORT.md, code/06-verifier-batch2-3/*.py) so the
wave-4 numbers are comparable with the wave-1..3 tables.
"""
import math
from collections import Counter, defaultdict

MERGE = {'cth': 'T', 'ckh': 'K', 'cph': 'P', 'cfh': 'F', 'ch': 'C', 'sh': 'S'}
MERGE_ORDER = sorted(MERGE, key=len, reverse=True)


def mrg(w):
    s = w
    for k in MERGE_ORDER:
        s = s.replace(k, MERGE[k])
    return s


def H1(seq):
    c = Counter(seq)
    n = sum(c.values())
    return -sum((v / n) * math.log2(v / n) for v in c.values())


def H2_wordinternal(words):
    ctx = Counter(); nxt = defaultdict(Counter)
    for w in words:
        for i in range(1, len(w)):
            ctx[w[i - 1]] += 1
            nxt[w[i - 1]][w[i]] += 1
    N = sum(ctx.values())
    if N == 0:
        return 0.0
    tot = 0.0
    for k, n in ctx.items():
        tot += (n / N) * (-sum((m / n) * math.log2(m / n) for m in nxt[k].values()))
    return tot


def H2_boundary(words):
    s = ' '.join(words)
    ctx = Counter(); nxt = defaultdict(Counter)
    for i in range(1, len(s)):
        ctx[s[i - 1]] += 1
        nxt[s[i - 1]][s[i]] += 1
    N = sum(ctx.values())
    if N == 0:
        return 0.0
    tot = 0.0
    for k, n in ctx.items():
        tot += (n / N) * (-sum((m / n) * math.log2(m / n) for m in nxt[k].values()))
    return tot


def ioc(words, merge=False):
    s = ''.join(mrg(w) for w in words) if merge else ''.join(words)
    c = Counter(s); N = len(s)
    return sum(v * (v - 1) for v in c.values()) / (N * (N - 1))


def mpd(types, alpha):
    bylen = defaultdict(set)
    for t in types:
        bylen[len(t)].add(t)
    hit = 0
    for t in types:
        L = len(t); found = False
        for i in range(L):
            for a in alpha:
                if a != t[i] and t[:i] + a + t[i + 1:] in bylen[L]:
                    found = True; break
            if found:
                break
        hit += found
    return hit / len(types) if types else 0.0


def boundary_mi(words_lines, merge=True):
    """I(last glyph of w_i ; first glyph of w_{i+1}) over within-line pairs, bits."""
    f = mrg if merge else (lambda w: w)
    pairs = []
    for ws in words_lines:
        m = [f(w) for w in ws]
        for i in range(len(m) - 1):
            if m[i] and m[i + 1]:
                pairs.append((m[i][-1], m[i + 1][0]))
    if not pairs:
        return 0.0
    n = len(pairs)
    cx = Counter(a for a, _ in pairs); cy = Counter(b for _, b in pairs)
    cxy = Counter(pairs)
    mi = 0.0
    for (a, b), c in cxy.items():
        mi += (c / n) * math.log2((c / n) / ((cx[a] / n) * (cy[b] / n)))
    return mi


def sandhi(words_lines):
    """Within-line P(prev ends -y | cur starts qo-) and | cur starts o-)."""
    qo = [0, 0]; o = [0, 0]
    for ws in words_lines:
        for i in range(1, len(ws)):
            prev, cur = ws[i - 1], ws[i]
            if cur.startswith('qo'):
                qo[1] += 1; qo[0] += prev.endswith('y')
            elif cur.startswith('o'):
                o[1] += 1; o[0] += prev.endswith('y')
    return (qo[0] / qo[1] if qo[1] else float('nan'), qo[1],
            o[0] / o[1] if o[1] else float('nan'), o[1])


def sandhi_crossline(words_lines):
    """Across a line break: P(prev line-final ends -y | line-initial starts qo-/o-)."""
    qo = [0, 0]; o = [0, 0]
    for a, b in zip(words_lines, words_lines[1:]):
        if not a or not b:
            continue
        prev, cur = a[-1], b[0]
        if cur.startswith('qo'):
            qo[1] += 1; qo[0] += prev.endswith('y')
        elif cur.startswith('o'):
            o[1] += 1; o[0] += prev.endswith('y')
    return (qo[0] / qo[1] if qo[1] else float('nan'), qo[1],
            o[0] / o[1] if o[1] else float('nan'), o[1])


def lag1(words_lines):
    same = 0; tot = 0
    for ws in words_lines:
        for i in range(1, len(ws)):
            tot += 1
            same += ws[i] == ws[i - 1]
    return same / tot if tot else 0.0


def linefill(words_lines):
    """Correlation between width used before the last word and last word length."""
    used = []; last = []
    for ws in words_lines:
        if len(ws) < 2:
            continue
        used.append(sum(len(w) for w in ws[:-1]) + len(ws) - 2)
        last.append(len(ws[-1]))
    n = len(used)
    if n < 3:
        return float('nan')
    mu = sum(used) / n; ml = sum(last) / n
    cov = sum((a - mu) * (b - ml) for a, b in zip(used, last))
    vu = math.sqrt(sum((a - mu) ** 2 for a in used))
    vl = math.sqrt(sum((b - ml) ** 2 for b in last))
    return cov / (vu * vl) if vu * vl else float('nan')


def ngrams(words_lines, k):
    c = Counter()
    for ws in words_lines:
        for i in range(len(ws) - k + 1):
            c[tuple(ws[i:i + k])] += 1
    return c


def line_final_ending_rates(words_lines, endings):
    """P(line-final | token ends with ending) for each ending, plus the baseline."""
    tot = Counter(); fin = Counter()
    ntok = 0; nfin = 0
    for ws in words_lines:
        if not ws:
            continue
        last_i = len(ws) - 1
        for i, w in enumerate(ws):
            ntok += 1
            for e in endings:
                if w.endswith(e):
                    tot[e] += 1
            if i == last_i:
                nfin += 1
                for e in endings:
                    if w.endswith(e):
                        fin[e] += 1
    out = {e: (fin[e] / tot[e] if tot[e] else float('nan'), tot[e]) for e in endings}
    return out, nfin / ntok if ntok else float('nan')


def ending_share(words, ending):
    return sum(1 for w in words if w.endswith(ending)) / len(words) if words else 0.0


def tvd(p, q):
    ks = set(p) | set(q)
    return 0.5 * sum(abs(p.get(k, 0) - q.get(k, 0)) for k in ks)


def page_stats(pages, min_tokens=40):
    """Per-page statistics. pages: dict page -> list of word-lists (prose)."""
    keep = {}
    for k, v in pages.items():
        flat = []
        for x in v:
            if isinstance(x, str):
                flat.append(x)
            else:
                flat.extend(x)
        if len(flat) >= min_tokens:
            keep[k] = flat
    allw = [w for v in keep.values() for w in v]
    cor = Counter(''.join(allw)); n = sum(cor.values())
    corp = {k: v / n for k, v in cor.items()}
    h2s = []; maxc = []; top3 = []; dom = []; tvds = []; h1s = []
    for k, ws in keep.items():
        h2s.append(H2_wordinternal(ws))
        c = Counter(ws)
        maxc.append(max(c.values()))
        top3.append(sum(v for _, v in c.most_common(3)) / len(ws))
        dom.append(max(c.values()) / len(ws))
        lc = Counter(''.join(ws)); m = sum(lc.values())
        tvds.append(tvd({x: y / m for x, y in lc.items()}, corp))
        h1s.append(H1(''.join(ws)))
    mean = lambda a: sum(a) / len(a) if a else float('nan')
    sd = lambda a: math.sqrt(sum((x - mean(a)) ** 2 for x in a) / len(a)) if a else float('nan')
    return dict(n_pages=len(keep), page_H2_mean=mean(h2s), page_H2_sd=sd(h2s),
                page_max_count=mean(maxc), page_top3_share=mean(top3),
                page_dom_share=mean(dom), page_letter_tvd=mean(tvds),
                page_H1_mean=mean(h1s), page_H1_sd=sd(h1s),
                h1_gap=H1(''.join(allw)) - mean(h1s))


def glyph_variety(words):
    return sum(len(set(w)) / len(w) for w in words) / len(words) if words else 0.0


def summarise(words_lines, endings=('am', 'ry', 'om', 'ly', 'an', 'ls'),
              pages=None, min_page_tokens=40):
    """Full metric block for a corpus given as a list of word-lists (lines)."""
    words = [w for ws in words_lines for w in ws]
    types = set(words)
    cnt = Counter(words)
    alpha = sorted(set(''.join(mrg(w) for w in types)))
    out = {}
    out['tokens'] = len(words)
    out['types'] = len(types)
    out['lines'] = len([ws for ws in words_lines if ws])
    out['mean_words_per_line'] = out['tokens'] / out['lines'] if out['lines'] else 0.0
    out['hapax_share'] = sum(1 for v in cnt.values() if v == 1) / len(cnt)
    out['ttr'] = len(types) / len(words)
    out['mean_word_len'] = sum(len(w) for w in words) / len(words)
    mwl = out['mean_word_len']
    out['len_sd'] = math.sqrt(sum((len(w) - mwl) ** 2 for w in words) / len(words))
    out['q_share'] = 100 * sum(1 for w in words if w.startswith('q')) / len(words)
    out['top10_share'] = 100 * sum(v for _, v in cnt.most_common(10)) / len(words)
    out['H1'] = H1(''.join(words))
    out['H2'] = H2_wordinternal(words)
    out['H2_boundary'] = H2_boundary(words)
    out['IoC'] = ioc(words, merge=False)
    out['IoC_merged'] = ioc(words, merge=True)
    mt = [mrg(t) for t in types]
    out['MPD_corpus'] = mpd(mt, alpha)
    bm = boundary_mi(words_lines)
    out['boundary_MI'] = bm
    # independent-draw null for boundary MI
    import random
    rng = random.Random(11)
    pool = [w for ws in words_lines for w in ws]
    nulls = []
    for _ in range(20):
        sh = pool[:]; rng.shuffle(sh)
        fake = []; i = 0
        for ws in words_lines:
            fake.append(sh[i:i + len(ws)]); i += len(ws)
        nulls.append(boundary_mi(fake))
    out['boundary_MI_null'] = sum(nulls) / len(nulls)
    yq, nq, yo, no = sandhi(words_lines)
    out['y_before_qo_pct'] = 100 * yq; out['y_before_qo_n'] = nq
    out['y_before_o_pct'] = 100 * yo; out['y_before_o_n'] = no
    cyq, cnq, cyo, cno = sandhi_crossline(words_lines)
    out['crossline_y_before_qo_pct'] = 100 * cyq; out['crossline_y_before_qo_n'] = cnq
    out['crossline_y_before_o_pct'] = 100 * cyo; out['crossline_y_before_o_n'] = cno
    out['lag1_repeat_pct'] = 100 * lag1(words_lines)
    out['linefill_corr'] = linefill(words_lines)
    out['daiin'] = cnt.get('daiin', 0)
    out['rep3'] = sum(1 for v in ngrams(words_lines, 3).values() if v >= 2)
    out['rep4'] = sum(1 for v in ngrams(words_lines, 4).values() if v >= 2)
    out['distinct3'] = len(ngrams(words_lines, 3))
    out['glyph_variety'] = glyph_variety(words)
    lf, base = line_final_ending_rates(words_lines, endings)
    out['line_final_baseline'] = base
    out['line_final_endings'] = {e: dict(rate=lf[e][0], n=lf[e][1]) for e in endings}
    # page layer
    if pages is None:
        pages = {0: words_lines}
    ps = page_stats({k: v for k, v in pages.items()}, min_page_tokens)
    out.update(ps)
    if len(ps) and ps['n_pages'] > 1:
        keep = {}
        for k, v in pages.items():
            flat = []
            for x in v:
                if isinstance(x, str):
                    flat.append(x)
                else:
                    flat.extend(x)
            if len(flat) >= min_page_tokens:
                keep[k] = flat
        per_page_mpd = [mpd([mrg(t) for t in set(v)], alpha) for v in keep.values()]
        out['MPD_page'] = sum(per_page_mpd) / len(per_page_mpd)
    return out
