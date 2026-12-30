"""Shared plumbing for this lane: corpus loading, the arrangement scorecard, nulls.

Every number this lane publishes goes through `score()`, so a model corpus and the
manuscript are always measured by the same code with the same conventions.
"""
from __future__ import annotations

import collections
import hashlib
import json
import os
import random
import sys
from typing import Dict, List, Sequence

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                    # labs/instinct-two
REPO = os.path.dirname(os.path.dirname(ROOT))   # repository root
sys.path.insert(0, ROOT)

from lib.ivtff import ParseSpec, load_corpus, glyphs   # noqa: E402
from lib import metrics, stats                          # noqa: E402
import lanemetrics as lm                                # noqa: E402

ZL3B = os.path.join(REPO, "data", "ZL3b-n.txt")
IT2A = os.path.join(REPO, "data", "IT2a-n.txt")


def corpus(path: str = ZL3B, spec: ParseSpec = ParseSpec()):
    return load_corpus(path, spec)


def prose_pages(c, currier: str | None = None, min_tokens: int = 40):
    """[page][line][word] over prose lines, optionally one Currier language."""
    out = []
    for p in c.pages:
        if currier and p.currier != currier:
            continue
        lines = [ln.words for ln in p.lines if ln.is_prose and ln.words]
        if sum(len(w) for w in lines) >= min_tokens:
            out.append(lines)
    return out


def score(page_lines, c=None) -> Dict[str, object]:
    """The arrangement scorecard: lib metrics plus this lane's four measures."""
    m = metrics.corpus_metrics(page_lines, corpus_for_cross=c)
    wl = metrics.within_line_pairs(page_lines)
    cells = lm.mi_cells(wl)
    out = {
        "tokens": m["tokens"], "types": m["types"],
        "H1": m["H1_char"], "H2_boundary": m["H2_char_boundary"],
        "len_mean": m["len_mean"], "top10_share": m["top10_share"],
        "BMI_within": m["BMI_within"], "BMI_sequence": m["BMI_sequence"],
        "sandhi_within": m["sandhi_within"],
        "lag1_pct": m["lag1_min1_pct"],
        "line_final_m_ratio": m["line_final_m_ratio"],
        "linefill_corr": m["linefill_corr"],
        "mi_effective_cells": cells["cells"],
        "mi_cells_90pct": cells["cells_90pct"],
    }
    if c is not None:
        out["sandhi_cross_continuation"] = m["sandhi_cross_continuation"]
        out["sandhi_cross_all"] = m["sandhi_cross_all"]
    out["bits_uni"] = round(lm.heldout_bits(page_lines, "none"), 4)
    out["bits_last"] = round(lm.heldout_bits(page_lines, "last"), 4)
    out["bits_prev"] = round(lm.heldout_bits(page_lines, "prev"), 4)
    out["bits_prevpos"] = round(lm.heldout_bits(page_lines, "prevpos"), 4)
    out["extra_from_prev"] = round(out["bits_prev"] - out["bits_last"], 4)
    return out


def boundary_null(page_lines, n: int = 1000, seed: int = 11) -> Dict[str, float]:
    """Within-line word shuffle, boundary MI recomputed each time."""
    rng = random.Random(seed)

    def resample(r):
        sh = []
        for page in page_lines:
            for ln in page:
                x = list(ln)
                r.shuffle(x)
                sh.append(x)
        return metrics.boundary_mi(metrics.within_line_pairs([[ln] for ln in sh]))

    return stats.permutation_test(metrics.boundary_mi(metrics.within_line_pairs(page_lines)),
                                  resample, n=n, seed=seed, alternative="greater")


def code_sha() -> str:
    h = hashlib.sha256()
    for f in ("PREREGISTRATION.md", "lanemetrics.py", "models.py",
              "common.py", "exp45.py", "exp46.py", "exp49.py"):
        p = os.path.join(HERE, f)
        if os.path.exists(p):
            h.update(open(p, "rb").read())
    return h.hexdigest()[:16]


def write(exp_id: str, claim: str, scope: str, metrics_obj, nulls, verdict,
          seeds=None, notes: str = "") -> str:
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    env = {
        "exp_id": exp_id,
        "lane": "structure",
        "claim": claim,
        "pre_registered": "structure-codebook/PREREGISTRATION.md",
        "scope": scope,
        "metrics": metrics_obj,
        "nulls": nulls,
        "verdict": verdict,
        "seeds": seeds or stats.SEEDS,
        "code_sha": code_sha(),
        "notes": notes,
    }
    path = os.path.join(HERE, "results", f"{exp_id}.json")
    stats.write_result(path, env)
    return path


def fmt(x, nd=3):
    return f"{x:.{nd}f}" if isinstance(x, float) else str(x)
