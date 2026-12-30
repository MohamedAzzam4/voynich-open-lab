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


def _read_lock() -> Dict[str, Dict[str, str]]:
    if not os.path.exists(LOCK):
        return {}
    with open(LOCK, encoding="utf-8") as fh:
        return json.load(fh)


def ensure(name: str) -> str:
    """Download a control text into the cache if it is not there. Returns its path."""
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f"{name}.txt")
    if not os.path.exists(path):
        url = SOURCES[name]["url"]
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
