# Pre-registration: EXP-57 (line unit) and EXP-58 (codebook consistency)

Written and committed **before** either experiment was run, against the thresholds already
fixed in the coordinator's briefs `E1-line-unit-41fdda4f.md` and
`E2-codebook-consistency-dcbef40e.md`. Nothing here moves a threshold; it records how I read
two clauses the briefs leave open, and the power checks the briefs require, before any number
is measured.

EXP-52 and EXP-53 asked the same two questions with my own design. They are superseded by
EXP-57 and EXP-58 for the synthesis table, and both pairs of results stay in the repository.
Where the two designs disagree I say so in the report rather than picking the friendlier one.

## EXP-57. Line unit

Design exactly as briefed: ZL3b, default parse, prose `P` loci, Currier B, replicated on IT2a
before any verdict. Line classes short <= 4, medium 5-9, long >= 10 words. Statistic is the
ending-class conditional plus the bare `o-` control in the form `lib.metrics.sandhi()` reports,
with the `-dy`/`-ey`/`-ed`/`-y` ending-class form reported alongside. Position split:
line-initial targets (word 1, which only exist as cross-line pairs) against interior targets.
Second population: `R` and `C` loci. Null: target onsets permuted inside each length class,
5,000 draws, seed 11.

Readings, quoted from the brief:

- **(B) generator:** pooled gap in short lines below 10 points, gap in long lines above 30
  points, and the difference survives the stratified null at p < 0.01.
- **(A) word-pair:** gap in short lines at least 0.6x the long-line gap, with the same null at
  p < 0.01.
- Otherwise INCONCLUSIVE, naming the underpowered cell. A cell with fewer than 100 usable pairs
  cannot carry a verdict.

Two clauses I am reading explicitly, fixed now:

1. "The same null at p < 0.01" for reading (A). A stratified permutation of target onsets
   destroys the association inside every class, so under the null both gaps go to zero and
   their difference goes to zero. I therefore take reading (A)'s clause to mean that the
   observed short-minus-long difference is **not** distinguishable from the null at p < 0.01,
   i.e. p >= 0.01, which is the only reading under which (A) and (B) are mutually exclusive.
   I will report the p-value for the difference either way so a different reading can be
   applied by the coordinator.
2. "Usable pairs" = pairs whose target begins `qo-` or bare `o-`, because those are the pairs
   that enter the statistic. I will also report the total within-line pair count per cell so
   the looser reading can be checked.

Power rule, fixed now: if any prose cell has fewer than 100 usable pairs, that cell cannot
carry a verdict and the prose item is reported as underpowered; the `R`/`C` population is then
corroboration only. I will also report the 95 % half-width of the short-class gap and state
whether it can exclude the 10-point generator threshold, because a cell can pass the 100-pair
rule and still be too thin to separate 42 from 30.

## EXP-58. Codebook consistency

Design exactly as briefed: closed-codebook prediction by simulation (one global inventory,
page-level multinomial sampling, 1,000 draws, seed 11); per-page prediction by simulation with
a page-specific table whose concentration is set so the simulated per-page distinct-type count
matches the observed mean; page pairs binned as same leaf, same quire non-adjacent, adjacent
quire, distant section; stratified on the smaller page's token count; observed/prediction per
bin with bootstrap CIs over page pairs; plus the rare end (types with count 2-5 confined to one
quire) against the frequency-only expectation.

Readings, quoted from the brief:

- **(A) shared codebook:** observed at or above 0.90 of the closed prediction in every bin, and
  no decay with distance beyond what the closed model predicts (slope difference p > 0.05).
- **(B) per-page table:** observed below 0.90 of the closed prediction, or a decay with
  distance significantly steeper than the closed model at p < 0.01.
- Otherwise INCONCLUSIVE, naming the deciding bin.

Power rule, fixed now, exactly as the brief asks: compute both predictions on the real page
sizes first and report their separation. If the closed and per-page predictions differ by less
than 5 % of the closed value in every bin, the test has no discriminating power and is reported
as NO POWER rather than given a verdict.

If the answer is (B), the report will say explicitly that EXP-46's "mild drift" reading was too
generous, as the brief requires.
