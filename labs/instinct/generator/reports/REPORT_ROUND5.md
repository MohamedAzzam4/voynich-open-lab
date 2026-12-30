# Round 5 — singleton inventory instead of minted words

Changes from round 4:
* Novel-word minting switched off. The type inventory is now supplied by the
  manuscript's own rare types: a shuffled pool of every real type with count <= 2 is
  drawn once each and spread across pages (boundary-letter conditioned so the sandhi
  structure survives).
* Those rare types are **masked out of the normal channel**, so the tail is not
  double-counted; that is what keeps the head share honest.
* One-edit page-local variants kept at a low rate (0.04) to hold per-page MPD.
* Collocation channel 0.12 with sharpening 3; unigram exponent 0.88.

## Metric table (Currier B prose, corrected parse)

| metric | real | round 4 | round 5 |
|---|---|---|---|
| tokens | 23,120 | 22,462 | 23,546 |
| types | 4,831 | 4,404 | 3,803 |
| hapax share | 0.681 | 0.565 | 0.750 |
| TTR | 0.208 | 0.196 | 0.162 |
| q-initial share | 18.01 % | 19.16 % | **17.43 %** |
| top-10 share | 14.70 % | 17.47 % | **15.65 %** |
| mean word length | 5.090 | 5.086 | 4.901 |
| length sd | 1.780 | 1.815 | 1.715 |
| length entropy | 2.848 | 2.873 | 2.791 |
| bigrams per character | 0.0021 | 0.0020 | 0.0021 |
| decile gradient | 5.33 -> 4.43 | 5.41 -> 4.63 | 5.12 -> 4.51 |
| H1 | 3.8602 | 3.855 | 3.851 |
| H2 | 1.9304 | 1.9488 | 1.8745 |
| IoC | 0.0767 | 0.0770 | 0.0770 |
| **MPD corpus** | **0.7815** | 0.8245 | **0.7804** |
| MPD per page | 0.5411 | 0.5081 | 0.5860 |
| boundary MI | 0.2489 | 0.2470 | 0.2528 |
| -y before qo- | 78.08 % | 78.95 % | 79.71 % |
| -y before bare o- | 38.04 % | 37.88 % | 37.44 % |
| cross-line -y before qo- | 45.28 % | 46.88 % | 42.21 % |
| lag-1 repeat | 0.925 % | 0.916 % | 0.759 % |
| line-fill corr | -0.2043 | -0.1285 | -0.1265 |
| repeated 3-grams | 110 | 118 | 85 |
| repeated 4-grams | 1 | 2 | 1 |
| `daiin` | 305 | 299 | 290 |

## What this bought and what it cost

Bought: **corpus MPD is now exact** (0.7804 vs 0.7815) and top-10 share fell from 17.5
to 15.7 (real 14.7), q-share is 17.4 (real 18.0), `daiin` 290 (real 305). Those were the
verifier's top three levers and they all moved the right way, without any minted word.

Cost: hapax share overshot to 0.75 (real 0.68) and TTR fell to 0.162 (real 0.208),
because masking removes the rare types from the normal channel and the pool then
supplies only singletons - so the middle of the distribution (types used two to five
times) is thin. Per-page MPD also overshot (0.586 vs 0.541).

## Round 6 plan

Let part of the rare pool be used twice: a `mask_frac` parameter that unmasks a
fraction of the pool so those types can also appear in the normal channel. That should
cut hapax share toward 0.68, lift TTR toward 0.208, thicken the middle of the
distribution (which also raises H2 back toward 1.93 and mean word length toward 5.09),
and pull per-page MPD down toward 0.541, all from one knob.
