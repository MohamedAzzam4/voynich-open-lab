# Round 11 — independent check (recomputed from ZL3b; their code not run)

Corpus: /downloads/SYNTH11_B_ZL3b-n-1788ef5e.txt. 82 page pairs, 22,707 synth tokens vs
23,182 real. Real reference: ZL3b-n.txt (sha256 bf5b6d4a...), corrected parse, Currier B
prose.

## Classifier — the question asked

| | R8 | R9 | R10 | **R11** |
|---|---|---|---|---|
| 15-feature AUC | 0.847 ± 0.014 | 0.823 ± 0.015 | 0.767 ± 0.024 | **0.726 ± 0.032** |
| 6-feature AUC | 0.788 ± 0.034 | 0.728 ± 0.034 | **0.709 ± 0.025** | 0.719 ± 0.038 |

Best 15-feature result of any round, down 0.141 from R6. The 6-feature set ticked up
slightly (0.709 → 0.719), so the gain is not uniform across feature sets.

## What landed

| | real | R10 | R11 |
|---|---|---|---|
| per-page max word count | 11.26 | 12.1 | **11.7** |
| `daiin` | 305 | 334 | **282** |
| lag-1 repeat % | 0.925 | 0.860 | **0.895** |
| `-y` before bare `o-` % | 38.04 | 33.35 | **36.84** |
| per-page letter TVD | 0.1202 | 0.1191 | 0.1211 |
| per-page H2 mean | 1.832 | 1.895 | **1.891** |
| per-page H2 sd | 0.117 | 0.123 | 0.112 |

Both fixes landed. Concentration and `daiin` are within a few percent, lag-1 recovered
most of what it lost.

## What it cost, with my own count

| | real | R11 | verdict |
|---|---|---|---|
| repeated trigrams (same method both sides) | 117 | 102 | -13 %, not -25 % |
| repeated bigrams | 1,685 | 1,607 | -4.6 % |
| boundary MI | 0.2485 | 0.2336 | -6 %, confirmed regression |
| pooled H2 | 2.0956 | 2.1147 | +0.019 (R10 was +0.014) |

Their repeated-trigram figure (82 vs 110) is more pessimistic than mine; measured the same
way on both sides it is 102 vs 117. The cost is real but smaller than stated.

## On their p_pair / pair_alpha question

Neither. Repeated bigrams are already within 5 % (1,607 vs 1,685) while repeated trigrams
are 13 % short. A pair-level channel cannot manufacture trigram repetition, so more
`p_pair` buys repeated bigrams you already have and, with `pair_alpha` at 3.0, piles them
on a few bigrams. What is missing is one word of reach: a trigram (or 4-gram) reuse
channel drawing on earlier text from the same section.

The shape it needs, measured: of the real corpus's 117 repeated trigrams, 104 recur across
different pages and only 13 inside a single page, and only 13 occur three times or more.
So the channel should reuse a 3-gram from anywhere in the section, mostly exactly twice.

## One regression they did not flag

Dominant-word variety got worse: the most common top word now tops 20.5 % of pages against
a real 13.3 %, where R10 had it at 12.0 %. Going `dom_k` 3 → 2 cut the pool of candidate
dominant words per page. Put `dom_k` back to 3 and lower `dom_boost` to about 2.5 to keep
max count near 11.3 without losing variety.

Also, per-page mean word length flipped to the other side: 5.088 vs real 5.020, where R9
and R10 were both under (4.963, 5.046). It is now the third classifier weight.

## What is left in the classifier

| feature | real (page) | R11 (page) | single AUC |
|---|---|---|---|
| per-page H2 | 1.832 | 1.891 | 0.645 |
| within-word glyph variety | 0.9187 | 0.9125 | 0.595 |
| length entropy | 2.774 | 2.747 | 0.559 |
| bigram inventory | 0.118 | 0.121 | 0.552 |
| per-page MPD | 0.542 | 0.521 | 0.546 |
| per-page mean word length | 5.020 | 5.088 | 0.541 |
| adjacent-word repetition | — | — | 0.538 |

Boundary MI and repeated trigrams are **not** in the 15-feature set. Restoring them is
worth doing for corpus fidelity, but it will not move the AUC.

## Integrity

Minting 551 types / 2.77 % of tokens on the shared pages against their 549 / 624 / 2.75 %.
Confirmed. One identical line appeared for the first time: synth f79r `+P` equals real
f84v `+P`, both the single word `dshedy`. That is a coincidence, not copying; 0.88 % of
3-grams are shared.

## Direction

1. Trigram reuse channel, section-scoped, mostly twice-repeated (fixes rep3 and boundary MI).
2. `dom_k` back to 3, `dom_boost` ~2.5 (restores dominant-word variety, keeps concentration).
3. Then per-page H2 mean and glyph variety, which are the two features still carrying real
   classifier signal. If they close, the residual features sit at 0.52-0.55 and the ceiling
   is about AUC 0.65-0.68.
