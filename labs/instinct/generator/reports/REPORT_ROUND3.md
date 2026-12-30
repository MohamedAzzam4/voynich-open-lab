# Round 3 — stem-level novelty, q-share rebalanced

Changes from round 2:
* Novelty moved to the **stem** level: a new stem is spliced from two real stems at a
  junction whose character bigram occurs in the corpus, then dressed with affixes the
  source stem licenses. Each novel type is required to have exactly one global
  Hamming-1 neighbour, which keeps minimal-pair density near the real value.
* A **page-local variant** channel: a fraction of novel words are one-edit mutations of
  a word already used on the same page, so the new type's neighbour is on that page.
* q-share rebalanced by raising both sandhi multipliers while holding their ratio near
  1.3: the *ratio* sets the reverse conditional (78 % of qo- followers have -y before),
  the *magnitude* sets the marginal q- share. Round 2 failed because only one moved.
* Positional length term kept from round 2.

## Metric table (Currier B prose, corrected parse)

| metric | real | round 1 | round 3 |
|---|---|---|---|
| tokens | 23,120 | 23,463 | 22,647 |
| types | 4,831 | 4,068 | **4,802** |
| hapax share | 0.681 | 0.525 | **0.604** |
| TTR | 0.208 | 0.173 | **0.212** |
| q-initial share | 18.01 % | 14.44 % | **18.45 %** |
| top-10 share | 14.70 % | 16.31 % | 17.49 % |
| mean word length | 5.090 | 4.933 | **5.086** |
| decile gradient | 5.33 -> 4.43 | 5.10 -> 4.58 | **5.36 -> 4.48** |
| H1 | 3.8602 | 3.8647 | 3.858 |
| H2 | 1.9304 | 1.9926 | 1.9954 |
| IoC | 0.0767 | 0.0768 | 0.0771 |
| MPD corpus | 0.7815 | 0.8269 | 0.8305 |
| MPD per page | 0.5411 | 0.5023 | 0.5072 |
| boundary MI | 0.2489 | 0.2446 | **0.2462** |
| -y before qo- | 78.08 % | 79.63 % | 80.46 % |
| -y before bare o- | 38.04 % | 39.74 % | 36.96 % |
| cross-line -y before qo- | 45.28 % | 46.58 % | **45.41 %** |
| lag-1 repeat | 0.925 % | 0.920 % | 0.813 % |
| line-fill corr | -0.2043 | -0.1401 | -0.1253 |
| repeated 3-grams | 110 | 103 | 124 |
| repeated 4-grams | 1 | 4 | 1 |
| `daiin` | 305 | 301 | 277 |

## Where it stands

Fixed against the verifier's list: types (-2 % now), TTR, q-initial share, mean word
length, and the positional length gradient. Boundary MI held (0.2462 vs 0.2489) and the
cross-line collapse is exact.

Still open: H2 +3.4 %, both MPDs ~6 % in opposite directions, top-10 share 17.5 % vs
14.7 % (worse than round 1), lag-1 repeat 0.81 % vs 0.93 %, line filling at 61 % of the
real magnitude.

The pattern across three rounds is consistent: **every novel-type token costs a little
H2, a little MPD accuracy and a little lag-1**. The type inventory and the arrangement
layer are coupled through the rare-type channel, and I have not yet found a novelty
mechanism that is free at the arrangement end.
