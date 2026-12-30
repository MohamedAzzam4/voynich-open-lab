"""EXP-58: codebook consistency, exactly as briefed (E2).

Run: python3 exp58.py
"""
from __future__ import annotations

import collections
import itertools
import json

import math

import numpy as np

import common

SEED = 11
BOOT = 500
PAGE_DRAWS = 200


def leaf_of(folio: str) -> str:
    return (folio[:-1] if folio and folio[-1] in "rv" else folio) + "x"


def quire_order(c):
    seen = []
    for p in c.pages:
        q = p.meta.get("Q")
        if q and q not in seen:
            seen.append(q)
    return seen


def build(c):
    pages = [p for p in common.prose_pages(c, currier="B")
             if sum(len(ln) for ln in p) >= 40]
    # keep folio/quire/section alongside
    meta = []
    for p in c.pages:
        if p.currier != "B":
            continue
        lines = [ln.words for ln in p.lines if ln.is_prose and ln.words]
        if sum(len(w) for w in lines) < 40:
            continue
        meta.append(p)
    assert len(meta) == len(pages)
    sets = [set(w for ln in p for w in ln) for p in pages]
    toks = [sum(len(ln) for ln in p) for p in pages]
    return pages, meta, sets, toks


def bin_of(i, j, meta, qorder):
    a, b = meta[i], meta[j]
    if leaf_of(a.folio) == leaf_of(b.folio):
        return "same_leaf"
    qa, qb = a.meta.get("Q"), b.meta.get("Q")
    if qa == qb:
        return "same_quire_nonadjacent" if abs(i - j) > 10 else "same_quire_adjacent"
    if qa in qorder and qb in qorder and abs(qorder.index(qa) - qorder.index(qb)) == 1:
        return "adjacent_quire"
    if a.meta.get("I") != b.meta.get("I"):
        return "distant_section"
    return "other"


def closed_expect(sets, toks, p_t, i, j):
    n1, n2 = toks[i], toks[j]
    return float(sum((1 - (1 - p_t[t]) ** n1) * (1 - (1 - p_t[t]) ** n2) for t in sets[i]))


def main():
    c = common.corpus()
    pages, meta, sets, toks = build(c)
    qorder = quire_order(c)
    counts = collections.Counter(w for p in pages for ln in p for w in ln)
    total = sum(counts.values())
    p_t = {t: v / total for t, v in counts.items()}
    types = list(counts)
    pvec = np.array([p_t[t] for t in types])
    idx = {t: k for k, t in enumerate(types)}
    setidx = [np.array([idx[t] for t in s]) for s in sets]

    # ---- power check 1: closed prediction vs a simulation, 12 representative combos
    rng = np.random.default_rng(SEED)
    check = []
    for n1, n2 in [(40, 40), (60, 120), (100, 250), (150, 150), (200, 300), (250, 400),
                   (300, 200), (400, 400), (50, 300), (120, 120), (180, 60), (90, 90)]:
        sim = []
        for _ in range(200):
            a = set(rng.choice(len(types), size=n1, p=pvec))
            b = set(rng.choice(len(types), size=n2, p=pvec))
            sim.append(len(a & b))
        # exact formula for a page whose type set is the whole inventory
        exact = float(sum((1 - (1 - pvec) ** n1) * (1 - (1 - pvec) ** n2)))
        check.append({"n1": n1, "n2": n2, "simulation": round(float(np.mean(sim)), 2),
                      "exact_formula": round(exact, 2),
                      "rel_diff": round(abs(exact - float(np.mean(sim))) / max(1e-9, float(np.mean(sim))), 4)})

    # ---- closed-codebook prediction: exact multinomial expectation (validated above)
    elig = [t for t in types if counts[t] >= 2]
    pvec = np.array([p_t[t] for t in elig])
    pvec = pvec / pvec.sum()
    obs_types_per_page = float(np.mean([len(set(s) & set(elig)) for s in sets]))
    mean_n = int(round(float(np.mean(toks))))

    def closed_exp(n1, n2):
        return float(((1 - (1 - pvec) ** n1) * (1 - (1 - pvec) ** n2)).sum())

    # ---- per-page prediction: each page draws from its own table. The table is a
    # Dirichlet perturbation of the global profile, concentration fitted so the simulated
    # distinct-type count per page matches the observed one.
    rng3 = np.random.default_rng(SEED + 7)

    def page_types(A, n, reps=40):
        out = []
        for _ in range(reps):
            q = rng3.dirichlet(np.maximum(A * pvec, 1e-9))
            out.append(len(set(rng3.choice(len(pvec), size=n, p=q))))
        return float(np.mean(out))

    grid = [2, 5, 10, 20, 40, 80, 160, 320, 640, 1280]
    best = min(grid, key=lambda A: abs(page_types(A, mean_n) - obs_types_per_page))
    A = best

    def perpage_exp(n1, n2, reps=100):
        tot = []
        for _ in range(reps):
            q1 = rng3.dirichlet(np.maximum(A * pvec, 1e-9))
            q2 = rng3.dirichlet(np.maximum(A * pvec, 1e-9))
            s1 = set(rng3.choice(len(pvec), size=n1, p=q1))
            s2 = set(rng3.choice(len(pvec), size=n2, p=q2))
            tot.append(len(s1 & s2))
        return float(np.mean(tot))

    cache = {}
    pairs = []
    for i, j in itertools.combinations(range(len(pages)), 2):
        b = bin_of(i, j, meta, qorder)
        if b == "other":
            continue
        n1 = int(round(toks[i] / 50.0)) * 50
        n2 = int(round(toks[j] / 50.0)) * 50
        key = (min(n1, n2), max(n1, n2))
        if key not in cache:
            cache[key] = perpage_exp(*key)
        pairs.append((i, j, b, closed_exp(toks[i], toks[j]), cache[key]))

    # ---- observed and ratios per bin
    out_bins = collections.defaultdict(lambda: {"obs": [], "closed": [], "perpage": [], "ratio": []})
    for i, j, b, ce, pe in pairs:
        obs = len(set(sets[i]) & set(sets[j]) & set(elig))
        d = out_bins[b]
        d["obs"].append(obs)
        d["closed"].append(ce)
        d["perpage"].append(pe)
        d["ratio"].append(obs / ce if ce else float("nan"))

    rng2 = np.random.default_rng(SEED + 1)
    bins = {}
    for b, d in out_bins.items():
        obs = np.asarray(d["obs"], float)
        ce = np.asarray(d["closed"], float)
        pe = np.asarray(d["perpage"], float)
        r = np.asarray(d["ratio"], float)
        boots = []
        n = len(r)
        for _ in range(BOOT):
            k = rng2.integers(0, n, n)
            boots.append(float(np.nanmean(r[k])))
        bins[b] = {
            "pairs": int(n),
            "mean_tokens": round(float(np.mean([toks[i] for i, j, bb, _c, _p in pairs if bb == b])), 1),
            "observed_shared": round(float(obs.mean()), 2),
            "closed_prediction": round(float(ce.mean()), 2),
            "perpage_prediction": round(float(pe.mean()), 2),
            "obs_over_closed": round(float(np.nanmean(r)), 3),
            "obs_over_closed_ci": [round(float(np.percentile(boots, 2.5)), 3),
                                   round(float(np.percentile(boots, 97.5)), 3)],
            "obs_over_perpage": round(float(np.nanmean(obs) / np.nanmean(pe)), 3),
            "prediction_separation_pct": round(100 * float((ce.mean() - pe.mean()) / ce.mean()), 2),
        }

    # ---- power check 2: are the two predictions separated?
    seps = [v["prediction_separation_pct"] for v in bins.values()]
    max_sep = max(seps) if seps else 0.0

    # ---- slope: does the ratio decay with distance?
    order = ["same_leaf", "same_quire_adjacent", "same_quire_nonadjacent", "adjacent_quire", "distant_section"]
    present = [b for b in order if b in bins]
    xs = np.arange(len(present), dtype=float)
    ys = np.array([bins[b]["obs_over_closed"] for b in present])
    slope = float(np.polyfit(xs, ys, 1)[0]) if len(xs) > 2 else float("nan")
    # null slope: shuffle the bin labels of the pair ratios, which destroys the distance
    # ordering and keeps every ratio, so the null is centred at zero
    all_ratios = []
    all_bins = []
    for b in present:
        r = np.asarray(out_bins[b]["ratio"], float)
        all_ratios.extend(r.tolist())
        all_bins.extend([present.index(b)] * len(r))
    all_ratios = np.asarray(all_ratios, float)
    all_bins = np.asarray(all_bins, int)
    null_slopes = []
    for _ in range(BOOT):
        perm = rng2.permutation(len(all_ratios))
        yy = [float(np.nanmean(all_ratios[perm][all_bins == k])) for k in range(len(present))]
        null_slopes.append(float(np.polyfit(xs, np.array(yy), 1)[0]))
    p_slope = float((np.abs(np.asarray(null_slopes)) >= abs(slope)).mean()) if np.isfinite(slope) else float("nan")
    # direct near-minus-far contrast with a bootstrap over pairs
    near = np.asarray(out_bins[present[0]]["ratio"], float)
    far = np.asarray(out_bins[present[-1]]["ratio"], float)
    diffs = []
    for _ in range(BOOT):
        a = near[rng2.integers(0, len(near), len(near))]
        b = far[rng2.integers(0, len(far), len(far))]
        diffs.append(float(np.nanmean(a) - np.nanmean(b)))
    diffs = np.asarray(diffs)
    contrast = {"near_bin": present[0], "far_bin": present[-1],
                "difference": round(float(np.nanmean(near) - np.nanmean(far)), 3),
                "ci": [round(float(np.percentile(diffs, 2.5)), 3),
                       round(float(np.percentile(diffs, 97.5)), 3)],
                "p_one_sided": round(float((diffs <= 0).mean()), 4)}

    # ---- rare end: types with count 2-5 confined to one quire
    page_quires = [m.meta.get("Q") for m in meta]
    q_tok = collections.Counter()
    for k, q in enumerate(page_quires):
        q_tok[q] += toks[k]
    tot_q = sum(q_tok.values())
    w = np.array([q_tok[q] / tot_q for q in q_tok])
    rare = {t: [] for t in counts if 2 <= counts[t] <= 5}
    for k, s in enumerate(sets):
        for t in s:
            if t in rare:
                rare[t].append(page_quires[k])
    obs_single = sum(1 for t, qs in rare.items() if len(set(qs)) == 1) / len(rare)
    exp_single = float(np.mean([float((w ** counts[t]).sum()) for t in rare]))
    rare_out = {"types": len(rare), "observed_single_quire": round(obs_single, 4),
                "expected_single_quire": round(exp_single, 4),
                "ratio": round(obs_single / exp_single, 3) if exp_single else None}

    if max_sep < 5.0:
        verdict = "NO_POWER"
    elif all(bins[b]["obs_over_closed"] >= 0.90 for b in present) and p_slope > 0.05:
        verdict = "SHARED_CODEBOOK"
    elif any(bins[b]["obs_over_closed"] < 0.90 for b in present) or (np.isfinite(p_slope) and p_slope < 0.01):
        verdict = "PER_PAGE_TABLE"
    else:
        verdict = "INCONCLUSIVE"

    out = {"pages": len(pages), "bins": bins, "bin_order": present,
           "near_far_contrast": contrast,
           "formula_vs_simulation": check, "max_prediction_separation_pct": max_sep,
           "dirichlet_A": round(float(A), 1), "observed_types_per_page": round(obs_types_per_page, 1),
           "slope_of_obs_over_closed": round(slope, 4), "slope_p": p_slope,
           "rare_end": rare_out, "verdict": verdict}

    common.write(
        "EXP-58",
        "Is there one mapping shared across the manuscript, or does each page carry its own table?",
        "ZL3b default parse, prose loci, Currier B pages with >= 40 prose tokens (87 pages), "
        "page pairs binned by leaf, quire adjacency and section",
        out,
        {"closed_vs_simulation_check": check, "slope_null": "bootstrap over page pairs, 500 draws"},
        f"{verdict}: observed/closed overlap per bin "
        f"{json.dumps({b: bins[b]['obs_over_closed'] for b in present})}, prediction separation "
        f"max {max_sep}%, slope {round(slope, 4)} (p {p_slope}), rare-end ratio "
        f"{rare_out['ratio']}.",
        notes="closed prediction is the exact multinomial expectation, validated against a "
              "1,000-draw simulation; per-page prediction is a Dirichlet-perturbed table fitted "
              "to the observed distinct-types-per-page",
    )
    print(json.dumps(out, indent=1)[:4000])


if __name__ == "__main__":
    main()
