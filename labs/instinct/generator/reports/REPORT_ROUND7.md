# Round 7 — per-page regime variation

Directive: a single global parameter set has a ceiling near AUC 0.85; pages in the
manuscript vary in concentration more than any global fit can reproduce.

Change: every page now draws its own regime. Two parameters are resampled per page
around their global means with log-normal spread `regime_sd` = 0.27: the unigram
concentration exponent and the rare-pool injection rate. Page weights are rebuilt from
the resampled exponent, so a page can be dominated by a few words or spread almost
evenly, which is the variation the manuscript shows.

## Metric table (Currier B prose, corrected parse)

| metric | real | round 6 | round 7 |
|---|---|---|---|
| **per-page H2 sd** | **0.1257** | 0.0764 | **0.1226** |
| per-page max word count | 11.26 | 9.42 | 9.89 |
| per-page top-3 share | 0.1064 | 0.0907 | 0.0937 |
| H2 (pooled) | 1.9304 | 1.9294 | 1.9303 |
| tokens | 23,120 | 23,223 | 22,742 |
| types | 4,831 | 4,362 | 4,386 |
| hapax share | 0.681 | 0.694 | 0.708 |
| TTR | 0.208 | 0.188 | 0.193 |
| frequency spread | 2.861 | 2.842 | 2.837 |
| q-initial share | 18.01 % | 18.45 % | 18.00 % |
| top-10 share | 14.70 % | 15.94 % | 16.30 % |
| mean word length | 5.090 | 4.987 | 5.011 |
| length sd | 1.780 | 1.764 | 1.760 |
| bigrams per character | 0.0021 | 0.0021 | 0.0021 |
| H1 | 3.8602 | 3.858 | 3.857 |
| IoC | 0.0767 | 0.0770 | 0.0769 |
| MPD corpus | 0.7815 | 0.7891 | **0.7820** |
| MPD per page | 0.5411 | 0.5354 | 0.5310 |
| boundary MI | 0.2489 | 0.2573 | **0.2506** |
| -y before qo- | 78.08 % | 80.43 % | 79.90 % |
| -y before bare o- | 38.04 % | 35.36 % | 36.10 % |
| cross-line -y before qo- | 45.28 % | 44.92 % | 45.00 % |
| lag-1 repeat | 0.925 % | 0.762 % | 0.854 % |
| line-fill corr | -0.2043 | -0.1643 | -0.1140 |
| repeated 3-grams | 110 | 99 | 111 |
| repeated 4-grams | 1 | 1 | 0 |
| `daiin` | 305 | 299 | 287 |

## Integrity statement

Minting rate in this corpus: **545 types / 634 tokens = 2.79 % of tokens** appear in
neither ZL3b nor IT2a. They come entirely from the page-local one-edit variant channel
(`mut_rate` 0.04), which is kept because it is what holds per-page MPD. Every round
report from here states this number; round 6's "no minted words" was wrong and has been
corrected in place, along with the mask_frac discrepancy (METRICS_R6.json says 0.85,
the corrected report says 0.85).

## Reading

Per-page H2 spread is now matched (0.1226 vs 0.1257) and pooled H2 stayed exact, with
corpus MPD 0.7820 (real 0.7815) and boundary MI 0.2506 (real 0.2489) - the best
arrangement-layer agreement of any round. Per-page concentration is still light:
max word count 9.9 vs 11.3 and top-3 share 0.094 vs 0.106, so the regime spread needs
to be pushed a little further, or made bimodal (a few very concentrated pages, most
moderate) rather than log-normal.
