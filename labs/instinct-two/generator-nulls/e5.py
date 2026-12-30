"""E5 (EXP-61): section-classifier cross-test. See PRE_REGISTRATION-E5.md."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import auc                                  # noqa: E402
from build import build, real_pages          # noqa: E402

SECTIONS = {"herbal": "herbal", "balneological": "balneological",
            "biological": "balneological", "pharmaceutical": "pharmaceutical",
            "phamaceutical": "pharmaceutical", "astronomical": "astronomical",
            "cosmological": "astronomical", "stars": "astronomical"}
BASE = {"zipf": 0.92, "lift_exp": 1.12, "fit_exp": 10, "fit_bonus": 2, "last_window": 10,
        "close_window": 8, "close_tol": 2, "m_final_boost": 1.0, "grad": 0.15,
        "p_rare": 0.20, "p_pair": 0.0, "fit_page_h2": 1, "letter_sd": 0.22,
        "boundary_sampler": 0, "close_draw": 1}


def page_sections():
    """Section per folio: scan the comment block between a page header and its first
    locus line, and take the first section keyword found there."""
    out = {}
    cur = None
    for raw in open(ROOT / "data" / "ZL3b-n.txt", encoding="utf-8", errors="replace"):
        line = raw.rstrip("\n")
        m = re.match(r"^<([^>]+)>", line)
        if m:
            hdr = m.group(1)
            if "." not in hdr:
                cur = hdr
                out.setdefault(cur, None)
            continue
        if cur and out.get(cur) is None and line.startswith("#"):
            low = line.lower()
            for kw, name in SECTIONS.items():
                if kw in low:
                    out[cur] = name
                    break
    return out


def fit_ovr(X, y, k, l2=1.0, steps=600, lr=0.5):
    W = []
    mu, sd = X.mean(0), X.std(0)
    sd[sd == 0] = 1.0
    Z = (X - mu) / sd
    n = len(y)
    for c in range(k):
        w = np.zeros(Z.shape[1])
        b = 0.0
        t = (y == c).astype(float)
        for _ in range(steps):
            p = 1 / (1 + np.exp(-np.clip(Z @ w + b, -30, 30)))
            g = p - t
            w -= lr * (Z.T @ g / n + l2 * w / n)
            b -= lr * g.mean()
        W.append((w, b))
    return mu, sd, W


def predict(model, X):
    mu, sd, W = model
    Z = (X - mu) / sd
    S = np.stack([Z @ w + b for w, b in W], axis=1)
    return S.argmax(1)


def acc(model, X, y):
    return float((predict(model, X) == y).mean())


def main():
    sec = page_sections()
    real, folios = real_pages()
    auc.set_quires(folios)
    labels = np.array([SECTIONS.get((sec.get(f) or "").lower(), "other") for f in folios])
    keep = labels != "other"
    keep &= np.isin(labels, list(set(SECTIONS.values())))
    print("section counts (real pages):",
          {k: int((labels == k).sum()) for k in sorted(set(labels))})
    if len(set(labels[keep])) < 3:
        print("NOT RUNNABLE: fewer than three sections recovered")
        return
    cls = sorted(set(labels[keep]))
    y = np.array([cls.index(l) if l in cls else -1 for l in labels])[keep]

    syn, _, _ = build(41, BASE, None)
    Xr = np.array([auc.feats_a(pg) for pg in real])[keep]
    Xs = np.array([auc.feats_a(pg) for pg in syn])[keep]
    k = len(cls)
    out = {"classes": cls, "n_real": int(keep.sum())}
    print(f"{'direction':28s} {'accuracy':>9s}")

    def run(name, Xtr, ytr, Xte, yte):
        m = fit_ovr(Xtr, ytr, k)
        a = acc(m, Xte, yte)
        base = float(np.bincount(yte, minlength=k).max() / len(yte))
        out[name] = {"acc": a, "majority": base}
        print(f"{name:28s} {a:9.3f}   majority {base:.3f}")
        return a

    run("synthetic -> real", Xs, y, Xr, y)
    run("real -> synthetic", Xr, y, Xs, y)

    # within-corpus ceilings: odd/even pages
    idx = np.arange(len(y))
    tr, te = idx % 2 == 0, idx % 2 == 1
    run("real half -> real half", Xr[tr], y[tr], Xr[te], y[te])
    run("synth half -> synth half", Xs[tr], y[tr], Xs[te], y[te])

    # permutation null on the cross direction
    rng = np.random.default_rng(11)
    nulls = []
    for _ in range(200):
        yp = rng.permutation(y)
        m = fit_ovr(Xs, yp, k, steps=200)
        nulls.append(acc(m, Xr, y))
    nulls = np.array(nulls)
    out["perm_null"] = {"mean": float(nulls.mean()), "p95": float(np.percentile(nulls, 95)),
                        "n": 200, "seed": 11}
    print("permutation null on synthetic->real: mean %.3f p95 %.3f" %
          (nulls.mean(), np.percentile(nulls, 95)))
    json.dump(out, open(Path(__file__).parent / "results" / "E5-raw.json", "w"), indent=2)


if __name__ == "__main__":
    main()
