"""EXP-57: the line-unit test, exactly as briefed (E1).

Run: python3 exp57.py
"""
from __future__ import annotations

import collections
import json

import numpy as np

import common
import lanemetrics as lm
from lib import metrics

CLASSES = [("short", 1, 4), ("medium", 5, 9), ("long", 10, 999)]
SEED = 11
DRAWS = 5000


def usable(pairs):
    return [(a, b) for a, b in pairs if b.startswith("qo") or
            (b.startswith("o") and not b.startswith("qo"))]


def cell(pairs):
    up = usable(pairs)
    s = metrics.sandhi(up)
    hit = tot = 0
    base_hit = 0
    for a, b in up:
        base_hit += b.startswith("qo")
        if lm.ending(a) in ("dy", "ey", "ed"):
            tot += 1
            hit += b.startswith("qo")
    s["ending_class"] = {"n": tot, "p_qo": round(hit / tot, 4) if tot else None,
                         "baseline": round(base_hit / len(up), 4) if up else None,
                         "lift": round((hit / tot) / (base_hit / len(up)), 2) if tot and base_hit else None}
    s["pairs_total"] = len(pairs)
    s["pairs_usable"] = len(up)
    # 95% half-width of the gap
    if s["qo_n"] and s["o_n"]:
        p1, p2 = s["qo_pct"] / 100, s["o_pct"] / 100
        se = 100 * (p1 * (1 - p1) / s["qo_n"] + p2 * (1 - p2) / s["o_n"]) ** 0.5
        s["gap_halfwidth_95"] = round(1.96 * se, 2)
    return s


def by_class(page_lines):
    out = {}
    for name, lo, hi in CLASSES:
        pairs = []
        for page in page_lines:
            for ln in page:
                if lo <= len(ln) <= hi:
                    pairs.extend(zip(ln[:-1], ln[1:]))
        out[name] = cell(pairs)
    return out


def stratified_null(page_lines, draws=DRAWS, seed=SEED):
    """Permute target onsets inside each length class; null distribution of short-long."""
    classes = {}
    for name, lo, hi in CLASSES:
        ends_y, onsets = [], []
        for page in page_lines:
            for ln in page:
                if not (lo <= len(ln) <= hi):
                    continue
                for a, b in zip(ln[:-1], ln[1:]):
                    o = 2 if b.startswith("qo") else (1 if (b.startswith("o") and not b.startswith("qo")) else 0)
                    if o:
                        ends_y.append(1 if a.endswith("y") else 0)
                        onsets.append(o)
        classes[name] = (np.asarray(ends_y, dtype=np.int8), np.asarray(onsets, dtype=np.int8))

    def gap_from(ends_y, onsets):
        q = onsets == 2
        o = onsets == 1
        if q.sum() == 0 or o.sum() == 0:
            return float("nan")
        return 100 * (ends_y[q].mean() - ends_y[o].mean())

    rng = np.random.default_rng(seed)
    obs = gap_from(*classes["short"]) - gap_from(*classes["long"])
    null = []
    for _ in range(draws):
        vals = {}
        for name, (ends_y, onsets) in classes.items():
            n = len(onsets)
            n_y = int(ends_y.sum())
            if n_y == 0 or n == 0:
                vals[name] = float("nan")
                continue
            # draw which n_y positions carry a -y predecessor, then read their onsets
            idx = rng.choice(n, size=n_y, replace=False)
            hit_q = int((onsets[idx] == 2).sum())
            hit_o = int((onsets[idx] == 1).sum())
            n_q = int((onsets == 2).sum())
            n_o = int((onsets == 1).sum())
            vals[name] = 100 * (hit_q / n_q - hit_o / n_o) if n_q and n_o else float("nan")
        null.append(vals["short"] - vals["long"])
    null = np.asarray(null, dtype=float)
    p = float((np.abs(null) >= abs(obs)).mean())
    return {"observed_difference": round(obs, 3),
            "null_mean": round(float(np.nanmean(null)), 3),
            "null_sd": round(float(np.nanstd(null)), 3),
            "null_2.5": round(float(np.nanpercentile(null, 2.5)), 3),
            "null_97.5": round(float(np.nanpercentile(null, 97.5)), 3),
            "p_two_sided": round(p, 4), "draws": draws, "seed": seed}


def cross_line_by_class(c):
    """Targets at word 1 of a line (cross-line pairs), and within-line targets."""
    out = {}
    for name, lo, hi in CLASSES:
        pairs = []
        for p in c.pages:
            if p.currier != "B":
                continue
            lines = [ln for ln in p.lines if ln.is_prose and ln.words]
            if sum(len(ln.words) for ln in lines) < 40:
                continue
            for a, b in zip(lines[:-1], lines[1:]):
                if b.cont != "+":
                    continue
                if lo <= len(b.words) <= hi:
                    pairs.append((a.words[-1], b.words[0]))
        out[name] = cell(pairs)
    return out


def rc_population(c):
    pairs = []
    for p in c.pages:
        for ln in p.lines:
            if ln.typ in ("R", "C") and len(ln.words) >= 2:
                pairs.extend(zip(ln.words[:-1], ln.words[1:]))
    return cell(pairs)


def main():
    c = common.corpus()
    b = common.prose_pages(c, currier="B")
    all_prose = common.prose_pages(c)
    it = common.corpus(common.IT2A)
    itb = common.prose_pages(it, currier="B")

    out = {"currier_B": by_class(b), "all_prose": by_class(all_prose),
           "IT2a_currier_B": by_class(itb),
           "cross_line_targets_by_class": cross_line_by_class(c),
           "radial_circular": rc_population(c)}
    out["null_currier_B"] = stratified_null(b)
    out["null_IT2a"] = stratified_null(itb)

    g = out["currier_B"]
    short, long_ = g["short"]["gap_pts"], g["long"]["gap_pts"]
    p = out["null_currier_B"]["p_two_sided"]
    min_usable = min(v["pairs_usable"] for v in g.values())
    power = {"min_usable_pairs": min_usable, "short_halfwidth_95": g["short"].get("gap_halfwidth_95"),
             "short_can_exclude_10pts": (g["short"].get("gap_halfwidth_95") is not None and
                                         short - g["short"]["gap_halfwidth_95"] > 10)}
    if min_usable < 100:
        verdict = "UNDERPOWERED"
    elif short is not None and long_ is not None and short < 10 and long_ > 30 and p < 0.01:
        verdict = "GENERATOR_line_scaled"
    elif short is not None and long_ is not None and short >= 0.6 * long_ and p >= 0.01:
        verdict = "WORD_PAIR_stable"
    else:
        verdict = "INCONCLUSIVE"
    out["power"] = power
    out["verdict"] = verdict
    out["ratio_short_over_long"] = round(short / long_, 3) if short and long_ else None
    it_short = out["IT2a_currier_B"]["short"]["gap_pts"]
    it_long = out["IT2a_currier_B"]["long"]["gap_pts"]
    out["IT2a_replication"] = {"short": it_short, "long": it_long,
                               "ratio": round(it_short / it_long, 3) if it_short and it_long else None,
                               "null_p": out["null_IT2a"]["p_two_sided"]}

    common.write(
        "EXP-57",
        "Is the line-internal sandhi reset a property of the written line or of the word pair?",
        "ZL3b default parse, prose P loci, Currier B (87 pages) as the reference, all-prose and "
        "IT2a Currier B for replication, R/C loci as corroboration; line classes short <=4, "
        "medium 5-9, long >=10 words; ending-class conditional with the bare o- control",
        out,
        {"stratified_onset_permutation_currier_B": out["null_currier_B"],
         "stratified_onset_permutation_IT2a": out["null_IT2a"]},
        f"{verdict}: short-line gap {short} points, long-line gap {long_}, ratio "
        f"{out['ratio_short_over_long']}, short-minus-long difference "
        f"{out['null_currier_B']['observed_difference']} against a stratified null "
        f"({out['null_currier_B']['null_mean']} +/- {out['null_currier_B']['null_sd']}), "
        f"p = {p}. Power: {json.dumps(power)}. IT2a replication "
        f"{json.dumps(out['IT2a_replication'])}.",
        notes="thresholds and the reading of the p<0.01 clause fixed in PREREGISTRATION-3.md",
    )
    print(json.dumps({k: {kk: {x: v[kk][x] for x in ('qo_pct','o_pct','gap_pts','qo_n','o_n','pairs_usable','gap_halfwidth_95') if x in v[kk]}
                          for kk in v if isinstance(v.get(kk), dict)}
                      for k, v in out.items()
                      if isinstance(v, dict) and "short" in v}, indent=1))
    print("null", out["null_currier_B"])
    print("power", power, "verdict", verdict, "ratio", out["ratio_short_over_long"])
    print("IT2a", out["IT2a_replication"])
    print("R/C", out["radial_circular"])
    print("cross-line", {k: {x: v[x] for x in ('gap_pts','qo_n','o_n','pairs_usable')} for k, v in out["cross_line_targets_by_class"].items()})


if __name__ == "__main__":
    main()
