"""EXP-52: is the sandhi wall the same in short lines and long lines?

Pre-registered in PREREGISTRATION-2.md. Statistic: the published sandhi gap computed on
within-line pairs inside each line-length bin. Reading: a per-line generator should scale
with the written line; a per-boundary rule (cipher or word-boundary generator) should not.

Run: python3 exp52.py
"""
from __future__ import annotations

import collections
import json

import common
import lanemetrics as lm

BINS = [(2, 4), (5, 7), (8, 11), (12, 99)]


def gap_from_pairs(pairs):
    qo = [a for a, b in pairs if b.startswith("qo")]
    oo = [a for a, b in pairs if b.startswith("o") and not b.startswith("qo")]
    qy = sum(1 for a in qo if a.endswith("y")) / len(qo) if qo else float("nan")
    oy = sum(1 for a in oo if a.endswith("y")) / len(oo) if oo else float("nan")
    se = None
    if qo and oo:
        se = 100 * (qy * (1 - qy) / len(qo) + oy * (1 - oy) / len(oo)) ** 0.5
    return {"qo_n": len(qo), "o_n": len(oo), "qo_pct": round(100 * qy, 2) if qo else None,
            "o_pct": round(100 * oy, 2) if oo else None,
            "gap_pts": round(100 * (qy - oy), 2) if qo and oo else None,
            "gap_se_pts": round(se, 2) if se else None}


def class_gap(pairs):
    """P(next starts qo- | prev ends -dy/-ey) and the baseline next-qo rate."""
    hit = tot = 0
    base_hit = 0
    for a, b in pairs:
        if b.startswith("qo"):
            base_hit += 1
        if lm.ending(a) in ("dy", "ey", "ed"):
            tot += 1
            hit += b.startswith("qo")
    return {"n": tot, "p_qo": round(hit / tot, 4) if tot else None,
            "baseline": round(base_hit / len(pairs), 4) if pairs else None,
            "lift": round((hit / tot) / (base_hit / len(pairs)), 2) if tot and base_hit else None}


def by_bin(page_lines):
    out = {}
    for lo, hi in BINS:
        pairs = []
        nlines = 0
        for page in page_lines:
            for ln in page:
                if lo <= len(ln) <= hi:
                    nlines += 1
                    pairs.extend(zip(ln[:-1], ln[1:]))
        d = gap_from_pairs(pairs)
        d["lines"] = nlines
        d["pairs"] = len(pairs)
        d["class_gap"] = class_gap(pairs)
        out[f"{lo}-{hi}"] = d
    return out


def main():
    c = common.corpus()
    b = common.prose_pages(c, currier="B")
    all_prose = common.prose_pages(c)
    herbal = []
    for p in c.pages:
        if p.meta.get("I") != "H":
            continue
        lines = [ln.words for ln in p.lines if ln.is_prose and ln.words]
        if sum(len(w) for w in lines) >= 40:
            herbal.append(lines)

    out = {"currier_B": by_bin(b), "all_prose": by_bin(all_prose), "herbal_only": by_bin(herbal)}
    for k, v in out.items():
        v["line_lengths"] = dict(collections.Counter(
            len(ln) for page in (b if k == "currier_B" else all_prose if k == "all_prose" else herbal)
            for ln in page).most_common(8))

    g = out["currier_B"]
    short, long_ = g["2-4"]["gap_pts"], g["12-99"]["gap_pts"]
    if short is not None and long_ is not None:
        if short < 10 and long_ > 30:
            verdict = "GENERATOR_line_scaled"
        elif abs(short - long_) <= 10:
            verdict = "CIPHER_per_boundary"
        else:
            verdict = "INTERMEDIATE"
    else:
        verdict = "INCONCLUSIVE"
    out["verdict"] = verdict
    out["short_vs_long"] = {"2-4": short, "12+": long_}

    common.write(
        "EXP-52",
        "Is the sandhi wall the same in short lines and long lines, or does it scale with the "
        "written line?",
        "ZL3b, ParseSpec default, prose loci; Currier B page set as the reference, with "
        "all-prose and herbal-only ($I=H) variants; lines binned by words per line, "
        "within-line pairs only",
        out, {},
        f"{verdict}: gap in the 2-4 word bin is {short} points and in the 12+ bin {long_} "
        f"points on the Currier B page set. Pre-registered reading: below 10 in short lines and "
        f"above 30 in long lines means the rule scales with the written line; gaps within 10 "
        f"points of each other mean the rule is a per-boundary property.",
        notes="lines of one word contribute no pairs and are excluded; bins are words per line",
    )
    print(json.dumps({k: {b_: v[b_] for b_ in v if b_ != "line_lengths"}
                      for k, v in out.items() if isinstance(v, dict) and "2-4" in v}, indent=1))
    print("verdict", verdict, out["short_vs_long"])
    print("line lengths", out["currier_B"]["line_lengths"])


if __name__ == "__main__":
    main()
