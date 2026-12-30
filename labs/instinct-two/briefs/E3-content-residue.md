# Brief: E3, the content-residue test

Owner lane: generator-nulls. Experiment: EXP-59. Written by the coordinator from
`SYNTHESIS.md` section 4, 30 December 2026.

## The question

Does the real text carry topic structure that a generator matched on the arrangement
statistics cannot produce?

This is the one experiment on the branch that could say "there is content here" without
reading a word. The arrangement layer is now well described: a 17-cell junction table, a
suffix-class rule that resets at the line, repeats needing their own mechanism, and about
0.30 bits per word of residual word-to-word information that no model has explained. If
meaning exists in this text, it lives in that residue. If the residue is mechanism noise,
the real text and a well-matched generator should carry the same amount of apparent topic
structure.

## Design

1. Metric, computed identically for both corpora through one function: excess word-to-folio
   topic mutual information. This is the quantity both earlier labs published as `ExMI`
   (+0.374 bits, the `6 sigma` page-level result), so it has a published value to compare
   against. Put the function in the lane, not in a throwaway script.
2. Matching. Start from the round-3 setting (`EXP-54`) and tune only what is needed to
   bring the synthetic corpus inside: boundary MI 0.247 +/- 0.01, sandhi within-line gap
   40 +/- 2 points, line fill between -0.20 and -0.16, H2 boundary 2.00 +/- 0.02, types
   4,911 +/- 3%. Report the achieved values, not the targets. If all five cannot be met at
   once, report which failed and treat the comparison as partial.
3. Compare `ExMI(real)` with `ExMI(synthetic)` on the same page set, with a page-level
   permutation null (5,000 draws, seed 11) for each.
4. Secondary check, same question by a different route: train a section classifier
   (herbal, balneological, recipes, zodiac) on the synthetic corpus and test it on the real
   one, and the reverse. A generator cannot manufacture section separation it was not given,
   so accuracy above chance on real pages, trained only on synthetic, is evidence of content.

## Pre-registered thresholds

- **Content reading supported (A):** `ExMI(real) - ExMI(synthetic) >= +0.05` bits at
  p < 0.01 under the page-level null, with the five-way match achieved.
- **Mechanism reading supported (B):** the difference within +/- 0.02 bits, again with the
  match achieved.
- **Otherwise INCONCLUSIVE**, and if the match failed, no verdict at all: report the trend
  and the gate that failed.

## Deliverable

`generator-nulls/results/EXP-59.json` through `stats.write_result()`, the metric function
committed in the lane, the achieved match table, and a report section. One updated row in
the synthesis table (the 0.30 bits residual row), and a line in section 5 saying whether
the branch can now say anything about meaning.

## Cost and dependencies

Medium. Needs the generator and one tuning pass to reach the five-way match; the metric and
the nulls are cheap. The lane has both already.

## What would make this brief wrong

If the five-way match turns out to be impossible for this family, as rounds 3 and 4 suggest
for line fill, then E3 cannot be run cleanly at all. In that case the honest outcome is a
partial comparison and a statement that the branch cannot answer the content question with
this generator, which is itself worth reporting.
