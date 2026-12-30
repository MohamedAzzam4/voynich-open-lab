# Brief: E2, the codebook-consistency test

Owner lane: structure-codebook. Experiment: EXP-58. Written by the coordinator from
`SYNTHESIS.md` section 4, 30 December 2026.

## The question

Is there one mapping shared across the manuscript, or does each page carry its own table?

This is the cleanest split between the two surviving explanations. A syllabic or
glyph-group encoding of real language is a shared code: the same plaintext syllable maps to
the same glyph group on every page, so distant pages must share types at the rate a closed
codebook predicts. A generator that builds each page from its own state would drift.

`EXP-46` already went most of the way: types appear on 86 to 99% of the pages the i.i.d.
null predicts, the concentration is strongest for frequent types, and the drift is mild.
That leans towards a shared table. But the closed-codebook prediction itself was never
tested, so the lean is indirect.

## Design

1. Build the closed-codebook prediction. One global type inventory, page-level sampling
   only: for a pair of pages with token counts n1 and n2, the expected number of shared
   types under one multinomial with the global frequency profile, computed by simulation
   (1,000 draws, seed 11) rather than by a formula, because the frequency profile is heavy
   tailed.
2. Build the per-page prediction. Same, but each page draws from its own table with the
   observed per-page type count, using the drift measured in `EXP-46` (types on 86 to 99%
   of predicted pages).
3. Measure observed shared types for page pairs binned by distance: same leaf (recto and
   verso), same quire non-adjacent, adjacent quire, distant section. Control for token
   count by stratifying on the smaller page's token count.
4. Report observed divided by each prediction, per bin, with bootstrap CIs over page pairs.
5. Second line of evidence, same question from the rare end: the share of hapax types whose
   only occurrence sits within one quire. A closed codebook predicts hapaxes spread by
   frequency; a per-page table predicts clustering. `EXP-46` measured 20.1% same-page
   neighbours against 73.6% for types with count >= 3, so this is a direct extension.

## Pre-registered thresholds

- **Shared-codebook reading supported (A):** observed overlap at or above 0.90 of the
  closed-codebook prediction in every distance bin, and no decay with distance beyond what
  the closed model predicts (slope difference p > 0.05).
- **Per-page-table reading supported (B):** observed below 0.90 of the closed prediction, or
  a decay with distance significantly steeper than the closed model at p < 0.01.
- **Otherwise INCONCLUSIVE**, with the bin that decided it named.

## Deliverable

`structure-codebook/results/EXP-58.json` through `stats.write_result()`, plus a report
section and one updated row in the synthesis table (the shared-inventory row). If the
answer is (B), say explicitly that `EXP-46`'s "mild drift" reading was too generous.

## Cost and dependencies

Small to medium. Simulation over page pairs is the only cost; cap it at 1,000 draws per bin
and report the seed. No generator needed.

## What would make this brief wrong

If the two predictions are within a few percent of each other at the token counts available,
the test has no discriminating power. Compute both predictions on the real page sizes first
and report their separation before measuring the observed value.
