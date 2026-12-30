"""E6 (EXP-62): cross-quire section classification, real vs generator control."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import auc                                   # noqa: E402
from build import build, real_pages           # noqa: E402
from e5 import BASE, page_sections, SECTIONS, fit_ovr, predict   # noqa: E402


def cross_quire(X, y, quires, k, folds=5):
    """Pooled out-of-fold predictions with quire-grouped folds."""
    uq = sorted(set(quires))
    fold_of = {q: i % folds for i, q in enumerate(uq)}
    f = np.array([fold_of[q] for q in quires])
    pred = np.full(len(y), -1)
    for j in range(folds):
        te = f == j
        if te.sum() == 0 or (~te).sum() < k:
            continue
        m = fit_ovr(X[~te], y[~te], k)
        pred[te] = predict(m, X[te])
    ok = pred >= 0
    return pred[ok], y[ok], ok


def acc_of(pred, y):
    return float((pred == y).mean())


def main():
    sec = page_sections()
    real, folios = real_pages()
    auc.set_quires(folios)
    labels = np.array([SECTIONS.get((sec.get(f) or "").lower(), "other") for f in folios])
    keep = labels != "other"
    cls = sorted(set(labels[keep]))
    y = np.array([cls.index(l) if l in cls else -1 for l in labels])[keep]
    quires = [auc.stats_quire(i) for i in range(len(folios))]
    quires = [q for q, k in zip(quires, keep) if k]

    Xr = np.array([auc.feats_a(pg) for pg in real])[keep]
    syn, _, _ = build(41, BASE, None)
    Xs = np.array([auc.feats_a(pg) for pg in syn])[keep]
    k = len(cls)

    pr, yr, _ = cross_quire(Xr, y, quires, k)
    ps, ys, _ = cross_quire(Xs, y, quires, k)
    a_real, a_ctrl = acc_of(pr, yr), acc_of(ps, ys)
    print(f"classes {cls}  pages {len(y)}  quires {len(set(quires))}")
    print(f"real cross-quire {a_real:.3f}   generator control {a_ctrl:.3f}   "
          f"majority {np.bincount(y, minlength=k).max()/len(y):.3f}")

    # bootstrap over pages
    rng = np.random.default_rng(11)
    br, bg = [], []
    n = len(y)
    for _ in range(1000):
        idx = rng.integers(0, n, n)
        br.append((pr[idx] == yr[idx]).mean())
        bg.append((pr[idx] == yr[idx]).mean() - (ps[idx] == ys[idx]).mean())
    br, bg = np.array(br), np.array(bg)
    print(f"real acc 95% CI [{np.percentile(br,2.5):.3f}, {np.percentile(br,97.5):.3f}]")
    print(f"gap {a_real-a_ctrl:+.3f} 95% CI [{np.percentile(bg,2.5):+.3f}, {np.percentile(bg,97.5):+.3f}]")

    # permutation null on the real side
    nulls = []
    for _ in range(200):
        yp = rng.permutation(y)
        p, yy, _ = cross_quire(Xr, yp, quires, k)
        nulls.append(acc_of(p, yy))
    nulls = np.array(nulls)
    print(f"permutation null mean {nulls.mean():.3f} p95 {np.percentile(nulls,95):.3f}")

    out = {"classes": cls, "n_pages": int(len(y)), "n_quires": len(set(quires)),
           "acc_real": a_real, "acc_control": a_ctrl,
           "majority": float(np.bincount(y, minlength=k).max() / len(y)),
           "real_ci": [float(np.percentile(br, 2.5)), float(np.percentile(br, 97.5))],
           "gap": a_real - a_ctrl,
           "gap_ci": [float(np.percentile(bg, 2.5)), float(np.percentile(bg, 97.5))],
           "perm_null": {"mean": float(nulls.mean()), "p95": float(np.percentile(nulls, 95)),
                         "n": 200, "seed": 11}}
    json.dump(out, open(Path(__file__).parent / "results" / "E6-raw.json", "w"), indent=2)


if __name__ == "__main__":
    main()
