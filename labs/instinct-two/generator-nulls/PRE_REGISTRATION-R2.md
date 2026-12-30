# Pre-registration — round 2 (EXP-49), generator and nulls

Status disclosure first: this file was written **after** the round-2 run it describes.
Main asked for the round mid-session and the run was executed in the same call, so the
round is reported as **post-hoc**, not pre-registered. The setting below is frozen now,
and the next run of it (fresh seeds) will be the pre-registered one. Round 1
(`PRE_REGISTRATION.md`, EXP-44) was pre-registered before its first build.

## Changes against round 1

1. **Collocation channel off** (`p_pair` 0.13 → 0). Round 1's ablation measured it
   costing 0.09 of Protocol A AUC.
2. **Line-final `-m` channel off** (`m_final_boost` 40 → 1). Same ablation, 0.07.
3. **Per-page letter mix fitted to per-page H2** (`fit_page_h2`): each page draws a
   target H2 from the real per-page distribution and its letter-multiplier sd is
   adjusted (one retry, tolerance 0.04) until the generated page matches. Round 1
   fitted one global `letter_sd` against the pooled entropy and overshot per-page H2 by
   0.07, which was the strongest single feature left in Protocol A.
4. **Length profile as a constraint on the length term** instead of an independent
   tilt: weight × exp(−0.5·grad·((len − target_len(position))/1.6)²), `grad` 0.15.
5. **Sandhi conditioned on the ending class** (`-dy` 1.98, `-ey` 1.68, `-ed` 1.67,
   bare `-y` 1.12; elsewhere 0.86) and **no licensing across line breaks**
   (`qo_line_start` 0.25 → 0.75). Source: the structure lane's suffix-wall result.
   Labels are untouched: this lane generates prose only, so the label-register finding
   is out of scope here and is recorded in REPORT.md as a scope limit.

## Frozen protocol and reporting

Unchanged from round 1: Protocol A (15 features, 5-fold by quire, seeds 3/5/11/13/17)
and Protocol B (antigravity port, 15 and 18 features), same page set, same metrics.
Fresh seeds 26–30, never used for tuning. Target unchanged: A15 and B15 < 0.65,
`BMI_within` ≥ 0.24, `linefill_corr` ≤ −0.18, types within 3 % of 4,911.

## Result (post-hoc, seeds 26–30)

A15 0.811 ± 0.029 (range 0.785–0.847), B15 0.743, types 4,399–4,624 (below band),
`BMI_within` 0.261–0.289 (above real 0.247), `linefill_corr` −0.024 to −0.101.
Verdict: **FALSIFIED**. The H2 fit worked (per-page H2 single-feature AUC fell from
0.691 to 0.53) but the letter-mix refit and the length constraint raised boundary MI
above the real value and cut the type count, and Protocol A moved the wrong way.
