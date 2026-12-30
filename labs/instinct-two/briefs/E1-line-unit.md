# Brief: E1, the line-unit test

Owner lane: structure-codebook. Experiment: EXP-57. Written by the coordinator from
`SYNTHESIS.md` section 4, 30 December 2026.

## The question

The junction rule resets at the written line: P(next starts `qo-` | this word ends `-y`)
is 31.1% inside a line and 13.7% across a continuing line break, below the 18.1% baseline
(`EXP-45`). Is the reset a property of the written line, or is the whole effect a property
of the word pair that the line break merely interrupts?

This is the cheapest discriminator on the branch because the two explanations predict
different shapes:

- If the written line is the unit, the wall should scale with the line. Short lines have
  little room for it, long lines have the most, and the rule should be weak or absent where
  lines are short.
- If the word pair is the unit, the wall should be the same everywhere the pair occurs,
  whatever the line length.

## Design

Population: `data/ZL3b-n.txt`, default parse, prose loci (`P`), Currier B. Repeat on
`data/IT2a-n.txt` before any verdict.

1. Classify every prose line by length in words: short (<= 4), medium (5 to 9), long
   (>= 10). Report n pairs in each cell.
2. Within each class, measure the ending-class conditional, not the bare-glyph one:
   P(target starts `qo-` | previous word ends `-dy`, `-ey`, `-ed`, bare `-y`), plus the
   bare `o-` control, exactly as `lib.metrics.sandhi()` reports it.
3. Add a position split: line-initial targets (word 1) against interior targets, so a
   line-start licence is not mistaken for a line-length effect.
4. Second population for the same test: radial and circular loci (`R`, `C`), where the
   written unit is a circle segment rather than a paragraph line. If the wall is a written
   line device, it should appear there at a strength set by the segment length; if it is a
   word-pair device, it should not care.
5. Null: length-stratified permutation of target onsets inside each length class, 5,000
   draws, seed 11, so the ending-class composition cannot drive the result.

## Pre-registered thresholds

Decide these before the first run and do not move them afterwards.

- **Generator reading supported (B):** pooled gap in short lines below 10 points, gap in
  long lines above 30 points, and the difference survives the stratified null at p < 0.01.
- **Word-pair reading supported (A):** gap in short lines at least 0.6x the long-line gap
  (i.e. roughly stable across line length) with the same null at p < 0.01.
- **Otherwise INCONCLUSIVE**, and say which cell was underpowered. A cell with fewer than
  100 usable pairs cannot carry a verdict.
- Radial/circular text is a corroboration only. If it contradicts the prose result, report
  both and call the item INCONCLUSIVE.

## Deliverable

`structure-codebook/results/EXP-57.json` through `stats.write_result()`, with the scope,
the per-cell counts, the nulls and the verdict; plus a section in the lane report stating
which reading the result supports and what it costs the other one. The synthesis table in
section 3 of `SYNTHESIS.md` gets one updated cell: the line-internal reset row.

## Cost and dependencies

Small. No new corpora, no generator. Everything needed is in `lib.metrics`, `lib.stats`
and the parsed corpus. Expect one session.

## What would make this brief wrong

If short prose lines barely exist in Currier B, the prose test has no power and the whole
weight falls on the radial text. Check the cell counts first and say so before running.
