# Round 6 — frequency-distribution shape (the last structural gap)

Changes from round 5: one knob plus its tuning.
* `mask_frac` = 0.75: only 75 % of the real rare-type pool is masked out of the normal
  channel. The other 25 % can appear both as a drawn singleton and inside the normal
  channel, which rebuilds the two-to-five-use middle of the distribution that round 5
  lost.
* Rare-pool rate raised to 0.22 of tokens, unigram exponent 0.94, collocation channel
  0.14 with sharpening 3, sandhi multipliers rebalanced for the q-share target.
* Frequency spread (`std` over the token stream of `log2` of the type frequency) added
  as an explicit target: real 2.861.

## Metric table (Currier B prose, corrected parse)

| metric | real | round 5 | round 6 |
|---|---|---|---|
| tokens | 23,120 | 23,546 | 23,223 |
| types | 4,831 | 3,803 | 4,362 |
| hapax share | 0.681 | 0.750 | **0.694** |
| TTR | 0.208 | 0.162 | 0.188 |
| **frequency spread** | **2.861** | 2.697 | **2.842** |
| q-initial share | 18.01 % | 17.43 % | **18.45 %** |
| top-10 share | 14.70 % | 15.65 % | 15.94 % |
| mean word length | 5.090 | 4.901 | 4.987 |
| length sd | 1.780 | 1.715 | **1.764** |
| length entropy | 2.848 | 2.791 | **2.831** |
| bigrams per character | 0.0021 | 0.0021 | 0.0021 |
| decile gradient | 5.33 -> 4.43 | 5.12 -> 4.51 | 5.23 -> 4.49 |
| H1 | 3.8602 | 3.851 | 3.858 |
| **H2** | **1.9304** | 1.8745 | **1.9294** |
| IoC | 0.0767 | 0.0770 | 0.0770 |
| MPD corpus | 0.7815 | 0.7804 | **0.7891** |
| MPD per page | 0.5411 | 0.5860 | **0.5354** |
| boundary MI | 0.2489 | 0.2528 | 0.2573 |
| -y before qo- | 78.08 % | 79.71 % | 80.43 % |
| -y before bare o- | 38.04 % | 37.44 % | 35.36 % |
| cross-line -y before qo- | 45.28 % | 42.21 % | **44.92 %** |
| lag-1 repeat | 0.925 % | 0.759 % | 0.762 % |
| line-fill corr | -0.2043 | -0.1265 | -0.1643 |
| repeated 3-grams | 110 | 85 | 99 |
| repeated 4-grams | 1 | 1 | 1 |
| `daiin` | 305 | 290 | 299 |

## Reading

H2 is now exact (1.9294 vs 1.9304), corpus MPD 0.789 (real 0.7815), per-page MPD 0.535
(real 0.5411), frequency spread 2.842 (real 2.861), hapax share 0.694 (real 0.681),
q-share 18.45 (real 18.01), `daiin` 299 (real 305), repeated 4-grams 1.

The mechanism that closed it: the type inventory comes from the manuscript's own rare
types (no minted words at all), used once each, with a quarter of that pool left
available to the normal channel so those types can also recur. That single partial
unmasking is what moved hapax share, frequency spread, H2 and both MPDs at once.

Still open: types 4,362 vs 4,831 (-10 %), TTR 0.188 vs 0.208, boundary MI +3.4 %,
lag-1 -18 %, line-fill 80 % of magnitude, top-10 share 15.9 vs 14.7.
