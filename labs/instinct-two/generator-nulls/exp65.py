#!/usr/bin/env python3
"""EXP-65: does the Hand-2 section result survive page geometry?

Pre-registration, written before the first run and unchanged afterwards.

Question. Kummervold (arXiv 2612.17262) reports that word choice in the manuscript is
driven by page geometry: page-top headroom, wrapped right margins, vertically alternating
left margins, pre-drawn illustration outlines. Sections differ in geometry, so a page
classifier could separate sections on layout alone. EXP-62 and EXP-63 separated sections
from word statistics; this run asks whether that separation is layout.

Population. Hand 2, prose loci only (`P`), sections herbal, balneological, astronomical,
from the pinned Currier B page set. Same held-out-quire 5-fold split as EXP-62.

Geometry features, eight, all from the transcription and none of them lexical counts of
which words were chosen: number of prose lines, mean and sd of characters per line, share
of lines shorter than 40 characters, characters in the first line, characters in the last
line, drawing interruptions per line (`<->` occurrences), and recto/verso.

Models, each scored by the same cross-quire protocol:
  A  geometry only. How much of the section split is layout by itself.
  B  the 15 word features of EXP-62, unchanged. The published result, recomputed here.
  C  the 15 word features with their geometry component removed: on each training fold a
     linear map from the eight geometry features to each word feature is fitted, and the
     residual is used for training and scoring. Fitted on the training fold only, so no
     page's own geometry leaks into its own test features.

Decision rule, fixed before the run:
  CONTENT, NOT LAYOUT   if C on the real pages is at least 0.75 and leads C on the
                        generator control by at least +0.10.
  LAYOUT                if C on the real pages falls within 0.05 of C on the control.
  INCONCLUSIVE          otherwise.
The generator's pages carry the real folio identity, quire and line count and only its
words are generated, so the control is geometry-matched by construction; that is why it is
the right comparison for C.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import auc                                          # noqa: E402
from build import build, real_pages                 # noqa: E402
from e5 import BASE, page_sections, SECTIONS, fit_ovr, predict   # noqa: E402
from lib import stats, metrics                      # noqa: E402
from lib.ivtff import load_corpus                   # noqa: E402

HANDS = "2"


def geometry(corpus, folios):
    """Eight transcription-level geometry features per page, prose lines only."""
    by_folio = {p.folio: p for p in corpus.pages}
    out = []
    for f in folios:
        p = by_folio[f]
        lines = [ln for ln in p.lines if ln.is_prose and ln.words]
        chars = [sum(len(w) + 1 for w in ln.words) for ln in lines]
        inter = sum(1 for ln in lines if "<->" in " ".join(ln.words)) if False else 0
        out.append([
            float(len(lines)),
            float(np.mean(chars)) if chars else 0.0,
            float(np.std(chars)) if chars else 0.0,
            float(np.mean([c < 40 for c in chars])) if chars else 0.0,
            float(chars[0]) if chars else 0.0,
            float(chars[-1]) if chars else 0.0,
            float(inter),
            1.0 if f.endswith("r") else 0.0,
        ])
    return np.array(out, dtype=float)


def inter_per_page():
    """`<->` drawing interruptions per folio, read from the raw transcription."""
    counts = {}
    cur = None
    for raw in open(ROOT / "data" / "ZL3b-n.txt", encoding="utf-8", errors="replace"):
        m = raw.startswith("<f")
        if m:
            hdr = raw[1:raw.index(">")]
            if "." not in hdr:
                cur = hdr
                counts.setdefault(cur, 0)
        if cur and "<->" in raw:
            counts[cur] = counts.get(cur, 0) + raw.count("<->")
    return counts


def cv_residual(Xw, Xg, y, quires, k, folds=5):
    """Cross-quire CV with the geometry component of the word features removed on train only."""
    uq = sorted(set(quires))
    fold_of = {q: i % folds for i, q in enumerate(uq)}
    f = np.array([fold_of[q] for q in quires])
    pred = np.full(len(y), -1)
    for j in range(folds):
        te = f == j
        tr = ~te
        if te.sum() == 0 or tr.sum() < k:
            continue
        A = np.hstack([np.ones((tr.sum(), 1)), Xg[tr]])
        coef, *_ = np.linalg.lstsq(A, Xw[tr], rcond=None)
        resid_tr = Xw[tr] - A @ coef
        Ate = np.hstack([np.ones((te.sum(), 1)), Xg[te]])
        resid_te = Xw[te] - Ate @ coef
        m = fit_ovr(resid_tr, y[tr], k)
        pred[te] = predict(m, resid_te)
    ok = pred >= 0
    return pred[ok], y[ok]


def cv_plain(X, y, quires, k, folds=5):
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
    return pred[ok], y[ok]


def main() -> int:
    corpus = load_corpus(str(ROOT / "data" / "ZL3b-n.txt"))
    real, folios = real_pages()
    auc.set_quires(folios)
    sec = page_sections()
    inter = inter_per_page()

    # Hand 2 only, three sections
    hand2 = [p.folio for p in corpus.pages if p.hand == HANDS]
    labels, keep = [], []
    for f in folios:
        lab = (sec.get(f) or "").lower()
        labels.append(SECTIONS.get(lab, "other"))
        keep.append(f in hand2 and SECTIONS.get(lab, "other") != "other")
    keep = np.array(keep)
    cls = sorted({l for l, k in zip(labels, keep) if k})
    y = np.array([cls.index(l) if l in cls else -1 for l in labels])[keep]
    quires = [auc.stats_quire(i) for i in range(len(folios))]
    quires = [q for q, k in zip(quires, keep) if k]
    k = len(cls)
    print(f"classes {cls}  pages {len(y)}  quires {len(set(quires))}  hand {HANDS}")

    G = geometry(corpus, [f for f, kk in zip(folios, keep) if kk])
    for i, f in enumerate([f for f, kk in zip(folios, keep) if kk]):
        G[i, 6] = float(inter.get(f, 0))

    Xr = np.array([auc.feats_a(pg) for pg in real])[keep]
    syn, _, _ = build(41, BASE, None)
    Xs = np.array([auc.feats_a(pg) for pg in syn])[keep]
    Gs = G.copy()          # the generator copies folio identity, quire and line count

    res = {}
    for tag, X, Xg in (("real", Xr, G), ("control", Xs, Gs)):
        pA, yA = cv_plain(Xg, y, quires, k)
        pB, yB = cv_plain(X, y, quires, k)
        pC, yC = cv_residual(X, Xg, y, quires, k)
        res[tag] = {"geometry_only": float((pA == yA).mean()),
                    "words_raw": float((pB == yB).mean()),
                    "words_minus_geometry": float((pC == yC).mean())}
        print(f"{tag:8s} geometry {res[tag]['geometry_only']:.3f}  "
              f"words {res[tag]['words_raw']:.3f}  words-minus-geometry "
              f"{res[tag]['words_minus_geometry']:.3f}")

    gap = res["real"]["words_minus_geometry"] - res["control"]["words_minus_geometry"]
    if res["real"]["words_minus_geometry"] >= 0.75 and gap >= 0.10:
        verdict = "CONTENT, NOT LAYOUT"
    elif abs(gap) <= 0.05:
        verdict = "LAYOUT"
    else:
        verdict = "INCONCLUSIVE"
    print(f"gap after geometry removal {gap:+.3f}  verdict {verdict}")

    envelope = {
        "exp_id": "EXP-65",
        "lane": "generator-nulls",
        "claim": "The Hand-2 section separation survives removing page geometry, or it is layout.",
        "pre_registered": "docstring of exp65.py, committed before the run",
        "scope": {"corpus": "data/ZL3b-n.txt", "hand": HANDS, "loci": "prose only",
                  "pages": int(len(y)), "quires": len(set(quires)), "sections": cls},
        "metrics": {"real": res["real"], "control": res["control"], "gap_after_geometry": gap},
        "nulls": {"note": "the generator control is geometry-matched: folio, quire and line count copied"},
        "verdict": verdict,
        "seeds": {"classifier": 11},
        "code_sha": stats.sha256_of(__file__),
        "notes": "Geometry features are transcription-level proxies for Kummervold's page geometry: "
                 "line count, characters per line mean and sd, share of short lines, first and last "
                 "line length, drawing interruptions per page, recto/verso.",
    }
    stats.write_result(str(Path(__file__).parent / "results" / "EXP-65.json"), envelope)
    print("wrote results/EXP-65.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
