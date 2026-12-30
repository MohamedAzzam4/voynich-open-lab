"""Round driver: build with a parameter set, score it, print the headline numbers.

Usage (from the repository root):
    python3 labs/instinct-two/gen/run.py --seeds 11 12 13 --params '{"zipf": 1.0}'
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from lib.ivtff import load_corpus        # noqa: E402
from lib import metrics                  # noqa: E402
from build import build                  # noqa: E402
from score import real_pages             # noqa: E402

HEAD = ["tokens", "types", "daiin", "H2_char_boundary", "MPD_char", "BMI_within",
        "lag1_min1_pct", "linefill_corr", "line_final_m_ratio", "len_mean", "ttr",
        "hapax_share", "top10_share", "q_init_pct", "per_page_letter_tvd"]


def one(seed, params):
    synth, folios, text = build(seed, params, None)
    pl = [ln for pg in synth for ln in pg]
    pages = [[ln for ln in pg] for pg in synth]
    m = metrics.corpus_metrics(pages)
    m["sandhi_within"] = metrics.sandhi(metrics.within_line_pairs(pages))
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[11])
    ap.add_argument("--params", default="{}")
    args = ap.parse_args()
    params = json.loads(args.params)
    real_corpus, real_pl = real_pages()
    rm = metrics.corpus_metrics(real_pl)
    rm["sandhi_within"] = metrics.sandhi(metrics.within_line_pairs(real_pl))
    rows = []
    for s in args.seeds:
        rows.append(one(s, params))
    print(f"{'metric':24s} {'real':>10s} " + " ".join(f"s{s:<9d}" for s in args.seeds))
    for k in HEAD:
        vals = [r.get(k) for r in rows]
        print(f"{k:24s} {rm.get(k, float('nan')):10.4f} " +
              " ".join(f"{v:10.4f}" for v in vals))
    for k in ("qo_pct", "o_pct"):
        vals = [r["sandhi_within"][k] for r in rows]
        print(f"{'sandhi_' + k:24s} {rm['sandhi_within'][k]:10.2f} " +
              " ".join(f"{v:10.2f}" for v in vals))


if __name__ == "__main__":
    main()
