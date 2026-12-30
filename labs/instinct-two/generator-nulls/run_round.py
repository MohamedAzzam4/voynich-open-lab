#!/usr/bin/env python3
"""Run one generator round from a frozen parameter set.

Rounds 1 to 3 were each launched from a throwaway script, so their result files name a
code revision but not the command that produced them. This is that command.

    python3 labs/instinct-two/generator-nulls/run_round.py \
        --params '{"zipf":0.92,"lift_exp":1.1,...}' --seeds 31 32 33 34 35

With --out it writes a result envelope; without it, it prints the per-seed table, which
is the check to run before trusting a committed result.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

LANE = Path(__file__).resolve().parent
sys.path.insert(0, str(LANE.parent))
sys.path.insert(0, str(LANE))

import auc                                        # noqa: E402
from build import build, real_pages               # noqa: E402
from lib import metrics, stats                    # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--params", required=True, help="frozen parameter JSON")
    ap.add_argument("--seeds", type=int, nargs="+", required=True)
    ap.add_argument("--exp-id", default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    params = json.loads(args.params)

    real, folios = real_pages()
    auc.set_quires(folios)
    runs = []
    for s in args.seeds:
        synth, _, _ = build(s, params, None)
        a, b = auc.protocol_a(real, synth), auc.protocol_b(real, synth)
        m = metrics.corpus_metrics(synth)
        runs.append({"seed": s, "A": a, "B": b, "metrics": m})
        print(f"seed {s}: A15 {a['auc15_mean']:.4f} A6 {a['auc6_mean']:.4f} "
              f"B15 {b['auc15']:.4f} B18 {b['auc18']:.4f} "
              f"types {m['types']} BMI {m['BMI_within']} linefill {m['linefill_corr']}")

    a15 = [r["A"]["auc15_mean"] for r in runs]
    b15 = [r["B"]["auc15"] for r in runs]
    print(f"mean A15 {np.mean(a15):.4f} sd {np.std(a15, ddof=1):.4f}  "
          f"mean B15 {np.mean(b15):.4f} sd {np.std(b15, ddof=1):.4f}")

    if args.out:
        envelope = {
            "exp_id": args.exp_id or "UNSET",
            "lane": "generator-nulls",
            "claim": "reproduction of a frozen generator round",
            "pre_registered": "see the round's PRE_REGISTRATION file",
            "scope": {"corpus": "data/ZL3b-n.txt", "pages": "Currier B prose, >= 40 words"},
            "metrics": {"A15_mean": float(np.mean(a15)), "A15_sd": float(np.std(a15, ddof=1)),
                        "B15_mean": float(np.mean(b15)), "B15_sd": float(np.std(b15, ddof=1)),
                        "per_seed": runs},
            "nulls": {},
            "verdict": "REPRODUCTION",
            "seeds": {"reported": args.seeds},
            "params": params,
            "code_sha": stats.sha256_of(__file__),
            "notes": "driver added by the coordinator so a round can be re-run from the repository",
        }
        stats.write_result(args.out, envelope)
        print("wrote", args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
