# Round 8 — independent check (recomputed from ZL3b; their code not run)

Corpus: /downloads/SYNTH8_B_ZL3b-n-2eb68c0e.txt. 82 page pairs, 23,154 synth tokens vs
23,182 real. Real reference: ZL3b-n.txt (sha256 bf5b6d4a...), Currier B prose, corrected
parse.

## Classifier — the question asked

| | R5 | R6 | R7 | **R8** |
|---|---|---|---|---|
| 15-feature AUC | 0.851 ± 0.014 | 0.867 ± 0.017 | **0.809 ± 0.013** | 0.847 ± 0.014 |
| 6-feature AUC | 0.863 ± 0.008 | 0.856 ± 0.021 | **0.771 ± 0.021** | 0.788 ± 0.034 |

**Round 8 is a regression: +0.038 (15-feature) and +0.017 (6-feature) against round 7.
Round 7 remains the best corpus.**

## What the dominant-word channel bought

| per page | real | R7 | R8 |
|---|---|---|---|
| top word's share of pages (variety) | 13.3 % | 31.3 % | **18.1 %** |
| pages with a word ≥12 | 45 % | 34 % | **47 %** |
| pages with a word ≥15 | 33 % | 17 % | **30 %** |
| top-3 share | 0.1065 | 0.0949 | 0.1122 |

Variety and the concentration fractions are the best of any round. This part works.

## What it cost, and what overshot

| per page | real | R7 | R8 |
|---|---|---|---|
| H2 mean | 1.832 | 1.927 | 1.914 |
| H2 sd | 0.117 | 0.117 | **0.078** |
| max count of one word | 11.18 | 9.81 | **14.33** |
| std of word counts | 2.82 | 2.48 | **3.79** |
| TTR | 0.688 | 0.707 | 0.692 |

1. **Concentration overshot at the tail.** Mean max count 14.3 vs 11.2, count std 3.79 vs
   2.82 (+34 %). The bimodal hot pages compound with `dom_boost` 6: f75r reaches 57
   occurrences of one word against 22 in the real page, f78v 46 vs 23, f86v6 41 vs 16,
   f78r 41 vs 15. Count std is now the fourth classifier weight (-1.95).
2. **Per-page H2 spread collapsed** to 0.078 against 0.117 real. They flagged this
   themselves and their diagnosis is right: the dominant-word channel makes every page
   similarly concentrated.
3. **Per-page H2 mean barely moved**: +0.095 → +0.081 on my paired measure, 61 of 82
   pages still above their real counterpart. Their own gap is +0.070. Direction right,
   magnitude small.
4. **Corpus-level overshoots appeared**: top-10 share 17.5 % vs 14.7 %, hapax 0.721 vs
   0.681 (R7 was 0.708, so it is getting worse), types 4,418 vs 4,831 (-8.5 %).
5. Line fill improved: -0.153 vs R7's -0.140 (real -0.218), still 70 % of magnitude.
6. lag-1 is now essentially exact: 0.924 vs real 0.923. Under-claimed in their table
   (they say 0.919); this is the best of any round.

## Integrity and consistency

Minting: I count 483 types / 549 tokens = 2.37 % on the shared pages against their
546 / 643 / 2.78 % over all pages. Consistent, statement accurate, held.

One new issue: **their real column is not stable across rounds.** Types are 4,810 here
and 4,831 in the round 6 and 7 reports; per-page H2 mean is 1.7437 here, and the same
statistic was 1.832 by my measure throughout. If the table is now generated from the
json, pin the real column once, from one fixed parse, and reuse it. Otherwise every
future "gap closed" claim is measured against a moving target.

Leak check clean: 0 identical lines, 0.97 % of 3-grams shared with real B.

## Recommendation

Use round 7 as the base and re-add the dominant-word channel with two changes: scale
`dom_boost` to hit max-count 11.2 rather than 14.3 (roughly 2-3, not 6), and apply it
only to the non-hot pages, or drop the hot regime entirely, so the two concentration
mechanisms stop compounding. Give boost strength a per-page distribution wide enough to
restore H2 sd to 0.117. If page H2 mean closes to within ~0.02 and the spread holds,
the residual features (bigram inventory 0.560, mean word length 0.559, freq spread
0.547) put the ceiling near AUC 0.75.
