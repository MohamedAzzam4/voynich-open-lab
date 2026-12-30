# Round 13 — final examination, and the packaging verdict

Corpus: /downloads/SYNTH13_B_ZL3b-n-ea2a2a61.txt. 82 page pairs, 22,771 synth tokens vs
23,182 real. Real reference: ZL3b-n.txt (sha256 bf5b6d4a...), corrected parse, Currier B
prose. Same protocol every round, same seeds, so the round numbers are directly comparable.

## Classifier — the question asked

| round | 15-feature AUC | 6-feature AUC |
|---|---|---|
| R3 | 0.903 ± 0.014 | 0.886 ± 0.011 |
| R4 | 0.851 ± 0.014 | 0.817 ± 0.008 |
| R5 | 0.851 ± 0.014 | 0.863 ± 0.008 |
| R6 | 0.867 ± 0.017 | 0.856 ± 0.021 |
| R7 | 0.809 ± 0.013 | 0.771 ± 0.021 |
| R8 | 0.847 ± 0.014 | 0.788 ± 0.034 |
| R9 | 0.823 ± 0.015 | 0.728 ± 0.034 |
| R10 | 0.767 ± 0.024 | 0.709 ± 0.025 |
| **R11** | **0.726 ± 0.032** | **0.719 ± 0.038** |
| R12 | 0.741 ± 0.028 | 0.763 ± 0.019 |
| R13 | 0.782 ± 0.015 | 0.764 ± 0.018 |

**R13 does not beat R11 on either feature set.** It is 0.056 worse on the 15-feature set and
0.045 worse on the 6-feature set. Under the stated rule the packaged corpus is **R11**
(/downloads/SYNTH11_B_ZL3b-n-1788ef5e.txt).

Per-page accuracy at the best threshold, for scale: R11 70.3 %, R13 74.0 %, chance 50 %.

## What R13 fixed

| | real | R11 | R13 |
|---|---|---|---|
| per-page max word count | 11.26 | 11.72 | **11.23** |
| dominant-word variety | 13.3 % | 20.5 % | **12.0 %** |
| per-page H2 sd | 0.117 | 0.112 | **0.117** |
| boundary-inclusive H2 (their new stat) | 1.9892 | 2.0163 | 2.0234 |

Max count and H2 spread are now exact, and dominant-word variety is the best of any round.
The frequent-pool restriction worked as intended on the trigram count itself: 93 repeated
trigrams against real 110 (R12 overshot at 133, R11 was 102).

## What R13 broke, and why it loses

| | real | R11 | R13 |
|---|---|---|---|
| lag-1 repeat % (same-page measure) | 0.844 | 0.853 | **0.754** |
| lag-1 repeat % (their full measure) | 0.925 | 0.875 | **0.769** |
| `daiin` | 305 | 282 | **253** |
| per-page top-10 share | 0.2427 | 0.2413 | **0.2370** |
| within-word glyph variety | 0.9187 | 0.9125 | **0.9122** |
| per-page H2 mean (paired) | 1.832 | +0.059 | **+0.072** |
| types | 4,810 | 4,473 | 4,386 |

`repeat_mult` went 1.28 → 1.15 at the same time as the trigram change, and lag-1 fell
17 % below real, the worst of any round since R6. `daiin` fell 17 % under. Within-word
glyph variety is now the strongest single classifier feature (AUC 0.616) and R13 is the
worst of the last four rounds on it.

## The packaged corpus: R11

/downloads/SYNTH11_B_ZL3b-n-1788ef5e.txt, 22,707 tokens, 4,473 types, 2,478 lines,
Currier B prose, corrected IVTFF parse.

What it reproduces: H1 3.8587 (real 3.8602), IoC 0.0767 (0.0767), per-page letter TVD
0.1211 (0.1202), per-page H1 3.7926 (3.7927), max word count 11.72 (11.26), page top-3
0.1101 (0.1064), page top-10 0.2413 (0.2427), MPD corpus 0.7847 (0.7815), lag-1 0.895
(0.925), `-y` before bare `o-` 36.84 (38.04), hapax 0.7188 (0.6809).

What it does not: types 4,473 vs 4,810 (-7 %), boundary MI 0.2336 vs 0.2489 (-6 %),
repeated trigrams 102 vs 117 (-13 %), line-fill -0.139 vs -0.218 (64 % of magnitude),
per-page H2 mean +0.059, dominant-word variety 20.5 % vs 13.3 %, minted types 551
(2.77 % of tokens, all page-local one-edit variants of real words).

Detection: a logistic classifier on 15 word-level page features, trained on the real
manuscript and tested on held-out quires, still separates R11 from real pages at
AUC 0.726 (70 % accuracy). That is the honest headline: the corpus matches the published
statistics to within a few percent on most measures and remains detectable at the page
level.

## If another round were possible

The untested combination worth one shot: R11's settings with R13's `dom_k` 3 /
`dom_boost` 2.5 and no trigram channel at all. R11's only bad item is dominant-word
variety (20.5 % vs 13.3 %), R13 fixed that, and the trigram channel is what cost the AUC
in both R12 and R13. Nothing else in R11 is further than 7 % from real.

## Integrity

Minting 546 types / 2.77 % of tokens on the shared pages against their 544 / 628 / 2.76 %.
Confirmed. One identical line, a single-word line: R13 f111v equals real f84v, both
`okchdy`. Coincidence, not copying; 0.84 % of 3-grams shared.
