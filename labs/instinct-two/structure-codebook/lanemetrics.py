"""Lane-local arrangement metrics, built on top of lib.metrics.

The shared lib pins the contested definitions (BMI_within, sandhi, lag1, H2).
This module adds the four measures this lane needs and the lib does not own:

  mi_concentration      effective number of (last-glyph, first-glyph) cells that
                        carry the boundary MI. A rule system concentrates; syntax
                        spreads.
  heldout_bits          bits per word on odd lines from a model trained on even
                        lines, at four context levels, same backoff for every
                        corpus. This is the only honest word-order measure at this
                        sample size (plug-in word MI is dominated by sparsity).
  ending_onset_table    P(onset class of next word | ending class of this word),
                        which is the mechanism behind the sandhi statistic: the
                        lib's sandhi() only looks at the -y share of qo-/o- targets.
  line_final_by_ending  P(line-final | ending) for the ending classes.

Nothing here reads a file or parses a corpus.
"""
from __future__ import annotations

import collections
import math
from typing import Dict, List, Sequence

ONSETS = ("cth", "ckh", "cph", "cfh", "qo", "ch", "sh", "ct", "ck", "cp", "cf")
ENDINGS2 = ("dy", "ey", "in", "ii", "ai", "ar", "or", "al", "ol", "am",
            "om", "an", "ls", "ly", "ry", "ir", "ee", "ch", "sh", "ed")


def onset(w: str) -> str:
    for p in ONSETS:
        if w.startswith(p):
            return p
    return w[:1]


def ending(w: str) -> str:
    two = w[-2:]
    return two if two in ENDINGS2 else w[-1:]


def _entropy(counts: collections.Counter) -> float:
    n = sum(counts.values())
    if n <= 0:
        return 0.0
    return -sum((c / n) * math.log2(c / n) for c in counts.values() if c)


def mi_cells(pairs: Sequence[tuple]) -> Dict[str, float]:
    """Boundary MI and the effective number of contributing cells."""
    n = len(pairs)
    if n < 2:
        return {"mi": 0.0, "cells": 0.0, "cells_90pct": 0}
    joint = collections.Counter((a[-1], b[0]) for a, b in pairs)
    left = collections.Counter(a[-1] for a, _ in pairs)
    right = collections.Counter(b[0] for _, b in pairs)
    contrib = {}
    for (x, y), c in joint.items():
        contrib[(x, y)] = (c / n) * math.log2((c / n) / ((left[x] / n) * (right[y] / n)))
    mi = sum(contrib.values())
    pos = {k: v for k, v in contrib.items() if v > 0}
    total = sum(pos.values()) or 1.0
    shares = collections.Counter({k: v / total for k, v in pos.items()})
    eff = 2 ** _entropy(shares)
    cum, k90 = 0.0, 0
    for k, v in sorted(pos.items(), key=lambda kv: -kv[1]):
        cum += v
        k90 += 1
        if cum >= 0.9 * total:
            break
    return {"mi": mi, "cells": round(eff, 2), "cells_90pct": k90}


def heldout_bits(page_lines, context: str = "prev", alpha: float = 2.0) -> float:
    """Bits/word on odd lines, trained on even lines, with a fixed backoff.

    context: none | last (prev last glyph + position class) | prev (prev word
    type) | prevpos (prev type + position class).
    """
    lines = [ln for page in page_lines for ln in page] if page_lines and isinstance(page_lines[0][0], list) else list(page_lines)
    train = [ln for i, ln in enumerate(lines) if i % 2 == 0]
    test = [ln for i, ln in enumerate(lines) if i % 2 == 1]
    uni: collections.Counter = collections.Counter()
    for ln in train:
        uni.update(ln)
    N = sum(uni.values())
    if not N:
        return float("nan")
    P = {w: c / N for w, c in uni.items()}
    floor = 0.5 / N

    def key(ln, i):
        prev = ln[i - 1] if i else None
        pos = 0 if i == 0 else (2 if i == len(ln) - 1 else 1)
        if context == "none":
            return ("",)
        if context == "last":
            return (prev[-1] if prev else "^", pos)
        if context == "prev":
            return (prev if prev else "^",)
        if context == "prevpos":
            return (prev if prev else "^", pos)
        raise ValueError(context)

    cc: Dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
    for ln in train:
        for i, w in enumerate(ln):
            cc[key(ln, i)][w] += 1
    tot, n = 0.0, 0
    for ln in test:
        for i, w in enumerate(ln):
            c = cc.get(key(ln, i))
            if c:
                k = sum(c.values())
                p = (c.get(w, 0) + alpha * P.get(w, floor)) / (k + alpha)
            else:
                p = P.get(w, floor)
            tot += -math.log2(p)
            n += 1
    return tot / n if n else float("nan")


def ending_onset_table(page_lines, min_n: int = 50) -> Dict[str, Dict[str, float]]:
    """P(onset | ending) and the lift over the corpus baseline onset rate."""
    joint: Dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    base: collections.Counter = collections.Counter()
    for page in page_lines:
        for ln in page:
            for a, b in zip(ln[:-1], ln[1:]):
                joint[ending(a)][onset(b)] += 1
                base[onset(b)] += 1
    tot = sum(base.values())
    out = {}
    for e, c in joint.items():
        n = sum(c.values())
        if n < min_n:
            continue
        out[e] = {o: (round(c[o] / n, 3), round((c[o] / n) / (base[o] / tot), 2), n)
                  for o in c}
    return out


def line_final_by_ending(page_lines, min_n: int = 50) -> Dict[str, Dict[str, float]]:
    fin: collections.Counter = collections.Counter()
    allc: collections.Counter = collections.Counter()
    nlines = 0
    for page in page_lines:
        for ln in page:
            if not ln:
                continue
            nlines += 1
            fin[ending(ln[-1])] += 1
            for w in ln:
                allc[ending(w)] += 1
    tot = sum(allc.values())
    base = nlines / tot if tot else 0.0
    return {e: {"p_final": round(fin[e] / allc[e], 3), "n": allc[e],
                "lift": round((fin[e] / allc[e]) / base, 2)}
            for e in allc if allc[e] >= min_n}


def repeat_asymmetry(page_lines) -> Dict[str, Dict[str, float]]:
    """Immediate-repeat rate split by the pair's onset/ending classes.

    The "self-compatibility loop" claim is that qo- words followed by -y words
    repeat more than the rest. Measured on consecutive triples (a, b, b).
    """
    same = collections.Counter()
    tot = collections.Counter()
    for page in page_lines:
        for ln in page:
            for a, b, c in zip(ln[:-2], ln[1:-1], ln[2:]):
                cls = (onset(b), ending(b))
                tot[cls] += 1
                if b == c:
                    same[cls] += 1
    out = {}
    for cls, n in tot.items():
        if n >= 40:
            out[f"{cls[0]}/{cls[1]}"] = {"p": round(same[cls] / n, 4), "n": n}
    return out
