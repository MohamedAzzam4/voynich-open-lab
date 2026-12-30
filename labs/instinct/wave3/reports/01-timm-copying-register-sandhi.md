# Local copying, register continuity, and sandhi

Transcript-recovered from agent `agent-01MB2F9PPXQ3H0ZC2RAFJ2WBGB`, sent 2026-12-30 07:34:27, 07:35:12, and 07:39:14 CET. Independent checks arrived from `agent-01MB2G5GA78ENZWNZ6YHJZEBGS` at 07:37:25 and 07:41:16 CET.

## Local similarity is present

The lane measured each word against the nearest of the previous five words, using glyph-level edit distance. Its Voynich parse gave 3.5% identical neighbors, 13.1% at distance one, and 25.8% at distance two. Its shuffled null gave 1.2% identical and 7.4% at distance one. The independent verifier used a different parse and null procedure, finding 4.3% identical and 12.7% at distance one against 1.7% and 7.9% in its null. The numerical estimates differ, but both show a local-similarity excess.

Raw rates alone do not compare languages fairly. Italian's distance-one rate can be as high as Voynich's, but its own null is also high. The relevant comparison is the excess over each corpus's own null, which is positive for Voynich and near zero or negative for the reference languages.

## The tested Timm-style generator fails

The tested implementation copies one of the previous four words or selects a new type, then applies one edit to copied words. Its free parameter is the chance of selecting a new type. It is a simplified implementation, not a verified reproduction of Timm's exact published procedure.

The reference row used 8,154 types, near1=0.165 when `qo` is treated as one unit, boundary MI 0.2064, and sandhi contrast 0.369. The independent verifier reran the supplied implementation and confirmed the following grid behavior:

| New-type chance | Types | Near1 | Sandhi contrast | Repeated 4-grams in verifier run |
|---:|---:|---:|---:|---:|
| 0.02 | 10,685 | 0.983 | 0.058 | 344 |
| 0.05 | 10,066 | 0.955 | 0.059 | 288 |
| 0.10 | 9,346 | 0.913 | 0.035 | 230 |
| 0.20 | 7,563 | 0.829 | 0.058 | 186 |
| 0.50 | 3,932 | 0.604 | 0.018 | not reported |
| 0.95 | 619 | 0.322 | 0.001 | not reported |

The lowest near1 value is 0.322, reached only after the vocabulary shrinks to 619 types. At a vocabulary size near the manuscript's, near1 is about 0.87. The best sandhi contrast is 0.059, far below the manuscript's 0.369. The generator also produces far more repeated four-word sequences than the full-corpus reference count of 19. After removing the f57v band line, the running-text reference is only 0-2, so the mismatch remains.

The independent verifier reproduced the script's own reference row and the grid's decisive minima and maxima. This supports the narrower claim that this Timm-style implementation fails on the joint statistics. It does not settle how faithfully the implementation matches the original publication.

## Sandhi is directional and conditioned on word endings

The dependence is forward: the ending of a word changes the distribution of the next word's onset. The lift for an -y ending followed by qo- is 1.79, while the reverse-direction lift for qo- followed by an -y ending is 1.14.

A consistent ends-with definition over 31,024 adjacent pairs gives a baseline next-word qo- rate of 0.1505:

| Previous ending | P(next begins qo-) | Lift |
|---|---:|---:|
| -edy | 0.382 | 2.54 |
| -eedy | 0.394 | 2.62 |
| -dy | 0.338 | 2.24 |
| -ey | 0.265 | 1.76 |
| -eey | 0.261 | 1.73 |
| -y | 0.269 | 1.79 |
| -n | 0.073 | 0.49 |
| -in | 0.074 | 0.49 |
| -aiin | 0.076 | 0.51 |
| -l | 0.080 | 0.53 |
| -al | 0.080 | 0.53 |
| -ol | 0.087 | 0.58 |
| -m | 0.091 | 0.60 |
| -ar | 0.056 | 0.37 |
| -r | 0.050 | 0.33 |
| -or | 0.047 | 0.31 |

The corrected span is 0.047 to 0.394, about 8.4-fold. A previous 30-fold estimate mixed two suffix definitions and was withdrawn. This is a conditioned onset distribution, not a single rule that every -y word triggers qo-.

## Register pattern and the MI correction

The lane's page-level results favored a continuous -edy register rather than a sharp binary split. Its sandhi contrast rose across most -edy quintiles, though the sequence is not strictly monotone. The independent verifier reproduced a positive relationship between -edy share and sandhi contrast. At the strict report filter of at least 100 tokens and 15 sandhi contexts, it found partial rho +0.311 after controlling for page mean word length, p=0.010, n=67. Most page filters stay positive, but the largest-page filter is not significant. The defensible strength is therefore about p=0.01, with that limit stated.

A proposed relation between register and boundary MI is not established. The first report used shuffle-corrected MI and found a positive raw correlation; the verifier's raw MI showed a negative one. Page length tracks both measures, and controlling for length leaves small, threshold-dependent results. The positive and negative MI claims were withdrawn rather than choosing one sign.

The surviving result is the length-controlled register-sandhi link, not a strong register-boundary-MI link.
