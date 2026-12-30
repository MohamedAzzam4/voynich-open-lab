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
