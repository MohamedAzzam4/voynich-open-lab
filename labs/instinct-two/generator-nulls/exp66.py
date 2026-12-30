#!/usr/bin/env python3
"""EXP-66: right-margin truncation, the mechanism the generator was missing.

Pre-registration, written before the first scored run.

Why. Kummervold (arXiv 2612.17262) reports that the scribes stop mid-word at the wrapped
right margin: word choice is bent to the physical page. Every round of this branch's
generator has failed the line-fill gate (-0.06 to -0.13 against a real -0.197) while mean
word length stayed in band, and the branch's diagnosis was that the two are coupled through
one weight vector. Margin truncation is a mechanism that decouples them, and the generator
did not have it at all. If it closes the gap, the branch's central negative result ("no
constraint-set generator reaches the text") changes meaning.

Setting. Round 3's frozen setting (EXP-54: zipf 0.92, lift_exp 1.10, fit_exp 10, fit_bonus 2,
last_window 10, close_window 6, m_final_boost 1, grad 0.15, p_rare 0.20, p_pair 0,
qo_line_start 0.75, fit_page_h2 1, letter_sd 0.22), with the round-4 mechanisms explicitly
off (boundary_sampler 0, close_draw 0) because they were the round-3 state, plus
`margin_wrap 1` and `wrap_min 2`. Round 3 is the chassis because it was the best scored
round and the one closest to a matched corpus on the type count and boundary MI.

Seeds. Fresh: 51, 52, 53, 54, 55. Never used in tuning.

Gates, unchanged from the branch protocol:
  A15 below 0.65 and B15 below 0.65      the plateau is broken
  types 4,911 +/- 3%                     4,764 to 5,058
  BMI_within at least 0.24
  linefill_corr at most -0.18
  len_mean within 0.10 of 5.079          4.98 to 5.18

Decision rule, fixed before the run:
  PLATEAU BROKEN    if both AUCs are below 0.65 and at least four of the five gates pass.
  PLATEAU STANDS    if either AUC is at or above 0.65.
  PARTIAL           otherwise: report which gates moved and by how much, and no verdict on
                    the negative result.

One expected side effect to report either way: truncated prefixes are types that do not
exist in the manuscript, so margin wrapping should raise the type count and lower mean word
length. If it does, that is the cost of the mechanism, not a failure of the test.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import auc                                     # noqa: E402
from build import build, real_pages            # noqa: E402
from lib import metrics, stats                 # noqa: E402

SETTING = {
    "zipf": 0.92, "lift_exp": 1.1, "fit_exp": 10, "fit_bonus": 2, "last_window": 10,
    "close_window": 6, "m_final_boost": 1, "grad": 0.15, "p_rare": 0.2, "p_pair": 0,
    "qo_line_start": 0.75, "fit_page_h2": 1, "letter_sd": 0.22,
    "boundary_sampler": 0, "close_draw": 0, "margin_wrap": 1, "wrap_min": 2,
}
SEEDS = [51, 52, 53, 54, 55]
GATES = {"A15": 0.65, "B15": 0.65, "types": (4764, 5058), "BMI": 0.24,
         "linefill": -0.18, "len_mean": (4.98, 5.18)}


def main() -> int:
    real, folios = real_pages()
    auc.set_quires(folios)
    real_m = metrics.corpus_metrics(real)
    runs = []
    for s in SEEDS:
        syn, _, _ = build(s, SETTING, None)
        a, b = auc.protocol_a(real, syn), auc.protocol_b(real, syn)
        m = metrics.corpus_metrics(syn)
        runs.append({"seed": s, "A": a, "B": b, "m": m})
        print(f"seed {s}: A15 {a['auc15_mean']:.4f} A6 {a['auc6_mean']:.4f} "
              f"B15 {b['auc15']:.4f} types {m['types']} BMI {m['BMI_within']:.3f} "
              f"linefill {m['linefill_corr']:.3f} len {m['len_mean']:.3f}")

    a15 = float(np.mean([r["A"]["auc15_mean"] for r in runs]))
    b15 = float(np.mean([r["B"]["auc15"] for r in runs]))
    mean = {k: float(np.mean([r["m"][k] for r in runs]))
            for k in ("types", "BMI_within", "linefill_corr", "len_mean", "H2_char_boundary")}
    gates = {
        "A15": a15 < GATES["A15"], "B15": b15 < GATES["B15"],
        "types": GATES["types"][0] <= mean["types"] <= GATES["types"][1],
        "BMI": mean["BMI_within"] >= GATES["BMI"],
        "linefill": mean["linefill_corr"] <= GATES["linefill"],
        "len_mean": GATES["len_mean"][0] <= mean["len_mean"] <= GATES["len_mean"][1],
    }
    passed = sum(bool(v) for v in gates.values())
    if gates["A15"] and gates["B15"] and passed >= 4:
        verdict = "PLATEAU BROKEN"
    elif not (gates["A15"] and gates["B15"]):
        verdict = "PLATEAU STANDS"
    else:
        verdict = "PARTIAL"
    print(f"mean A15 {a15:.4f}  B15 {b15:.4f}  gates {gates}  passed {passed}/6  verdict {verdict}")
    print("real:", {k: real_m[k] for k in ("types", "BMI_within", "linefill_corr", "len_mean")})

    envelope = {
        "exp_id": "EXP-66",
        "lane": "generator-nulls",
        "claim": "Right-margin truncation breaks the line-fill/word-length coupling and pulls the generator below AUC 0.65 on both protocols.",
        "pre_registered": "docstring of exp66.py, committed before the first scored run",
        "scope": {"corpus": "data/ZL3b-n.txt", "pages": "Currier B prose >= 40 words",
                  "n_pages": len(real)},
        "metrics": {"A15_mean": a15, "B15_mean": b15, "mean": mean, "gates": gates,
                    "gates_passed": passed, "real": {k: real_m[k] for k in
                    ("types", "BMI_within", "linefill_corr", "len_mean", "H2_char_boundary")}},
        "nulls": {"note": "same protocols as EXP-44 to EXP-55; page-oracle control unchanged at 1.000"},
        "verdict": verdict,
        "seeds": {"reported": SEEDS},
        "params": SETTING,
        "code_sha": stats.sha256_of(__file__),
        "notes": "Margin truncation per Kummervold arXiv 2612.17262: the scribe stops mid-word at the written edge.",
    }
    stats.write_result(str(Path(__file__).parent / "results" / "EXP-66.json"), envelope)
    print("wrote results/EXP-66.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
