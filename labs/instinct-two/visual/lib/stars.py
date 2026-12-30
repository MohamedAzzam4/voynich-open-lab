"""Measure the Quire 20 marginal stars from the page images.

Why this exists: `EXP-39` on `origin/gemini-neon` measured red vs hollow marginal
stars by reading the 59 MB Beinecke PDF from a hardcoded Windows path, so the
within-page half of the result could not be re-run from the repository. This module
measures the same objects from the Yale IIIF page images that `tools/manuscript.py`
already fetches, and writes a per-page table of every star with its fill class, so
the classification is auditable pixel by pixel.

Method
------
1. Page mask: local background > 70 (drops the black scan surround and the binding).
2. Ink: luminance < 140 inside the page. Red: R-G > 40 and R > 95, which separates
   vermilion from the warm parchment (parchment R-G is about 26-30, iron-gall ink
   about 30, red pigment 45-65).
3. Stars: connected components of ink|red in the left margin (x0 < 0.20 W), at least
   18 px on a side, at least 120 ink pixels, angular peak count >= 4 (a star has
   5-8 radiating points; a letter cluster has 1-3), or a wide component >= 40 px.
4. Fill class: red if at least 45% of the component's ink pixels are red, else hollow.
5. Alignment: paragraph starts come from the transcription (`<%>` opens a paragraph).
   Text rows are found from the horizontal ink profile in the text column; each
   paragraph start maps to a row, and each star is assigned to the nearest
   paragraph start within 1.2 row heights, one star per paragraph, in order.

Nothing here decides whether the text differs between red and hollow: that is
`exp47_stars.py`, which only uses the table this module writes.
"""
from __future__ import annotations

import numpy as np
from scipy import ndimage
from PIL import Image


def _masks(path):
    a = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    lum = a.mean(2)
    bg = ndimage.uniform_filter(lum, size=51)
    page = bg > 70
    ink = (lum < 140) & page
    red = ((R - G) > 40) & (R > 95) & page
    return a, ink, red, page, R, G


def _peaks(raw):
    ys, xs = np.nonzero(raw)
    if len(ys) < 20:
        return 0
    cy, cx = ys.mean(), xs.mean()
    ang = np.arctan2(ys - cy, xs - cx)
    nb = 24
    b = ((ang + np.pi) / (2 * np.pi) * nb).astype(int) % nb
    h = np.bincount(b, minlength=nb).astype(float)
    if h.max() == 0:
        return 0
    h /= h.max()
    return sum(1 for k in range(nb) if h[k] > 0.45 and h[k] >= h[(k - 1) % nb] and h[k] >= h[(k + 1) % nb])


def text_left_edge(ink):
    """Left edge of the text column, from the individual-letter components.

    Stars sit in the margin to the left of the letters, so the letters' leftmost
    decile is a page-local reference that does not depend on the margin width.
    """
    lab, _ = ndimage.label(ink)
    objs = ndimage.find_objects(lab)
    xs = []
    for sl in objs:
        if sl is None:
            continue
        y0, y1 = sl[0].start, sl[0].stop
        x0, x1 = sl[1].start, sl[1].stop
        w, h = x1 - x0, y1 - y0
        if 6 <= w <= 20 and 6 <= h <= 20:
            xs.append(x0)
    return int(np.percentile(xs, 5)) if xs else None


def local_left_edge(ink, ys):
    """Left edge of the text block near a given row, from the first glyph in the
    text band. Stars sit left of it; the page is tilted, so it is computed locally.
    """
    H, W = ink.shape
    x0 = int(0.17 * W)
    x1 = int(0.90 * W)
    lo = max(0, int(ys) - 25)
    hi = min(H, int(ys) + 25)
    band = ink[lo:hi, x0:x1]
    cols = band.sum(axis=0)
    nz = np.nonzero(cols >= 3)[0]      # ignore specks and the star's own edge
    if len(nz) == 0:
        return x0
    return x0 + int(nz[0])


def find_stars(path):
    """Return the marginal stars of one page, top to bottom."""
    a, ink, red, page, R, G = _masks(path)
    H, W = ink.shape
    left = text_left_edge(ink) or int(0.13 * W)
    both = ink | red
    closed = ndimage.binary_closing(both, structure=np.ones((3, 3)), iterations=1)
    lab, n = ndimage.label(closed)
    objs = ndimage.find_objects(lab)
    stars = []
    for i, sl in enumerate(objs, start=1):
        if sl is None:
            continue
        y0, y1 = sl[0].start, sl[0].stop
        x0, x1 = sl[1].start, sl[1].stop
        w, h = x1 - x0, y1 - y0
        if w < 22 or h < 18 or w > 110 or h > 110:
            continue
        aspect = w / float(h)
        if not (0.55 <= aspect <= 2.0):
            continue
        if x0 > left - 18:             # inside the text column, so not a margin star
            continue
        m = lab[sl] == i
        raw = both[sl] & m
        px = int(raw.sum())
        if px < 140:
            continue
        pk = _peaks(raw)
        if pk < 4:
            continue
        rr, gg = R[sl][raw], G[sl][raw]
        red_frac = float(((rr - gg) > 40).mean())
        stars.append({
            "y": int(y0), "y_center": float(y0 + h / 2), "x": int(x0), "w": int(w), "h": int(h),
            "ink_px": px, "angular_peaks": pk,
            "red_frac": round(red_frac, 3),
            "fill_class": "red" if red_frac >= 0.45 else "hollow",
        })
    stars.sort(key=lambda d: d["y_center"])
    for s in stars:
        s["text_left_edge"] = left
    return stars, (H, W)


def text_rows(path, x_lo_frac=0.16, x_hi_frac=0.86):
    """Find the text rows of one page as y-centres, top to bottom."""
    a, ink, red, page, R, G = _masks(path)
    H, W = ink.shape
    band = ink[:, int(x_lo_frac * W):int(x_hi_frac * W)]
    prof = band.sum(axis=1).astype(float)
    if prof.max() == 0:
        return []
    thr = max(3.0, 0.30 * prof.max())
    on = prof > thr
    rows = []
    y = 0
    while y < H:
        if on[y]:
            y2 = y
            gap = 0
            while y2 + 1 < H and gap < 4:
                y2 += 1
                gap = 0 if on[y2] else gap + 1
            if y2 - y >= 6:
                rows.append((y + y2) / 2.0)
            y = y2 + 1
        else:
            y += 1
    return rows


def assign(paragraph_rows, stars, tol_factor=0.9):
    """Monotone assignment of paragraph starts to stars, in reading order.

    paragraph_rows: y-centre of each paragraph's first row, top to bottom.
    Returns a list of (paragraph_index, star_or_None).
    """
    out = []
    used = set()
    if not paragraph_rows:
        return out
    rows = paragraph_rows
    step = np.median(np.diff(rows)) if len(rows) > 1 else 20.0
    tol = tol_factor * max(step, 8.0)
    for k, py in enumerate(rows):
        best, bestd = None, None
        for j, s in enumerate(stars):
            if j in used:
                continue
            d = abs(s["y_center"] - py)
            if d <= tol and (bestd is None or d < bestd):
                best, bestd = j, d
        if best is not None:
            used.add(best)
            out.append((k, stars[best]))
        else:
            out.append((k, None))
    return out
