# Round 6 — independent check (recomputed from ZL3b, not from their code)

Corpus: /downloads/SYNTH6_B_ZL3b-n-3a085219.txt (201,111 bytes).
Real reference: ZL3b-n.txt, sha256 bf5b6d4a..., Currier B prose, corrected parse
(`<->` and `<~>` as word separators). 82/83 page pairs, 23,223 synth tokens vs 23,182 real.

## Classifier (the question asked)

| | R4 | R5 | **R6** |
|---|---|---|---|
| 15-feature AUC | 0.851 ± 0.014 | 0.851 ± 0.014 | **0.867 ± 0.017** |
| 6-feature AUC | 0.817 ± 0.008 | 0.863 ± 0.008 | **0.856 ± 0.021** |

Same protocol as every round: 15 word-level page features, real B vs synthetic
page-by-page, 5 quire-held-out folds (folio//8), logistic regression, 10 splits.
R6 is inside the noise of R5 on both feature sets: no improvement, 15-feature point
estimate moved the wrong way by ~1 sd.

## Claim-by-claim

| claim | theirs | mine | verdict |
|---|---|---|---|
| H2 exact 1.9294 vs 1.9304 | -0.0010 | merged+space 2.1054 vs 2.0956 (+0.0098); word-internal 2.0455 vs 2.0442 (+0.0013) | CONFIRMED (gap ≤0.01 bits; absolute level differs by a fixed ~0.11 bit convention offset present in every round) |
| frequency spread 2.842 vs 2.861 | -0.019 | 2.8422 vs 2.8732 | CONFIRMED |
| hapax matched 0.694 vs 0.681 | +0.013 | 0.6935 vs 0.6812 | CONFIRMED (R5 was +0.069) |
| MPD corpus near-exact 0.789 vs 0.7815 | +0.96% | 0.7891 vs 0.7827 (+0.8%) | CONFIRMED |
| MPD per page 0.5354 vs 0.5411 | -1.1% | 0.5995 vs 0.6156 (-2.6%) | CONFIRMED (closer than R5's +6.4%, now undershooting) |
| types -10% | 4,362 vs 4,831 | 4,362 vs 4,831 (-9.7%) | CONFIRMED |
| lag-1 -18% | 0.762 vs 0.925 | 0.795 vs 0.923 (-13.9%) | PARTLY (direction right, magnitude overstated) |

Everything they reported reproduces. The H2, spread, hapax and MPD gaps really are closed.

## What they did not list, and it matters

1. **"No minted words at all" is not true.** 560 of R6's types (12.8%) do not occur in
   real B prose. Of those, only 71 appear anywhere in the whole ZL3b manuscript or in
   IT2a; **489 types (2.3% of all tokens) appear in neither transcription** and are
   therefore invented strings, not the manuscript's own rare types. Their own parameter
   set contains the mechanism (`mut_frac` 0.8, `mut_rate` 0.04). The claim should be
   "12% of types are minted, 2.4% of tokens", not "none".

2. **Parameter mismatch between the two documents.** REPORT_ROUND6.md says `mask_frac`
   = 0.75; METRICS_R6 json says 0.85. One of the two is stale.

3. **The corpus-level match was bought with per-page shape.** Page-by-page, R6 is
   further from real than R5 on exactly the features the classifier reads:

   | per-page | real | R5 | R6 |
   |---|---|---|---|
   | H2 | 1.832 (sd 0.117) | 1.883 (sd 0.070) | 1.926 (sd 0.074) |
   | H1 | 3.793 | 3.833 | 3.840 |
   | TTR | 0.689 | 0.684 | 0.703 |
   | max count of one word on a page | 11.2 | 9.3 | 9.4 |
   | top-3 share of a page | 0.106 | 0.091 | 0.091 |

   Real pages are *less* predictable per page than the corpus mean suggests, and each
   real page has a more dominant word. R6 tuned the pooled distribution and made the
   pages more uniform. That is why AUC did not move: it is a page-level classifier and
   the page-level gaps are the ones left.

4. **Real page-to-page H2 sd is 0.117; R6's is 0.074.** The manuscript's pages are not
   drawn from one process. A single-parameter-set generator cannot close that, and no
   amount of further aggregate tuning will.

## Leak check

0 identical lines. 0.86% of R6's 3-grams occur in real B (R5: 0.85%), 4-grams 7 of
23,219. No meaningful copying; the AUC is not a leak artefact.
