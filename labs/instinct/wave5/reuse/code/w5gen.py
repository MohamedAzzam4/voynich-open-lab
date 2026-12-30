"""Wave 5 lane A: three candidate changes to the wave-4 rule-built generator.

All three are subclasses of wave4.RuleGen and inherit every measured parameter of the
wave-4 rule set (R1-R6).  With the new parameter set to its null value each one
reproduces wave4 G1 exactly, which is the check that nothing else moved.

  M1 TopicGen    sigma_page : per-page word-weight jitter (a topic / per-page lexicon)
  M3 GammaGen    gamma      : global lexical concentration, weight ~ p_w**gamma
  M2 PhraseGen   p_bi       : phrase memory, the next word drawn from the training
                              corpus's own successor distribution of the previous word
                              insert mode  (M2): tried before the standard mid-line draw
                              replace mode (M5): replaces a standard non-rare draw, so
                                                 the rare-type inventory rate is kept
"""
import os
import sys
import math
import bisect
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', '..', 'wave4', 'generator', 'code')))
import wave4 as W
import numpy as np


class TopicGen(W.RuleGen):
    """M1: per-page word-weight jitter. sigma_page=0 reproduces wave4 G1 exactly."""
    def __init__(self, train, sigma_page=0.0, **kw):
        self.sigma_page = sigma_page
        super().__init__(train, **kw)

    def gen_page(self, section, n_tokens, n_lines=None):
        if not self.sigma_page:
            return super().gen_page(section, n_tokens, n_lines)
        rng = self.rng
        z = {w: rng.gauss(0.0, self.sigma_page) for w in self.vocab}
        oml, olf = self.p_ml, self.p_lf
        self.p_ml = {w: oml[w] * math.exp(z[w]) for w in self.vocab}
        self.p_lf = {w: olf[w] * math.exp(z[w]) for w in self.vocab}
        try:
            return super().gen_page(section, n_tokens, n_lines)
        finally:
            self.p_ml, self.p_lf = oml, olf


class PhraseGen(W.RuleGen):
    """M2: phrase memory. With prob p_bi the next mid-line word is drawn from the
    training corpus's own successor distribution of the previous word."""

    def __init__(self, train, p_bi=0.0, core_k=0, alpha_bi=20.0, replace_mode=False, **kw):
        self.p_bi = p_bi
        self.core_k = core_k
        self.alpha_bi = alpha_bi
        self.replace_mode = replace_mode
        self.p_phrase = 0.0
        super().__init__(train, **kw)
        self.bi = defaultdict(Counter)
        for _, _, L in self.lines:
            for a, b in zip(L, L[1:]):
                self.bi[a][b] += 1
        order = sorted(self.cnt, key=lambda w: -self.cnt[w])
        self.core = set(order[:core_k]) if core_k else None
        self.bi_pack = {}
        for a, c in self.bi.items():
            lst = sorted(c)
            cum = []
            s = 0.0
            for w in lst:
                s += c[w]
                cum.append(s)
            self.bi_pack[a] = (lst, cum, s)

    def _bi_pick(self, prev, maxlen):
        if self.core is not None and prev not in self.core:
            return None
        pk = self.bi.get(prev)
        if not pk:
            return None
        allowed = [(w, c + self.alpha_bi * self.pg[w]) for w, c in pk.items()
                   if len(w) <= maxlen and not (self.inventory and w in self._rare_used)
                   and not (self.inventory and self.cnt[w] <= self.rare_max)]
        if not allowed:
            return None
        t = sum(x[1] for x in allowed)
        x = self.rng.random() * t
        acc = 0.0
        for w, v in allowed:
            acc += v
            if acc >= x:
                return w
        return allowed[-1][0]

    # ---- gen_page: byte-identical copy of wave4.RuleGen.gen_page except for the
    #      marked M2 insertion in the mid-line branch --------------------------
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
                g[W.f2(w)].append(w)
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

        out_lines = []
        produced = 0
        Wd = int(round(self._w()))
        used = 0
        cur = []
        prev = '^'
        guard = 0
        while produced < n_tokens and guard < 500000:
            guard += 1
            R = Wd - used
            if R < 1:
                if cur:
                    out_lines.append(cur)
                cur = []
                prev = '^'
                used = 0
                Wd = int(round(self._w()))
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
                    Wd = int(round(self._w()))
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
                # ---------------- wave5 R7 insertion -----------------
                if self.p_phrase > 0 and rng.random() < self.p_phrase:
                    ph = self._take_phrase(R)
                    if ph is not None:
                        for ww in ph:
                            cur.append(ww)
                            produced += 1
                            used += len(ww) + 1
                            prev = ww[-1]
                        continue
                # ------------- end wave5 R7 insertion ----------------
                # ---------------- wave5 M2 insertion ----------------
                if self.p_bi > 0 and cur and prev != '^' and rng.random() < self.p_bi:
                    cand = self._bi_pick(cur[-1], R + 3)
                    if cand is not None and cand != cur[-1] and \
                            not (self.inventory and cand in self._rare_used):
                        w = cand
                        cur.append(w)
                        produced += 1
                        used += len(w) + 1
                        prev = w[-1]
                        continue
                # ------------- end wave5 M2 insertion --------------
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
                        elif self.p_bi > 0 and self.replace_mode and cur and prev != '^' \
                                and rng.random() < self.p_bi:
                            cand = self._bi_pick(cur[-1], R + 3)
                            if cand is not None and cand != cur[-1] and \
                                    not (self.inventory and cand in self._rare_used):
                                w = cand
                        break
                if w is None:
                    if cur:
                        out_lines.append(cur)
                    cur = []
                    prev = '^'
                    used = 0
                    Wd = int(round(self._w()))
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
                Wd = int(round(self._w()))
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


class GammaGen(W.RuleGen):
    """M3: global lexical concentration. weight ~ p_w^gamma (gamma>1 sharpens)."""
    def __init__(self, train, gamma=1.0, **kw):
        self.gamma = gamma
        super().__init__(train, **kw)

    def gen_page(self, section, n_tokens, n_lines=None):
        if self.gamma == 1.0:
            return super().gen_page(section, n_tokens, n_lines)
        e = self.gamma - 1.0
        oml, olf = self.p_ml, self.p_lf
        self.p_ml = {w: oml[w] * (self.pg[w] ** e) for w in self.vocab}
        self.p_lf = {w: olf[w] * (self.pg[w] ** e) for w in self.vocab}
        try:
            return super().gen_page(section, n_tokens, n_lines)
        finally:
            self.p_ml, self.p_lf = oml, olf


class PhraseTableGen(PhraseGen):
    """R7: a phrase table, spent once each, exactly like R6 spends the rare types.

    The table is every k-gram the training corpus repeats (k=3, count >= 2), carried as a
    fixed multiset of occurrences and inserted at the corpus's own rate per mid-line slot.
    Nothing is tuned: the table and the rate are both direct measurements.
    """

    def __init__(self, train, k_phrase=3, use_table=True, **kw):
        self.k_phrase = k_phrase
        self.use_table = use_table
        super().__init__(train, p_bi=0.0, **kw)
        cnt = Counter()
        for _, _, L in self.lines:
            for i in range(len(L) - k_phrase + 1):
                cnt[tuple(L[i:i + k_phrase])] += 1
        self.phrase_pool = [t for t, n in sorted(cnt.items()) if n >= 2 for _ in range(n)]
        self.n_phrase = len(self.phrase_pool)
        self.n_mid = max(1, self.N - self.N_lf)
        self.p_phrase = self.n_phrase / self.n_mid if use_table else 0.0

    def gen_page(self, section, n_tokens, n_lines=None):
        # fresh shuffled pool per page, but a single pool per corpus run
        if not hasattr(self, '_pool') or getattr(self, '_pool_used', None) is None:
            pass
        return super().gen_page(section, n_tokens, n_lines)

    def gen_corpus(self, layout):
        pool = self.phrase_pool[:]
        self.rng.shuffle(pool)
        self._pool = pool
        self._pi = 0
        return super().gen_corpus(layout)

    def _take_phrase(self, R):
        if not self.use_table or self._pi >= len(self._pool):
            return None
        ph = self._pool[self._pi]
        if sum(len(w) for w in ph) + len(ph) - 1 > R:
            return None
        self._pi += 1
        return ph
