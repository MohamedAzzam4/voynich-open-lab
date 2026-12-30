"""EXP-51 (post hoc, requested by the coordinator): does the prose around the label
layer behave differently from prose with no label layer?

The visual lane established that labels are object-bound and that 299 Lz loci match the
299 zodiac nymphs one for one. Test: (a) prose on pages that carry label loci against
prose on pages that do not; (b) prose lines immediately adjacent to a label locus;
(c) the junction across a prose->label and label->prose boundary, which is where a
layer-blind glyph rule and a separate register make different predictions.

Run: python3 exp51.py
"""
from __future__ import annotations

import collections
import json

import common
import lanemetrics as lm
from lib import metrics

LABEL = "L"


def split(c):
    no_label, with_label, adjacent = [], [], []
    for p in c.pages:
        prose = [ln for ln in p.lines if ln.is_prose and ln.words]
        if not prose:
            continue
        has = any(ln.typ == LABEL and ln.words for ln in p.lines)
        (with_label if has else no_label).extend(ln.words for ln in prose)
        for i, ln in enumerate(p.lines):
            if ln.typ != LABEL or not ln.words:
                continue
            for j in (i - 1, i + 1):
                if 0 <= j < len(p.lines) and p.lines[j].is_prose and p.lines[j].words:
                    adjacent.append(p.lines[j].words)
    wrap = lambda lines: [[ln] for ln in lines]
    return wrap(no_label), wrap(with_label), wrap(adjacent)


def cross_pairs(c, prose_first=True):
    """(last prose word, first label word) and the reverse, in locus order."""
    out = []
    for p in c.pages:
        lines = [ln for ln in p.lines if ln.words]
        for a, b in zip(lines[:-1], lines[1:]):
            if prose_first and a.is_prose and b.typ == LABEL:
                out.append((a.words[-1], b.words[0]))
            if not prose_first and a.typ == LABEL and b.is_prose:
                out.append((a.words[-1], b.words[0]))
    return out


def qo_after_y(pairs):
    hit = tot = 0
    for a, b in pairs:
        if lm.ending(a) in ("dy", "ey", "ed", "y"):
            tot += 1
            hit += b.startswith("qo")
    return {"n": tot, "p_qo": round(hit / tot, 4) if tot else None}


def main():
    c = common.corpus()
    no_label, with_label, adjacent = split(c)
    out = {"prose_no_label": common.score(no_label),
           "prose_with_label": common.score(with_label),
           "prose_adjacent_to_label": common.score(adjacent)}

    # junction across the layer boundary, against the prose-prose conditional
    vms_b = common.prose_pages(c, currier="B")
    prose_pairs = metrics.within_line_pairs(vms_b)
    out["junction"] = {
        "prose_to_prose": qo_after_y(prose_pairs),
        "prose_to_label": qo_after_y(cross_pairs(c, True)),
        "label_to_prose": qo_after_y(cross_pairs(c, False)),
        "prose_to_label_boundary_mi": round(metrics.boundary_mi(cross_pairs(c, True)), 4),
        "label_to_prose_boundary_mi": round(metrics.boundary_mi(cross_pairs(c, False)), 4),
        "prose_to_prose_boundary_mi": round(metrics.boundary_mi(prose_pairs), 4),
    }
    # label-layer vocabulary: how isolated is it?
    lab = [w for p in c.pages for ln in p.lines if ln.typ == LABEL for w in ln.words]
    pr = [w for p in c.pages for ln in p.lines if ln.is_prose for w in ln.words]
    lset, pset = set(lab), set(pr)
    out["labels"] = {"tokens": len(lab), "types": len(lset),
                     "share_in_prose": round(sum(1 for w in lab if w in pset) / max(1, len(lab)), 4),
                     "top": collections.Counter(lab).most_common(10)}
    common.write(
        "EXP-51",
        "POST HOC: does the prose around the object-bound label layer behave differently from "
        "prose with no label layer, and does the junction rule cross the layer boundary?",
        "ZL3b, ParseSpec default, all prose loci split by whether the page carries any L locus, "
        "plus prose lines adjacent to an L locus; junctions taken in locus order",
        out, {},
        "See metrics: compare prose_no_label / prose_with_label / prose_adjacent_to_label on "
        "BMI_within, sandhi gap, lag1, H2 and type count, and junction.prose_to_label against "
        "junction.prose_to_prose.",
        notes="post hoc, added on the coordinator's request after EXP-49/50 were run",
    )
    print(json.dumps({k: {kk: v[kk] for kk in ("tokens", "types", "H2_boundary", "len_mean",
                                               "BMI_within", "lag1_pct", "mi_effective_cells",
                                               "top10_share")}
                      for k, v in out.items() if k.startswith("prose")}, indent=1))
    print(json.dumps(out["junction"], indent=1))
    print(json.dumps(out["labels"], indent=1))


if __name__ == "__main__":
    main()
