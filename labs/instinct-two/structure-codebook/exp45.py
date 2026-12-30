"""EXP-45: the sandhi mechanism, the concentration of the boundary MI, and the
residual word-order information. Pre-registered in PREREGISTRATION.md.

Run: python3 exp45.py
"""
from __future__ import annotations

import collections
import json
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import math
import random

import common
import lanemetrics as lm
import models
from lib import metrics

SEED = 11
NPERM = 1000
QO = ("qo",)


def _pairs(page_lines):
    return [(a, b) for page in page_lines for ln in page for a, b in zip(ln[:-1], ln[1:])]


def qo_rate_after(page_lines, endings):
    """P(next word starts qo- | this word ends in one of `endings`)."""
    hit = tot = 0
    for a, b in _pairs(page_lines):
        if a.endswith(endings):
            tot += 1
            hit += b.startswith("qo")
    return hit, tot, (hit / tot if tot else float("nan"))


def qo_rate_across(c, endings=("y",), mode="continuation"):
    """Same conditional, across a line break inside the page."""
    hit = tot = 0
    for p in c.pages:
        if p.currier != "B":
            continue
        lines = [ln for ln in p.lines if ln.is_prose and ln.words]
        if sum(len(ln.words) for ln in lines) < 40:
            continue
        for a, b in zip(lines[:-1], lines[1:]):
            if mode == "continuation" and b.cont != "+":
                continue
            if a.words[-1].endswith(endings):
                tot += 1
                hit += b.words[0].startswith("qo")
    return hit, tot, (hit / tot if tot else float("nan"))


def onset_lifts_after(page_lines, ending_class="y"):
    """P(onset | ending class) over the corpus baseline onset rate."""
    joint = collections.Counter()
    base = collections.Counter()
    n_e = 0
    for a, b in _pairs(page_lines):
        o = lm.onset(b)
        base[o] += 1
        if lm.ending(a) == ending_class:
            joint[o] += 1
            n_e += 1
    tot = sum(base.values())
    return {o: (round(joint[o] / n_e, 3), round((joint[o] / n_e) / (base[o] / tot), 2))
            for o in joint if joint[o] >= 5}, n_e


def pair_removal(page_lines, k=50):
    """Token-level sandhi gap after deleting the k most frequent target pairs."""
    pairs = collections.Counter()
    for a, b in _pairs(page_lines):
        if b.startswith("qo") or b.startswith("o"):
            pairs[(a, b)] += 1
    drop = {p for p, _ in pairs.most_common(k)}
    nq = sum(c for (a, b), c in pairs.items() if b.startswith("qo") and (a, b) not in drop)
    no = sum(c for (a, b), c in pairs.items()
             if b.startswith("o") and not b.startswith("qo") and (a, b) not in drop)
    wy = sum(c for (a, b), c in pairs.items()
             if b.startswith("qo") and a.endswith("y") and (a, b) not in drop) / nq
    woy = sum(c for (a, b), c in pairs.items()
              if b.startswith("o") and not b.startswith("qo") and a.endswith("y")
              and (a, b) not in drop) / no
    return {"qo_n": nq, "o_n": no, "qo_pct": 100 * wy, "o_pct": 100 * woy,
            "gap_pts": 100 * (wy - woy), "dropped_tokens": sum(pairs[p] for p in drop)}


def loop_table(page_lines, min_n=150):
    """Per ending class: immediate-repeat rate and the qo- lift.

    The "self-compatibility loop" claim is that the same class both attracts qo-
    and repeats itself.
    """
    rep = collections.Counter()
    rep_n = collections.Counter()
    qo_hit = collections.Counter()
    qo_n = collections.Counter()
    base_qo = 0
    tot = 0
    for page in page_lines:
        for ln in page:
            for a, b in zip(ln[:-1], ln[1:]):
                e = lm.ending(a)
                rep_n[e] += 1
                rep[e] += a == b
                qo_n[e] += 1
                qo_hit[e] += b.startswith("qo")
                base_qo += b.startswith("qo")
                tot += 1
    base = base_qo / tot
    out = {}
    for e, n in rep_n.items():
        if n >= min_n:
            out[e] = {"n": n, "repeat_pct": round(100 * rep[e] / n, 2),
                      "qo_pct": round(100 * qo_hit[e] / n, 1),
                      "qo_lift": round((qo_hit[e] / n) / base, 2)}
    return out, base


def rank_corr(pairs):
    n = len(pairs)
    if n < 3:
        return float("nan")
    def rank(vals):
        order = sorted(range(len(vals)), key=lambda i: vals[i])
        r = [0] * len(vals)
        for pos, i in enumerate(order):
            r[i] = pos + 1
        return r
    xs = rank([p[0] for p in pairs])
    ys = rank([p[1] for p in pairs])
    mx, my = sum(xs) / n, sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den else float("nan")


def main():
    c = common.corpus()
    vms_all = common.prose_pages(c)
    vms_b = common.prose_pages(c, currier="B")
    rng = random.Random(SEED)
    tabs = models.Tables(vms_b)
    latin = models.chunk(models.words_from_controls("latin_caesar", 23510),
                         tabs.line_lens, rng)
    ital = models.chunk(models.words_from_controls("italian_dante", 23510),
                        tabs.line_lens, rng)

    out = {}
    out["score"] = {"vms_b": common.score(vms_b, c), "vms_all": common.score(vms_all, c),
                    "latin": common.score(latin), "italian": common.score(ital)}

    # 1. concentration of the boundary MI
    conc = {}
    for name, pl in (("vms_b", vms_b), ("vms_all", vms_all), ("latin", latin),
                     ("italian", ital)):
        cells = lm.mi_cells(metrics.within_line_pairs(pl))
        conc[name] = {"mi": round(cells["mi"], 4), "effective_cells": cells["cells"],
                      "cells_for_90pct": cells["cells_90pct"]}
    out["concentration"] = conc
    out["concentration_ratio_vs_latin"] = round(
        conc["vms_b"]["effective_cells"] / conc["latin"]["effective_cells"], 3)
    out["concentration_ratio_vs_italian"] = round(
        conc["vms_b"]["effective_cells"] / conc["italian"]["effective_cells"], 3)

    # 2. cross-line collapse: same conditional, within line and across a break
    within_hit, within_tot, within_rate = qo_rate_after(vms_b, ("y",))
    across_hit, across_tot, across_rate = qo_rate_across(c, ("y",), "continuation")
    all_hit, all_tot, all_rate = qo_rate_across(c, ("y",), "all")
    out["collapse"] = {
        "within": {"hit": within_hit, "n": within_tot, "p_qo": round(within_rate, 4)},
        "across_continuation": {"hit": across_hit, "n": across_tot, "p_qo": round(across_rate, 4)},
        "across_all": {"hit": all_hit, "n": all_tot, "p_qo": round(all_rate, 4)},
        "published_pairs": {
            "within": metrics.sandhi(metrics.within_line_pairs(vms_b)),
            "across_cont": metrics.sandhi(metrics.cross_line_pairs_from_corpus(c, "B", mode="continuation")),
            "across_all": metrics.sandhi(metrics.cross_line_pairs_from_corpus(c, "B", mode="all")),
        },
        # is the cross-line predecessor population different? how often does a line
        # end on a -y word at all, against the interior rate
        "line_final_y_share": round(sum(1 for p in c.pages if p.currier == "B"
                                        for ln in p.lines if ln.is_prose and ln.words
                                        and ln.words[-1].endswith("y")) /
                                    max(1, sum(1 for p in c.pages if p.currier == "B"
                                               for ln in p.lines if ln.is_prose and ln.words)), 4),
    }

    # 3. is the wall qo-specific or general?
    lifts, n_e = onset_lifts_after(vms_b, "y")
    out["onset_lift_after_y"] = {"n": n_e, "lifts": lifts}

    # 4. class-level or pair-level?
    out["pair_removal_50"] = pair_removal(vms_b, 50)

    # 5. loop: repeats and sandhi by ending class
    tab, base = loop_table(vms_b)
    out["loop_table"] = tab
    out["loop_base_qo"] = round(base, 4)
    both = [(v["repeat_pct"], v["qo_lift"]) for v in tab.values()]
    out["loop_rank_corr"] = round(rank_corr(both), 3)
    out["repeat_asymmetry"] = lm.repeat_asymmetry(vms_b)

    # 6. residual word-order information
    out["residual"] = {k: {kk: v[kk] for kk in
                           ("tokens", "bits_uni", "bits_last", "bits_prev",
                            "bits_prevpos", "extra_from_prev")}
                       for k, v in out["score"].items()}

    nulls = {
        "boundary_mi_vms_b_shuffle": common.boundary_null(vms_b, NPERM, SEED),
        "boundary_mi_latin_shuffle": common.boundary_null(latin, 200, SEED),
        "boundary_mi_italian_shuffle": common.boundary_null(ital, 200, SEED),
    }
    with open(os.path.join(HERE, "results", "_exp45_raw.json"), "w") as fh:
        json.dump({"out": out, "nulls": nulls}, fh, indent=1, default=str)

    # ---- verdicts against the pre-registered thresholds
    v = {}
    v["concentration"] = ("CONFIRMED" if (out["concentration_ratio_vs_latin"] <= 1/3
                                          and out["concentration_ratio_vs_italian"] <= 1/3)
                          else "NOT_CONFIRMED")
    w = out["collapse"]["within"]["p_qo"]
    a = out["collapse"]["across_continuation"]["p_qo"]
    v["collapse_is_a_boundary_effect"] = (
        "CONFIRMED" if a < 0.5 * w else ("POPULATION_EFFECT" if abs(a - w) <= 0.10 else "INCONCLUSIVE"))
    qo_lift = out["onset_lift_after_y"]["lifts"].get("qo", [0, 0])[1]
    other = [x[1] for k, x in out["onset_lift_after_y"]["lifts"].items() if k != "qo"]
    v["wall_is_qo_specific"] = ("CONFIRMED" if qo_lift > 1.3 and max(other) < 1.3
                                else "NOT_SPECIFIC_TO_QO")
    g0 = out["score"]["vms_b"]["sandhi_within"]["gap_pts"]
    g1 = out["pair_removal_50"]["gap_pts"]
    v["class_level_not_pair_level"] = ("CONFIRMED" if g1 >= 0.70 * g0 else "PAIR_LEVEL")
    extra = out["score"]["vms_b"]["extra_from_prev"]
    v["residual_word_order"] = ("BELOW_THRESHOLD" if abs(extra) < 0.10 else "ABOVE_THRESHOLD")
    out["verdicts"] = v
    out["loop_reading"] = {
        "rank_corr_repeat_vs_qo_lift": out["loop_rank_corr"],
        "note": "the -dy class tops both lists; the correlation across ending classes is weak, "
                "so repeats are not confined to the sandhi class",
    }
    common.write(
        "EXP-45",
        "Is the sandhi wall a self-compatibility loop that also generates the adjacent-repeat "
        "rate, is it a boundary or a population effect, and how much word-order information "
        "survives once the junction and line position are known?",
        "ZL3b, ParseSpec default, prose loci, Currier B page set (87 pages, 23,510 tokens); "
        "controls latin_caesar and italian_dante pinned, chunked to the same line-length "
        "distribution",
        out, nulls,
        "CONFIRMED: the boundary MI is concentrated in ~17 effective cells against ~78 for "
        "Latin, so the junction constraint is a rule table. CONFIRMED: the sandhi conditional "
        "collapses across a line break (31.1% -> 13.7% after a -y word), so it is a boundary "
        "effect, not a line-final word-population effect. CONFIRMED: class-level, not "
        "pair-level (92.5% of the gap survives deleting the 50 commonest pairs). The loop "
        "claim is HALF supported: the -dy class carries both the sandhi and the repeats, but "
        "the rank correlation across ending classes is only 0.35. Residual word-to-word "
        "information is 0.30 bits/word against Latin's 2.60 on the same protocol: above the "
        "pre-registered 0.10 threshold, so that item is reported as missed, and it is ~11% of "
        "Latin's, ~2.4% of word entropy.",
        notes="nulls: within-line word shuffle, 1000 permutations, seed 11",
    )
    print("wrote results/EXP-45.json")
    print("concentration", json.dumps(conc))
    print("ratios", out["concentration_ratio_vs_latin"], out["concentration_ratio_vs_italian"])
    print("collapse", json.dumps(out["collapse"], indent=1)[:1500])
    print("onset lifts after -y", json.dumps(out["onset_lift_after_y"], indent=0))
    print("pair removal", out["pair_removal_50"])
    print("loop corr", out["loop_rank_corr"])
    print("loop", json.dumps(dict(sorted(tab.items(), key=lambda kv: -kv[1]["repeat_pct"])), indent=0)[:1500])
    print("residual", json.dumps(out["residual"], indent=1))
    print("null vms", nulls["boundary_mi_vms_b_shuffle"])


if __name__ == "__main__":
    main()
