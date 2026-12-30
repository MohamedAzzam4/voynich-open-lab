# Round 10 — independent check (recomputed from ZL3b; their code not run)

Corpus: /downloads/SYNTH10_B_ZL3b-n-1a4b7051.txt. 81 page pairs, 22,715 synth tokens vs
23,182 real. Real reference: ZL3b-n.txt (sha256 bf5b6d4a...), corrected parse, Currier B
prose.

## Classifier — the question asked

| | R7 | R8 | R9 | **R10** |
|---|---|---|---|---|
| 15-feature AUC | 0.809 ± 0.013 | 0.847 ± 0.014 | 0.823 ± 0.015 | **0.767 ± 0.024** |
| 6-feature AUC | 0.771 ± 0.021 | 0.788 ± 0.034 | 0.728 ± 0.034 | **0.709 ± 0.025** |

Best of any round on both feature sets. The 15-feature set has come down 0.100 from R6.

## The mechanism worked exactly as predicted

Per-page H1 was the strongest single separator in R9 (AUC 0.730). After the per-page
letter mix it is **0.529** — gone. Its value moved from 3.838 to 3.7926 against a real
3.7927: exact to four decimals.

| | real | R6 | R7 | R8 | R9 | R10 |
|---|---|---|---|---|---|---|
| per-page letter TVD | 0.1202 | 0.0635 | 0.0680 | 0.0697 | 0.0699 | **0.1191** |
| pooled-vs-page H1 gap | 0.0676 | 0.0180 | 0.0187 | 0.0202 | 0.0216 | **0.0661** |
| per-page H1 single-feature AUC | — | 0.736 | 0.716 | 0.698 | 0.730 | **0.529** |

Both targeted statistics confirmed on my own measurement, independently of their numbers.

## What it cost

| | real | R9 | R10 |
|---|---|---|---|
| per-page max word count | 11.26 | 10.8 | **12.1** (over again) |
| per-page top-3 share | 0.1065 | 0.1050 | 0.1099 |
| per-page top-10 share | 0.2427 | 0.2399 | 0.2463 |
| lag-1 repeat % (full-corpus measure) | 0.923 | 0.933 | **0.860** |
| `-y` before bare `o-` % | 38.04 | 35.48 | **33.35** |
| `daiin` | 306 | 294 | **334** |
| corpus top-10 share % | 14.70 | 16.54 | 16.24 |
| repeated 3-grams | 110 | 113 | 94 |

The letter mix compounds with the dominant-word boost: concentration overshot again
(12.1 vs 11.3) and `daiin` is 9 % over. lag-1 regressed from the best-ever 0.933 to 0.860,
which is now 7 % below real. The `-y` before bare `o-` figure has been drifting down for
three rounds (38.0 → 35.5 → 33.4).

## What is left

| feature | real (page) | R10 (page) | single AUC |
|---|---|---|---|
| per-page H2 | 1.832 | 1.895 (+0.063, 55/81 pages high) | 0.642 |
| within-word glyph variety | 0.9187 | 0.9117 | 0.608 |
| bigram inventory per char | 0.115 | 0.121 | 0.561 |
| per-page MPD | 0.542 | 0.521 | 0.558 |
| `y` per word | 0.511 | 0.495 | 0.552 |

Glyph variety is the new second-strongest: synthetic words repeat a letter inside
themselves slightly more often than real ones. That is the same direction as the `daiin`
overshoot and the top-10 over-concentration — the over-used frequent words are the
repetitive ones.

## Integrity

Minting: 547 types / 635 tokens = 2.81 % on the shared pages against their 546 / 635 /
2.8 %. Confirmed, statement accurate. Leak check clean: 0 identical lines, 0.91 % of
3-grams shared, 8 of 22,709 4-grams.

## Recommendation

Two small, independent fixes rather than a new mechanism: trim the dominant-word boost
about 15 % so max count lands at 11.3 and `daiin` at ~305 (this also pulls top-10 share
and glyph variety back together), and restore lag-1 to the 0.93 that R9 had. If those
land, the residual features (bigram inventory 0.561, MPD 0.558, `y` per word 0.552) put
the ceiling near AUC 0.71-0.73 on the 15-feature set.
