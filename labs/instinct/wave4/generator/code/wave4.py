#!/usr/bin/env python3
"""Wave 4: a generator built only from the laws that survived verification.

One algorithm, two corpora (Voynich Currier B prose, and Caesar's Gallic Wars
as a natural-language control).  Every parameter is *measured* from the
training corpus; nothing is tuned against the metric table.  There is no
round loop.

Rules implemented (each one is a branch finding, not a knob):
  R1  whole-word table drawn from the training corpus (a codebook, not a
      character process);
  R2  boundary phonotactics: P(first two letters | final letter of the
      previous word), which is the boundary-MI law and contains the
      -y -> qo- sandhi rule as its strongest cell;
  R3  line filling: a line has a width budget from the corpus's own
      line-width distribution and a measured stopping hazard;
  R4  line-final endings: the ending classes the corpus enriches at line
      ends are boosted when the line is being closed;
  R5  section and register: section-conditioned word frequencies, a per-page
      draw of the register ending share (-edy for Voynich) from the
      corpus's own page distribution, and a per-page letter mix whose
      spread is measured from the corpus;
  R6  rare-type inventory (optional): types at or below the hapax band are
      spent once each instead of being resampled, which is the branch's
      finding that a stationary draw under-produces the type inventory.

Usage:
  python3 wave4.py all            # run every experiment, write data/*.json
  python3 wave4.py <experiment>   # run one
"""
import argparse
import bisect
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
import vparse
import vmetrics as VM

MERGE = VM.MERGE


# --------------------------------------------------------------------------
# corpora
# --------------------------------------------------------------------------

def f2(w):
    return w[:2] if len(w) >= 2 else w


def voynich_corpora(zl_path, it_path, min_page_tokens=40):
    """Currier B prose lines, keyed by page, from two transcriptions.

    Page metadata (Currier language, section, quire, hand) is taken from ZL3b's
    own header block and applied to IT2a by page id, because IT2a carries no
    Currier comment lines.
    """
    zpages, order = vparse.parse(zl_path)
    meta = {k: dict(lang=p['lang'], section=p['illus'], quire=p['quire'],
                    hand=p['hand']) for k, p in zpages.items()}

    def build(pages, meta_map):
        out = {}
        for k, p in pages.items():
            m = meta_map.get(k, {})
            if m.get('lang') != 'B':
                continue
            lines = [l['words'] for l in p['lines'] if l['typ'] == 'P' and l['words']]
            if not lines:
                continue
            out[k] = dict(page=k, section=m.get('section'), quire=m.get('quire'),
                          hand=m.get('hand'), lines=lines,
                          tokens=sum(len(x) for x in lines))
        return out

    B = build(zpages, meta)
    ipages, _ = vparse.parse(it_path)
    I = build(ipages, meta)
    return B, I


def latin_corpus(paths, min_page_tokens=40):
    """Caesar, The Latin Library: paragraph = 'page', sentence = 'line'."""
    import re
    pages = {}
    for bi, path in enumerate(paths, 1):
        html = open(path, encoding='utf-8', errors='replace').read()
        body = html.split('<body', 1)[1] if '<body' in html else html
        body = re.sub(r'(?is)<script.*?</script>', '', body)
        paras = re.findall(r'(?is)<p[^>]*>(.*?)</p>', body)
        for pi, para in enumerate(paras):
            txt = re.sub(r'<[^>]+>', ' ', para)
            txt = re.sub(r'\[[^\]]*\]', ' ', txt)      # editorial brackets
            txt = re.sub(r'\d+', ' ', txt)             # chapter/verse numbers
            txt = txt.replace('\t', ' ')
            if len(txt.split()) < 20:
                continue
            sents = re.split(r'(?<=[.!?;])\s+', txt)
            lines = []
            for s in sents:
                ws = [w.lower() for w in re.findall(r'[A-Za-z]+', s)]
                if ws:
                    lines.append(ws)
            if not lines:
                continue
            key = 'lib%d.ch%02d' % (bi, pi)
            pages[key] = dict(page=key, section='lib%d' % bi,
                              quire='lib%d' % bi, hand=None, lines=lines,
                              tokens=sum(len(x) for x in lines))
    return pages


# --------------------------------------------------------------------------
# the generator
# --------------------------------------------------------------------------

class RuleGen:
    """Rule-built generator.  All parameters measured from `train` pages."""

    def __init__(self, train, seed=0, reg_end='edy', endings_n=6,
                 alpha_b=5.0, alpha_sec=200.0, alpha_start=20.0,
                 inventory=True, rare_max=3, sigma_letter=None, verbose=False):
        self.rng = random.Random(seed)
        self.reg_end = reg_end
        self.endings_n = endings_n
        self.alpha_b = alpha_b
        self.alpha_sec = alpha_sec
        self.alpha_start = alpha_start
        self.inventory = inventory
        self.rare_max = rare_max
        self.verbose = verbose

        lines = []           # (page, section, [words])
        page_words = defaultdict(list)
        for k, p in train.items():
            for L in p['lines']:
                if L:
                    lines.append((k, p['section'], L))
                    page_words[k].extend(L)
        self.lines = lines
        self.page_words = page_words

        allw = [w for _, _, L in lines for w in L]
        self.cnt = Counter(allw)
        self.N = len(allw)
        self.pg = {w: c / self.N for w, c in self.cnt.items()}
        self.vocab = sorted(self.cnt)
        self.letters = sorted(set(''.join(self.vocab)))

        # section-conditioned counts
        self.sec_cnt = defaultdict(Counter)
        for _, s, L in lines:
            self.sec_cnt[s].update(L)
        self.sec_tot = {s: sum(c.values()) for s, c in self.sec_cnt.items()}

        # R2: boundary phonotactics
        self.pf2 = Counter()
        for w in allw:
            self.pf2[f2(w)] += 1
        self.pf2 = {k: v / self.N for k, v in self.pf2.items()}
        self.cLf2 = Counter()
        self.cL = Counter()
        self.start = Counter()
        for _, _, L in lines:
            self.start[f2(L[0])] += 1
            for a, b in zip(L, L[1:]):
                key = (a[-1], f2(b))
                self.cLf2[key] += 1
                self.cL[key] += 1
        self.nstart = sum(self.start.values())

        # R3: line width budget and stopping hazard
        self.widths = []
        self.hz = defaultdict(lambda: [0, 0])   # R -> [n_last, n_total]
        self.lastlen = defaultdict(Counter)
        for _, _, L in lines:
            W = sum(len(w) for w in L) + len(L) - 1
            self.widths.append(W)
            used = 0
            for i, w in enumerate(L):
                R = W - used
                is_last = (i == len(L) - 1)
                self.hz[R][0] += is_last
                self.hz[R][1] += 1
                if is_last:
                    self.lastlen[min(R, 10)][len(w)] += 1
                used += len(w) + 1
        self.width_mean = statistics.mean(self.widths)
        pmeans = []
        pwithin = []
        for k, _, _ in [(k, None, None) for k in page_words]:
            pass
        by_page = defaultdict(list)
        for k, _, L in lines:
            by_page[k].append(sum(len(w) for w in L) + len(L) - 1)
        for k, v in by_page.items():
            if len(v) >= 5:
                pmeans.append(statistics.mean(v))
                pwithin.append(statistics.pstdev(v))
        self.width_page_sd = statistics.pstdev(pmeans) if len(pmeans) > 2 else 0.0
        self.width_line_sd = statistics.mean(pwithin) if pwithin else 0.0

        # R4: line-final endings, measured
        lf, base = VM.line_final_ending_rates([L for _, _, L in lines],
                                              tuple(self._ending_pool()))
        cand = []
        for e, (rate, n) in lf.items():
            if n >= 30 and rate == rate:
                cand.append((rate, e, n))
        cand.sort(reverse=True)
        self.endings = [(e, rate) for rate, e, n in cand[:endings_n]]
        self.lf_baseline = base
        self.lf_rates = {e: lf[e][0] for _, e, n in cand[:endings_n]}

        # R4b: position-conditioned codebook (line-final vs mid-line), measured lift
        self.cnt_lf = Counter()
        self.cnt_ml = Counter()
        self.n_ww = Counter()
        for _, _, L in lines:
            if not L:
                continue
            self.cnt_lf[L[-1]] += 1
            for w in L[:-1]:
                self.cnt_ml[w] += 1
            for a, b in zip(L, L[1:]):
                if a == b:
                    self.n_ww[a] += 1
        self.N_lf = sum(self.cnt_lf.values())
        self.N_ml = sum(self.cnt_ml.values())
        a_lf = 0.02 * self.N_lf
        a_ml = 0.02 * self.N_ml
        self.p_lf = {w: (self.cnt_lf.get(w, 0) + a_lf * self.pg[w]) / (self.N_lf + a_lf)
                     for w in self.vocab}
        self.p_ml = {w: (self.cnt_ml.get(w, 0) + a_ml * self.pg[w]) / (self.N_ml + a_ml)
                     for w in self.vocab}
        # R2b: self-transition (the sandhi self-compatibility loop), measured
        self.alpha_rep = 20.0
        n_pairs = sum(len(L) - 1 for _, _, L in lines if L)
        self.pi_global = sum(self.n_ww.values()) / n_pairs if n_pairs else 0.0
        self.self_rep = {}
        for w in self.vocab:
            self.self_rep[w] = ((self.n_ww.get(w, 0) + self.alpha_rep * self.pi_global) /
                                (self.cnt[w] + self.alpha_rep))

        # R5a: register ending share per page, within section
        self.reg_by_sec = defaultdict(list)
        self.reg_all = []
        for k, ws in page_words.items():
            if len(ws) < 40:
                continue
            sh = VM.ending_share(ws, reg_end) if reg_end else 0.0
            self.reg_all.append(sh)
            sec = train[k]['section']
            self.reg_by_sec[sec].append(sh)
        self.rho_mean = statistics.mean(self.reg_all) if self.reg_all else 0.0

        # R5b: per-page letter mix, measured against the section profile
        sec_letter = {}
        for s, c in self.sec_cnt.items():
            cc = Counter(''.join(w * 1 for w in c.elements()))
            n = sum(cc.values())
            sec_letter[s] = {ch: v / n for ch, v in cc.items()}
        logs = defaultdict(list)
        for k, ws in page_words.items():
            if len(ws) < 40:
                continue
            cc = Counter(''.join(ws)); n = sum(cc.values())
            ref = sec_letter.get(train[k]['section']) or sec_letter.get(None, {})
            for ch, p in ref.items():
                if p >= 0.005:
                    logs[ch].append(math.log(((cc.get(ch, 0.5) / n)) / p))
        per_letter_sd = [statistics.pstdev(v) for v in logs.values() if len(v) >= 10]
        self.sigma_letter_measured = statistics.median(per_letter_sd) if per_letter_sd else 0.0
        self.sigma_letter = (self.sigma_letter_measured if sigma_letter is None
                             else sigma_letter)

        # R6: rare-type inventory
        self.rare_types = [w for w in self.vocab if self.cnt[w] <= rare_max]
        self.rare = [w for w in self.rare_types for _ in range(self.cnt[w])]
        n_mid = max(1, self.N - self.N_lf)
        self.p_rare = len(self.rare) / n_mid
        self._rare_used = set()

    def _ending_pool(self):
        ends = Counter()
        for w in self.vocab:
            for L in (2, 3):
                if len(w) > L:
                    ends[w[-L:]] += self.cnt[w]
        return [e for e, c in ends.most_common(40) if c >= 100]

    # ---- boundary weights -------------------------------------------------
    def _hazard(self, R):
        hb = self.hz.get(R)
        if hb and hb[1] >= 20:
            return hb[0] / hb[1]
        if R <= 2:
            return 0.95
        if R <= 6:
            return 0.35
        return 0.0

    def _cond(self, prev_last, key):
        """P(first two letters | final letter of the previous word), smoothed."""
        p = self.pf2.get(key, 0.0)
        if p <= 0:
            return 0.0
        return (self.cLf2.get((prev_last, key), 0) + self.alpha_b * p) / \
               (self.cL.get(prev_last, 0) + self.alpha_b)

    def _cond_start(self, key):
        p = self.pf2.get(key, 0.0)
        if p <= 0:
            return 0.0
        return (self.start.get(key, 0) + self.alpha_start * p) / \
               (self.nstart + self.alpha_start)

    def _draw_lastlen(self, R):
        lb = self.lastlen.get(min(R, 10))
        if not lb or sum(lb.values()) < 20:
            return None
        rng = self.rng
        lens = sorted(lb)
        t = sum(lb.values())
        x = rng.random() * t
        acc = 0
        for L in lens:
            acc += lb[L]
            if acc >= x:
                return L
        return lens[-1]

    def _ending_boost(self, w):
        for e, rate in self.endings:
            if w.endswith(e):
                return (rate / self.lf_baseline) if self.lf_baseline else 1.0
        return 1.0

    # ---- page generation --------------------------------------------------
    def gen_page(self, section, n_tokens, n_lines=None):
        rng = self.rng
        page_margin = rng.gauss(self.width_mean, self.width_page_sd)
        self._w = lambda: min(95, max(6, rng.gauss(page_margin, self.width_line_sd)))
        pool = self.reg_by_sec.get(section) or self.reg_all or [0.0]
        rho = rng.choice(pool) if self.reg_end else 0.0
        eps = {c: rng.gauss(0.0, self.sigma_letter) for c in self.letters}
        nsec = self.sec_tot.get(section, 0)
        sc = self.sec_cnt.get(section) or Counter()
        reg_mult = (rho / self.rho_mean) if (self.reg_end and self.rho_mean > 0) else 1.0
        common = {}
        for w in self.vocab:
            f = (sc.get(w, 0) + self.alpha_sec * self.pg[w]) / \
                ((nsec + self.alpha_sec) * self.pg[w])
            if self.reg_end and w.endswith(self.reg_end):
                f *= reg_mult
            s = 0.0
            for ch in w:
                s += eps.get(ch, 0.0)
            common[w] = f * math.exp(s)
        pw_ml = {w: self.p_ml[w] * common[w] for w in self.vocab}
        pw_lf = {w: self.p_lf[w] * common[w] for w in self.vocab}

        def build(pw, words):
            g = defaultdict(list)
            for w in words:
                g[f2(w)].append(w)
            keys = sorted(g)
            tot = []
            within = {}
            for k in keys:
                lst = g[k]
                cum = []
                t = 0.0
                for w in lst:
                    t += pw[w]
                    cum.append(t)
                within[k] = (lst, cum, t)
                tot.append(t)
            return keys, np.array(tot, dtype=float), within

        rare_set = set(self.rare) if self.inventory else set()
        fkeys, ftot, fwithin = build(pw_ml, [w for w in self.vocab if w not in rare_set])
        fkidx = {k: i for i, k in enumerate(fkeys)}
        ftotd = {k: fwithin[k][2] for k in fkeys}
        if self.inventory:
            avail = [w for w in self.rare if w not in self._rare_used]
            rkeys, rtot, rwithin = build(pw_ml, avail)
        else:
            rkeys, rtot, rwithin = [], np.zeros(0), {}
        lkeys, ltot, lwithin = build(pw_lf, self.vocab)
        lkidx = {k: i for i, k in enumerate(lkeys)}

        states = list(self.letters) + ['^']
        cond = {}
        for st in states:
            if st == '^':
                cf = np.array([self._cond_start(k) for k in fkeys])
                cr = np.array([self._cond_start(k) for k in rkeys]) if len(rkeys) else np.zeros(0)
                cl = np.array([self._cond_start(k) for k in lkeys])
            else:
                cf = np.array([self._cond(st, k) for k in fkeys])
                cr = np.array([self._cond(st, k) for k in rkeys]) if len(rkeys) else np.zeros(0)
                cl = np.array([self._cond(st, k) for k in lkeys])
            cond[st] = (cf, cr, cl)

        lf_by_len = defaultdict(list)
        for k in lkeys:
            for w in lwithin[k][0]:
                lf_by_len[len(w)].append((k, w))

        def pick_group(st, use_rare):
            if use_rare:
                v = cond[st][1] * (rtot > 0)
                keys = rkeys
            else:
                v = cond[st][0]
                keys = fkeys
            sv = v.sum()
            if sv <= 0:
                return None, use_rare
            cum = np.cumsum(v)
            i = int(np.searchsorted(cum, rng.random() * sv))
            if i >= len(keys):
                i = len(keys) - 1
            return keys[i], use_rare

        def pick_within(k, use_rare):
            lst, cum, t = (rwithin if use_rare else fwithin)[k]
            if not lst or t <= 0:
                return None
            i = bisect.bisect_left(cum, rng.random() * t)
            if i >= len(lst):
                i = len(lst) - 1
            return lst[i]

        def remove_rare(k, w):
            lst, cum, t = rwithin[k]
            lst.remove(w)
            cum2 = []
            s = 0.0
            for x in lst:
                s += pw_ml[x]
                cum2.append(s)
            rwithin[k] = (lst, cum2, s)
            rtot[rkeys.index(k)] = s
            self._rare_used.add(w)

        def self_prob(w, prev_state):
            base = self.self_rep.get(w, 0.0)
            k = f2(w)
            if k in ftotd and ftotd[k] > 0:
                implied = self._cond(prev_state, k) * pw_ml[w] / ftotd[k]
            else:
                implied = 0.0
            return max(0.0, base - implied)

        out_lines = []
        produced = 0
        W = int(round(self._w()))
        used = 0
        cur = []
        prev = '^'
        guard = 0
        while produced < n_tokens and guard < 500000:
            guard += 1
            R = W - used
            if R < 1:
                if cur:
                    out_lines.append(cur)
                cur = []
                prev = '^'
                used = 0
                W = int(round(self._w()))
                continue
            last = rng.random() < self._hazard(R)
            w = None
            if last:
                Lwant = self._draw_lastlen(R)
                cvec = cond[prev][2]
                if Lwant is not None:
                    pool_words = [(k, ww) for (k, ww) in lf_by_len.get(Lwant, []) if len(ww) <= R]
                else:
                    pool_words = []
                if not pool_words:
                    pool_words = [(k, ww) for L in range(1, R + 1)
                                  for (k, ww) in lf_by_len.get(L, [])]
                scored = []
                for k, ww in pool_words:
                    scored.append((ww, pw_lf[ww] * cvec[lkidx[k]]))
                if not scored:
                    if cur:
                        out_lines.append(cur)
                    cur = []
                    prev = '^'
                    used = 0
                    W = int(round(self._w()))
                    continue
                t = sum(x[1] for x in scored)
                x = rng.random() * t
                acc = 0.0
                for ww, v in scored:
                    acc += v
                    if acc >= x:
                        w = ww
                        break
                if w is None:
                    w = scored[-1][0]
            else:
                if cur and prev != '^' and rng.random() < self.self_rep.get(cur[-1], 0.0) \
                        and len(cur[-1]) <= R + 3:
                    w = cur[-1]
                    cur.append(w)
                    produced += 1
                    used += len(w) + 1
                    continue
                for _ in range(4):
                    use_rare = bool(self.inventory and len(rkeys) and rng.random() < self.p_rare)
                    k, israre = pick_group(prev, use_rare)
                    if k is None:
                        continue
                    ww = pick_within(k, israre)
                    if ww is None:
                        continue
                    if len(ww) <= R + 3:
                        if cur and ww == cur[-1]:
                            continue
                        w = ww
                        if israre:
                            remove_rare(k, ww)
                        break
                if w is None:
                    if cur:
                        out_lines.append(cur)
                    cur = []
                    prev = '^'
                    used = 0
                    W = int(round(self._w()))
                    continue
            cur.append(w)
            produced += 1
            used += len(w) + 1
            prev = w[-1]
            if last:
                out_lines.append(cur)
                cur = []
                prev = '^'
                used = 0
                W = int(round(self._w()))
        if cur:
            out_lines.append(cur)
        flat = [w for L in out_lines for w in L]
        if len(flat) > n_tokens:
            keep = []
            n = 0
            for L in out_lines:
                if n + len(L) <= n_tokens:
                    keep.append(L)
                    n += len(L)
                else:
                    take = n_tokens - n
                    if take > 0:
                        keep.append(L[:take])
                        n += take
                    break
            out_lines = keep
        return out_lines

    def gen_corpus(self, layout):
        self._rare_used = set()
        out = {}
        for page, section, nt in layout:
            out[page] = self.gen_page(section, nt)
        return out


# --------------------------------------------------------------------------
# discriminative test (the branch's 15-feature page classifier)
# --------------------------------------------------------------------------

def page_features(ws, merge=True):
    f = VM.mrg if merge else (lambda w: w)
    m = [f(w) for w in ws]
    s = ' '.join(m)
    letters = s.replace(' ', '')
    c = Counter(m)
    n = len(m)
    L = [len(w) for w in m]
    bigr = Counter(letters[i:i + 2] for i in range(len(letters) - 1))
    ld = Counter(L)
    alpha = sorted(set(letters))
    types = list(c)

    def ent(cc):
        N = sum(cc.values())
        return -sum((v / N) * math.log2(v / N) for v in cc.values())
    return [VM.H2_boundary(m),
            -ent(Counter(letters)),
            len(c) / n, float(np.mean(L)), float(np.std(L)),
            VM.mpd(types, alpha),
            sum(1 for v in c.values() if v == 1) / len(c),
            sum(v for _, v in c.most_common(10)) / n,
            len(bigr) / len(letters), -ent(ld),
            float(np.mean([w.count('y') for w in m])),
            sum(1 for w in m if w.startswith('q')) / n,
            float(np.mean([len(set(w)) / len(w) for w in m])),
            sum(1 for i in range(1, len(m)) if m[i] == m[i - 1]) / n,
            float(np.std([c[w] for w in m]))]


FEATURE_NAMES = ['H2_boundary', 'H1_letters', 'TTR', 'mean_len', 'sd_len',
                 'MPD_page', 'hapax_share', 'top10_share', 'bigram_per_char',
                 'len_entropy', 'mean_y_per_word', 'q_share', 'glyph_variety',
                 'lag1_repeat', 'count_sd']


def logreg(Xtr, ytr, Xte, iters=4000, lr=0.1, l2=1e-3):
    mu = Xtr.mean(0); sd = Xtr.std(0) + 1e-9
    A = (Xtr - mu) / sd; B = (Xte - mu) / sd
    w = np.zeros(A.shape[1]); b = 0.0
    for _ in range(iters):
        p = 1 / (1 + np.exp(-(A @ w + b)))
        w -= lr * (A.T @ (p - ytr) / len(ytr) + l2 * w)
        b -= lr * np.mean(p - ytr)
    return 1 / (1 + np.exp(-(B @ w + b))), w


def auc(sc, y):
    pos = sc[y == 1]; neg = sc[y == 0]
    return float(np.mean((pos[:, None] > neg[None, :]) + 0.5 * (pos[:, None] == neg[None, :])))


def auc_test(real_pages, gen_pages, groups, merge=True, seed=31):
    """5-fold quire-held-out logistic regression, real vs generated pages."""
    np.random.seed(seed)
    keys = [k for k in real_pages if k in gen_pages and len(real_pages[k]) >= 40]
    X = []; y = []; g = []
    for k in keys:
        X.append(page_features(real_pages[k], merge)); y.append(1); g.append(groups[k])
        X.append(page_features(gen_pages[k], merge)); y.append(0); g.append(groups[k])
    X = np.array(X); y = np.array(y); g = np.array(g)
    uq = sorted(set(g.tolist()))
    rng = np.random.RandomState(seed)
    perm = rng.permutation(len(uq))
    sc = np.zeros(len(y))
    for f in np.array_split(perm, min(5, len(uq))):
        te = np.isin(g, [uq[i] for i in f])
        sc[te], w = logreg(X[~te], y[~te], X[te])
    pooled = auc(sc, y)
    single = {}
    for i, nm in enumerate(FEATURE_NAMES):
        a = auc(X[:, i], y)
        single[nm] = round(max(a, 1 - a), 4)
    return dict(pooled=round(pooled, 4), single_feature_auc=single,
                n_pages=len(keys), weights=None)


def halfsplit_sanity(real_pages, groups, seed=7):
    """Same page, two random halves: the test's floor, should sit near 0.5."""
    np.random.seed(seed)
    rng = random.Random(seed)
    X = []; y = []; g = []
    for k, ws in real_pages.items():
        if len(ws) < 80:
            continue
        idx = list(range(len(ws))); rng.shuffle(idx)
        h = len(ws) // 2
        X.append(page_features([ws[i] for i in idx[:h]])); y.append(1); g.append(groups[k])
        X.append(page_features([ws[i] for i in idx[h:]])); y.append(0); g.append(groups[k])
    X = np.array(X); y = np.array(y); g = np.array(g)
    uq = sorted(set(g.tolist())); rng2 = np.random.RandomState(seed)
    perm = rng2.permutation(len(uq)); sc = np.zeros(len(y))
    for f in np.array_split(perm, min(5, len(uq))):
        te = np.isin(g, [uq[i] for i in f])
        sc[te], _ = logreg(X[~te], y[~te], X[te])
    return dict(pooled=round(auc(sc, y), 4), n_pages=len(X) // 2)


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------

def lines_of(pages):
    out = []
    for k in sorted(pages):
        for L in pages[k]['lines']:
            if L:
                out.append(L)
    return out


def pages_of(pages):
    return {k: [w for L in v['lines'] for w in L] for k, v in pages.items()}


def layout_of(pages):
    return [(k, v['section'], v['tokens']) for k in sorted(pages) for v in [pages[k]]]


def metrics_block(pages, endings=('am', 'ry', 'om', 'ly', 'an', 'ls')):
    lines = lines_of(pages)
    pg = pages_of(pages)
    return VM.summarise(lines, endings=endings, pages=pg)


def gen_metrics(genlines, endings=('am', 'ry', 'om', 'ly', 'an', 'ls')):
    lines = [L for k in sorted(genlines) for L in genlines[k] if L]
    pg = {k: [w for L in v for w in L] for k, v in genlines.items()}
    return VM.summarise(lines, endings=endings, pages=pg)


def iid_null(pages, seed=5):
    """i.i.d. draw from the same word table in the same line structure."""
    rng = random.Random(seed)
    pool = [w for L in lines_of(pages) for w in L]
    out = {}
    for k in sorted(pages):
        out[k] = []
        for L in pages[k]['lines']:
            if L:
                out[k].append([rng.choice(pool) for _ in L])
    return out


def jsonable(o):
    if isinstance(o, dict):
        return {str(k): jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [jsonable(v) for v in o]
    if isinstance(o, float):
        if o != o or o in (float('inf'), float('-inf')):
            return None
        return round(o, 6)
    return o


def save(name, obj):
    d = os.path.abspath(os.path.join(HERE, '..', 'data'))
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name)
    with open(p, 'w') as fh:
        json.dump(jsonable(obj), fh, indent=1, sort_keys=True)
    print('wrote', p)
    return p


def fit_sigma_letter(train, target_tvd, seed=0, n_pages=10, verbose=False):
    """Moment fit: choose the per-page letter-mix spread that reproduces the
    corpus's own mean page-vs-corpus letter TVD.  Two probe runs, linear solve.
    """
    layout = layout_of(train)[:n_pages]
    probes = []
    for sig in (0.0, 0.6):
        g = RuleGen(train, seed=seed, sigma_letter=sig)
        gen = {}
        for page, section, nt in layout:
            gen[page] = g.gen_page(section, nt)
        m = gen_metrics(gen)
        probes.append((sig, m['page_letter_tvd']))
    (s0, t0), (s1, t1) = probes
    if t1 - t0 <= 1e-9:
        sig = 0.3
    else:
        sig = s0 + (target_tvd - t0) * (s1 - s0) / (t1 - t0)
    sig = max(0.0, min(1.5, sig))
    if verbose:
        print('  sigma probe: %s -> fitted %.3f (target TVD %.4f)' % (probes, sig, target_tvd))
    return sig, probes


def auc_test_multi(real_pages, gen_pages, groups, merge=True, n_splits=20, seed0=31):
    """Same test, repeated over n_splits random fold assignments: mean +- sd."""
    keys = [k for k in real_pages if k in gen_pages and len(real_pages[k]) >= 40]
    X = []; y = []; g = []
    for k in keys:
        X.append(page_features(real_pages[k], merge)); y.append(1); g.append(groups[k])
        X.append(page_features(gen_pages[k], merge)); y.append(0); g.append(groups[k])
    X = np.array(X); y = np.array(y); g = np.array(g)
    uq = sorted(set(g.tolist()))
    vals = []
    for s in range(n_splits):
        rng = np.random.RandomState(seed0 + s)
        perm = rng.permutation(len(uq))
        sc = np.zeros(len(y))
        for f in np.array_split(perm, min(5, len(uq))):
            te = np.isin(g, [uq[i] for i in f])
            sc[te], _ = logreg(X[~te], y[~te], X[te])
        vals.append(auc(sc, y))
    single = {}
    for i, nm in enumerate(FEATURE_NAMES):
        a = auc(X[:, i], y)
        single[nm] = round(max(a, 1 - a), 4)
    return dict(mean=round(float(np.mean(vals)), 4), sd=round(float(np.std(vals)), 4),
                min=round(float(np.min(vals)), 4), max=round(float(np.max(vals)), 4),
                n_splits=n_splits, n_pages=len(keys),
                single_feature_auc=single)


def halfsplit_sanity_multi(real_pages, groups, n=20, seed0=101):
    vals = [halfsplit_sanity(real_pages, groups, seed=seed0 + i)['pooled'] for i in range(n)]
    return dict(mean=round(float(np.mean(vals)), 4), sd=round(float(np.std(vals)), 4),
                values=vals)
