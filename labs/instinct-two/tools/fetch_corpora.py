#!/usr/bin/env python3
"""Fetch each control corpus once and write corpora/corpora.lock.json.

Run from the repository root:

    python3 labs/instinct-two/tools/fetch_corpora.py

Re-running with unchanged upstream files leaves the lock unchanged. A changed hash
is a deliberate decision, so this script prints the old and new hash and refuses to
overwrite unless --repin is passed.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from lib import corpora
from lib.stats import sha256_of


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repin", action="store_true", help="accept a changed upstream hash")
    args = ap.parse_args()
    lock = corpora._read_lock()
    changed = False
    all_sources = {**corpora.SOURCES, **corpora.MANUSCRIPT}
    for name, meta in all_sources.items():
        path = corpora.ensure(name)
        digest = sha256_of(path)
        size = os.path.getsize(path)
        old = lock.get(name, {}).get("sha256")
        if old and old != digest and not args.repin:
            print(f"{name}: HASH CHANGED {old[:12]} -> {digest[:12]} (not overwritten)")
            changed = True
            continue
        lock[name] = {"url": meta["url"], "sha256": digest, "bytes": size, "note": meta["note"]}
        print(f"{name}: {digest[:12]} {size} bytes")
    os.makedirs(os.path.dirname(corpora.LOCK), exist_ok=True)
    with open(corpora.LOCK, "w", encoding="utf-8") as fh:
        json.dump(lock, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print(f"wrote {corpora.LOCK}")
    return 1 if changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
