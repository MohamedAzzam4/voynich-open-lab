"""Pinned metric definitions.

The two labs published different numbers for the same named statistic because each
metric had a hidden choice in it. Every such choice is an argument here, the choice
used is echoed back in the result, and `CONVENTIONS` at the bottom of this file
records which variant reproduces which lab's published value.

Units and scopes
----------------
All functions take `page_lines`: a list of pages, each a list of lines, each a list
of words, as produced by `Corpus.page_lines()`. Words are EVA strings.

Nothing here reads a file. Nothing here has a default that silently changes meaning
between runs; the defaults are the ones that reproduce the published tables and each
result dict names them.
"""
from __future__ import annotations

import collections
import math
from typing import Dict, Iterable, List, Optional, Sequence

import numpy as np

from .ivtff import glyphs

DIGRAPH_SET = ("cth", "ckh", "cph", "cfh", "ch", "sh")


# ---------------------------------------------------------------- basics
def flatten(page_lines: Sequence[Sequence[Sequence[str]]]) -> List[str]:
    return [w for page in page_lines for line in page for w in line]


def char_stream(words: Sequence[str], boundary: bool = True) -> List[str]:
    """Character stream. boundary=True inserts a space symbol between words.

    boundary=True is the convention behind the published H1 3.880 / H2 2.277 and
    the classifier's H2 ~2.00 (boundary-inclusive). boundary=False is the
    word-internal convention (H2 ~1.93 on Currier B prose).
    """
    out: List[str] = []
    for w in words:
        out.extend(list(w))
        if boundary:
            out.append(" ")
    return out


def entropy(seq: Sequence) -> float:
    n = len(seq)
    if n < 2:
        return 0.0
    c = collections.Counter(seq)
    return -sum((v / n) * math.log2(v / n) for v in c.values())


def h1_h2(words: Sequence[str], boundary: bool = True) -> tuple:
    """H1 and the conditional bigram entropy H(next | current).

    H2 is reported as H(joint) - H1, the convention behind the published
    H1 3.880 / H2 2.277 (all prose) and H2 ~2.00 (Currier B, boundary-inclusive).
    """
    if boundary:
        s = char_stream(words, boundary=True)
        joint = entropy(list(zip(s[:-1], s[1:])))
        h1 = entropy(s)
    else:
        # word-internal only: no pairs are formed across a word boundary
        chars = [c for w in words for c in w]
        pairs = [(w[i], w[i + 1]) for w in words for i in range(len(w) - 1)]
        h1 = entropy(chars)
        joint = entropy(pairs)
    return h1, joint - h1


def ioc_chars(words: Sequence[str]) -> float:
    """Character-level index of coincidence, no boundary symbol. Real EVA ~0.0766."""
    return ioc(list("".join(words)))


def ioc(tokens: Sequence) -> float:
    n = len(tokens)
    if n < 2:
        return 0.0
    c = collections.Counter(tokens)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))


def ioc_digraph(words: Sequence[str]) -> float:
    """IoC over glyph-tuple tokens (cth/ckh/cph/cfh/ch/sh merged). Real ~0.0813."""
    return ioc([g for w in words for g in glyphs(w)])


# ------------------------------------------------------------------- MPD
def mpd_char(types: Iterable[str]) -> float:
    """Share of types with at least one same-length one-character neighbour.

    Character level, exactly the definition the antigravity lab used. It is
    sensitive to EVA multi-glyph strings (one substitution can change the glyph
    count), which is why the verifier lab rejected it as the primary definition.
    """
    types = list(types)
    if len(types) < 2:
        return 0.0
    by_mask: Dict[tuple, int] = collections.defaultdict(int)
    for w in types:
        for i in range(len(w)):
            by_mask[(len(w), i, w[:i] + "*" + w[i + 1:])] += 1
    hits = 0
    for w in types:
        for i in range(len(w)):
            if by_mask[(len(w), i, w[:i] + "*" + w[i + 1:])] >= 2:
                hits += 1
                break
    return hits / len(types)


def mpd_glyph(words: Sequence[str], inventory: Optional[Sequence[str]] = None) -> float:
    """Share of types with at least one glyph-level neighbour.

    Token = glyph tuple. A neighbour is the same tuple with one position replaced
    by one symbol from the corpus inventory (default: the glyph inventory of the
    supplied words). This is the verifier lab's primary definition.
    """
    types = {tuple(glyphs(w)) for w in words}
    if len(types) < 2:
        return 0.0
    if inventory is None:
        inventory = sorted({g for t in types for g in t})
    inv = list(inventory)
    hits = 0
    for t in types:
        found = False
        for i in range(len(t)):
            for sym in inv:
                if sym == t[i]:
                    continue
                if t[:i] + (sym,) + t[i + 1:] in types:
                    found = True
                    break
            if found:
                break
        hits += found
    return hits / len(types)


# --------------------------------------------------------- boundary / sandhi
def boundary_mi(pairs: Sequence[tuple]) -> float:
    """I(last glyph of word i; first glyph of word i+1) in bits."""
    n = len(pairs)
    if n < 2:
        return 0.0
    joint = collections.Counter((a[-1], b[0]) for a, b in pairs)
    left = collections.Counter(a[-1] for a, _ in pairs)
    right = collections.Counter(b[0] for _, b in pairs)
    return sum((c / n) * math.log2((c / n) / ((left[x] / n) * (right[y] / n)))
               for (x, y), c in joint.items())


def within_line_pairs(page_lines: Sequence[Sequence[Sequence[str]]]) -> List[tuple]:
    return [(a, b) for page in page_lines for line in page for a, b in zip(line[:-1], line[1:])]


def sequence_pairs(page_lines: Sequence[Sequence[Sequence[str]]]) -> List[tuple]:
    """Every consecutive pair in a page, including across line breaks."""
    out = []
    for page in page_lines:
        flat = [w for line in page for w in line]
        out.extend(zip(flat[:-1], flat[1:]))
    return out


def cross_line_pairs(page_lines, mode: str = "continuation") -> List[tuple]:
    """Last word of a line to first word of the next line, inside one page.

    mode="continuation" counts only a line whose locus continues the paragraph,
    which is what the peer lab's "mid-paragraph" figure uses.
    mode="all" counts every line break, which is what the antigravity lab's
    cross-line gap uses.
    """
    # page_lines carries no locus marks, so "continuation" must be supplied by the
    # caller through `cross_line_pairs_from_corpus`. This function is "all".
    if mode not in ("all",):
        raise ValueError("page_lines has no locus marks; use cross_line_pairs_from_corpus for mode='continuation'")
    out = []
    for page in page_lines:
        for a, b in zip(page[:-1], page[1:]):
            if a and b:
                out.append((a[-1], b[0]))
    return out


def cross_line_pairs_from_corpus(corpus, currier: str = "B", min_prose_tokens: int = 40,
                                 mode: str = "continuation") -> List[tuple]:
    """Cross-line pairs with the locus continuation mark available.

    mode="continuation": only lines whose locus starts with '+' (the paragraph
    continues), the peer lab's "mid-paragraph" measurement.
    mode="all": every prose line break in the page.
    """
    out = []
    for p in corpus.pages:
        if p.currier != currier:
            continue
        lines = [ln for ln in p.lines if ln.is_prose and ln.words]
        if sum(len(ln.words) for ln in lines) < min_prose_tokens:
            continue
        for a, b in zip(lines[:-1], lines[1:]):
            if mode == "continuation" and b.cont != "+":
                continue
            out.append((a.words[-1], b.words[0]))
    return out


def sandhi(pairs: Sequence[tuple]) -> Dict[str, float]:
    """Share of `qo-` and of bare `o-` targets whose predecessor ends in -y."""
    qo = [a for a, b in pairs if b.startswith("qo")]
    oo = [a for a, b in pairs if b.startswith("o") and not b.startswith("qo")]
    qy = sum(1 for a in qo if a.endswith("y")) / len(qo) if qo else float("nan")
    oy = sum(1 for a in oo if a.endswith("y")) / len(oo) if oo else float("nan")
    return {"qo_n": len(qo), "o_n": len(oo),
            "qo_pct": 100.0 * qy, "o_pct": 100.0 * oy,
            "gap_pts": 100.0 * (qy - oy)}


# ------------------------------------------------------------------ others
def lag1_rate(page_lines, min_len: int = 1) -> float:
    pairs = sequence_pairs(page_lines)
    if not pairs:
        return 0.0
    hits = sum(1 for a, b in pairs if a == b and len(a) >= min_len)
    return 100.0 * hits / len(pairs)


def line_fill_corr(page_lines, min_words: int = 4) -> float:
    """Correlation between the width already used and the length of the last word."""
    used, last = [], []
    for page in page_lines:
        for line in page:
            if len(line) >= min_words:
                used.append(sum(len(w) + 1 for w in line[:-1]))
                last.append(len(line[-1]))
    if len(used) < 21 or np.std(last) == 0 or np.std(used) == 0:
        return 0.0
    return float(np.corrcoef(used, last)[0, 1])


def line_final_m_ratio(page_lines) -> float:
    fin, non = [], []
    for page in page_lines:
        for line in page:
            if len(line) >= 2:
                fin.append(line[-1])
                non.extend(line[:-1])
    if not fin or not non:
        return 0.0
    a = sum(1 for w in fin if w.endswith("m")) / len(fin)
    b = sum(1 for w in non if w.endswith("m")) / len(non)
    return a / b if b else 0.0


def per_page_letter_tvd(page_lines) -> float:
    corpus = collections.Counter()
    for page in page_lines:
        corpus.update("".join(w for line in page for w in line))
    total = sum(corpus.values())
    if not total:
        return 0.0
    base = {k: v / total for k, v in corpus.items()}
    out = []
    for page in page_lines:
        c = collections.Counter("".join(w for line in page for w in line))
        n = sum(c.values())
        if not n:
            continue
        keys = set(base) | set(c)
        out.append(0.5 * sum(abs(c.get(k, 0) / n - base.get(k, 0)) for k in keys))
    return float(np.mean(out)) if out else 0.0


def share(words: Sequence[str], pred) -> float:
    return 100.0 * sum(1 for w in words if pred(w)) / len(words) if words else 0.0


# ---------------------------------------------------------------- bundles
def corpus_metrics(page_lines, corpus_for_cross=None) -> Dict[str, object]:
    """The 15-metric scorecard, with every convention named in the output."""
    words = flatten(page_lines)
    types = set(words)
    wl = [len(w) for w in words]
    counts = collections.Counter(words)
    top10 = sum(v for _, v in counts.most_common(10)) / len(words) if words else 0.0
    h1, h2 = h1_h2(words, boundary=True)
    wl_pairs = within_line_pairs(page_lines)
    out: Dict[str, object] = {
        "tokens": len(words),
        "types": len(types),
        "pages": len(page_lines),
        "daiin": words.count("daiin"),
        "H1_char": round(h1, 4),
        "H2_char_boundary": round(h2, 4),
        "H2_char_internal": round(h1_h2(words, boundary=False)[1], 4),
        "IoC_raw": round(ioc_chars(words), 4),
        "IoC_digraph": round(ioc_digraph(words), 4),
        "IoC_word": round(ioc(words), 4),
        "MPD_char": round(mpd_char(types), 4),
        "MPD_glyph": round(mpd_glyph(words), 4),
        "BMI_within": round(boundary_mi(wl_pairs), 4),
        "BMI_sequence": round(boundary_mi(sequence_pairs(page_lines)), 4),
        "sandhi_within": sandhi(wl_pairs),
        "lag1_min1_pct": round(lag1_rate(page_lines, 1), 3),
        "lag1_min2_pct": round(lag1_rate(page_lines, 2), 3),
        "linefill_corr": round(line_fill_corr(page_lines), 4),
        "line_final_m_ratio": round(line_final_m_ratio(page_lines), 3),
        "len_mean": round(float(np.mean(wl)), 3) if wl else 0.0,
        "len_sd": round(float(np.std(wl)), 3) if wl else 0.0,
        "ttr": round(len(types) / len(words), 4) if words else 0.0,
        "hapax_share": round(sum(1 for v in counts.values() if v == 1) / len(types), 4) if types else 0.0,
        "top10_share": round(top10, 4),
        "q_init_pct": round(share(words, lambda w: w.startswith("q")), 2),
        "qo_init_pct": round(share(words, lambda w: w.startswith("qo")), 2),
        "o_init_pct": round(share(words, lambda w: w.startswith("o") and not w.startswith("qo")), 2),
        "y_final_pct": round(share(words, lambda w: w.endswith("y")), 2),
        "per_page_letter_tvd": round(per_page_letter_tvd(page_lines), 4),
    }
    if corpus_for_cross is not None:
        out["sandhi_cross_continuation"] = sandhi(
            cross_line_pairs_from_corpus(corpus_for_cross, mode="continuation"))
        out["sandhi_cross_all"] = sandhi(cross_line_pairs(page_lines, mode="all"))
    return out


CONVENTIONS = {
    "MPD_char": "antigravity lab (compute_mpd): character level over types. Real Currier B ~0.78.",
    "MPD_glyph": "verifier lab: glyph tuples, one position replaced by one inventory symbol. Real prose ~0.815 corpus-wide, ~0.557 per page.",
    "BMI_within": "antigravity lab: consecutive pairs inside a line only. Real Currier B ~0.2488.",
    "BMI_sequence": "this branch only: every consecutive pair in the page, including across line breaks. Real Currier B ~0.2232. Both labs' published 0.248 is the within-line variant, so quote BMI_within when comparing to them.",
    "sandhi_within": "both labs agree: consecutive pairs inside a line.",
    "sandhi_cross_continuation": "peer lab 'mid-paragraph': line breaks whose locus starts with '+'.",
    "sandhi_cross_all": "antigravity lab: every line break inside a page.",
    "lag1_min2": "antigravity lab: repeats with len(word) >= 2.",
    "H2_char_boundary": "space symbol inserted between words (published H2 ~2.00 for Currier B).",
    "H2_char_internal": "no boundary symbol (published H2 ~1.93 for Currier B).",
}
