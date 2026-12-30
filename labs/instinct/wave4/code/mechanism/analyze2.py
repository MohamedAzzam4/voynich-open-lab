import os
"""Mediation tests: is the line-break collapse explained by line-initial selection?"""
import math, random, json
from collections import Counter, defaultdict
from ivtff import parse

HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,'..','..','..','..','..'))
ZL=os.path.join(ROOT,'data','ZL3b-n.txt')
IT=os.path.join(ROOT,'data','IT2a-n.txt')
PROSE = ('P', 'C', 'R')
GALLOWS = ('p', 't', 'k', 'f')


def load(path, lang='B'):
    pages, recs = parse(path)
    return [r for r in recs if r['ltype'] in PROSE and pages.get(r['page'], {}).get('L') == lang]


def py_given(ps, sel_next, sel_prev=lambda w: w.endswith('y')):
    d = n = 0
    for a, b in ps:
        if sel_next(b):
            d += 1
            n += sel_prev(a)
    return (n / d if d else float('nan')), d


def main():
    res = {}
    for tag, path in (('ZL3b', ZL), ('IT2a', IT)):
        recs = load(path)
        R = {}
        # onset distribution: line-initial vs interior
        first = Counter(r['words'][0][0] for r in recs)
        inter = Counter(w[0] for r in recs for w in r['words'][1:])
        nf = sum(first.values()); ni = sum(inter.values())
        R['onset_first_vs_interior'] = {
            g: dict(first=first[g] / nf, interior=inter[g] / ni,
                    ratio=((first[g] / nf) / (inter[g] / ni)) if inter[g] else None)
            for g in 'otpksfdychlra'}
        # gallows share at line start vs interior
        R['gallows_share'] = dict(
            first=sum(first[g] for g in GALLOWS) / nf,
            interior=sum(inter[g] for g in GALLOWS) / ni)
        # line-initial word distribution by length
        R['first_word_len'] = sum(len(r['words'][0]) for r in recs) / len(recs)
        R['interior_word_len'] = sum(len(w) for r in recs for w in r['words'][1:]) / ni

        # crossing pairs: split by whether the line-initial word is gallows-initial
        cross = []
        prev = None
        for r in recs:
            if prev is not None and prev['page'] == r['page']:
                cross.append((prev['words'][-1], r['words'][0]))
            prev = r
        gall = [(a, b) for a, b in cross if b[0] in GALLOWS]
        nong = [(a, b) for a, b in cross if b[0] not in GALLOWS]
        within = [(a, b) for r in recs for a, b in zip(r['words'], r['words'][1:])]
        # interior qo/o words that are not gallows-initial are the comparison set
        wq, dq = py_given(within, lambda w: w.startswith('qo'))
        wo, do = py_given(within, lambda w: w.startswith('o') and not w.startswith('qo'))
        gq, gdq = py_given(gall, lambda w: w.startswith('qo'))
        go, gdo = py_given(gall, lambda w: w.startswith('o') and not w.startswith('qo'))
        nq, ndq = py_given(nong, lambda w: w.startswith('qo'))
        no, ndo = py_given(nong, lambda w: w.startswith('o') and not w.startswith('qo'))
        R['cross_mediated'] = dict(
            within=dict(qo=(wq, dq), o=(wo, do), gap=(wq - wo) * 100),
            cross_gallows_init=dict(qo=(gq, gdq), o=(go, gdo), gap=(gq - go) * 100 if gdo else None),
            cross_nongallows_init=dict(qo=(nq, ndq), o=(no, ndo), gap=(nq - no) * 100 if ndo else None),
            gallows_share_of_line_initials=len(gall) / len(cross))

        # does the effect survive at the second pair of the new line?
        p12 = []
        for r in recs:
            if len(r['words']) >= 3:
                p12.append((r['words'][1], r['words'][2]))
        a1, d1 = py_given(p12, lambda w: w.startswith('qo'))
        a2, d2 = py_given(p12, lambda w: w.startswith('o') and not w.startswith('qo'))
        R['pair_2_3_of_line'] = dict(qo=(a1, d1), o=(a2, d2), gap=(a1 - a2) * 100)

        # where does the effect live? onset only, or whole word?
        # I(prev_last ; next_word) decomposed by next first glyph
        ps = within
        n = len(ps)
        joint = Counter((a[-1], b) for a, b in ps)
        pa = Counter(a[-1] for a, b in ps)
        pb = Counter(b for a, b in ps)
        mi_word = sum((c / n) * math.log2((c / n) / ((pa[x] / n) * (pb[y] / n))) for (x, y), c in joint.items())
        joint2 = Counter((a[-1], b[0]) for a, b in ps)
        pb2 = Counter(b[0] for a, b in ps)
        mi_glyph = sum((c / n) * math.log2((c / n) / ((pa[x] / n) * (pb2[y] / n))) for (x, y), c in joint2.items())
        # conditional part: I(prev_last ; word | first glyph)
        cond = 0.0
        byg = defaultdict(list)
        for (x, y), c in joint.items():
            byg[y[0]].append((x, y, c))
        for g, rows in byg.items():
            tot = sum(c for _, _, c in rows)
            pax = Counter()
            for x, y, c in rows:
                pax[x] += c
            for x, y, c in rows:
                p = c / tot
                cond += (tot / n) * p * math.log2(p / ((pax[x] / tot) * (Counter(yy for _, yy, cc in rows)[y] / tot)))
        R['mi_decomposition'] = dict(mi_prevlast_to_word=mi_word, mi_prevlast_to_firstglyph=mi_glyph,
                                     mi_conditional_on_firstglyph=cond,
                                     share_beyond_onset=cond / mi_word)

        # JSD of left neighbours: qoX vs oX, with within-stem null (swap labels)
        stems = defaultdict(lambda: dict(qo=[], o=[]))
        for i, (a, b) in enumerate(ps):
            if b.startswith('qo') and len(b) > 2:
                stems[b[2:]]['qo'].append(i)
            elif b.startswith('o') and len(b) > 1:
                stems[b[1:]]['o'].append(i)
        twin = {s: d for s, d in stems.items() if len(d['qo']) >= 15 and len(d['o']) >= 15}

        def jsd(p, q):
            ks = set(p) | set(q); sp = sum(p.values()); sq = sum(q.values()); m = 0.0
            for k in ks:
                a = p.get(k, 0) / sp; b = q.get(k, 0) / sq; c = (a + b) / 2
                if a: m += 0.5 * a * math.log2(a / c)
                if b: m += 0.5 * b * math.log2(b / c)
            return m
        obs_l, obs_r, null_l, null_r = [], [], [], []
        rng = random.Random(11)
        for s, d in twin.items():
            idx_q, idx_o = d['qo'], d['o']
            lq = Counter(ps[i][0] for i in idx_q); lo = Counter(ps[i][0] for i in idx_o)
            rq = Counter(ps[i + 1][1] for i in idx_q if i + 1 < len(ps))
            ro = Counter(ps[i + 1][1] for i in idx_o if i + 1 < len(ps))
            obs_l.append(jsd(lq, lo)); obs_r.append(jsd(rq, ro))
            for _ in range(50):
                allidx = idx_q + idx_o
                rng.shuffle(allidx)
                a = Counter(ps[i][0] for i in allidx[:len(idx_q)])
                b = Counter(ps[i][0] for i in allidx[len(idx_q):])
                null_l.append(jsd(a, b))
                a2 = Counter(ps[i + 1][1] for i in allidx[:len(idx_q)] if i + 1 < len(ps))
                b2 = Counter(ps[i + 1][1] for i in allidx[len(idx_q):] if i + 1 < len(ps))
                null_r.append(jsd(a2, b2))
        R['jsd'] = dict(n_twins=len(twin),
                        left=sum(obs_l) / len(obs_l), left_null=sum(null_l) / len(null_l),
                        right=sum(obs_r) / len(obs_r), right_null=sum(null_r) / len(null_r))
        res[tag] = R
    print(json.dumps(res, indent=1, default=str))


if __name__ == '__main__':
    main()
