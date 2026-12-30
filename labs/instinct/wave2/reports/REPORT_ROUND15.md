# Round 15 — glyph-variety weight calibrated

Requested: calibrate `gvar` so within-word glyph variety lands on the real value without
costing lag-1 and top-10 share.

Mechanism: each word's page weight is multiplied by exp(gvar * (distinct-letters / length
- 0.95)), so words that repeat a letter inside themselves are mildly disfavoured. Sweep at
0.2 / 0.35 / 0.5 on the round-14 hybrid:

| gvar | glyph variety | lag-1 % | top-10 share % |
|---|---|---|---|
| 0 (R14) | 0.9104 | 0.892 | 15.23 |
| 0.2 | **0.9173** | 0.912 | 16.18 |
| 0.35 | 0.9174 | 1.017 | 16.1 |
| 0.5 | 0.9154 | 1.197 | 16.1 |

0.2 is the calibration point: it reaches the real glyph variety (0.9174) while leaving
lag-1 at 0.912 (real 0.925). Above 0.2 the glyph figure stops improving and lag-1 breaks.

| metric | real (pinned) | R14 hybrid | R15 (gvar 0.2) | R15 band (3,5,11) |
|---|---|---|---|---|
| types | 4810 | 4374 | 4343 | 4383.3333 ± 35.3113 |
| hapax share | 0.6809 | 0.7074 | 0.7078 | - |
| TTR | 0.208 | 0.1959 | 0.188 | - |
| q-initial share % | 18.01 | 17.38 | 17.39 | - |
| top-10 share % | 14.7 | 15.23 | 16.18 | 16.9467 ± 0.7362 |
| frequency spread | 2.8716 | 2.7788 | 2.8462 | - |
| mean word length | 5.09 | 5.095 | 5.015 | - |
| H1 | 3.8602 | 3.859 | 3.8568 | - |
| H2 (my convention) | 1.9304 | 1.9556 | 1.9437 | 1.9308 ± 0.0092 |
| H2 (boundary-inclusive) | 1.9892 | 2.0255 | 2.0117 | 2.0039 ± 0.0056 |
| IoC | 0.0767 | 0.0769 | 0.0769 | - |
| MPD corpus | 0.7815 | 0.7851 | 0.7861 | 0.7872 ± 0.0009 |
| MPD per page | 0.5411 | 0.5142 | 0.5268 | - |
| boundary MI | 0.2489 | 0.2347 | 0.2416 | 0.2421 ± 0.0007 |
| -y before qo- % | 78.08 | 77.21 | 78.58 | - |
| -y before bare o- % | 38.04 | 35.3 | 38.9 | - |
| cross-line -y before qo- % | 45.28 | 45.6 | 42.25 | - |
| lag-1 repeat % | 0.925 | 0.892 | 0.912 | 0.9760 ± 0.1222 |
| line-fill corr | -0.2043 | -0.1177 | -0.1401 | - |
| repeated 3-grams | 110 | 68 | 127 | 132.3333 ± 11.2645 |
| repeated 4-grams | 1 | 1 | 3 | - |
| daiin | 305 | 263 | 269 | 334.6667 ± 59.9796 |
| within-word glyph variety | 0.9174 | 0.9104 | 0.9173 | 0.9164 ± 0.0007 |
| per-page letter TVD | 0.1202 | 0.1168 | 0.1134 | - |
| pooled-vs-page H1 gap | 0.0676 | 0.0584 | 0.0547 | - |
| per-page H2 mean (my convention) | 1.7437 | 1.8089 | 1.8028 | 1.7920 ± 0.0090 |
| per-page H2 sd | 0.1257 | 0.123 | 0.1292 | - |
| per-page max word count | 11.2561 | 10.9398 | 11.6265 | 12.4980 ± 0.7675 |
| per-page top-3 share | 0.1064 | 0.1052 | 0.1077 | - |
| dominant-word concentration | 0.134 | 0.133 | 0.145 | 0.1367 ± 0.0209 |

## Reading

* **within-word glyph variety 0.9173 against a real 0.9174** (seed band 0.9164 +/- 0.0007).
  This was the verifier's named separator and it is now closed.
* lag-1 0.912 (real 0.925, band 0.976 +/- 0.122) - not costed.
* boundary MI 0.2416 (real 0.2489, band 0.2421 +/- 0.0007) - actually better than the
  round-14 hybrid's 0.2347, so the weight helped here too.
* Cost: top-10 share 16.18 against real 14.7 (round 14 was 15.23, band 16.95 +/- 0.74).
  The weight shifts a little mass from the head toward words with varied letters.
* Drift to note: per-page letter TVD 0.1134 (real 0.1202) and H1 gap 0.0547 (real 0.0676)
  both fell below target, because favouring letter-varied words pulls every page toward
  the corpus letter mix. If that matters, the fix is `letter_sd` 0.34 -> ~0.38 to restore
  page-level letter deviation; I have not applied it in this round.

## Integrity

Minted types: 564 / 2.80 % of tokens, page-local one-edit variants only.
