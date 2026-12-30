"""Build a synthetic corpus from the reconstructed generator and write IVTFF.

Usage (from the repository root):
    python3 labs/instinct-two/gen/build.py --seed 11 --out labs/instinct-two/generator-nulls/corpora/SYNTH44_s11.txt
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # labs/instinct-two

from lib.ivtff import load_corpus                    # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gen import VoynichGen, DEFAULTS                  # noqa: E402

ZL3B = ROOT / "data" / "ZL3b-n.txt"


def real_pages(min_tokens: int = 40):
    corpus = load_corpus(str(ZL3B))
    out = []
    folios = []
    for p in corpus.pages:
        if p.currier != "B":
            continue
        lines = [ln.words for ln in p.lines if ln.is_prose and ln.words]
        if sum(len(ln) for ln in lines) < min_tokens:
            continue
        out.append(lines)
        folios.append(p.folio)
    return out, folios


def to_ivtff(pages, folios):
    chunks = []
    for folio, lines in zip(folios, pages):
        chunks.append(f"<{folio}>      <! $L=B $Q=x $H=1>")
        for i, words in enumerate(lines, start=1):
            mark = "@" if i == 1 else "+"
            chunks.append(f"<{folio}.{i},{mark}P0>       " + ".".join(words))
        chunks.append("")
    return "\n".join(chunks) + "\n"


def build(seed=11, params=None, out=None, match_counts=True):
    pages, folios = real_pages()
    gen = VoynichGen(pages, params=params, seed=seed)
    targets = [sum(len(ln) for ln in pg) for pg in pages] if match_counts else None
    synth = gen.build(pages, targets=targets)
    text = to_ivtff(synth, folios)
    if out:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text)
    return synth, folios, text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--out", default="labs/instinct-two/generator-nulls/corpora/SYNTH44.txt")
    ap.add_argument("--params", default=None, help="JSON dict of overrides")
    args = ap.parse_args()
    params = json.loads(args.params) if args.params else None
    synth, folios, text = build(args.seed, params, str(ROOT / args.out))
    tok = sum(len(ln) for pg in synth for ln in pg)
    types = len({w for pg in synth for ln in pg for w in ln})
    print(f"wrote {args.out}: {len(synth)} pages, {tok} tokens, {types} types")


if __name__ == "__main__":
    main()
