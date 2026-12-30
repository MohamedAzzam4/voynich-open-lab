"""Pinned control corpora.

Every plaintext a lane compares against is fetched once, hashed, and recorded in
corpora/corpora.lock.json. Experiments read through `control()`, which refuses a
file whose hash is not in the lock, so a control text cannot drift under a number.

Before this branch, both labs fetched from Gutenberg and the German Wikipedia inside
the experiment script with no checksum, so a re-run could silently use a different
edition of Dante.
"""
from __future__ import annotations

import json
import os
import re
import urllib.request
from typing import Dict, List

from .stats import sha256_of

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LOCK = os.path.join(ROOT, "corpora", "corpora.lock.json")
CACHE = os.path.join(ROOT, "corpora", "cache")

MANUSCRIPT: Dict[str, Dict[str, str]] = {
    "manuscript_pdf": {
        "url": "https://collections.library.yale.edu/pdfs/2002046.pdf",
        "note": "Beinecke MS 408, Yale 'Download as PDF' rendering of oid 2002046. 214 pages, 113 MB. "
                "Page order is the PDF's own; it contains duplicate scans (the earlier lab found pp. 179-180, "
                "181-182 and p. 195 duplicating f106r), so map folios through the manifest, not by offset.",
    },
    "manuscript_manifest": {
        "url": "https://collections.library.yale.edu/manifests/2002046",
        "note": "IIIF Presentation 3 manifest for MS 408: 213 canvases, each labelled with its folio (1r, 1v, ...). "
                "This is the authoritative folio -> image map; the PDF has 214 pages because of duplicate scans.",
    },
}

SOURCES: Dict[str, Dict[str, str]] = {
    "latin_caesar": {
        "url": "https://www.gutenberg.org/cache/epub/218/pg218.txt",
        "note": "Caesar, De Bello Gallico, Gutenberg 218, Latin.",
    },
    "italian_dante": {
        "url": "https://www.gutenberg.org/cache/epub/1012/pg1012.txt",
        "note": "Dante, Divina Commedia, Gutenberg 1012, Italian.",
    },
    "german_faust": {
        "url": "https://www.gutenberg.org/cache/epub/2229/pg2229.txt",
        "note": "Goethe, Faust, Gutenberg 2229, German.",
    },
    "english_culpeper": {
        "url": "https://www.gutenberg.org/cache/epub/49513/pg49513.txt",
        "note": "Culpeper, Complete Herbal 1653, Gutenberg 49513, Early Modern English.",
    },
}


def manuscript(name: str = "manuscript_pdf") -> str:
    """Path to a pinned manuscript artefact (PDF or manifest), verified against the lock."""
    lock = _read_lock()
    if name not in lock:
        raise RuntimeError(f"{name} is not pinned; run tools/fetch_corpora.py")
    path = ensure(name)
    got = sha256_of(path)
    if got != lock[name]["sha256"]:
        raise RuntimeError(f"{name}: sha256 {got[:12]} != pin {lock[name]['sha256'][:12]}")
    return path


def pages() -> List[Dict[str, object]]:
    """Folio-labelled canvases from the pinned manifest, in manuscript order.

    Each entry: {index, label, canvas_id, image_url, width, height}. `label` is the
    folio ('1r', '1v', ...) or a bracketed binding part ('[Front cover]').
    """
    with open(manuscript("manuscript_manifest"), encoding="utf-8") as fh:
        man = json.load(fh)
    out = []
    for i, canvas in enumerate(man.get("items", [])):
        label = canvas.get("label")
        if isinstance(label, dict):
            vals = label.get("none") or label.get("en") or []
            label = vals[0] if vals else ""
        body = None
        try:
            body = canvas["items"][0]["items"][0]["body"]
        except (KeyError, IndexError):
            pass
        out.append({
            "index": i,
            "label": label,
            "canvas_id": canvas.get("id", ""),
            "image_url": (body or {}).get("id", ""),
            "width": (body or {}).get("width"),
            "height": (body or {}).get("height"),
        })
    return out


def folio_map() -> Dict[str, Dict[str, object]]:
    """label -> page entry, for the folio labels only ('1r' style).

    Simple labels only. Foldouts carry compound labels ('94v and 95r', '95v (part)'),
    which `find()` resolves; this dict is the exact-match index.
    """
    out = {}
    for p in pages():
        lab = str(p["label"]).strip()
        if lab and lab[0].isdigit():
            out[lab] = p
    return out


def find(label: str) -> Dict[str, object]:
    """Resolve a folio label to its canvas, including compound and '(part)' labels.

    '88v' matches a canvas labelled '88v', and also one labelled '88v and 89r' or
    '88v (part)' when no exact canvas exists. The returned entry carries
    `match` = 'exact' | 'compound' | 'part'.
    """
    pages_ = pages()
    exact = [p for p in pages_ if str(p["label"]).strip() == label]
    if exact:
        return {**exact[0], "match": "exact"}
    toks = {label, label.lower()}
    compound = [p for p in pages_ if any(t in str(p["label"]).split() for t in toks)]
    if compound:
        kind = "part" if "(part)" in str(compound[0]["label"]) else "compound"
        return {**compound[0], "match": kind}
    raise KeyError(f"no canvas carries the folio {label!r}")


def image_url(label: str, width: int = 2400) -> str:
    """IIIF image URL for a folio at a requested pixel width (full height, no rotation)."""
    entry = find(label)
    base = str(entry["image_url"]).split("/full/")[0]
    return f"{base}/full/{width},/0/default.jpg"


def _read_lock() -> Dict[str, Dict[str, str]]:
    if not os.path.exists(LOCK):
        return {}
    with open(LOCK, encoding="utf-8") as fh:
        return json.load(fh)


def _source(name: str) -> Dict[str, str]:
    if name in SOURCES:
        return SOURCES[name]
    if name in MANUSCRIPT:
        return MANUSCRIPT[name]
    raise KeyError(f"unknown source {name!r}; add it to SOURCES or MANUSCRIPT")


def ensure(name: str) -> str:
    """Download a pinned artefact into the cache if it is not there. Returns its path."""
    os.makedirs(CACHE, exist_ok=True)
    suffix = ".pdf" if name.endswith("_pdf") else ".txt" if name in SOURCES else ".json"
    path = os.path.join(CACHE, f"{name}{suffix}")
    if not os.path.exists(path):
        url = _source(name)["url"]
        req = urllib.request.Request(url, headers={"User-Agent": "voynich-open-lab/instinct-two"})
        with urllib.request.urlopen(req, timeout=60) as resp, open(path, "wb") as out:
            out.write(resp.read())
    return path


def words(name: str, min_len: int = 2, limit: int = None) -> List[str]:
    """Lowercased alphabetic words of a pinned control corpus."""
    lock = _read_lock()
    if name not in lock:
        raise RuntimeError(f"{name} is not pinned in {LOCK}; run tools/fetch_corpora.py first")
    path = ensure(name)
    got = sha256_of(path)
    if got != lock[name]["sha256"]:
        raise RuntimeError(
            f"{name}: sha256 {got[:12]} does not match the pin {lock[name]['sha256'][:12]}; "
            "the upstream file changed. Re-pin deliberately, in a commit of its own."
        )
    with open(path, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    # strip the Gutenberg header and footer
    start = text.find("*** START OF")
    end = text.find("*** END OF")
    if start != -1:
        text = text[text.find("\n", start) + 1:]
    if end != -1:
        text = text[:text.find("*** END OF")]
    out = [w for w in re.findall(r"[a-zA-Zäöüß]+", text.lower()) if len(w) >= min_len]
    return out[:limit] if limit else out


def verify_all() -> Dict[str, str]:
    lock = _read_lock()
    status = {}
    for name, meta in lock.items():
        try:
            path = ensure(name)
            ok = sha256_of(path) == meta["sha256"]
            status[name] = "ok" if ok else "HASH MISMATCH"
        except Exception as exc:                     # noqa: BLE001 - reported, not raised
            status[name] = f"error: {exc}"
    return status
