# Round 9 — independent check (recomputed from ZL3b; their code not run)

Corpus: /downloads/SYNTH9_B_ZL3b-n-02c42aee.txt. 82 page pairs, 22,746 synth tokens vs
23,182 real. Real reference: ZL3b-n.txt (sha256 bf5b6d4a...), corrected parse, Currier B
prose. Their REAL_PINNED.json accepted as their fixed reference column.

## Classifier — the question asked

| | R6 | R7 | R8 | **R9** |
|---|---|---|---|---|
| 15-feature AUC | 0.867 ± 0.017 | **0.809 ± 0.013** | 0.847 ± 0.014 | 0.823 ± 0.015 |
| 6-feature AUC | 0.856 ± 0.021 | 0.771 ± 0.021 | 0.788 ± 0.034 | **0.728 ± 0.034** |

Split result: the cheap 6-feature set is the best of any round by a wide margin
(0.771 → 0.728). The 15-feature set is better than R8 but still worse than R7. The
page-concentration work paid off exactly where it was aimed; the full feature set is
picking up a different gap now (below).

## Claim-by-claim

| claim | theirs | mine | verdict |
|---|---|---|---|
| max word count 10.83 vs 11.26 | closed | 10.8 vs 11.2 | CONFIRMED |
| top-3 share 0.1050 vs 0.1064 | closed | 0.1050 vs 0.1065 | CONFIRMED |
| H2 sd 0.1420 vs 0.1257 | closed, over | 0.133 vs 0.117 | CONFIRMED (slightly over) |
| per-page H2 mean gap 0.033 "on your scale" | 0.033 | +0.056 same-convention, +0.075 on mine | REFUTED as stated |
| minting 2.81 % | 547 / 639 tok | 487 types / 549 tok = 2.41 % on shared pages | CONFIRMED |
| real column pinned | REAL_PINNED.json | stable, accepted | CONFIRMED |

The H2-mean claim mixes conventions: their synth value 1.7994 is measured without word
boundaries, so it can only be compared with their own pinned real (1.7437), which gives
+0.056. Comparing it to my real (1.832) understates the gap. My measurement of the same
delivered file gives 1.907 against my real 1.832, +0.075 paired, with 55 of 82 pages
still above their real counterpart. Direction is right and it improved from R8's +0.081
and R7's +0.095, but it is not 0.033.

## Two wins they did not claim

Per-page top-10 share is now 0.2399 vs real 0.2427 (R8 was 0.223), and per-page TTR is
0.687 vs real 0.688 (R8 was 0.692, R7 0.707). Both are exact. The std of word counts per
page came back from R8's overshoot to 2.72 vs real 2.82.

## The gap that has not moved in four rounds

| | real | R6 | R7 | R8 | R9 |
|---|---|---|---|---|---|
| per-page H1 | 3.7927 | 3.8396 | 3.8359 | 3.8309 | 3.8379 |
| single-feature AUC of per-page H1 | — | 0.736 | 0.716 | 0.698 | **0.730** |

Per-page H1 is now the strongest single separator in the classifier, ahead of per-page H2
(0.671). Word-level concentration does not touch it, because it is a letter-level
statistic.

**Mechanism, quantified.** Mean total-variation distance between a page's letter
distribution and the whole corpus's letter distribution:

| | real | R6 | R7 | R8 | R9 |
|---|---|---|---|---|---|
| mean TVD | **0.1202** | 0.0635 | 0.0680 | 0.0697 | 0.0699 |

and the gap between pooled H1 and the mean per-page H1: real 0.0676, every synthetic
round 0.018-0.022. Real pages are letter-level sub-dialects; every synthetic page draws
its letters from one shared mix. That is why per-page H1 sits ~0.045 bits high in all
four rounds while everything else moved.

## Still open, minor

- Corpus top-10 share 16.54 % vs 14.70 %, even though the page-level figure is exact:
  the same few words recur as globally frequent (`chedy` 2.6 % of tokens vs 2.1 %).
  Distinct words that ever appear in a page's top-3: real 56, R9 48.
- Line fill: -0.1503 on my measure (their -0.1339), real -0.2183. 69 % of magnitude.
- Types 4,388 vs 4,831 / 4,810.

Leak check clean: 0 identical lines, 0.92 % of 3-grams shared, 1 of 22,741 4-grams.

## Recommendation

Give each page its own letter mix, scaled so the page-versus-corpus TVD matches 0.120.
That is one mechanism, it is independent of everything already tuned, and it should close
per-page H1 (0.730) and part of per-page H2 (0.671) together. If it lands, the 15-feature
AUC should fall below 0.80 and the 6-feature set below 0.70.
