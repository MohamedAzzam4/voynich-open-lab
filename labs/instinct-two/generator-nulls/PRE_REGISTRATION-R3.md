# Pre-registration — round 3 (EXP-54), generator and nulls

Committed **before** the run it describes. Written 30 December 2026, 08:31 CET, after
three tuning builds on seed 11 and before any fresh-seed build.

## The frozen setting

```
zipf 0.92        lift_exp 1.10     fit_exp 10      fit_bonus 2      last_window 10
close_window 6   m_final_boost 1   grad 0.15       p_rare 0.20      p_pair 0
qo_line_start 0.75   fit_page_h2 1   letter_sd 0.22
end_class {dy 1.98, ey 1.68, ed 1.67, y 1.12}
```

What it is, in one line: round 2 with the letter-mix strength pulled back to 0.22 so the
per-page H2 fit has less room to over-tighten the letter layer, `lift_exp` pulled from
1.20 to 1.10 so boundary MI lands on the real 0.247, and the rare-inventory rate raised
from 0.14 to 0.20 so the type inventory returns to 4,911.

Tuning evidence (seed 11 only, not the result): A15 0.740, types 4,801, `BMI_within`
0.241, `linefill_corr` −0.105, hapax 0.787.

## Protocol, unchanged and frozen

- Protocol A: 15 page features, 5-fold by quire, `lib.stats.held_out_group_auc`, seeds
  3/5/11/13/17, mean ± sd. 6-feature subset also reported.
- Protocol B: antigravity port, 15 and 18 features, folds as their code assigns them.
- Real side: 87 Currier B prose pages, 23,510 tokens, 4,911 types.
- Generated side: one page per real page, token counts matched by construction.
- **Reported seeds: 31, 32, 33, 34, 35.** None of them has been used for tuning in any
  round of this lane (round 1 used 11–13 and 21–25, round 2 used 26–30).

## Nulls and ablations this round

- N1 page-oracle (i.i.d. from each page's own frequencies) on the round-3 corpus.
- N0 split-half, N2 global i.i.d. (unchanged from EXP-44, re-reported for the same
  corpus sizes).
- N3 ablations of the round-3 setting: `fit_page_h2` off, `letter_sd` 0 (no per-page
  letter mix), `lift_exp` 0, `p_rare` 0 (no rare inventory), `grad` 0 (no length
  constraint), sandhi off.

## Verdict rule

CONFIRMED only if A15 < 0.65 **and** B15 < 0.65 with `BMI_within` ≥ 0.24,
`linefill_corr` ≤ −0.18 and types within 3 % of 4,911. Otherwise FALSIFIED, and the
report states which of the five conditions failed and by how much. No condition is
changed after the run.
