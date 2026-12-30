# Round 12 — independent check (recomputed from ZL3b; their code not run)

Corpus: /downloads/SYNTH12_B_ZL3b-n-ff489470.txt. 82 page pairs, 22,765 synth tokens vs
23,182 real. Real reference: ZL3b-n.txt (sha256 bf5b6d4a...), corrected parse, Currier B
prose.

## Classifier — the question asked

| | R9 | R10 | R11 | **R12** |
|---|---|---|---|---|
| 15-feature AUC | 0.823 ± 0.015 | 0.767 ± 0.024 | **0.726 ± 0.032** | 0.741 ± 0.028 |
| 6-feature AUC | 0.728 ± 0.034 | **0.709 ± 0.025** | 0.719 ± 0.038 | 0.763 ± 0.019 |

**Round 12 is a regression on both feature sets.** The 6-feature jump (0.719 → 0.763) is
the largest upward move of the whole series. Round 11 remains the best corpus.

## What landed

| | real | R11 | R12 |
|---|---|---|---|
| per-page max word count | 11.26 | 11.7 | **11.30** |
| dominant-word variety | 13.3 % | 20.5 % | **15.7 %** |
| repeated trigrams | 117 | 102 | 133 (+14 %, was -13 %) |
| lag-1 repeat % | 0.925 | 0.895 | **0.902** |
| hapax share | 0.681 | 0.719 | **0.702** |
| corpus top-10 share % | 14.70 | 15.81 | **15.27** |
| `daiin` | 305 | 282 | 310 |

Max count and dominant-word variety are the closest of any round, and the trigram channel
does produce section-level, cross-page, mostly-twice reuse as designed. `p_tri` 0.0035 is
about 15 % too strong, not wrong in kind.

## What it broke

| | real | R11 | R12 |
|---|---|---|---|
| per-page top-10 share | 0.2427 | 0.241 | **0.2312** |
| per-page H2 mean | 1.832 | 1.891 | **1.915** |
| per-page H2 sd | 0.117 | 0.112 | **0.140** |
| frequency spread | 2.8732 | 2.8419 | **2.7795** |
| per-page letter TVD | 0.1202 | 0.1211 | 0.1161 |
| pooled H2 | 2.0956 | 2.1147 | **2.1397** |

Per-page top-10 share had been matched in R11 and is now 5 % low; per-page H2 mean went
from +0.059 to +0.085; frequency spread lost twice what it had gained.

## The mechanism behind it, measured

Mean corpus-frequency rank of the words inside repeated trigrams:

| | real | R11 | R12 |
|---|---|---|---|
| mean rank of a repeated-trigram word | **19** | 23 | **161** |
| share of those words in the global top-10 | **54.4 %** | 60.5 % | **42.7 %** |

Real repeated trigrams are made almost entirely of the most frequent words — they are
formulaic phrases, not recycled oddities. R11's incidental repetition already had that
character (rank 23, 60 % top-10). R12 draws uniformly from the stored pool, so it injects
rare-word trigrams: rep3 goes up while top-10 share and per-page H2 go wrong. That is why
a fidelity fix cost AUC.

## Correction on their H2 claim

They report the per-page H2 mean gap as 0.007 "on the verifier's scale" by comparing their
synth value (1.8252, measured without word boundaries) to my real value (1.832). Against
their own pinned real the gap is +0.0815, and on my measurement of the same file it is
+0.085. This is the same convention mix as round 9; the honest figure is 0.08, not 0.007.

Also, the note that H2 is "a fidelity item, not an AUC lever" holds only for the pooled
statistic. The per-page H2 is the classifier's top weight, and the trigram channel moved
it backwards.

## Direction

1. **Draw the trigram pool from the frequent end.** Restrict reuse to trigrams whose words
   are all inside the top ~50 by corpus frequency, or weight the pool by the product of
   the words' frequencies. Real repeated trigrams average word rank 19; the target is that
   number, not just the count.
2. **`p_tri` 0.0035 → about 0.0025** to land rep3 near 117 instead of 133.
3. Then the residual levers are per-page H2 mean (+0.085), within-word glyph variety
   (0.9125 vs 0.9187, AUC 0.589), bigram inventory (0.551) and per-page MPD (0.559).

If the pool fix lands, expect both feature sets back below R11 and the ceiling around AUC
0.65-0.68.

## Integrity

Minting 541 types / 2.75 % of tokens on the shared pages against their 539 / 624 / 2.74 %.
Confirmed. Leak check clean: 0 identical lines, 0.80 % of 3-grams shared, 3 of 22,758
4-grams.
