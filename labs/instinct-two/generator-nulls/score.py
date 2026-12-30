"""Scorecard: one generated corpus against the pinned real page set.

Usage (from the repository root):
    python3 labs/instinct-two/gen/score.py labs/instinct-two/gen/corpora/SYNTH44_s11.txt
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from lib.ivtff import load_corpus          # noqa: E402
from lib import metrics                    # noqa: E402

ZL3B = ROOT / "data" / "ZL3b-n.txt"
IT2A = ROOT / "data" / "IT2a-n.txt"

# metrics compared against the real corpus, with the relative weight each one has
# in the report (all are printed; this list only fixes the order)
KEYS = [
    "tokens", "types", "daiin", "H1_char", "H2_char_boundary", "H2_char_internal",
    "IoC_raw", "MPD_char", "MPD_glyph", "BMI_within", "BMI_sequence",
    "lag1_min1_pct", "linefill_corr", "line_final_m_ratio", "len_mean", "len_sd",
    "ttr", "hapax_share", "top10_share", "q_init_pct", "y_final_pct",
    "per_page_letter_tvd",
]


def real_pages():
    corpus = load_corpus(str(ZL3B))
    return corpus, corpus.page_lines("B", 40)


def synth_pages(path):
    corpus = load_corpus(str(path))
    return corpus, corpus.page_lines("B", 40)


def sandhi_bundle(corpus, page_lines):
    out = {}
    for key, val in metrics.corpus_metrics(page_lines, corpus_for_cross=corpus).items():
        if key.startswith("sandhi"):
            out[key] = val
    return out


def compare(synth_path, real_corpus=None, real_pl=None):
    if real_corpus is None:
        real_corpus, real_pl = real_pages()
    sc, sp = synth_pages(synth_path)
    rm = metrics.corpus_metrics(real_pl, corpus_for_cross=real_corpus)
    sm = metrics.corpus_metrics(sp, corpus_for_cross=sc)
    real_types = {w for pg in real_pl for ln in pg for w in ln}
    synth_words = [w for pg in sp for ln in pg for w in ln]
    minted = [w for w in synth_words if w not in real_types]
    out = {
        "corpus": str(synth_path),
        "real": rm, "synth": sm,
        "delta": {}, "rel_pct": {},
        "sandhi_real": sandhi_bundle(real_corpus, real_pl),
        "sandhi_synth": sandhi_bundle(sc, sp),
        "minted_types": len(set(minted)),
        "minted_tokens": len(minted),
        "minted_pct": 100.0 * len(minted) / len(synth_words) if synth_words else 0.0,
    }
    for k in KEYS:
        a, b = sm.get(k), rm.get(k)
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            out["delta"][k] = a - b
            out["rel_pct"][k] = 100.0 * (a - b) / b if b else 0.0
    return out


def print_report(res):
    rm, sm = res["real"], res["synth"]
    print(f"{'metric':26s} {'real':>10s} {'synth':>10s} {'delta':>10s} {'%':>7s}")
    for k in KEYS:
        a, b = rm.get(k), sm.get(k)
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            pct = 100.0 * (a - b) / b if b else 0.0
            print(f"{k:26s} {a:10.4f} {b:10.4f} {a-b:+10.4f} {pct:+7.1f}")
    for k in ("sandhi_within", "sandhi_cross_continuation"):
        a = res["sandhi_real"].get(k, {})
        b = res["sandhi_synth"].get(k, {})
        print(f"{k:26s} qo {a.get('qo_pct',0):6.2f} -> {b.get('qo_pct',0):6.2f} | "
              f"o {a.get('o_pct',0):6.2f} -> {b.get('o_pct',0):6.2f}")
    print(f"{'minted':26s} {res['minted_types']:10d} types, "
          f"{res['minted_tokens']:6d} tokens, {res['minted_pct']:.2f} %")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    res = compare(sys.argv[1])
    print_report(res)
    if len(sys.argv) > 2:
        with open(sys.argv[2], "w") as fh:
            json.dump(res, fh, indent=2)


if __name__ == "__main__":
    main()
