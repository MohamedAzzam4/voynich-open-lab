"""Null controls, seeds and the classifier protocol.

Two rules from the repository's CONTRIBUTING.md are enforced here rather than
described: every positive claim carries a permutation null with the seed recorded,
and the classifier is always trained on held-out quires so a page cannot leak into
its own training fold.
"""
from __future__ import annotations

import collections
import hashlib
import json
import math
import random
from typing import Callable, Dict, Iterable, List, Optional, Sequence

import numpy as np

# Frozen seed set. Add a seed, never replace one: a round that changed its seed set
# is not comparable with the rounds before it.
SEEDS: Dict[str, object] = {
    "smoke": 3,
    "main": 11,
    "band": [3, 5, 11, 13, 17],
    "permutations": 5000,
}


def auc(scores_pos: Sequence[float], scores_neg: Sequence[float]) -> float:
    """Rank AUC with ties counted as half."""
    pos = np.asarray(scores_pos, dtype=float)
    neg = np.asarray(scores_neg, dtype=float)
    if len(pos) == 0 or len(neg) == 0:
        return float("nan")
    allv = np.concatenate([pos, neg])
    order = allv.argsort()
    ranks = np.empty(len(allv), dtype=float)
    ranks[order] = np.arange(1, len(allv) + 1)
    # average ranks for ties
    for v in np.unique(allv):
        idx = np.where(allv == v)[0]
        if len(idx) > 1:
            ranks[idx] = ranks[idx].mean()
    rp = ranks[:len(pos)].sum()
    return float((rp - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg)))


def permutation_test(observed: float, resample: Callable[[random.Random], float],
                     n: int = 5000, seed: int = 11, alternative: str = "two-sided") -> Dict[str, float]:
    """Monte-Carlo null. Returns the null mean, Z and the empirical p-value."""
    rng = random.Random(seed)
    nulls = [resample(rng) for _ in range(n)]
    mu = float(np.mean(nulls))
    sd = float(np.std(nulls, ddof=1)) if n > 1 else 0.0
    z = (observed - mu) / sd if sd else float("nan")
    if alternative == "greater":
        p = (sum(1 for x in nulls if x >= observed) + 1) / (n + 1)
    elif alternative == "less":
        p = (sum(1 for x in nulls if x <= observed) + 1) / (n + 1)
    else:
        p = (sum(1 for x in nulls if abs(x - mu) >= abs(observed - mu)) + 1) / (n + 1)
    return {"observed": observed, "null_mean": mu, "null_sd": sd, "Z": z, "p": p,
            "n": n, "seed": seed, "alternative": alternative}


def stratified_shuffle(items: Sequence, groups: Sequence, rng: random.Random) -> List:
    """Shuffle within groups only, so a dialect or length stratum cannot drift."""
    by = collections.defaultdict(list)
    for it, g in zip(items, groups):
        by[g].append(it)
    out = []
    for g in sorted(by, key=str):
        bucket = list(by[g])
        rng.shuffle(bucket)
        out.extend(bucket)
    return out


def _fit_logistic(X: np.ndarray, y: np.ndarray, l2: float = 1.0, iters: int = 400, lr: float = 0.5) -> np.ndarray:
    X = np.hstack([np.ones((X.shape[0], 1)), X])
    w = np.zeros(X.shape[1])
    n = X.shape[0]
    for _ in range(iters):
        z = X @ w
        p = 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))
        grad = X.T @ (p - y) / n
        grad[1:] += l2 * w[1:] / n
        w -= lr * grad
    return w


def held_out_group_auc(X: np.ndarray, y: np.ndarray, groups: Sequence,
                       folds: int = 5, seed: int = 11) -> Dict[str, object]:
    """Train on all but one group-fold, score the held-out pages, pool the AUC.

    X: pages x features, y: 1 real / 0 synthetic, groups: quire label per page.
    """
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    uniq = sorted(set(groups), key=str)
    rng = random.Random(seed)
    rng.shuffle(uniq)
    fold_of = {g: i % folds for i, g in enumerate(uniq)}
    fold_arr = np.array([fold_of[g] for g in groups])
    scores = np.full(len(y), np.nan)
    for k in range(folds):
        test = fold_arr == k
        train = ~test
        if test.sum() < 2 or train.sum() < 4:
            continue
        mu = X[train].mean(axis=0)
        sd = X[train].std(axis=0)
        sd[sd == 0] = 1.0
        w = _fit_logistic((X[train] - mu) / sd, y[train])
        Z = np.hstack([np.ones((test.sum(), 1)), (X[test] - mu) / sd])
        scores[test] = Z @ w
    ok = ~np.isnan(scores)
    return {
        "auc": auc(scores[ok][y[ok] == 1], scores[ok][y[ok] == 0]),
        "folds": folds, "seed": seed,
        "n_scored": int(ok.sum()), "groups": len(uniq),
    }


def sign_test(positive: int, total: int) -> float:
    """One-sided binomial p that `positive` of `total` are positive by chance."""
    if total == 0:
        return float("nan")
    return sum(math.comb(total, k) for k in range(positive, total + 1)) / 2 ** total


def bonferroni(p: float, tests: int) -> float:
    return min(1.0, p * max(1, tests))


def sha256_of(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_result(path: str, envelope: Dict[str, object]) -> None:
    """Every lane writes its results through this, so the shape cannot drift."""
    required = {"exp_id", "lane", "claim", "scope", "metrics", "nulls", "verdict", "seeds"}
    missing = required - set(envelope)
    if missing:
        raise ValueError(f"result envelope missing {sorted(missing)}")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(envelope, fh, indent=2, sort_keys=False)
        fh.write("\n")
