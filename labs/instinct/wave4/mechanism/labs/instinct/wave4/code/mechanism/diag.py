import os
"""Diagnostics on the sandhi profile: what the conditioning actually is."""
import math, random, json
from collections import Counter, defaultdict
from ivtff import parse

HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,'..','..','..','..','..'))
ZL=os.path.join(ROOT,'data','ZL3b-n.txt')
IT=os.path.join(ROOT,'data','IT2a-n.txt')
PROSE = ('P', 'C', 'R')


def load(path, lang='B'):
    pages, recs = parse(path)
    recs = [r for r in recs if r['ltype'] in PROSE and pages.get(r['page'], {}).get('L') == lang]
    return pages, recs


def within_pairs(recs):
    out = []
    for r in recs:
        w = r['words']
        out.extend(zip(w, w[1:]))
    return out


def cross_pairs(recs):
    """Return list of (prev_word, next_word, prev_mark)."""
    out = []
    prev = None
    for r in recs:
        if prev is not None and prev['page'] == r['page']:
            out.append((prev['words'][-1], r['words'][0], prev['mark']))
        prev = r
    return out


def jsd(p, q):
    ks = set(p) | set(q)
    sp = sum(p.values()); sq = sum(q.values())
    m = 0.0
    for k in ks:
        a = p.get(k, 0) / sp; b = q.get(k, 0) / sq
        c = (a + b) / 2
        if a: m += 0.5 * a * math.log2(a / c)
        if b: m += 0.5 * b * math.log2(b / c)
    return m


def main():
    out = {}
    for tag, path in (('ZL3b', ZL), ('IT2a', IT)):
        pages, recs = load(path, 'B')
        wp = within_pairs(recs)
        cp = cross_pairs(recs)
        R = {}

        # --- 1. conditioning by final character
        byc = defaultdict(lambda: [0, 0, 0])   # final char -> [n, n_qo, n_o]
        for a, b in wp:
            k = a[-1]
            byc[k][0] += 1
            if b.startswith('qo'):
                byc[k][1] += 1
            elif b.startswith('o'):
                byc[k][2] += 1
        base_qo = sum(v[1] for v in byc.values()) / len(wp)
        base_o = sum(v[2] for v in byc.values()) / len(wp)
        R['final_char'] = {k: dict(n=v[0], p_qo=v[1] / v[0], p_o=v[2] / v[0],
                                   lift_qo=(v[1] / v[0]) / base_qo)
                           for k, v in sorted(byc.items(), key=lambda kv: -kv[1][0])}
        R['base_qo'] = base_qo
        R['base_o'] = base_o

        # --- 2. segmental or lexical? among -y-final words, between-type spread
        # expected variance under a single rate, vs observed between-type variance
        bytype = defaultdict(lambda: [0, 0])
        for a, b in wp:
            if a.endswith('y'):
                bytype[a][0] += 1
                if b.startswith('qo'):
                    bytype[a][1] += 1
        types = [(t, n, k) for t, (n, k) in bytype.items() if n >= 20]
        pbar = sum(k for _, _, k in types) / sum(n for _, n, _ in types)
        obs_var = sum(n * (k / n - pbar) ** 2 for _, n, k in types) / sum(n for _, n, _ in types)
        exp_var = sum(n * pbar * (1 - pbar) / n for _, n, _ in types) / sum(n for _, n, _ in types)
        # chi-square test of homogeneity
        chi2 = sum(n * (k / n - pbar) ** 2 / (pbar * (1 - pbar)) for _, n, k in types)
        R['lexical_vs_segmental'] = dict(
            n_types=len(types), tokens=sum(n for _, n, _ in types), pbar=pbar,
            obs_between_var=obs_var, exp_binomial_var=exp_var,
            chi2=chi2, df=len(types) - 1,
            ratio=obs_var / exp_var if exp_var else None,
            top=[(t, n, round(k / n, 3)) for t, n, k in sorted(types, key=lambda x: -x[1])[:12]],
            bottom=[(t, n, round(k / n, 3)) for t, n, k in sorted(types, key=lambda x: x[1])[:12]])

        # --- 3. cross-line split by whether the previous line ends its paragraph
        seg = defaultdict(lambda: [0, 0, 0])
        for a, b, mark in cp:
            k = 'mid' if mark in '+&' else 'end'
            seg[k][0] += 1
            if b.startswith('qo'):
                seg[k][1] += 1
                if a.endswith('y'):
                    seg[k][2] += 1
        # need P(y|qo) and P(y|o) per segment
        seg2 = defaultdict(lambda: {'qo': [0, 0], 'o': [0, 0]})
        for a, b, mark in cp:
            k = 'mid' if mark in '+&' else 'end'
            if b.startswith('qo'):
                seg2[k]['qo'][0] += 1; seg2[k]['qo'][1] += a.endswith('y')
            elif b.startswith('o'):
                seg2[k]['o'][0] += 1; seg2[k]['o'][1] += a.endswith('y')
        R['cross_by_mark'] = {k: dict(n_qo=v['qo'][0], p_y_given_qo=v['qo'][1] / max(1, v['qo'][0]),
                                      n_o=v['o'][0], p_y_given_o=v['o'][1] / max(1, v['o'][0]))
                              for k, v in seg2.items()}

        # --- 4. left vs right neighbour JSD for qoX vs oX twin stems
        stems = defaultdict(lambda: dict(qo=[], o=[]))
        for i, (a, b) in enumerate(wp):
            if b.startswith('qo') and len(b) > 2:
                stems[b[2:]]['qo'].append(i)
            elif b.startswith('o') and len(b) > 1:
                stems[b[1:]]['o'].append(i)
        twin = {s: d for s, d in stems.items() if len(d['qo']) >= 20 and len(d['o']) >= 20}
        lefts, rights = [], []
        for s, d in twin.items():
            lq = Counter(wp[i][0] for i in d['qo']); lo = Counter(wp[i][0] for i in d['o'])
            rq = Counter(wp[i][1] for i in d['qo']); ro = Counter(wp[i][1] for i in d['o'])
            lefts.append(jsd(lq, lo)); rights.append(jsd(rq, ro))
        R['jsd_twins'] = dict(n_twins=len(twin),
                              left=sum(lefts) / len(lefts) if lefts else None,
                              right=sum(rights) / len(rights) if rights else None,
                              left_over_right=(sum(lefts) / sum(rights)) if rights and sum(rights) else None)

        # --- 5. twin coverage in prose: how many qo- types have a bare o- twin
        qtypes = Counter(b for a, b in wp if b.startswith('qo') and len(b) > 2)
        otypes = Counter(b for a, b in wp if b.startswith('o') and not b.startswith('qo'))
        qs = set(t[2:] for t in qtypes); os_ = set(t[1:] for t in otypes)
        R['twins'] = dict(n_qo_types=len(qs), n_o_types=len(os_),
                          qo_with_o_twin=len(qs & os_) / len(qs),
                          o_with_qo_twin=len(qs & os_) / len(os_),
                          qo_token_share_in_stems=sum(qtypes.values()) / (sum(qtypes.values()) + sum(otypes.values())))

        # --- 6. six line-final endings
        lastw = [r['words'][-1] for r in recs]
        allw = [w for r in recs for w in r['words']]
        R['line_final'] = dict(base=len(lastw) / len(allw))
        lf = {}
        for e in ('am', 'ry', 'om', 'ly', 'an', 'ls', 'y', 'dy', 'edy', 'n', 'l', 'r', 'm', 'ol', 'or', 'ar', 's'):
            tot = sum(1 for w in allw if w.endswith(e))
            fin = sum(1 for w in lastw if w.endswith(e))
            lf[e] = dict(n=tot, p_final=fin / tot if tot else None, lift=(fin / tot) / (len(lastw) / len(allw)) if tot else None)
        R['line_final']['endings'] = lf

        # --- 7. onset of the first word of a line vs interior positions
        first = Counter(r['words'][0][:2] for r in recs)
        nfirst = sum(first.values())
        R['line_initial'] = dict(n=nfirst, qo=first['qo'] / nfirst, o=sum(v for k, v in first.items() if k.startswith('o') and k != 'qo') / nfirst)

        # --- 8. bMI restricted to mid-paragraph line breaks
        mids = [(a, b) for a, b, m in cp if m in '+&']
        ends = [(a, b) for a, b, m in cp if m not in '+&']

        def bmi(ps):
            j = Counter((a[-1], b[0]) for a, b in ps)
            pa = Counter(a[-1] for a, b in ps); pb = Counter(b[0] for a, b in ps)
            n = len(ps)
            return sum((c / n) * math.log2((c / n) / ((pa[x] / n) * (pb[y] / n))) for (x, y), c in j.items())
        R['bmi_split'] = dict(mid=bmi(mids) if len(mids) > 10 else None, n_mid=len(mids),
                              end=bmi(ends) if len(ends) > 10 else None, n_end=len(ends))
        out[tag] = R
    print(json.dumps(out, indent=1, default=str))


if __name__ == '__main__':
    main()
