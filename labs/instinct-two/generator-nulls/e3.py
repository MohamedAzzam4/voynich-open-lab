"""E3 (EXP-52): excess word-to-folio topic information, real vs matched generator.

See PRE_REGISTRATION-E3.md. The statistic is ported from the antigravity lab's
compute_excess_topic_mi with 20 fixed shuffles.

Usage (from the repository root):
    python3 labs/instinct-two/gen/e3.py
"""
from __future__ import annotations

import collections
import json
import math
import random
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from build import build, real_pages      # noqa: E402
from lib import metrics                  # noqa: E402

SHUFFLE_SEEDS = list(range(1, 21))       # frozen in the pre-registration

BASE = {"zipf": 0.92, "fit_exp": 10, "close_window": 8, "close_tol": 2,
        "m_final_boost": 1.0, "grad": 0.15, "p_rare": 0.20, "p_pair": 0.0,
        "fit_page_h2": 1, "letter_sd": 0.22, "boundary_sampler": 0, "close_draw": 1,
        "last_window": 10, "fit_bonus": 2}


def mi_words_pages(p_lists):
    N = sum(len(p) for p in p_lists)
    wc = collections.Counter(w for p in p_lists for w in p)
    mi = 0.0
    for p in p_lists:
        n = len(p)
        pc = collections.Counter(p)
        for w, c in pc.items():
            mi += (c / N) * math.log2((c * N) / (wc[w] * n))
    return mi


def excess_topic_mi(pages):
    pl = [[w for ln in pg for w in ln] for pg in pages if sum(len(ln) for ln in pg) >= 20]
    obs = mi_words_pages(pl)
    flat = [w for p in pl for w in p]
    lens = [len(p) for p in pl]
    nulls = []
    for s in SHUFFLE_SEEDS:
        rng = random.Random(s)
        sh = list(flat)
        rng.shuffle(sh)
        sp, idx = [], 0
        for L in lens:
            sp.append(sh[idx:idx + L])
            idx += L
        nulls.append(mi_words_pages(sp))
    return obs - float(np.mean(nulls)), obs, float(np.mean(nulls))


def stats_of(pages):
    m = metrics.corpus_metrics(pages)
    return {"BMI": m["BMI_within"], "qo": m["sandhi_within"]["qo_pct"],
            "o": m["sandhi_within"]["o_pct"], "linefill": m["linefill_corr"],
            "H2": m["H2_char_boundary"], "types": m["types"], "len_mean": m["len_mean"]}


def dist(a, b):
    return (abs(a["BMI"] - b["BMI"]) / 0.015 + abs(a["qo"] - b["qo"]) / 3.0
            + abs(a["linefill"] - b["linefill"]) / 0.05 + abs(a["H2"] - b["H2"]) / 0.03)


def main():
    real, folios = real_pages()
    R = stats_of(real)
    e_real = excess_topic_mi(real)
    print("REAL", {k: round(v, 4) for k, v in R.items()}, "E=%.4f" % e_real[0])

    # ---- calibration on seed 11: pick the closest match of the four criteria
    best, best_d = None, 1e9
    for lift in (1.10, 1.12, 1.15):
        for fb, lw in ((2, 10), (4, 12)):
            p = dict(BASE, lift_exp=lift, fit_bonus=fb, last_window=lw)
            s, _, _ = build(11, p, None)
            st = stats_of(s)
            d = dist(st, R)
            print(f"  calib lift {lift} fb {fb} lw {lw}: d {d:.1f} " +
                  " ".join(f"{k}={st[k]:.4f}" for k in ("BMI", "qo", "linefill", "H2")))
            if d < best_d:
                best_d, best = d, p
    print("chosen setting", best, "distance", round(best_d, 2))

    # ---- matched corpora on fresh seeds 41-45
    rows = []
    for s in (41, 42, 43, 44, 45):
        syn, _, _ = build(s, best, None)
        st = stats_of(syn)
        e = excess_topic_mi(syn)
        rows.append({"seed": s, "E": e[0], "MI_obs": e[1], "MI_null": e[2], **st})
        print(f"seed {s}: E {e[0]:.4f} BMI {st['BMI']:.4f} qo {st['qo']:.2f} "
              f"lf {st['linefill']:.4f} H2 {st['H2']:.4f} types {st['types']}")
    E = [r["E"] for r in rows]
    crit = {
        "BMI": all(abs(r["BMI"] - R["BMI"]) <= 0.015 for r in rows),
        "qo": all(abs(r["qo"] - R["qo"]) <= 3.0 for r in rows),
        "linefill": all(abs(r["linefill"] - R["linefill"]) <= 0.05 for r in rows),
        "H2": all(abs(r["H2"] - R["H2"]) <= 0.03 for r in rows),
    }
    margin = e_real[0] - float(np.mean(E))
    out = {"real": {"E": e_real[0], "MI_obs": e_real[1], "MI_null": e_real[2], **R},
           "matched": rows, "matched_mean_E": float(np.mean(E)),
           "matched_sd_E": float(np.std(E, ddof=1)), "margin": margin,
           "criteria": crit, "setting": best,
           "seed_spread_2sd": 2 * float(np.std(E, ddof=1))}
    print(json.dumps({k: out[k] for k in ("matched_mean_E", "matched_sd_E", "margin",
                                          "criteria", "seed_spread_2sd")}, indent=1))
    json.dump(out, open(Path(__file__).parent / "results" / "E3-raw.json", "w"), indent=2)


if __name__ == "__main__":
    main()


def excess_topic_mi_fast(pages, n_perm=5000, seed=11):
    """Same statistic, vectorised, with the brief's 5,000-draw page-level null."""
    pl = [[w for ln in pg for w in ln] for pg in pages if sum(len(ln) for ln in pg) >= 20]
    vocab = {}
    codes, page_of = [], []
    for i, p in enumerate(pl):
        for w in p:
            if w not in vocab:
                vocab[w] = len(vocab)
            codes.append(vocab[w])
            page_of.append(i)
    codes = np.asarray(codes, dtype=np.int64)
    page_of = np.asarray(page_of, dtype=np.int64)
    n_pages = len(pl)
    sizes = np.bincount(page_of, minlength=n_pages)
    N = len(codes)

    def mi(c, pg):
        joint = np.bincount(c * n_pages + pg, minlength=len(vocab) * n_pages)
        joint = joint[joint > 0].astype(float)
        wc = np.bincount(c, minlength=len(vocab)).astype(float)
        pc = np.bincount(pg, minlength=n_pages).astype(float)
        # joint index -> word, page
        idx = np.nonzero(np.bincount(c * n_pages + pg, minlength=len(vocab) * n_pages))[0]
        w_i, p_i = idx // n_pages, idx % n_pages
        return float(np.sum((joint / N) * np.log2((joint * N) / (wc[w_i] * pc[p_i]))))

    obs = mi(codes, page_of)
    rng = np.random.default_rng(seed)
    nulls = np.empty(n_perm)
    for k in range(n_perm):
        sh = rng.permutation(codes)
        nulls[k] = mi(sh, page_of)
    p = float((np.sum(nulls >= obs) + 1) / (n_perm + 1))
    return {"obs": obs, "null_mean": float(nulls.mean()), "null_sd": float(nulls.std(ddof=1)),
            "exmi": obs - float(nulls.mean()), "p": p, "n_perm": n_perm, "seed": seed}
