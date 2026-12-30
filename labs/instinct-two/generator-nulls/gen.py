"""Reconstruction of the Instinct round-11 generator.

The code that produced `labs/instinct/generator/corpus/SYNTH11_B_ZL3b-n.txt` was never
committed. This module rebuilds it from `generator/reports/FINAL_REPORT.md` (the eleven
mechanisms) and `generator/metrics/METRICS_R11-9a52b28b.json` (the parameter set, which
was committed). Parameter names and values are the ones in that file; the code that
gives them meaning is this file, so a number produced here is a reconstruction, not the
original round's number.

Mechanisms, in the order they act on one word choice:

 1. codebook            whole words from the manuscript's own inventory, weight count^zipf
 2. per-page regime     the exponent is resampled per page (log-normal, sd = regime_sd)
 3. boundary lift       P(first two letters | last letter of previous word) / P(first two)
                        raised to lift_exp
 4. sandhi              qo- after -y, at line start, elsewhere; bare o- after -y
 5. margin fitting      within `last_window` characters of the width budget, weight by
                        how well the word fits what is left
 6. dominant words      dom_k words per page boosted by dom_boost (log-normal jitter)
 7. per-page letter mix per-letter log-normal multipliers applied to every word
 8. rare inventory      most rare types are removed from the frequency pool and emitted
                        once each from a reserved queue
 9. collocation         with p_pair, draw from the previous word's own successors
10. repetition          a word already used in the line is multiplied by repeat_mult
11. mutation            with mut_rate, a one-letter edit that keeps known bigrams
"""
from __future__ import annotations

import math
from collections import Counter, defaultdict

import numpy as np

from lib import metrics

LETTERS = "abcdefghijklmnopqrstuvwxyz"
LIDX = {c: i for i, c in enumerate(LETTERS)}

# labs/instinct/generator/metrics/METRICS_R11-9a52b28b.json, "params"
DEFAULTS = {
    "jitter": 0.0,
    "q_family": 0.0,
    "lift_exp": 0.88,
    "fit_exp": 8.0,
    "fit_bonus": 1.0,
    "min_remaining": 2,
    "margin_wrap": 0,
    "wrap_min": 2,
    "last_window": 26,
    "qo_after_y": 1.15,
    "qo_line_start": 0.25,
    "qo_elsewhere": 0.86,
    "width_scale": 1.02,
    "zipf": 0.88,
    "repeat_keep": 0.75,
    "eps_novel": 0.0,
    "repeat_mult": 1.28,
    "p_pair": 0.13,
    "pair_alpha": 3.0,
    "close_zone": 0,
    "width_noise": 0.0,
    "grad": 0.15,
    "stem_novel": 1,
    "novel_min_nb": 1,
    "novel_max_nb": 1,
    "mut_frac": 0.8,
    "novel_bigrams_known": 1,
    "bg_min": 10,
    "mut_rate": 0.04,
    "hapax_rate": 0.22,
    "hapax_maxcount": 3,
    "fam_seeds": 0,
    "mask_rare": 1,
    "mask_frac": 0.85,
    "regime_sd": 0.27,
    "regime_pair_sd": 0.0,
    "dom_boost": 3.0,
    "dom_boost_sd": 1.4,
    "dom_k": 2,
    "dom_zipf": 0.7,
    "hot_frac": 0,
    "letter_sd": 0.34,
    "o_after_y": 1.2,
    # ending-class conditioning of the qo- lift (structure lane, 30 Dec: the lift is
    # 1.98 after -dy, 1.68 after -ey, 1.67 after -ed and only 1.12 after a bare -y,
    # so the licence is a property of the suffix, not of the final glyph)
    "end_class": {"dy": 1.98, "ey": 1.68, "ed": 1.67, "y": 1.12},
    "fit_page_h2": 1,
    # round 4: the boundary structure comes from a sampled table, not multipliers
    "boundary_sampler": 1,
    "table_eps": 0.12,
    # round 4: the closing word is drawn from a width-matched pool of its own
    "close_draw": 1,
    "close_tol": 2,
    # not in the R11 file; the reserved-queue emission rate that the report's
    # "rare types each used once, 15 % also open to the normal channel" implies
    "p_rare": 0.14,
    # line-final -m channel (not in the R11 file: its metric table had no
    # line-final measure; real line-final words end in -m 18.1 % of the time
    # against 0.53 % elsewhere, so R11's corpus cannot have matched this)
    "m_final_boost": 40.0,
    "close_window": 10.0,
    "p_tri": 0.0,
}


class VoynichGen:
    def __init__(self, real_pages, params=None, seed=11):
        self.p = dict(DEFAULTS)
        if params:
            self.p.update(params)
        self.rng = np.random.default_rng(seed)
        self.seed = seed
        p = self.p

        words = [w for pg in real_pages for ln in pg for w in ln]
        counts = Counter(words)
        self.types = sorted(counts)
        self.idx = {w: i for i, w in enumerate(self.types)}
        n = len(self.types)
        self.n = n
        self.cnt = np.array([counts[w] for w in self.types], dtype=float)
        self.lens = np.array([len(w) for w in self.types], dtype=float)

        # letter-count matrix
        L = np.zeros((n, 26))
        for i, w in enumerate(self.types):
            for ch in w:
                L[i, LIDX[ch]] += 1
        self.L = L

        # ---- boundary tables -------------------------------------------------
        p2 = Counter(w[:2] for w in self.types for _ in range(0))  # placeholder
        p2 = Counter()
        for w, c in counts.items():
            p2[w[:2]] += c
        pairs = [(a, b) for pg in real_pages for ln in pg for a, b in zip(ln, ln[1:])]
        p2g = defaultdict(Counter)
        for a, b in pairs:
            p2g[a[-1]][b[:2]] += 1
        tot2 = sum(p2.values())
        self.first2 = [w[:2] for w in self.types]
        lift = np.ones((26, n))
        for ch, row in p2g.items():
            li = LIDX.get(ch)
            if li is None:
                continue
            rs = sum(row.values())
            for i in range(n):
                f2 = self.first2[i]
                cond = (row.get(f2, 0) + 0.5) / (rs + 0.5 * len(p2))
                marg = (p2.get(f2, 0) + 0.5) / (tot2 + 0.5 * len(p2))
                lift[li, i] = cond / marg
        self.lift = lift ** p["lift_exp"]

        # ---- boundary class table (round 4) ---------------------------------
        # P(first-two-letters class | last letter of previous word), estimated from the
        # manuscript's within-line pairs. Sampling this replaces the hand-set sandhi
        # multipliers, which round 3 measured costing 0.058 of AUC.
        classes = {}
        cls_of = np.zeros(n, dtype=int)
        for i, f2 in enumerate(self.first2):
            if f2 not in classes:
                classes[f2] = len(classes)
            cls_of[i] = classes[f2]
        self.cls_of = cls_of
        ncls = len(classes)
        marg = np.zeros(ncls)
        tab = np.zeros((26, ncls))
        for i in range(n):
            marg[cls_of[i]] += counts[self.types[i]]
        marg /= marg.sum()
        for a, b in pairs:
            li = LIDX.get(a[-1])
            if li is None:
                continue
            tab[li, classes[b[:2]]] += 1
        eps = p["table_eps"]
        for li in range(26):
            row = tab[li]
            tot = row.sum()
            cond = row / tot if tot else marg
            tab[li] = (1 - eps) * cond + eps * marg
        self.class_tab = tab
        self.class_marg = marg
        self.cls_members = [np.where(cls_of == c)[0] for c in range(ncls)]

        # ---- successor table for the collocation channel ---------------------
        succ = defaultdict(Counter)
        for a, b in pairs:
            succ[a][b] += 1
        self.succ = {}
        for a, cc in succ.items():
            items = list(cc.items())
            ix = np.array([self.idx[b] for b, _ in items])
            wt = np.array([c for _, c in items], dtype=float) ** p["pair_alpha"]
            self.succ[self.idx[a]] = (ix, wt / wt.sum())

        # ---- rare inventory --------------------------------------------------
        rare = self.cnt <= p["hapax_maxcount"]
        rare_ix = np.where(rare)[0]
        order = self.rng.permutation(len(rare_ix))
        n_reserved = int(round(p["mask_frac"] * len(rare_ix))) if p["mask_rare"] else 0
        self.reserved = list(rare_ix[order[:n_reserved]][::-1])
        self.queue = list(self.reserved)
        self.page_params = []
        self.pool_mask = np.ones(n)
        self.pool_mask[self.reserved] = 0.0

        # ---- line widths -----------------------------------------------------
        # widths are drawn per page (a page has its own margin) with a per-line
        # residual, which is the variance structure the real pages show: a page's
        # lines end on a common right margin, so within a page the width varies much
        # less than across pages (this is what the line-fill correlation rides on)
        self.widths = np.array([sum(len(w) + 1 for w in ln) for pg in real_pages for ln in pg])
        pm, resid = [], []
        for pg in real_pages:
            ws = [sum(len(w) + 1 for w in ln) for ln in pg]
            if not ws:
                continue
            m = float(np.mean(ws))
            pm.append(m)
            resid.extend([w - m for w in ws])
        self.page_width_mean = np.array(pm) if pm else self.widths
        self.width_resid = np.array(resid) if resid else np.zeros(1)

        # ---- empirical length profile along the line ------------------------
        # real lines shorten toward the margin (5.33 chars in the first decile,
        # 4.43 in the last), so the target mean length per position quintile is
        # estimated here and imposed as an exponential tilt on the word weights
        # (estimated on the words the frequency pool actually draws: the common types.
        # The reserved rare types are injected separately and are longer, so including
        # them here would shorten the pool and overshoot the corpus mean, R6.)
        bins = [[] for _ in range(5)]
        for pg in real_pages:
            for ln in pg:
                if len(ln) < 5:
                    continue
                for k, w in enumerate(ln):
                    if counts[w] > self.p["hapax_maxcount"]:
                        bins[min(4, int(5 * k / len(ln)))].append(len(w))
        self.len_target = [sum(b) / len(b) if b else 5.0 for b in bins]

        # ---- per-page H2 targets -------------------------------------------
        # the classifier's strongest per-page feature. R2 fits each page's letter
        # mix to a target H2 drawn from the real per-page distribution instead of
        # tuning one global letter_sd against the pooled entropy.
        h2s = []
        for pg in real_pages:
            words = [w for ln in pg for w in ln]
            if len(words) >= 40:
                h2s.append(metrics.h2_h2(words)[1] if hasattr(metrics, "h2_h2")
                           else metrics.h1_h2(words, boundary=True)[1])
        self.h2_targets = np.array(h2s) if h2s else np.array([2.0])

        # ---- known bigrams for the mutation channel --------------------------
        bigrams = Counter()
        for w in words:
            for a, b in zip(w, w[1:]):
                bigrams[(a, b)] += 1
        self.bigrams = {k for k, v in bigrams.items() if v >= p["bg_min"]}

        # sandhi / initial-letter masks
        self.ends_m = np.array([w.endswith("m") for w in self.types])
        self.starts_qo = np.array([w.startswith("qo") for w in self.types])
        self.starts_o = np.array([w.startswith("o") and not w.startswith("qo")
                                  for w in self.types])

    def _profile_tilt(self, base):
        """Solve weight *= exp(-c*len) so that the expected length in each
        position quintile equals the real corpus's length in that quintile."""
        out = []
        for target in self.len_target:
            lo, hi = -1.5, 1.5
            for _ in range(40):
                c = 0.5 * (lo + hi)
                w = base * np.exp(-c * self.lens)
                s = w.sum()
                m = (w * self.lens).sum() / s if s > 0 else 0.0
                if m > target:
                    lo = c          # need shorter words -> larger c
                else:
                    hi = c
            out.append(0.5 * (lo + hi))
        return out

    # ------------------------------------------------------------------ helpers
    def _mutate(self, word):
        if len(word) < 2:
            return word
        i = int(self.rng.integers(len(word)))
        cand = [c for c in LETTERS if c != word[i]]
        self.rng.shuffle(cand)
        for c in cand:
            new = word[:i] + c + word[i + 1:]
            ok = True
            for j in range(len(new) - 1):
                if (new[j], new[j + 1]) not in self.bigrams:
                    ok = False
                    break
            if ok:
                return new
        return word

    # -------------------------------------------------------------------- build
    def build(self, real_pages, targets=None):
        p = self.p
        rng = self.rng
        n = self.n
        out = []
        for pg in real_pages:
            r_p = math.exp(rng.normal(0.0, p["regime_sd"])) if p["regime_sd"] else 1.0
            base = self.cnt ** (p["zipf"] * r_p)
            dom_vec = np.ones(n)
            if p["dom_k"]:
                w = np.sqrt(self.cnt) / np.sqrt(self.cnt).sum()
                picks = rng.choice(n, size=min(p["dom_k"], n), replace=False, p=w)
                for d in picks:
                    boost = p["dom_boost"] * (math.exp(rng.normal(0.0, p["dom_boost_sd"]))
                                              if p["dom_boost_sd"] else 1.0)
                    dom_vec[d] = boost

            target = targets[len(out)] if targets is not None else None
            # R2: the page's letter mix is fitted to a target per-page H2 drawn from
            # the real per-page distribution, not to the pooled entropy
            tgt_h2 = float(rng.choice(self.h2_targets)) if p["fit_page_h2"] else None
            sd_page = p["letter_sd"]
            best_page = None
            for _h2 in range(2 if tgt_h2 is not None else 1):
                log_lm = rng.normal(0.0, sd_page, 26) if sd_page else np.zeros(26)
                log_lm -= log_lm.mean()
                # subtract the per-length expectation: with log-normal letter multipliers
                # a long word multiplies more factors, so without this the channel biases
                # every page toward long words (R2)
                lettermult = np.exp(self.L @ log_lm - 0.5 * (sd_page ** 2) * self.lens)
                page_w = base * lettermult * dom_vec * self.pool_mask
                prof_c = self._profile_tilt(page_w)

                scale = p["width_scale"]
                best = None
                for _attempt in range(3):
                    local = list(self.queue)      # each attempt replays the same queue
                    lines = self._one_page(pg, page_w, prof_c, scale, local)
                    n_tok = sum(len(ln) for ln in lines)
                    if best is None or abs(n_tok - target) < abs(best[0] - target):
                        best = (n_tok, lines, local)
                    if target is None or n_tok == target:
                        break
                    scale *= target / max(n_tok, 1)
                words = [w for ln in best[1] for w in ln]
                h2 = metrics.h1_h2(words, boundary=True)[1]
                if best_page is None or (tgt_h2 is not None and
                                         abs(h2 - tgt_h2) < abs(best_page[3] - tgt_h2)):
                    best_page = (best[0], best[1], best[2], h2, sd_page)
                if tgt_h2 is None or abs(h2 - tgt_h2) <= 0.04:
                    break
                sd_page = max(0.0, min(0.9, sd_page + (h2 - tgt_h2) * 1.5))
            out.append(best_page[1])
            self.queue = best_page[2]
            self.page_params.append({
                "regime": r_p, "letter_sd": best_page[4], "h2_target": tgt_h2,
                "dom_rank": float(np.mean([self.cnt[d] for d in picks])) if p["dom_k"] else 0.0,
                "dom_len": float(np.mean([len(self.types[d]) for d in picks])) if p["dom_k"] else 0.0,
                "tokens": best_page[0]})
        return out

    def _one_page(self, pg, page_w, prof_c, scale, reserved):
        p = self.p
        rng = self.rng
        n = self.n
        lines = []
        if True:
            base_w = float(rng.choice(self.page_width_mean))
            for _li in range(len(pg)):
                width = (base_w + float(rng.choice(self.width_resid))) * scale
                words = []
                used = 0
                prev = None
                line_mult = np.ones(n)
                while True:
                    remaining = width - used
                    if len(words) >= p["min_remaining"] and remaining < 3:
                        break
                    if len(words) > 40:
                        break
                    w_vec = page_w * line_mult

                    if prev is not None:
                        w_vec = w_vec * self.lift[LIDX[prev[-1]]]
                        lift_q = p["qo_elsewhere"]
                        ec = p["end_class"]
                        if prev.endswith("dy"):
                            lift_q = ec["dy"]
                        elif prev.endswith("ey"):
                            lift_q = ec["ey"]
                        elif prev.endswith("ed"):
                            lift_q = ec["ed"]
                        elif prev.endswith("y"):
                            lift_q = ec["y"]
                        w_vec = w_vec * np.where(self.starts_qo, lift_q, 1.0)
                        if prev.endswith("y"):
                            w_vec = w_vec * np.where(self.starts_o, p["o_after_y"], 1.0)
                    else:
                        w_vec = w_vec * np.where(self.starts_qo, p["qo_line_start"], 1.0)

                    # the length profile is a constraint on the length term, not an
                    # independent tilt: weight by distance from the real mean length
                    # at this position (R2)
                    if p["grad"]:
                        b = min(4, int(5 * used / max(width, 1.0)))
                        w_vec = w_vec * np.exp(-0.5 * p["grad"] *
                                               ((self.lens - self.len_target[b]) / 1.6) ** 2)

                    if remaining <= p["close_window"]:
                        w_vec = w_vec * np.where(self.ends_m, p["m_final_boost"], 1.0)

                    if remaining <= p["last_window"]:
                        # margin fitting: a word that overruns the budget is nearly
                        # excluded, and inside the window a mild pull toward words that
                        # use up what is left (this is what makes the closing word short)
                        over = np.maximum(self.lens - remaining, 0.0)
                        under = np.maximum(remaining - self.lens, 0.0) / max(remaining, 1.0)
                        w_vec = w_vec * np.exp(-p["fit_exp"] * over
                                               - p["fit_bonus"] * under)

                    w_vec = np.nan_to_num(w_vec, nan=0.0, posinf=0.0, neginf=0.0)
                    pick = None
                    if reserved and rng.random() < p["p_rare"]:
                        pick = reserved.pop()
                    elif p["close_draw"] and len(words) >= p["min_remaining"] and remaining <= p["close_window"]:
                        lo = max(1.0, remaining - p["close_tol"])
                        cand = np.where((self.lens <= remaining) & (self.lens >= lo)
                                        & (self.pool_mask > 0))[0]
                        if len(cand) == 0:
                            cand = np.where((self.lens <= remaining) & (self.pool_mask > 0))[0]
                        if len(cand):
                            # the closing word is chosen to fill the gap, not just to
                            # fit in it: without this the leftover gap varies freely and
                            # the line-fill correlation stays near zero (E3 matching)
                            cw = w_vec[cand] * np.exp(-2.0 * np.abs(remaining - self.lens[cand]))
                            s_c = cw.sum()
                            if not np.isfinite(s_c) or s_c <= 0:
                                cw = np.ones(len(cand))
                                s_c = cw.sum()
                            pick = int(rng.choice(cand, p=cw / s_c))
                    elif p["boundary_sampler"] and prev is not None:
                        tab = self.class_tab[LIDX[prev[-1]]]
                        c = int(rng.choice(len(tab), p=tab))
                        members = self.cls_members[c]
                        cw = np.nan_to_num(w_vec[members], nan=0.0, posinf=0.0, neginf=0.0)
                        s_c = cw.sum()
                        if not np.isfinite(s_c) or s_c <= 0:
                            cw = page_w[members]
                            s_c = cw.sum()
                            if not np.isfinite(s_c) or s_c <= 0:
                                cw = np.ones(len(members))
                                s_c = cw.sum()
                        pick = int(members[rng.choice(len(members), p=cw / s_c)])
                    elif prev is not None and self.idx[prev] in self.succ and rng.random() < p["p_pair"]:
                        ix, pr = self.succ[self.idx[prev]]
                        pick = int(ix[rng.choice(len(ix), p=pr)])
                    else:
                        s = w_vec.sum()
                        if not np.isfinite(s) or s <= 0:
                            w_vec = page_w.copy()
                            s = w_vec.sum()
                        pick = int(rng.choice(n, p=w_vec / s))

                    word = self.types[pick]
                    if rng.random() < p["mut_rate"] and rng.random() < p["mut_frac"]:
                        word = self._mutate(word)

                    # Right-margin wrapping: the scribe stops mid-word at the written edge
                    # (Kummervold, arXiv 2612.17262). The prefix that fits is written and the
                    # line ends there, so the final word of a full line is short by geometry
                    # rather than by choice.
                    if p.get("margin_wrap"):
                        remaining = width - used
                        if len(word) + 1 > remaining and remaining >= p.get("wrap_min", 2):
                            cut = int(max(p.get("wrap_min", 2), min(len(word), remaining - 1)))
                            words.append(word[:cut])
                            used += cut + 1
                            break

                    words.append(word)
                    used += len(word) + 1
                    line_mult[pick] = p["repeat_mult"]
                    prev = self.types[pick]
                    if p["close_draw"] and remaining <= p["close_window"] and len(words) >= p["min_remaining"]:
                        break
                lines.append(words)
        return lines
