# Round 4 — bigram inventory, length width, H2

Changes from round 3:
* Novel stems must now be built **only from character bigrams that already exist in the
  corpus** (`bg_min` occurrences), which was the verifier's first lever.
* Novelty rate cut (0.05 of tokens, was 0.07) and the collocation channel retuned.
* Page tilt removed (jitter 0), unigram weight exponent 1.0 so the marginal word
  distribution follows the manuscript's own frequencies.

## Metric table (Currier B prose, corrected parse)

| metric | real | round 3 | round 4 |
|---|---|---|---|
| tokens | 23,120 | 22,647 | 22,462 |
| types | 4,831 | 4,802 | 4,404 |
| hapax share | 0.681 | 0.604 | 0.565 |
| TTR | 0.208 | 0.212 | 0.196 |
| q-initial share | 18.01 % | 18.45 % | 19.16 % |
| top-10 share | 14.70 % | 17.49 % | 17.47 % |
| mean word length | 5.090 | 5.086 | 5.086 |
| length sd | 1.780 | 1.843 | **1.815** |
| length entropy | 2.848 | 2.895 | **2.873** |
| bigrams per character | 0.0021 | 0.0020 | **0.0020** |
| decile gradient | 5.33 -> 4.43 | 5.36 -> 4.48 | 5.41 -> 4.63 |
| H1 | 3.8602 | 3.858 | 3.855 |
| **H2** | **1.9304** | 1.9954 | **1.9488** |
| IoC | 0.0767 | 0.0771 | 0.0770 |
| MPD corpus | 0.7815 | 0.8305 | 0.8245 |
| MPD per page | 0.5411 | 0.5072 | 0.5081 |
| boundary MI | 0.2489 | 0.2462 | 0.2470 |
| -y before qo- | 78.08 % | 80.46 % | 78.95 % |
| -y before bare o- | 38.04 % | 36.96 % | 37.88 % |
| cross-line -y before qo- | 45.28 % | 45.41 % | 46.88 % |
| lag-1 repeat | 0.925 % | 0.813 % | 0.916 % |
| line-fill corr | -0.2043 | -0.1253 | -0.1285 |
| repeated 3-grams | 110 | 124 | 118 |
| repeated 4-grams | 1 | 1 | 2 |
| `daiin` | 305 | 277 | 299 |

## The exchange rate I measured

H2 and the type inventory are supplied by the same channel, and the rate is now
measured: novelty 0.03 of tokens gives H2 1.941 with 4,109 types; 0.05 gives 1.949
with 4,404; 0.06 gives 1.966 with 4,610; 0.09 gives 2.00 with ~4,900. That is roughly
**+0.05 H2 per +300 types**, and it holds even when novel words are restricted to
existing character bigrams, so the cost is not bigram *inventory* - it is bigram
*frequency*: novel types reuse real bigrams in the wrong proportions.

## Round 5 plan

Stop minting words. Supply the type inventory from the manuscript's own rare types: a
**singleton inventory** channel that draws each real hapax (count <= 2) exactly once,
spread across pages. That adds types and hapax share with zero novel bigrams and
therefore no H2 cost. Page-local one-edit variants stay, but only to hold per-page MPD.
Top-10 share still needs a lever: it is now the largest static error (17.5 vs 14.7) and
the collocation channel is the likely cause, since it concentrates mass on the head.
