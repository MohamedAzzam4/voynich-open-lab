# Pre-registration — round 4 (EXP-51), generator and nulls

Committed **before** any round-4 build. Written 30 December 2026, 08:35 CET.

## Two mechanism changes, both named by the ablation record

1. **Boundary-table sampler replaces the sandhi multipliers.** Round 3's ablation measured
   the multipliers costing 0.058 of Protocol A AUC: the multiplicative boost on `qo-`
   words overshoots the real conditional. The replacement samples the next word's first
   two letters from the real position-conditioned boundary table (26×26, estimated from
   the manuscript's within-line pairs, smoothed), then draws a word with those first two
   letters from the page weights. The `-y`/`-dy`/`-ey`/`-ed` structure is therefore a
   property of the table, not a hand-set multiplier, and `end_class`, `qo_after_y`,
   `qo_elsewhere`, `qo_line_start` and `o_after_y` are all removed from the model.
2. **Line fill as a separate closing-word draw.** When the remaining budget drops below
   the closing window, the line is closed with a word drawn from a pool matched on the
   remaining width (candidates within ±2 characters of the gap, weighted by frequency),
   instead of the closing word being chosen inside the main weighted draw. Round 3's
   conflict came from the closing preference sharing a weight vector with the body of the
   line, which is what pushed mean word length up whenever line fill improved.

Everything else is frozen at the round-3 setting (`zipf` 0.92, `lift_exp` 1.10,
`fit_exp` 10, `fit_bonus` 2, `last_window` 10, `m_final_boost` 1, `grad` 0.15, `p_rare`
0.20, `p_pair` 0, `letter_sd` 0.22, `fit_page_h2` 1).

## Protocol (unchanged, frozen)

Protocol A 15 features / 6-feature subset, 5-fold by quire, seeds 3/5/11/13/17; Protocol
B antigravity port 15 and 18 features. Real side: 87 Currier B prose pages, 23,510
tokens, 4,911 types. Generated pages matched to real token counts by construction.
**Reported seeds: 36, 37, 38, 39, 40** — none used for tuning in any round of this lane
(11–13 and 21–25 used in round 1, 26–30 in round 2, 31–35 in round 3).

## Decision rule, including the stopping condition main set

- CONFIRMED only if A15 < 0.65 and B15 < 0.65 with `BMI_within` ≥ 0.24,
  `linefill_corr` ≤ −0.18 and types within 3 % of 4,911.
- **Boundary condition:** if `linefill_corr` stays above −0.10 while `len_mean` stays
  within 0.10 of 5.079 across this round and the two settings immediately around it, the
  pair is reported as the boundary of this generator family: line fill and mean word
  length cannot be moved together under this parameterisation. No further tuning of the
  pair in this lane; the report says so in those words.
- A failed round is reported as failed, with the per-feature table, the nulls and the
  ablations that carry it.

## Nulls and ablations this round

N1 page-oracle on the round-4 corpus; N0 split-half; N2 global i.i.d. Ablations: the
boundary-table sampler off (falling back to unconstrained first letters), the closing
draw off (round-3 behaviour), and the two together, so the two new mechanisms are
attributable separately.
