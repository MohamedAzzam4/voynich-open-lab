"""Evaluate one generator setting on both pre-registered protocols.

Usage (from the repository root):
    python3 labs/instinct-two/gen/evaluate.py --seeds 11 --params '{"zipf":0.92}'
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np                       # noqa: E402

import auc                                # noqa: E402
from build import build, real_pages       # noqa: E402
from lib import metrics                   # noqa: E402


def evaluate(seed, params, with_nulls=False, null_seed=7):
    real, folios = real_pages()
    auc.set_quires(folios)
    synth, _, _ = build(seed, params, None)
    # build() already matches each page's token count, so no resampling alignment is
    # applied here: resampling with replacement would destroy the arrangement
    # features the protocols are asking about
    fake = synth
    out = {
        "seed": seed,
        "params": params,
        "A": auc.protocol_a(real, fake),
        "B": auc.protocol_b(real, fake),
        "single_feature_A": auc.single_feature_auc(real, fake, auc.A_NAMES),
    }
    m = metrics.corpus_metrics(synth)
    out["metrics"] = {k: m[k] for k in (
        "tokens", "types", "daiin", "H1_char", "H2_char_boundary", "MPD_char",
        "MPD_glyph", "BMI_within", "lag1_min1_pct", "linefill_corr",
        "line_final_m_ratio", "len_mean", "ttr", "hapax_share", "top10_share",
        "q_init_pct", "per_page_letter_tvd")}
    if with_nulls:
        half_a, half_b = auc.null_split_half(real, seed=null_seed)
        oracle = auc.null_page_oracle(real, seed=null_seed)
        glob = auc.null_global_iid(real, seed=null_seed)
        out["nulls"] = {
            "N0_split_half": {"A": auc.protocol_a(half_a, half_b), "B": auc.protocol_b(half_a, half_b)},
            "N1_page_oracle": {"A": auc.protocol_a(real, oracle), "B": auc.protocol_b(real, oracle)},
            "N2_global_iid": {"A": auc.protocol_a(real, glob), "B": auc.protocol_b(real, glob)},
        }
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[11])
    ap.add_argument("--params", default="{}")
    ap.add_argument("--nulls", action="store_true")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    params = json.loads(args.params)
    results = []
    for s in args.seeds:
        r = evaluate(s, params, with_nulls=args.nulls)
        results.append(r)
        print(f"seed {s}: A15 {r['A']['auc15_mean']:.4f}±{r['A']['auc15_sd']:.3f}  "
              f"A6 {r['A']['auc6_mean']:.4f}  B15 {r['B']['auc15']:.4f}  B18 {r['B']['auc18']:.4f}")
        if args.nulls:
            for k, v in r["nulls"].items():
                print(f"   {k:16s} A15 {v['A']['auc15_mean']:.4f}  B15 {v['B']['auc15']:.4f}")
    if len(results) > 1:
        a = [r["A"]["auc15_mean"] for r in results]
        print(f"mean A15 over seeds {np.mean(a):.4f} (sd {np.std(a, ddof=1):.4f})")
    if args.out:
        with open(args.out, "w") as fh:
            json.dump(results, fh, indent=2)


if __name__ == "__main__":
    main()
