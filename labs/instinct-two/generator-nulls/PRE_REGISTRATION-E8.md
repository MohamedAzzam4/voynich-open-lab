# Pre-registration — E8, register control on the generator's own channels (EXP-64)

Committed before the run. Written 30 December 2026, 08:59 CET.

## Why

E6 and E7 use the generator as a "section-free control". That is only valid if the
generator's per-page channels carry no section information. This run tests that directly
instead of asserting it.

## The channels (frozen)

Every per-page quantity the generator draws or fits, recorded at build time:

1. the concentration-regime exponent multiplier `r_p` (log-normal, sd 0.27);
2. the letter-mix strength `letter_sd` actually used for the page (after the H2 fit);
3. the target per-page H2 drawn from the real per-page distribution;
4. the dominant-word set (`dom_k` = 2 words drawn by sqrt(frequency)) — summarised as the
   mean frequency rank and mean length of those two words;
5. the page's token count (matched to the real page by construction).

## Test (frozen)

Classifier: the E5/E6 pipeline (one-vs-rest logistic, L2 1.0, 600 steps, standardized on
train), 5-fold grouped by quire, on the five channel features, predicting section on the
82 real-labelled pages. Permutation null 200 draws, seed 11. Bootstrap CI over pages.

## Decision rule (frozen)

- **CONTROL VALID** if channel accuracy is inside the permutation null's 95 % band, i.e.
  the generator's own draws do not predict section.
- **CONTROL INVALID** if channel accuracy exceeds the null's 95th percentile: then the
  generator leaks section information through its per-page channels and E6/E7's control
  must be discounted, which the report states plainly.
- Either way the accuracy and the null band are reported.
