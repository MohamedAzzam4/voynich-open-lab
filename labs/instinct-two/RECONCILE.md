# Reconcile: published numbers against this branch's code

Regenerated on 30 December 2026 with `lib/ivtff.py` and `lib/metrics.py` at their
default conventions, on `data/ZL3b-n.txt` and `data/IT2a-n.txt`, Currier B prose pages
with at least 40 prose tokens. Reproduce with `python3 -m unittest discover -s
labs/instinct-two/tests -v`.

| Statistic | Published | Source | Regenerated | Verdict |
| --- | --- | --- | --- | --- |
| ZL3b tokens / types / `daiin` | 38,982 / 8,163 / 849 | Instinct verifier | 38,982 / 8,163 / 849 | exact |
| ZL3b, braces stripped | 38,966 / 7,950 / 850 | antigravity brief | 38,963 / 7,948 / 850 | 0.01% apart, bracket handling |
| ZL3b, antigravity convention | 38,835 / 8,104 / 848 | antigravity round 11 audit | 38,835 / 8,104 / 848 on their parser; 38,982 on ours | two conventions, both documented |
| IT2a tokens / types / `daiin` | 37,886 / 8,078 / 864 | Instinct verifier | 37,886 / 8,078 / 864 | exact |
| H1, H2 (boundary-inclusive) | 3.860 / 1.989 | antigravity pinned real | 3.871 / 2.008 | within page-set difference |
| IoC raw / glyph-merged | 0.0766 / 0.0813 | Instinct verifier | 0.0767 / 0.0817 | confirmed |
| MPD character level | 0.781 | antigravity round 11 | 0.782 | confirmed |
| MPD glyph tuple | 0.815 corpus-wide | Instinct verifier | 0.819 | confirmed |
| Boundary MI within-line | 0.2479 / 0.2484 | both labs | 0.2468 | confirmed |
| Boundary MI across line breaks | not published | - | 0.2232 | new variant, quote with its name |
| Sandhi within-line, `qo-` / `o-` | 78.12 / 38.08 and 78.01 / 37.70 | both labs | 78.07 / 37.95 | confirmed |
| Sandhi cross-line, `qo-` / `o-` | 44.72 / 36.22 and 44.78 / 38.76 | both labs | 45.18 / 38.64 | confirmed in substance; collapse factor 4.7x to 6.7x is definition-dependent |
| Same on IT2a | "identical to two decimals" | antigravity brief | 77.93 / 38.04 and 45.00 / 37.36 | replication real, the "identical" claim is false |
| Lag-1 repeat | 0.92% | both labs | 0.84% | page-set difference, confirmed |
| Line-fill correlation | -0.205 / -0.206 | both labs | -0.197 | confirmed |
| Line-final `-m` ratio | 35.2x | antigravity round 11 | 34.2x | confirmed |
| Top-10 share | 0.147 | antigravity pinned real | 0.146 | confirmed |
| Per-page letter TVD | 0.1202 | Instinct generator report | 0.1241 | confirmed |
| Page set, Currier B >= 40 prose tokens | 82 pages | antigravity round 11 | 87 pages | open: their page filter is not in the script's docstring; the generator lane should match whichever set it compares against and say so |
| H2 word-internal | 1.9304 | Instinct generator report | 1.6873 | open: their internal convention differs from "no boundary symbol"; quote the boundary-inclusive value when comparing |
| `EXP-39` within-page star tests | 7 features null | antigravity round 12 | not reproducible | needs the 59 MB manuscript PDF, absent from the repository |

Two corrections to carry forward:

1. Both labs' minimal-pair density was computed on a parse that deleted `<->`; the
   corrected values are about 0.045 higher. Any figure quoted from a report written
   before the correction inherits that bias.
2. The antigravity lab's round 11 and 12 scripts do reproduce on a clean clone (round
   11 byte-identical, round 12 identical for `EXP-37` and `EXP-38`). The scripts are
   not the problem; the unpinned control corpora and the missing PDF are.

## Addendum after the three lanes reported

These change how the table above should be read. They are results, not conventions.

- **The `-y` to `qo-` wall is a suffix-family wall.** Conditioning on the bare last glyph
  understates it and names it wrongly: the `qo-` lift is 1.98 after `-dy`, 1.68 after
  `-ey`, 1.67 after `-ed`, but only 1.12 after a bare `-y`. The 78.07 / 37.95 contrast
  remains a correct measurement of a real effect; the mechanism is morphological, not
  glyph-level (`EXP-45`).
- **The sandhi is line-internal.** Across a continuing line break the conditional does not
  merely weaken, it falls below the corpus baseline: 13.7% against 18.1% overall, from
  31.1% within a line. A rule of a spoken language has no reason to stop at a line break; a
  table read line by line does (`EXP-45`).
- **The boundary MI is a small rule table.** 90% of it sits in 17 (last glyph, first glyph)
  cells, effective cell count 16.8 against 78.3 for Latin and 68.7 for Italian measured the
  same way (`EXP-45`).
- **Conjugate bifolio symmetry is a production state, not shared content.** It survives
  reading-order distance, hand, section and page length (adjusted coefficient +0.080, p =
  0.0002), but it is carried by letter 3-gram and function-word profiles; rare content
  vocabulary adds nothing under joint control, and phrase-level parallelism across sections
  is falsified (`EXP-40`, `EXP-41`). A rule trained on eight quires recovers a held-out
  quire's collation at 34/38 and 31/38 against a chance of 9 (`EXP-43`).
- **The label layer's strong form is isolation, not perplexity.** Only 7% of jar-label words
  occur anywhere in the prose against 55-80% for every other label type; the 2.1x
  perplexity ratio reproduces (2.18) but another label type reaches 2.24, so it is the
  weaker instrument (`EXP-48`).
- **The red-versus-hollow star result is inconclusive, not a replication.** Red ink is a
  different colour on different pages, stars are not one per paragraph, and two of seven
  features fall below 0.05 without surviving Bonferroni (`EXP-47`). The published null was
  measured with a fixed pixel threshold that does not hold across pages.
