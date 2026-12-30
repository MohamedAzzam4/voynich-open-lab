"""Pinned IVTFF 2.0 parser for ZL3b-n.txt and IT2a-n.txt.

Why this file exists
--------------------
Before this branch there were six parsers in the repository, and the two labs'
numbers drifted apart because of it. The `<->` drawing-gap marker was deleted as an
empty string in some of them, which glues the words on either side of a plant stem.
This module has one parser with explicit, frozen conventions, and a golden test that
pins the token counts both labs published.

Conventions (ParseSpec)
-----------------------
braces      "unwrap"  keep the letters inside {...}          -> ZL3b 38,982 tokens
            "strip"   delete {...} entirely                  -> ZL3b 38,963 tokens
uncertain   "glyph"   ? and ! are removed, letters join      -> `d?n` is one word
            "space"   ? and ! break the word                 -> `d` and `n`
alt         "first"   [a:b] takes `a`                        (the usual reading)
            "join"    [a:b] takes `ab`
            "drop"    [a:b] is deleted

Separators are always: whitespace, `.`, `,`, and every inline `<...>` tag
(`<->`, `<~>`, `<%>`, `<!...>`, `<$>`) which becomes a word break. That is the
rule the IVTFF 2.0 specification gives and the rule the repository's data/README.md
documents.

Locus types
-----------
The locus header is `<folio.line,locus>`. `locus` starts with a continuation mark
(`@` start of paragraph, `+` continuation, `*` new paragraph, `=` text-only, `&`
label) followed by a locus type letter: `P` running prose, `L` label, `R` radial,
`C` circular, `T` title, `Z`? unknown. Only `P` is prose; the sandhi and line
statistics in this repository are computed on `P` only.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Sequence

_INLINE = re.compile(r"<[^>]*>")
_ALT = re.compile(r"\[([^\[\]]*)\]")
_BRACE = re.compile(r"\{([^{}]*)\}")
_AT = re.compile(r"@\d+;?")
_NONWORD = re.compile(r"[^a-z]")
_HEADER = re.compile(r"^<([^>]*)>(.*)$")
_META = re.compile(r"\$(\w)=([^\s>]+)")
_LOCUS = re.compile(r"^([@+=*&])([A-Za-z])([A-Za-z]?)")


@dataclass(frozen=True)
class ParseSpec:
    braces: str = "unwrap"
    uncertain: str = "glyph"
    alt: str = "first"

    def label(self) -> str:
        return f"braces={self.braces},uncertain={self.uncertain},alt={self.alt}"


DEFAULT = ParseSpec()


@dataclass
class Line:
    folio: str
    line: str
    cont: str
    typ: str
    sub: str
    words: List[str] = field(default_factory=list)

    @property
    def is_prose(self) -> bool:
        return self.typ == "P"


@dataclass
class Page:
    folio: str
    meta: Dict[str, str] = field(default_factory=dict)
    lines: List[Line] = field(default_factory=list)

    @property
    def currier(self) -> Optional[str]:
        return self.meta.get("L")

    @property
    def hand(self) -> Optional[str]:
        return self.meta.get("H")

    @property
    def quire(self) -> Optional[str]:
        return self.meta.get("Q")


@dataclass
class Corpus:
    path: str
    spec: ParseSpec
    pages: List[Page]

    # -- selection -------------------------------------------------------
    def pages_where(self, currier: Optional[str] = None, hand: Optional[str] = None,
                    quire: Optional[str] = None) -> List[Page]:
        out = []
        for p in self.pages:
            if currier and p.currier != currier:
                continue
            if hand and p.hand != hand:
                continue
            if quire and p.quire != quire:
                continue
            out.append(p)
        return out

    def prose_lines(self, pages: Optional[Sequence[Page]] = None) -> List[Line]:
        pages = pages if pages is not None else self.pages
        return [ln for p in pages for ln in p.lines if ln.is_prose and ln.words]

    def words(self, pages: Optional[Sequence[Page]] = None,
              prose_only: bool = False) -> List[str]:
        if prose_only:
            return [w for ln in self.prose_lines(pages) for w in ln.words]
        pages = pages if pages is not None else self.pages
        return [w for p in pages for ln in p.lines for w in ln.words]

    # -- the page set the 15-feature tables use --------------------------
    def page_lines(self, currier: str = "B", min_prose_tokens: int = 40) -> List[List[List[str]]]:
        """Pages as [page][line][word], prose lines only.

        Default reproduces the page set behind the published 15-metric tables:
        Currier B pages with at least 40 prose tokens (82 pages on ZL3b).
        """
        out = []
        for p in self.pages:
            if p.currier != currier:
                continue
            lines = [ln.words for ln in p.lines if ln.is_prose and ln.words]
            if sum(len(w) for w in lines) >= min_prose_tokens:
                out.append(lines)
        return out

    def summary(self) -> Dict[str, object]:
        allw = self.words()
        return {
            "path": self.path,
            "spec": self.spec.label(),
            "pages": len(self.pages),
            "tokens": len(allw),
            "types": len(set(allw)),
            "daiin": allw.count("daiin"),
        }


def _clean(body: str, spec: ParseSpec) -> str:
    body = _INLINE.sub(" ", body)                 # every tag, including <-> and <~>
    body = _AT.sub("", body)
    if spec.braces == "unwrap":
        body = _BRACE.sub(lambda m: m.group(1), body)
    else:
        body = _BRACE.sub("", body)
    if spec.alt == "first":
        body = _ALT.sub(lambda m: m.group(1).split(":")[0], body)
    elif spec.alt == "join":
        body = _ALT.sub(lambda m: "".join(m.group(1).split(":")), body)
    else:
        body = _ALT.sub("", body)
    if spec.uncertain == "space":
        body = re.sub(r"[?!]", " ", body)
    else:
        body = re.sub(r"[?!]", "", body)
    body = body.replace("*", "").replace("%", "")
    body = re.sub(r"\d", "", body)
    return body.replace(".", " ").replace(",", " ")


def load_corpus(path: str, spec: ParseSpec = DEFAULT) -> Corpus:
    pages: List[Page] = []
    page: Optional[Page] = None
    meta: Dict[str, str] = {}
    with open(path, encoding="utf-8", errors="replace") as fh:
        for raw in fh:
            line = raw.rstrip("\n")
            if not line.startswith("<"):
                continue                       # comments and the IVTFF header
            m = _HEADER.match(line)
            if not m:
                continue
            header, rest = m.group(1), m.group(2)
            if "." not in header:              # <f1r> <! $Q=A $L=A ...>
                meta.update(dict(_META.findall(rest)))
                continue
            folio_part, _, locus = header.partition(",")
            folio = folio_part.split(".")[0]
            lineno = folio_part.split(".")[1] if "." in folio_part else ""
            if page is None or page.folio != folio:
                page = Page(folio=folio, meta=dict(meta))
                pages.append(page)
            lm = _LOCUS.match(locus)
            cont, typ, sub = (lm.group(1), lm.group(2), lm.group(3)) if lm else ("", "?", "")
            words = [w for w in (_NONWORD.sub("", t) for t in _clean(rest, spec).split()) if w]
            page.lines.append(Line(folio=folio, line=lineno, cont=cont, typ=typ, sub=sub, words=words))
    return Corpus(path=path, spec=spec, pages=pages)


def glyphs(word: str) -> List[str]:
    """EVA glyph tuple: cth/ckh/cph/cfh/ch/sh count as one glyph."""
    out, i = [], 0
    while i < len(word):
        for d in ("cth", "ckh", "cph", "cfh", "ch", "sh"):
            if word.startswith(d, i):
                out.append(d)
                i += len(d)
                break
        else:
            out.append(word[i])
            i += 1
    return out
