#!/usr/bin/env python3
"""EXP-67: the decisive layout control, with page geometry measured from the images.

Pre-registration, written before the first measurement on these images.

Why. EXP-65 regressed out transcription-level geometry proxies and the section result fell
to the majority baseline, but characters per line is partly a function of the words, so the
regression may have removed lexical information along with the layout. This run measures the
physical page instead: margins, headroom, text-block size and ink density, from the pinned
IIIF images, with no words in the features.

Population. Hand 2, prose pages, from the pinned Currier B page set. The astronomical class
is dropped: it is three pages on one foldout, two of which resolve to partial canvases and
one of which the image server would not return, so its geometry cannot be measured honestly.
What remains is herbal against balneological, 36 pages.

Physical features, eight, all from the image and none from the text: page width and height
in pixels (normalised to the median), headroom above the first text row, left and right
margin of the text block, text-block width and height as fractions of the page, mean ink
density inside the text block, and the row-profile line count.

Models, the same cross-quire protocol as EXP-62 and EXP-65:
  A  physical geometry only
  B  the 15 word features
  C  word features with the physical geometry regressed out on each training fold

Decision rule, fixed now:
  CONTENT   if C on the real pages is at least 0.75 and leads the generator control by 0.10
  LAYOUT    if C on the real pages is within 0.05 of the control
  INCONCLUSIVE otherwise
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import auc                                      # noqa: E402
from build import build, real_pages             # noqa: E402
from e5 import BASE, page_sections, SECTIONS, fit_ovr, predict   # noqa: E402
from exp65 import cv_plain, cv_residual          # noqa: E402
from lib import stats                            # noqa: E402
from lib.ivtff import load_corpus                # noqa: E402

IMAGES = Path(__file__).resolve().parent / "images"


def physical(path: Path):
    """Eight geometry features measured from the page image alone."""
    im = Image.open(path).convert("L")
    a = np.asarray(im, dtype=float)
    h, w = a.shape
    # page = the bright region; the scan background is dark
    thr = 0.55 * a.max()
    page = a > thr
    rows = np.where(page.mean(axis=1) > 0.3)[0]
    cols = np.where(page.mean(axis=0) > 0.3)[0]
    if len(rows) < 10 or len(cols) < 10:
        return None
    top, bot, left, right = rows[0], rows[-1], cols[0], cols[-1]
    page_h, page_w = bot - top + 1, right - left + 1
    sub = a[top:bot + 1, left:right + 1]
    # ink = clearly darker than the page's own median tone
    med = np.median(sub)
    ink = sub < (med - 0.12 * med)
    # text rows: moderate ink, not the solid blocks of an illustration
    frac = ink.mean(axis=1)
    text_rows = np.where((frac > 0.01) & (frac < 0.35))[0]
    if len(text_rows) < 20:
        return None
    headroom = text_rows[0] / page_h
    tcols = np.where(ink[text_rows].mean(axis=0) > 0.02)[0]
    if len(tcols) < 10:
        return None
    lmargin = tcols[0] / page_w
    rmargin = (page_w - tcols[-1]) / page_w
    block_w = (tcols[-1] - tcols[0]) / page_w
    block_h = (text_rows[-1] - text_rows[0]) / page_h
    density = float(ink[text_rows].mean())
    # line count from the row profile: count runs of text rows
    runs = 1 + int(np.sum(np.diff(text_rows) > 1)) if len(text_rows) > 1 else 1
    return [page_w / 1000.0, page_h / 1000.0, headroom, lmargin, rmargin,
            block_w, block_h, density, float(runs)]


def main() -> int:
    corpus = load_corpus(str(ROOT / "data" / "ZL3b-n.txt"))
    real, folios = real_pages()
    auc.set_quires(folios)
    sec = page_sections()
    hand2 = {p.folio for p in corpus.pages if p.hand == "2"}

    keep, labels = [], []
    for f in folios:
        lab = SECTIONS.get((sec.get(f) or "").lower(), "other")
        img = IMAGES / f"{f}.jpg"
        ok = f in hand2 and lab in ("herbal", "balneological") and img.exists()
        keep.append(ok)
        labels.append(lab)
    keep = np.array(keep)
    cls = sorted({l for l, k in zip(labels, keep) if k})
    y = np.array([cls.index(l) for l, k in zip(labels, keep) if k])
    quires = [auc.stats_quire(i) for i in range(len(folios))]
    quires = [q for q, k in zip(quires, keep) if k]
    k = len(cls)
    fol = [f for f, kk in zip(folios, keep) if kk]
    print(f"classes {cls}  pages {len(y)}  quires {len(set(quires))}")

    G, good = [], []
    for i, f in enumerate(fol):
        v = physical(IMAGES / f"{f}.jpg")
        if v is None:
            print("geometry unmeasurable:", f)
            continue
        G.append(v); good.append(i)
    G = np.array(G)
    y = y[good]; quires = [quires[i] for i in good]
    print(f"measured {len(G)} pages")

    Xr = np.array([auc.feats_a(pg) for pg in real])[keep][good]
    syn, _, _ = build(41, BASE, None)
    Xs = np.array([auc.feats_a(pg) for pg in syn])[keep][good]
    Gs = G.copy()

    out = {}
    for tag, X, Xg in (("real", Xr, G), ("control", Xs, Gs)):
        pA, yA = cv_plain(Xg, y, quires, k)
        pB, yB = cv_plain(X, y, quires, k)
        pC, yC = cv_residual(X, Xg, y, quires, k)
        out[tag] = {"physical_only": float((pA == yA).mean()),
                    "words_raw": float((pB == yB).mean()),
                    "words_minus_physical": float((pC == yC).mean())}
        print(f"{tag:8s} physical {out[tag]['physical_only']:.3f}  words "
              f"{out[tag]['words_raw']:.3f}  words-minus-physical "
              f"{out[tag]['words_minus_physical']:.3f}")

    gap = out["real"]["words_minus_physical"] - out["control"]["words_minus_physical"]
    if out["real"]["words_minus_physical"] >= 0.75 and gap >= 0.10:
        verdict = "CONTENT"
    elif abs(gap) <= 0.05:
        verdict = "LAYOUT"
    else:
        verdict = "INCONCLUSIVE"
    print(f"gap {gap:+.3f}  verdict {verdict}")

    envelope = {
        "exp_id": "EXP-67",
        "lane": "generator-nulls",
        "claim": "The section separation survives removing physical page geometry, or it is layout.",
        "pre_registered": "docstring of exp67.py, committed before the first measurement",
        "scope": {"corpus": "data/ZL3b-n.txt", "hand": "2", "loci": "prose",
                  "sections": cls, "pages": int(len(y)), "quires": len(set(quires)),
                  "excluded": "astronomical: 3 pages, two on partial canvases, one unavailable"},
        "metrics": {"real": out["real"], "control": out["control"], "gap": gap},
        "nulls": {"note": "the generator copies folio identity, quire and line count"},
        "verdict": verdict,
        "seeds": {"classifier": 11},
        "code_sha": stats.sha256_of(__file__),
        "notes": "Geometry measured from the pinned IIIF images: page box, headroom, left and "
                 "right margins, text-block width and height, ink density, line count.",
    }
    stats.write_result(str(Path(__file__).parent / "results" / "EXP-67.json"), envelope)
    print("wrote results/EXP-67.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
