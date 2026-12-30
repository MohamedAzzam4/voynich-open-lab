# Round 7 — independent check (recomputed from ZL3b; their code not run)

Corpus: /downloads/SYNTH7_B_ZL3b-n-4da899c0.txt. Real reference: ZL3b-n.txt
(sha256 bf5b6d4a...), Currier B prose, corrected parse. 81 page pairs, 22,742 synth
tokens vs 23,182 real.

## Classifier — the question asked

| | R4 | R5 | R6 | **R7** |
|---|---|---|---|---|
| 15-feature AUC | 0.851 ± 0.014 | 0.851 ± 0.014 | 0.867 ± 0.017 | **0.809 ± 0.013** |
| 6-feature AUC | 0.817 ± 0.008 | 0.863 ± 0.008 | 0.856 ± 0.021 | **0.771 ± 0.021** |

Largest single-round drop so far: -0.058 (15-feature) and -0.085 (6-feature).
Same protocol every round (15 word-level page features, real B vs synthetic page-by-page,
5 quire-held-out folds, logistic regression, 10 splits).

## Claim-by-claim

| claim | theirs | mine | verdict |
|---|---|---|---|
| per-page H2 sd 0.1226 vs 0.1257 | +0.003 below | 0.117 vs 0.117 (my real sd) | CONFIRMED — spread now matched |
| pooled H2 intact 1.9303 vs 1.9304 | 0.0001 | 2.1127 vs 2.0956 merged+space (+0.017); R6 was +0.0098 | PARTLY — still ≤0.02 bits but the smallest gap was R6's |
| corpus MPD 0.7820 vs 0.7815 | -0.0005 | 0.7820 vs 0.7827 raw-EVA | CONFIRMED (best of any round) |
| boundary MI 0.2506 vs 0.2489 | +0.0017 | 0.2506 vs 0.2485 | CONFIRMED (best of any round) |
| minting 2.79% of tokens (545 types) | 545 / 634 tok | 546 types, 527 tokens = 2.32% on the 81 shared pages | CONFIRMED — integrity statement now accurate |
| mask_frac corrected to 0.85 | — | json and report both 0.85 | CONFIRMED |

## Not claimed, and it matters

1. **The per-page H2 spread was matched but its mean was not moved at all.** Real pages
   average 1.832; R7 averages 1.927, exactly where R6 was (1.926). 60 of 82 pages sit
   above their real counterpart, mean signed difference +0.095, sd 0.153. Regime
   resampling widened the distribution in both directions around an unchanged centre.
   This is now the single strongest separator in the classifier (weight -3.31, single
   feature AUC 0.728), together with per-page H1 (3.836 vs 3.793, AUC 0.716).

2. **Per-page concentration improved only marginally and is still the same story.**
   | per page | real | R6 | R7 |
   |---|---|---|---|
   | max count of one word | 11.18 (median 10) | 9.42 | 9.81 (median 8) |
   | pages with a word ≥12 | 45 % | — | 34 % |
   | pages with a word ≥15 | 33 % | — | 17 % |
   | top-3 share | 0.1065 | 0.0907 | 0.0949 |
   | top-10 share | 0.239 | 0.223 | 0.223 |
   | TTR | 0.688 | 0.703 | 0.707 |

3. **The wrong word dominates.** In real B the most frequent word on a page varies:
   `aiin` tops 11 pages, `shedy` 10, `ol` 8, `chedy` 7, `or` 6. In R7 `chedy` tops
   26 of 82 pages. The regime resampling varies *how* concentrated a page is but not
   *which* word carries the concentration.

4. **Line-fill correlation regressed.** Real -0.2183, R6 -0.1643, R7 -0.1396: now only
   64 % of the real magnitude, moving the wrong way. Their table lists the number
   without flagging it.

5. **Report and json disagree again** on cross-line `-y` before `qo-`: report table
   45.00 %, METRICS_R7 json 47.46 %, my measurement 48.08 % (real 45.28). Same class of
   slip as R6's mask_frac.

6. `rep4`: they report 0, I count 1. Trivial, noted for completeness.

## Leak check

0 identical lines. 1.03 % of R7's 3-grams occur in real B (R6 0.86 %), 4 of 22,738
4-grams. Still negligible.

## Where the remaining signal is

Every separator still standing is per-page evenness: H2 (0.728), H1 (0.716), top-10
share (0.604), then bigram inventory (0.579), page frequency spread (0.578) and mean
word length (0.576). Nothing pooled remains above noise. Moving per-page concentration
up to the real level, and letting the dominant word vary by page, should move H2, H1 and
top-10 together. If that lands, the ceiling implied by the residual features is around
AUC 0.72-0.75.
