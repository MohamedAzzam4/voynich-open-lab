#!/usr/bin/env python3
"""Wave 6 lane A: what the corpus-level test is actually detecting.

The instrument is wave 5 lane B's (`wave5/discriminator/corpus_disc.py`), used
here unchanged: same thirteen corpus-level features, same real-corpus-pair
bands, same three-band tolerance.  What this file adds is a generator whose
word-choice policy is a plug, so a policy can be changed one at a time while
the arrangement machinery (line widths, stopping hazard, boundary
phonotactics, position codebook, register ending, per-page letter mix) stays
byte-for-byte the same object.

Nothing here is a decipherment.  No policy says what a word means.
"""
import math
import os
import random
import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.abspath(os.path.join(HERE, '..', '..', '..'))       # labs/instinct
W4 = os.path.join(LAB, 'wave4', 'generator', 'code')
W5D = os.path.join(LAB, 'wave5', 'discriminator')
for p in (W4, W5D):
    if p not in sys.path:
        sys.path.insert(0, p)
import vparse                       # noqa: E402
import vmetrics as VM               # noqa: E402
import wave4 as W                   # noqa: E402
import run_experiments as RE        # noqa: E402
import corpus_disc as CD            # noqa: E402


def f2(w):
    return w[:2] if len(w) >= 2 else w


# ---------------------------------------------------------------------------
# the arrangement machinery: wave 4's rules R2-R5, with a pluggable word policy
# ---------------------------------------------------------------------------

class ArrGen:
    """Wave-4 arrangement rules, with the word-choice policy as a parameter.

    The measured parameters are the wave-4 ones (alpha_b 5, alpha_start 20, the
    2 per cent position prior, alpha_rep 20, the hazard and last-length tables,
    the page-margin and line-width spreads, the register-ending share, the
    per-page letter-mix spread).  `policy` decides only which word is drawn.
    """

    def __init__(self, train, seed=0, policy='inventory', reg_end='edy',
                 alpha_b=5.0, alpha_sec=200.0, alpha_start=20.0, rare_max=3,
                 sigma_letter=None, topic_alpha=None, reuse_boost=0.0,
                 phrase_stock=None, sec_override=None, localise=False,
                 stock_scale=1.0, verbose=False):
        self.rng = random.Random(seed)
        self.nprng = np.random.RandomState(seed + 7717)
        self.policy = policy
        self.reg_end = reg_end
        self.alpha_b = alpha_b
        self.alpha_sec = alpha_sec
        self.alpha_start = alpha_start
        self.rare_max = rare_max
        self.topic_alpha = topic_alpha
        self.reuse_boost = reuse_boost
        self.phrase_stock = phrase_stock          # dict tuple3 -> multiplicity
        self.localise = localise
        self.stock_scale = stock_scale
        self.use_stock = bool(phrase_stock)
        self.verbose = verbose

        lines = []
        page_words = defaultdict(list)
        for k in sorted(train):
            p = train[k]
            for L in p['lines']:
                if L:
                    lines.append((k, p['section'], L))
                    page_words[k].extend(L)
        self.train = train
        self.lines = lines
        self.page_words = page_words

        allw = [w for _, _, L in lines for w in L]
        self.cnt = Counter(allw)
        self.N = len(allw)
        self.vocab = sorted(self.cnt)
        self.V = len(self.vocab)
        self.idx = {w: i for i, w in enumerate(self.vocab)}
        self.cntv = np.array([self.cnt[w] for w in self.vocab], dtype=float)
        self.pg = self.cntv / self.N
        self.lens = np.array([len(w) for w in self.vocab], dtype=int)

        # letter index for the per-page letter-mix layer
        self.letters = sorted(set(''.join(self.vocab)))
        self.lidx = {c: i for i, c in enumerate(self.letters)}
        wl = np.zeros((self.V, len(self.letters)))
        for i, w in enumerate(self.vocab):
            for c in w:
                wl[i, self.lidx[c]] += 1
        self.wletter = wl

        # section tables
        self.sec_cnt = defaultdict(Counter)
        for _, s, L in lines:
            self.sec_cnt[s].update(L)
        self.sec_tot = {s: sum(c.values()) for s, c in self.sec_cnt.items()}
        if sec_override is not None:
            self.sec_cnt = defaultdict(Counter, sec_override)

        # R2: boundary phonotactics, indexed by (last letter, first-two group)
        self.pf2 = Counter()
        for w in allw:
            self.pf2[f2(w)] += 1
        self.pf2 = {k: v / self.N for k, v in self.pf2.items()}
        self.groups = sorted({f2(w) for w in self.vocab})
        self.gidx_of = {g: i for i, g in enumerate(self.groups)}
        self.wg = np.array([self.gidx_of[f2(w)] for w in self.vocab])
        self.G = len(self.groups)
        self.gwords = [np.where(self.wg == gi)[0] for gi in range(self.G)]
        self.cLf2 = Counter()
        self.cL = Counter()
        self.start = Counter()
        for _, _, L in lines:
            self.start[f2(L[0])] += 1
            for a, b in zip(L, L[1:]):
                self.cLf2[(a[-1], f2(b))] += 1
                self.cL[(a[-1])] += 1
        self.nstart = sum(self.start.values())

        # R3: widths, hazard, last-word length
        self.widths = []
        self.hz = defaultdict(lambda: [0, 0])
        self.lastlen = defaultdict(Counter)
        by_page = defaultdict(list)
        for _, _, L in lines:
            wdt = sum(len(w) for w in L) + len(L) - 1
            self.widths.append(wdt)
            used = 0
            for i, w in enumerate(L):
                R = wdt - used
                self.hz[R][0] += (i == len(L) - 1)
                self.hz[R][1] += 1
                if i == len(L) - 1:
                    self.lastlen[min(R, 10)][len(w)] += 1
                used += len(w) + 1
        self.width_mean = statistics.mean(self.widths)
        pmeans, pwithin = [], []
        bp = defaultdict(list)
        for k, _, L in lines:
            bp[k].append(sum(len(w) for w in L) + len(L) - 1)
        for k, v in bp.items():
            if len(v) >= 5:
                pmeans.append(statistics.mean(v))
                pwithin.append(statistics.pstdev(v))
        self.width_page_sd = statistics.pstdev(pmeans) if len(pmeans) > 2 else 0.0
        self.width_line_sd = statistics.mean(pwithin) if pwithin else 0.0

        # R4b: position-conditioned codebook
        cnt_lf = Counter()
        cnt_ml = Counter()
        n_ww = Counter()
        for _, _, L in lines:
            cnt_lf[L[-1]] += 1
            for w in L[:-1]:
                cnt_ml[w] += 1
            for a, b in zip(L, L[1:]):
                if a == b:
                    n_ww[a] += 1
        self.N_lf = sum(cnt_lf.values())
        self.N_ml = sum(cnt_ml.values())
        a_lf = 0.02 * self.N_lf
        a_ml = 0.02 * self.N_ml
        self.p_lf = np.array([(cnt_lf.get(w, 0) + a_lf * self.pg[i]) / (self.N_lf + a_lf)
                              for i, w in enumerate(self.vocab)])
        self.p_ml = np.array([(cnt_ml.get(w, 0) + a_ml * self.pg[i]) / (self.N_ml + a_ml)
                              for i, w in enumerate(self.vocab)])

        # R2b: self-transition
        n_pairs = sum(max(0, len(L) - 1) for _, _, L in lines)
        pi_global = sum(n_ww.values()) / n_pairs if n_pairs else 0.0
        alpha_rep = 20.0
        self.self_rep = np.array([(n_ww.get(w, 0) + alpha_rep * pi_global) /
                                  (self.cnt[w] + alpha_rep) for w in self.vocab])

        # R5a: register ending share per page
        self.reg_by_sec = defaultdict(list)
        self.reg_all = []
        for k, ws in page_words.items():
            if len(ws) < 40:
                continue
            sh = VM.ending_share(ws, reg_end) if reg_end else 0.0
            self.reg_all.append(sh)
            self.reg_by_sec[train[k]['section']].append(sh)
        self.rho_mean = statistics.mean(self.reg_all) if self.reg_all else 0.0

        # R5b: per-page letter mix spread (measured, then optionally pinned)
        sec_letter = {}
        for s, c in self.sec_cnt.items():
            cc = Counter(''.join(w for w in c.elements()))
            n = sum(cc.values())
            sec_letter[s] = {ch: v / n for ch, v in cc.items()}
        logs = defaultdict(list)
        for k, ws in page_words.items():
            if len(ws) < 40:
                continue
            cc = Counter(''.join(ws))
            n = sum(cc.values())
            ref = sec_letter.get(train[k]['section']) or sec_letter.get(None, {})
            for ch, p in ref.items():
                if p >= 0.005:
                    logs[ch].append(math.log((cc.get(ch, 0.5) / n) / p))
        sd = [statistics.pstdev(v) for v in logs.values() if len(v) >= 10]
        self.sigma_letter_measured = statistics.median(sd) if sd else 0.0
        self.sigma_letter = self.sigma_letter_measured if sigma_letter is None else sigma_letter

        # R6: the rare band
        self.rare_mask = self.cntv <= rare_max
        self.rare_idx = np.where(self.rare_mask)[0]
        self.p_rare = float(self.cntv[self.rare_mask].sum() / max(1, self.N - self.N_lf))

        # page locality of types, by count band (measured)
        self.band_pages = defaultdict(list)
        where = defaultdict(set)
        for pi, k in enumerate(sorted(train)):
            for w in set(x for L in train[k]['lines'] for x in L):
                where[w].add(pi)
        def band(c):
            if c <= 1:
                return '1'
            if c <= 3:
                return '2-3'
            if c <= 10:
                return '4-10'
            if c <= 100:
                return '11-100'
            return '101+'
        for w, c in self.cnt.items():
            self.band_pages[band(c)].append(len(where[w]))
        self.band_pages = {b: sorted(v) for b, v in self.band_pages.items()}
        self.n_pages = len(set(k for k, _, _ in lines))

        # phrase stock (measured multiset of repeated trigram types)
        self._stock = []
        if phrase_stock:
            for t, m in phrase_stock.items():
                self._stock.extend([t] * int(m))

    # ---- measured conditional tables ------------------------------------
    def cond_matrix(self):
        """cond[state][group] for every previous-last-letter state and line start."""
        states = list(self.letters) + ['^']
        M = np.zeros((len(states), len(self.groups)))
        for si, st in enumerate(states):
            for gi, g in enumerate(self.groups):
                p = self.pf2.get(g, 0.0)
                if st == '^':
                    M[si, gi] = (self.start.get(g, 0) + self.alpha_start * p) / \
                                (self.nstart + self.alpha_start)
                else:
                    M[si, gi] = (self.cLf2.get((st, g), 0) + self.alpha_b * p) / \
                                (self.cL.get(st, 0) + self.alpha_b)
        return states, M

    def _hazard(self, R):
        hb = self.hz.get(R)
        if hb and hb[1] >= 20:
            return hb[0] / hb[1]
        if R <= 2:
            return 0.95
        if R <= 6:
            return 0.35
        return 0.0

    def _draw_lastlen(self, R):
        lb = self.lastlen.get(min(R, 10))
        if not lb or sum(lb.values()) < 20:
            return None
        lens = sorted(lb)
        t = sum(lb.values())
        x = self.rng.random() * t
        acc = 0
        for L in lens:
            acc += lb[L]
            if acc >= x:
                return L
        return lens[-1]

    # ---- per-page multiplier: section lift, register, letter mix, policy ----
    def page_common(self, section):
        rng = self.rng
        pool = self.reg_by_sec.get(section) or self.reg_all or [0.0]
        rho = rng.choice(pool) if self.reg_end else 0.0
        eps = self.nprng.normal(0.0, self.sigma_letter, len(self.letters))
        nsec = self.sec_tot.get(section, 0)
        sc = self.sec_cnt.get(section) or Counter()
        reg_mult = (rho / self.rho_mean) if (self.reg_end and self.rho_mean > 0) else 1.0
        secw = np.array([sc.get(w, 0) for w in self.vocab], dtype=float)
        f = (secw + self.alpha_sec * self.pg) / ((nsec + self.alpha_sec) * self.pg)
        if self.reg_end:
            ends = np.array([w.endswith(self.reg_end) for w in self.vocab])
            f = np.where(ends, f * reg_mult, f)
        s = self.wletter @ eps
        return f * np.exp(s)

    # ---- word policies ---------------------------------------------------
    def policy_mult(self, common, section, used_on_page):
        """The policy's multiplicative weight over the vocabulary."""
        pol = self.policy
        if pol in ('table', 'phrase'):
            return common
        if pol == 'inventory':
            m = np.where(self.rare_mask & ~self.rare_avail, 0.0, 1.0)
            return common * m
        if pol == 'multiset':
            m = np.zeros(self.V)
            nz = self._remaining > 0
            m[nz] = self._remaining[nz]
            if self.localise:
                ml = m * self._allow_vec
                if ml.sum() > 0:
                    m = ml
            return common * m
        if pol == 'topic':
            if self._topic is None:
                g = self.nprng.gamma(self.topic_alpha, 1.0, self.V)
                self._topic = g
            m = self._topic.copy()
            if self.reuse_boost and used_on_page.any():
                m[used_on_page] *= (1.0 + self.reuse_boost)
            return common * m
        if pol == 'cycle':
            m = np.zeros(self.V)
            m[self._cycle_i] = 1.0
            return m
        raise ValueError(pol)

    # ---- page generation -------------------------------------------------
    def gen_page(self, section, n_tokens):
        rng = self.rng
        states, CM = self._CM
        si = {st: i for i, st in enumerate(states)}
        page_margin = rng.gauss(self.width_mean, self.width_page_sd)

        def new_width():
            return min(95, max(6, rng.gauss(page_margin, self.width_line_sd)))

        common = self.page_common(section)
        self._topic = None
        used_on_page = np.zeros(self.V, dtype=bool)
        if self.policy == 'cycle':
            self._cycle_i = 0
        if self.policy == 'inventory':
            self._rare_used = set()
        phrase = []
        if self._stock and self.policy in ('phrase', 'multiset', 'inventory') and \
                self.use_stock:
            n_stock = int(round(len(self._stock) * n_tokens / max(1, self.N) * self.stock_scale))
            phrase = [w for t in self._stock for w in t]
            rng.shuffle(phrase)
            phrase = phrase[:3 * n_stock]

        out_lines = []
        produced = 0
        Wd = int(round(new_width()))
        used = 0
        cur = []
        prev_state = '^'
        guard = 0

        def break_line():
            nonlocal cur, prev_state, used, Wd
            if cur:
                out_lines.append(cur)
            cur = []
            prev_state = '^'
            used = 0
            Wd = int(round(new_width()))

        while produced < n_tokens and guard < 60 * n_tokens + 5000:
            guard += 1
            R = Wd - used
            if R < 1:
                break_line()
                continue
            last = rng.random() < self._hazard(R)
            if phrase and not last and self.lens[self.idx[phrase[0]]] <= R + 3 \
                    and (self.policy != 'multiset' or self._remaining[self.idx[phrase[0]]] > 0):
                j = self.idx[phrase.pop(0)]
                w = self.vocab[j]
                self._consume(j, used_on_page)
                cur.append(w)
                produced += 1
                used += len(w) + 1
                prev_state = w[-1]
                continue
            base = self.p_lf if last else self.p_ml
            wts = base * self.policy_mult(common, section, used_on_page)
            if self.policy == 'inventory' and not last and \
                    self.rare_avail.any() and rng.random() < self.p_rare:
                wts = np.where(self.rare_avail, wts, 0.0)
            if last:
                Lwant = self._draw_lastlen(R)
                mask = (self.lens == Lwant) if Lwant is not None else (self.lens <= R)
                wts = wts * CM[si[prev_state]][self.wg]
            else:
                mask = self.lens <= R + 3
            wts = np.where(mask, wts, 0.0)
            if (not last) and cur:
                wts[self.idx[cur[-1]]] = 0.0
            if wts.sum() <= 0:
                break_line()
                continue
            if (not last) and cur and prev_state != '^' and \
                    rng.random() < self.self_rep[self.idx[cur[-1]]]:
                j = self.idx[cur[-1]]
                if self.lens[j] <= R + 3:
                    w = cur[-1]
                    self._consume(j, used_on_page)
                    cur.append(w)
                    produced += 1
                    used += len(w) + 1
                    continue
            if last:
                j = self._draw_arr(wts)
            else:
                gsum = np.bincount(self.wg, weights=wts, minlength=self.G)
                gw = CM[si[prev_state]] * (gsum > 0)
                if gw.sum() <= 0:
                    break_line()
                    continue
                k = self._draw_arr(gw)
                gi = self.gwords[k]
                sub = wts[gi]
                if sub.sum() <= 0:
                    break_line()
                    continue
                j = gi[self._draw_arr(sub)]
            w = self.vocab[j]
            self._consume(j, used_on_page)
            cur.append(w)
            produced += 1
            used += len(w) + 1
            prev_state = w[-1]
            if last:
                break_line()
        if cur:
            out_lines.append(cur)
        flat = [w for L in out_lines for w in L]
        if len(flat) > n_tokens:
            keep, n = [], 0
            for L in out_lines:
                if n + len(L) <= n_tokens:
                    keep.append(L)
                    n += len(L)
                else:
                    take = n_tokens - n
                    if take > 0:
                        keep.append(L[:take])
                    break
            out_lines = keep
        return out_lines

    def _draw_arr(self, wts):
        c = np.cumsum(wts)
        t = c[-1]
        x = self.rng.random() * t
        j = int(np.searchsorted(c, x))
        if j >= len(wts):
            j = len(wts) - 1
        return j

    def _consume(self, j, used_on_page):
        used_on_page[j] = True
        if self.policy == 'inventory' and self.rare_avail[j]:
            self.rare_avail[j] = False
        elif self.policy == 'multiset':
            self._remaining[j] = max(0.0, self._remaining[j] - 1.0)
        elif self.policy == 'cycle':
            self._cycle_i = (self._cycle_i + 1) % self.V

    def assign_pages(self, pages):
        """Each type gets a set of allowed pages, drawn from the corpus's own
        measured distribution of pages-per-type within its count band."""
        rng = random.Random(self.rng.random() * 1e9)
        self._allow = {}
        self._allowed = {}
        for w in self.vocab:
            c = self.cnt[w]
            if c > self.rare_max:
                self._allowed[w] = set(pages)
                continue
            b = '1' if c <= 1 else '2-3'
            pool = self.band_pages.get(b) or [1]
            n = min(len(pages), pool[rng.randrange(len(pool))])
            self._allowed[w] = set(rng.sample(pages, n))

    def gen_corpus(self, layout):
        self._CM = self.cond_matrix()
        self._rare_used = set()
        self.rare_avail = self.rare_mask.copy()
        self._remaining = self.cntv.copy()
        self._topic = None
        if self.localise:
            self.assign_pages([p for p, _, _ in layout])
        out = {}
        for page, section, nt in layout:
            if self.localise:
                self._allow_vec = np.array([page in self._allowed[w] for w in self.vocab])
            out[page] = self.gen_page(section, nt)
        return out


# ---------------------------------------------------------------------------
# arrangement laws, for the cost table
# ---------------------------------------------------------------------------

def arrangement(lines):
    """The laws the branch has confirmed, recomputed on a line list."""
    qo, nqo, o, no = VM.sandhi(lines)
    cqo, cnqo, co, cno = VM.sandhi_crossline(lines)
    return dict(
        boundary_MI=VM.boundary_mi(lines),
        sandhi_qo=qo, sandhi_o=o, sandhi_gap=100 * (qo - o),
        cross_qo=cqo, cross_o=co, cross_gap=100 * (cqo - co),
        lag1_repeat_pct=100 * VM.lag1(lines),
        line_fill=VM.linefill(lines),
        H1=VM.H1(''.join(w for L in lines for w in L)),
        H2=VM.H2_wordinternal([w for L in lines for w in L]),
        IoC=VM.ioc([w for L in lines for w in L], merge=False),
    )


def lines_of(pages, order=None):
    keys = order or sorted(pages)
    return [L for k in keys for L in pages[k] if L]


# ---------------------------------------------------------------------------
# measured parameters
# ---------------------------------------------------------------------------

def measure_alpha_sec(train, grid=(0.0, 5.0, 20.0, 50.0, 100.0, 200.0, 500.0, 1000.0,
                                   2000.0, 5000.0)):
    """alpha_sec by held-out log-likelihood: each page against its own section's
    table built from the other pages of that section.  A measurement, not a knob."""
    by_sec = defaultdict(list)
    for k in sorted(train):
        by_sec[train[k]['section']].append(k)
    out = {}
    for alpha in grid:
        ll = 0.0
        n = 0
        for sec, keys in by_sec.items():
            for k in keys:
                others = [j for j in keys if j != k]
                if len(others) < 2:
                    continue
                c = Counter()
                for j in others:
                    for L in train[j]['lines']:
                        c.update(L)
                tot = sum(c.values())
                glob = Counter()
                for j in keys:
                    for L in train[j]['lines']:
                        glob.update(L)
                gtot = sum(glob.values())
                for L in train[k]['lines']:
                    for w in L:
                        pg = glob[w] / gtot
                        p = (c.get(w, 0) + alpha * pg) / (tot + alpha)
                        ll += math.log(max(p, 1e-12))
                        n += 1
        out[alpha] = ll / n if n else float('nan')
    best = max(out, key=lambda a: out[a])
    return dict(grid=out, best=best)


def measure_topic_alpha(train, tokens_of_page=None):
    """Dirichlet-multinomial concentration from the between-page dispersion index.

    For a stationary multinomial the page chi-square over types has expectation
    V-1; a Dirichlet-multinomial with total concentration alpha inflates it by
    (1 + (n-1)/(alpha+1)).  Measured, not assumed."""
    cnt = Counter()
    for k in train:
        for L in train[k]['lines']:
            cnt.update(L)
    N = sum(cnt.values())
    V = len(cnt)
    idx = []
    ns = []
    for k in train:
        ws = [w for L in train[k]['lines'] for w in L]
        n = len(ws)
        if n < 80:
            continue
        ns.append(n)
        pc = Counter(ws)
        chi = 0.0
        for w, c in cnt.items():
            e = n * c / N
            if e >= 1.0:
                chi += (pc.get(w, 0) - e) ** 2 / e
        idx.append(chi / max(1, V - 1))
    infl = statistics.median(idx) if idx else 1.0
    nbar = statistics.mean(ns) if ns else 0.0
    alpha = None
    if infl > 1.0001:
        alpha = max((nbar - 1) / (infl - 1) - 1, 0.01)
    return dict(inflation=float(infl), alpha=(float(alpha) if alpha else None),
                n_bar=float(nbar), pages=len(idx))


def measured_phrase_stock(lines, k=3, min_count=2):
    c = VM.ngrams(lines, k)
    return {t: v for t, v in c.items() if v >= min_count}


# ---------------------------------------------------------------------------
# scoring helpers
# ---------------------------------------------------------------------------

INV = ['types', 'hapax_share', 'hapax_token_share', 'growth', 'zipf_slope']
CONC = ['top10_share', 'top100_share', 'count_dispersion']
REP = ['rep3', 'rep3_token_share', 'distinct3_per_token']
BR = ['type_page_breadth', 'single_page_type_share']
CORE = INV + CONC + REP + BR


def score(real, order, real_g, groups, band, ctrl_gap, cand, cand_order=None,
          tol_factor=3.0):
    return CD.score_candidate(real_feat_cache, real_g, groups, cand,
                              cand_order or list(cand), band,
                              ctrl_gap=ctrl_gap, tol_factor=tol_factor,
                              real_order=order)


def spectrum(pages, order=None):
    keys = order or sorted(pages)
    ws = [w for k in keys for L in pages[k] for w in L]
    cnt = Counter(ws)
    n = len(ws)
    V = len(cnt)
    bands = [(1, 1), (2, 2), (3, 3), (4, 10), (11, 100), (101, 10 ** 9)]
    out = dict(tokens=n, types=V, hapax_share=sum(1 for v in cnt.values() if v == 1) / V)
    for a, b in bands:
        t = sum(1 for v in cnt.values() if a <= v <= b)
        tok = sum(v for v in cnt.values() if a <= v <= b)
        out['types_%d_%d' % (a, b)] = t
        out['typepct_%d_%d' % (a, b)] = 100 * t / V
        out['tokpct_%d_%d' % (a, b)] = 100 * tok / n
    return out


def top_share(pages, k, order=None):
    keys = order or sorted(pages)
    ws = [w for kk in keys for L in pages[kk] for w in L]
    c = Counter(ws)
    return 100 * sum(v for _, v in c.most_common(k)) / len(ws)


real_feat_cache = None
