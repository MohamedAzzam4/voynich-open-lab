# Round 14 — the hybrid, examined

Corpus: /downloads/SYNTH14_B_ZL3b-n-7a088047.txt. 82 page pairs, 22,325 synth tokens vs
23,182 real. Same protocol and seeds as every round.

## Answer

**No. R14 does not beat R11.**

| round | 15-feature AUC | 6-feature AUC |
|---|---|---|
| R11 | **0.726 ± 0.032** | **0.719 ± 0.038** |
| R12 | 0.741 ± 0.028 | 0.763 ± 0.019 |
| R13 | 0.782 ± 0.015 | 0.764 ± 0.018 |
| R14 | 0.764 ± 0.014 | 0.758 ± 0.015 |

R14 is 0.038 worse than R11 on the 15-feature set and 0.039 worse on the 6-feature set.
**The packaged corpus stays R11** (/downloads/SYNTH11_B_ZL3b-n-1788ef5e.txt).

I named this hybrid as the one combination worth a shot. It did not work, and the reason
is instructive rather than mysterious.

## What it fixed

| | real | R11 | R14 |
|---|---|---|---|
| dominant-word variety | 13.3 % | 20.5 % | **13.3 %** |
| per-page max word count | 11.26 | 11.72 | **10.94** |
| per-page top-3 share | 0.1065 | 0.1101 | **0.1052** |
| per-page H2 sd | 0.117 | 0.112 | **0.119** |

Dominant-word variety is exact and max count is the closest of any round. On the
concentration side the hybrid is the best corpus yet.

## Why it still loses

| | real | R11 | R14 |
|---|---|---|---|
| letter-bigram inventory per char (page mean) | 0.1206 | 0.1217 | **0.1285** |
| within-word glyph variety | 0.9187 | 0.9125 | **0.9111** |
| per-page top-10 share | 0.2427 | 0.2413 | **0.2354** |
| per-page H2 mean (paired, my measure) | 1.832 | +0.059 | **+0.080** |
| per-page letter TVD | 0.1202 | 0.1211 | 0.1168 |
| pooled-vs-page H1 gap | 0.0676 | 0.0731 | 0.0584 |

`dom_k` 3 at `dom_boost` 2.5 spreads the page weight over three words at a lower boost.
That buys variety, but it also pulls more distinct letter pairs into use: the bigram
inventory goes 6.5 % over real and becomes the classifier's strongest feature (weight
-3.71, single AUC 0.574). Per-page top-10 share drops 3 % under and per-page H2 gets
further from real, not closer. The concentration channel and the letter-level inventory
pull against each other, and R11 sits at the better point on that trade.

## The recurring measurement error, third time

They report the per-page H2 mean as "0.023 from your real on their convention" by
comparing their synth value 1.8089 with my real 1.832. Those are different conventions.
Against their own pinned real (1.7437) their gap is +0.065, and on my measurement of the
same file it is +0.080, which is worse than R11's +0.059. This is the third round (R9,
R12, R14) where a synth number computed one way is compared to a real number computed
another way. They now have a boundary-inclusive H2 for exactly this purpose; per-page H2
should be compared only against their own pinned real.

## Where the corpus stands

R11, AUC 0.726, about 70 % per-page accuracy against 50 % chance. Every word-level
statistic is now within a few percent of the manuscript: H1, IoC, per-page letter TVD,
per-page H1, max word count, top-3 and top-10 share, MPD, lag-1, hapax, `-y` before
`o-`. What is left is letter-level: within-word glyph variety (real 0.9187 vs 0.9111-0.9125)
and letter-bigram inventory (0.1206 vs 0.1217-0.1285). Both say the same thing — synthetic
words use slightly more distinct letter pairs and slightly fewer repeated glyphs inside a
word than real ones. That is a within-word sequencing property, and the `gvar` weight they
built is the right tool for it if it gets its own calibration. Nothing at the word or page
level is left to tune.

## Integrity

Minting 522 types / 2.71 % of tokens on the shared pages against their 519 / 2.67 %.
Confirmed. Leak check clean: 0 identical lines, 0.90 % of 3-grams shared.
