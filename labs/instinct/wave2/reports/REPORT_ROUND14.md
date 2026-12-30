# Round 14 — the verifier's named hybrid

Settings: round 11 exactly, with round 13's dominant-word settings (`dom_k` 3,
`dom_boost` 2.5) and the trigram reuse channel switched off (`p_tri` 0). Nothing else
changed: letter mix sd 0.34, `repeat_mult` 1.28, `o_after_y` 1.2, collocation 0.13 with
sharpening 3, rare-pool rate 0.22 with `mask_frac` 0.85, page regime sd 0.27, unigram
exponent 0.88, `lift_exp` 0.88, `fit_exp` 8, `mut_rate` 0.04.

| metric | real (pinned) | R11 (AUC 0.726) | R14 hybrid | R14 band (3,5,11) |
|---|---|---|---|---|
| types | 4810 | 4473 | 4374 | 4420.3333 ± 33.8657 |
| hapax share | 0.6809 | 0.7188 | 0.7074 | - |
| TTR | 0.208 | 0.197 | 0.1959 | - |
| q-initial share % | 18.01 | 17.07 | 17.38 | - |
| top-10 share % | 14.7 | 15.81 | 15.23 | 15.7067 ± 0.4393 |
| frequency spread | 2.8716 | 2.8419 | 2.7788 | - |
| mean word length | 5.09 | 5.064 | 5.095 | - |
| H1 | 3.8602 | 3.8587 | 3.859 | - |
| H2 (my convention) | 1.9304 | 1.9467 | 1.9556 | 1.9538 ± 0.0014 |
| H2 (boundary-inclusive) | 1.9892 | 2.0163 | 2.0255 | 2.0244 ± 0.0036 |
| IoC | 0.0767 | 0.0767 | 0.0769 | - |
| MPD corpus | 0.7815 | 0.7847 | 0.7851 | 0.7884 ± 0.0023 |
| MPD per page | 0.5411 | 0.5193 | 0.5142 | - |
| boundary MI | 0.2489 | 0.2336 | 0.2347 | 0.2336 ± 0.0010 |
| -y before qo- % | 78.08 | 79.23 | 77.21 | - |
| -y before bare o- % | 38.04 | 36.84 | 35.3 | - |
| cross-line -y before qo- % | 45.28 | 45.34 | 45.6 | - |
| lag-1 repeat % | 0.925 | 0.875 | 0.892 | 0.9293 ± 0.0329 |
| line-fill corr | -0.2043 | -0.127 | -0.1177 | -0.1172 ± 0.0072 |
| repeated 3-grams | 110 | 82 | 68 | 89.6667 ± 15.4560 |
| repeated 4-grams | 1 | 2 | 1 | - |
| daiin | 305 | 282 | 263 | 288.0000 ± 26.6958 |
| within-word glyph variety | 0.9174 | 0.9152 | 0.9104 | 0.9125 ± 0.0018 |
| per-page letter TVD | 0.1202 | 0.1211 | 0.1168 | - |
| pooled-vs-page H1 gap | 0.0676 | 0.0731 | 0.0584 | - |
| per-page H2 mean (my convention) | 1.7437 | 1.7906 | 1.8089 | 1.8024 ± 0.0052 |
| per-page H2 sd | 0.1257 | 0.1197 | 0.123 | - |
| per-page max word count | 11.2561 | 11.7229 | 10.9398 | 11.8956 ± 0.7456 |
| per-page top-3 share | 0.1064 | 0.1101 | 0.1052 | - |
| dominant-word concentration | 0.134 | 0.205 | 0.133 | 0.1450 ± 0.0098 |

## Reading

The hybrid does what it was meant to do on the concentration side: dominant-word
concentration is 0.133 against a real 0.134 (R11 was 0.205), and per-page H2 mean is
1.809 against the verifier's real 1.832, i.e. 0.023 away (R11 was 0.041 away). Per-page
max count is 10.94 (band 11.90), per-page H2 sd 0.123 (real 0.126), per-page top-3 0.105
(real 0.106).

The two numbers that moved the wrong way relative to R11: within-word glyph variety
0.9104 (R11 0.9152, real 0.9174) - and glyph variety is one of the two named AUC levers -
and repeated 3-grams 68 (R11 82, real 110), which is expected since the trigram channel
is off and the dominant-word channel is now weaker than R11's.

I did not add a glyph-variety weight to fix the first one, because the instruction was
this exact hybrid. A mild weight exists in the code (`gvar`): at 0.8 it lifts glyph
variety to 0.9215 but costs lag-1 and top-10 share, so it needs its own calibration
rather than being slipped into this round.

Pooled metrics held: H2 1.9556 (band 1.954 ± 0.001), boundary-inclusive H2 2.0255,
MPD corpus 0.7851, boundary MI 0.2347, letter TVD 0.1168, H1 gap 0.0584, lag-1 0.892,
line-fill -0.118, types 4,374, daiin 263.

## Integrity

Minted types: 519 / 2.67 % of tokens, page-local one-edit variants only.
