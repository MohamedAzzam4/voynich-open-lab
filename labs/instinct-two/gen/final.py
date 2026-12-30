"""Final pre-registered run for EXP-44: fresh seeds, nulls, ablations, result envelope.

Usage (from the repository root):
    python3 labs/instinct-two/gen/final.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import auc                                  # noqa: E402
from build import build, real_pages, to_ivtff   # noqa: E402
from lib import metrics, stats              # noqa: E402

# the round the coordinate walk stopped on (see REPORT.md, rounds R0-R9)
FINAL = {
    "zipf": 0.92, "lift_exp": 1.2, "fit_exp": 10.0, "fit_bonus": 2.0,
    "last_window": 10.0, "close_window": 6.0, "m_final_boost": 40.0, "grad": 1.0,
    "p_rare": 0.14,
}
FRESH_SEEDS = [21, 22, 23, 24, 25]          # never used for tuning
ABLATIONS = {
    "no_boundary_lift": {"lift_exp": 0.0},
    "no_letter_mix": {"letter_sd": 0.0},
    "no_dominant_words": {"dom_k": 0},
    "no_sandhi": {"qo_after_y": 1.0, "qo_elsewhere": 1.0, "qo_line_start": 1.0, "o_after_y": 1.0},
    "no_collocation": {"p_pair": 0.0},
    "no_line_final_m": {"m_final_boost": 1.0},
    "no_margin_fit": {"fit_exp": 0.0, "fit_bonus": 0.0},
}
OUT = Path(__file__).resolve().parent / "results" / "EXP-44.json"
CORPUS = Path(__file__).resolve().parent / "corpora" / "SYNTH44_final_s21.txt"


CACHE = Path("/tmp/final_seeds.json")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", default="all", choices=["all", "seeds", "rest"])
    args = ap.parse_args()
    real, folios = real_pages()
    auc.set_quires(folios)
    real_m = metrics.corpus_metrics(real)

    runs = []
    if args.stage == "rest":
        runs = json.load(open(CACHE))
        synth = None
    for s in ([] if args.stage == "rest" else FRESH_SEEDS):
        synth, _, _ = build(s, FINAL, None)
        pa = auc.protocol_a(real, synth)
        pb = auc.protocol_b(real, synth)
        m = metrics.corpus_metrics(synth)
        runs.append({"seed": s, "A": pa, "B": pb, "metrics": m})
        print(f"seed {s}: A15 {pa['auc15_mean']:.4f}±{pa['auc15_sd']:.3f} "
              f"A6 {pa['auc6_mean']:.4f} B15 {pb['auc15']:.4f} B18 {pb['auc18']:.4f} "
              f"types {m['types']} BMI {m['BMI_within']} linefill {m['linefill_corr']}")

    if args.stage == "seeds":
        json.dump(runs, open(CACHE, "w"))
        return
    # keep one corpus on disk as the deliverable artifact
    synth, folios, text = build(FRESH_SEEDS[0], FINAL, str(CORPUS))

    a15 = [r["A"]["auc15_mean"] for r in runs]
    a6 = [r["A"]["auc6_mean"] for r in runs]
    b15 = [r["B"]["auc15"] for r in runs]
    b18 = [r["B"]["auc18"] for r in runs]
    summary = {
        "A15_mean": float(np.mean(a15)), "A15_sd": float(np.std(a15, ddof=1)),
        "A6_mean": float(np.mean(a6)),
        "B15_mean": float(np.mean(b15)), "B15_sd": float(np.std(b15, ddof=1)),
        "B18_mean": float(np.mean(b18)),
        "metrics_mean": {k: float(np.mean([r["metrics"][k] for r in runs]))
                         for k in runs[0]["metrics"]
                         if isinstance(runs[0]["metrics"][k], (int, float))},
        "real": real_m,
        "single_feature_A": auc.single_feature_auc(real, synth, auc.A_NAMES),
    }

    # ---- nulls ----------------------------------------------------------
    half_a, half_b = auc.null_split_half(real, seed=7)
    oracle = auc.null_page_oracle(real, seed=7)
    glob = auc.null_global_iid(real, seed=7)
    nulls = {
        "N0_split_half": {"A": auc.protocol_a(half_a, half_b), "B": auc.protocol_b(half_a, half_b)},
        "N1_page_oracle": {"A": auc.protocol_a(real, oracle), "B": auc.protocol_b(real, oracle)},
        "N2_global_iid": {"A": auc.protocol_a(real, glob), "B": auc.protocol_b(real, glob)},
    }
    for k, v in nulls.items():
        print(f"{k:16s} A15 {v['A']['auc15_mean']:.4f}  B15 {v['B']['auc15']:.4f}")

    # ---- ablations ------------------------------------------------------
    ab = {}
    for name, over in ABLATIONS.items():
        params = dict(FINAL, **over)
        s_synth, _, _ = build(FRESH_SEEDS[0], params, None)
        pa = auc.protocol_a(real, s_synth)
        m = metrics.corpus_metrics(s_synth)
        ab[name] = {"A15": pa["auc15_mean"], "BMI_within": m["BMI_within"],
                    "linefill_corr": m["linefill_corr"], "types": m["types"]}
        print(f"ablation {name:18s} A15 {pa['auc15_mean']:.4f} BMI {m['BMI_within']:.4f} "
              f"linefill {m['linefill_corr']:.4f}")

    verdict = ("CONFIRMED" if (summary["A15_mean"] < 0.65 and summary["B15_mean"] < 0.65)
               else "FALSIFIED")
    envelope = {
        "exp_id": "EXP-44",
        "lane": "gen",
        "claim": ("A generator built only from the agreed constraint set, with the "
                  "Instinct round-11 mechanism reconstructed and extended with the "
                  "line-final -m channel and an empirical length profile, stays below "
                  "15-feature AUC 0.65 on both pre-registered protocols."),
        "pre_registered": "labs/instinct-two/gen/PRE_REGISTRATION.md",
        "scope": {"corpus": "data/ZL3b-n.txt", "parse": "lib.ivtff default (braces=unwrap, uncertain=glyph, alt=first)",
                  "pages": "Currier B, prose, >= 40 words", "n_pages": len(real)},
        "metrics": summary,
        "nulls": nulls,
        "ablations": ab,
        "verdict": verdict,
        "seeds": {"tuning": [11, 12, 13], "reported": FRESH_SEEDS, "band": stats.SEEDS["band"]},
        "params": FINAL,
        "code_sha": stats.sha256_of(str(Path(__file__))),
        "notes": ("Reconstruction, not the original round: the round-11 code was never "
                  "committed. Tuning seeds 11-13, reported seeds 21-25, per "
                  "PRE_REGISTRATION.md section 4."),
    }
    stats.write_result(str(OUT), envelope)
    print("wrote", OUT, "verdict", verdict)


if __name__ == "__main__":
    main()
