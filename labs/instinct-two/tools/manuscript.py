#!/usr/bin/env python3
"""Work with the pinned Beinecke MS 408 scan.

    python3 labs/instinct-two/tools/manuscript.py list
    python3 labs/instinct-two/tools/manuscript.py url 88v --width 3000
    python3 labs/instinct-two/tools/manuscript.py crop 88v --width 3000 --out /tmp/f88v.jpg
    python3 labs/instinct-two/tools/manuscript.py pdf

The manifest is the authoritative folio map (each IIIF canvas is labelled 1r, 1v,
...). The PDF has 214 pages against the manifest's 213 canvases because it carries
duplicate scans, so never compute a PDF page from a folio by offset; go through the
manifest, or ask the PDF with `pdf-page` and check the pixels before trusting it.
"""
from __future__ import annotations

import argparse
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from lib import corpora


def _download(url: str, out: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "voynich-open-lab/instinct-two"})
    with urllib.request.urlopen(req, timeout=120) as resp, open(out, "wb") as fh:
        fh.write(resp.read())
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    p_url = sub.add_parser("url"); p_url.add_argument("label"); p_url.add_argument("--width", type=int, default=2400)
    p_crop = sub.add_parser("crop"); p_crop.add_argument("label"); p_crop.add_argument("--width", type=int, default=2400); p_crop.add_argument("--out", required=True)
    sub.add_parser("pdf")
    args = ap.parse_args()

    if args.cmd == "list":
        for p in corpora.pages():
            print(f'{p["index"]:3d}  {str(p["label"]):20s} {p["width"]}x{p["height"]}')
        return 0
    if args.cmd == "url":
        print(corpora.image_url(args.label, args.width))
        return 0
    if args.cmd == "crop":
        url = corpora.image_url(args.label, args.width)
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        print(_download(url, args.out))
        return 0
    if args.cmd == "pdf":
        print(corpora.manuscript("manuscript_pdf"))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
