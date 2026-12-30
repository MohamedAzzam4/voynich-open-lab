# Wave 24 lane A: the boundary table and the cap on one surface

Wave 23 left the branch with two mechanisms measured apart. A boundary form table fitted at
section B's own size and weighted at 0.95 closes the in-line mutual information and the top-ten
mass and costs the type count, 1,606 to 1,655 against a ceiling of 1,571. The nine-glyph cap buys
the type count back, 1,520 to 1,577, and opens the doubleton at 0.121 against a ceiling of 0.116.
Each fixes what the other breaks, and neither wave ran them together.

This lane runs them together. The table's weight is one axis, four values; the cap's bound is the
other, six values; every cell is three replications on wave 21's battery, and every cell is scored
on all fifteen of the branch's standing measurements. Ninety-nine arm-seeds in thirty-three cells.
The question was whether a single arm holds all fifteen, and if not, what the two requirements cost
each other and which one is binding.

**No cell holds all fifteen, and the ceiling is thirteen, not fourteen.** Nine cells hold thirteen
on all three seeds: (0.95, 9), (0.95, 14) and every bound from eight to fourteen at weight 1.00
(`tables/t01_grid.csv`, `tables/t02_holds.csv`). Nothing holds fourteen. Wave 23's "fourteen of
fifteen" is the per-seed reading of the same arms, and section 5 says why the two readings part.

**The doubleton share is the measurement that binds, and it is the only one no arm can hold.** It
is held in one cell of thirty-three, `jm090_b12`, and that cell fails the type count by 0.26 of a
band width. The type count is held in four cells, the in-line MI in sixteen, the top-ten mass in
twenty-seven; the other eleven measurements are held in every cell but one or in all of them
(`tables/t03_per_measure.csv`). The doubleton's worst margin over the surface is 1.47 band widths,
which is not a near miss.

**The two requirements are not in opposition in the way wave 23 described; they are in opposition
inside the noise.** At the cells where the type count is comfortable, weight 0.95 and 1.00 at bound
eight, the doubleton's *mean* is inside its band, 0.1128 and 0.1168 against a ceiling of 0.116, and
one seed in three is outside. The doubleton's own seed range inside a single cell runs 0.4 to 1.8
band widths, 0.0062 to 0.0261 on a band 0.0143 wide (`tables/t01_grid.csv`). The cap moves its mean
by half a band width between bound eight and bound fourteen. So the requirement the branch cannot
meet at three seeds is finer than the arm's own replication error at 6,259 tokens.

**Fifteen of fifteen is reached, on one seed, in three different cells.** `jm095_b8` seed 217,
`jm100_b8` seed 15 and `dir12_b9` seed 15 each pass all fifteen (`data/e05_surface.json`,
`single_seed`). No cell reaches it twice. That is the whole of the gap between wave 23's headline
and this lane's: a profile satisfied by one draw in three is a draw, not an arm.

**The answer to the second question is the doubleton share.** It is the measurement the branch
should stop asking for as a standing requirement, for four reasons in section 6: no arm holds it
with the type count, its band is narrower than the arm's own seed noise, it is narrower than the
disagreement between the two transcriptions of the same pages, and at the type count's own ceiling
it has no room left. The type count should be kept, and section 6 says why it is the one to keep.

Nothing here is a decipherment. No number here says what a word means.

---

## 1. The instrument, the two axes, and the three checks

Imported, not re-implemented: wave 23's lane A library (`w23lib`), which brings wave 22's bands,
scorer, instrument and budgets, wave 21's battery, wave 19's protocol, wave 15's instrument and
page budgets, wave 14's form table and its cross-validation, wave 12's character model, width
hazard and sandhi table, and wave 10's parse and corpus. Nothing in those files is edited.

The protocol is wave 19's, unchanged: every object at section B's size, 6,259 tokens, 745 lines,
5,514 in-line pairs, paginated at 329 tokens a page, even pages train and odd pages generate at
their own budgets, three replications at seeds 15, 116 and 217.

**The two axes.** The boundary table is a Jelinek-Mercer form table over the last glyph of the
previous word, fitted on B's own in-line pairs, at weights 0.85, 0.90, 0.95 and 1.00. The cap is a
bound on word length in glyphs, applied by redrawing a word that exceeds it, at bounds 8, 9, 10,
11, 12 and 14. Bound sixteen is the unbound arm through the same code path, so the gradient has a
right end that does not bind; it is the reproduction check in section 1 and not a cell of the grid.
The second family, a Dirichlet table toward the marginal, is carried at concentrations 12 and 35
across bounds 9, 10 and 11, so the weight axis is not one family's artefact. The cap's other
implementation, the deletion, is carried at three cells beside the redraw.

**Three checks before any cell is read.**

The fifteen are wave 21's fifteen and the bands are wave 22's file, not re-derived here: a lane
that re-centred the bands would be judging its own verdict (`data/e00_instrument.json`).

Wave 23's own four arms reproduce through this lane's code path to the digit: the plain line
machine at 0.2283 / 0.2523 / 0.2143 on the in-line MI, weight 0.90 at 0.2334 / 0.2626 / 0.2612,
weight 0.95 at 0.2748 / 0.2873 / 0.2737, and the nine-glyph cap at 0.2755 / 0.2896 / 0.2778
(`data/e01_repro.json`, `tables/t06_repro.csv`; wave 23's `e05_lamarms.json` and `e07_caps.json`).
The surface is therefore comparable with the record arm for arm.

The table's held-out information at every weight on the axis, five-fold by line at B's size, is
0.2340 at 0.85, 0.2341 at 0.90, 0.2288 at 0.95, 0.2183 at 0.98 and −0.0309 at 1.00, with the
assertion at B's contexts reading 0.2213, 0.2499, 0.2812, 0.3015 and 0.3161
(`data/e00_instrument.json`, `weights`). The two ends of the axis are the two ends of wave 23's
trade: 1.00 is the maximum-likelihood table, which asserts B's own value and does not generalise to
a held-out line; 0.90 is the likelihood optimum, which does not close the measurement.

## 2. The surface

`tables/t01_grid.csv`, `data/e02_grid.json`. Every cell is three seeds. `holds` counts the
measurements inside their band on **all three** seeds; `per-seed` gives each seed's own count; the
four columns at the right are the worst seed's margin in band widths for the four measurements the
surface turns on, positive inside.

| weight | bound | holds | per-seed | types | doubleton | in-line MI | top-10 | fails |
|---:|---:|---:|---|---:|---:|---:|---:|---|
| 0.85 | 8 | 11 | 11/12/13 | +0.10 | −1.05 | −1.14 | −0.05 | hapax, doubleton, top-10, MI |
| 0.85 | 9 | 10 | 13/12/12 | −0.10 | −0.26 | −1.16 | −0.02 | types, doubleton, top-10, MI, gallows |
| 0.85 | 10 | 11 | 13/12/12 | −0.15 | −0.55 | −0.95 | −0.00 | types, doubleton, top-10, MI |
| 0.85 | 11 | 12 | 13/13/12 | −0.18 | −0.12 | −0.96 | +0.00 | types, doubleton, MI |
| 0.85 | 12 | 12 | 13/13/12 | −0.23 | −0.25 | −1.04 | +0.01 | types, doubleton, MI |
| 0.85 | 14 | 12 | 12/13/12 | −0.26 | −0.32 | −0.95 | +0.02 | types, doubleton, MI |
| 0.90 | 8 | 11 | 14/11/13 | +0.11 | −0.60 | −0.58 | −0.00 | doubleton, top-10, MI, cross-MI |
| 0.90 | 9 | 11 | 14/11/11 | −0.05 | −0.47 | −0.68 | +0.01 | types, doubleton, MI, cross-MI |
| 0.90 | 10 | 11 | 14/12/12 | −0.22 | −0.77 | −0.69 | +0.01 | types, doubleton, MI, cross-MI |
| 0.90 | 11 | 11 | 13/11/12 | −0.23 | −0.29 | −0.79 | +0.03 | types, doubleton, MI, cross-MI |
| 0.90 | 12 | 12 | 13/12/13 | −0.26 | **+0.07** | −0.74 | +0.02 | types, MI, cross-MI |
| 0.90 | 14 | 11 | 13/12/12 | −0.27 | −0.18 | −0.74 | +0.02 | types, doubleton, MI, cross-MI |
| 0.95 | 8 | 12 | 13/14/**15** | +0.17 | −0.19 | −0.11 | −0.03 | doubleton, top-10, MI |
| 0.95 | 9 | **13** | 14/13/14 | −0.02 | −1.04 | +0.08 | +0.03 | types, doubleton |
| 0.95 | 10 | 12 | 14/13/13 | −0.17 | −0.43 | +0.03 | +0.04 | types, doubleton, cross-MI |
| 0.95 | 11 | 12 | 12/13/14 | −0.17 | −0.18 | −0.01 | +0.04 | types, doubleton, MI |
| 0.95 | 12 | 12 | 14/13/13 | −0.22 | −0.60 | +0.01 | +0.06 | types, doubleton, cross-MI |
| 0.95 | 14 | **13** | 14/14/13 | −0.25 | −0.06 | +0.05 | +0.04 | types, doubleton |
| 1.00 | 8 | **13** | **15**/13/14 | +0.14 | −0.82 | +0.17 | −0.00 | doubleton, top-10 |
| 1.00 | 9 | **13** | 14/14/13 | −0.11 | −0.51 | +0.15 | +0.04 | types, doubleton |
| 1.00 | 10 | **13** | 14/14/13 | −0.20 | −0.05 | +0.11 | +0.07 | types, doubleton |
| 1.00 | 11 | **13** | 14/13/13 | −0.25 | −0.15 | +0.15 | +0.06 | types, doubleton |
| 1.00 | 12 | **13** | 13/13/14 | −0.28 | −0.19 | +0.19 | +0.06 | types, doubleton |
| 1.00 | 14 | **13** | 13/14/14 | −0.27 | −0.17 | +0.15 | +0.08 | types, doubleton |

Four things to read off it.

**The top right of the surface is a plateau at thirteen, and it is the maximum-likelihood table.**
Weight 1.00 holds thirteen at every bound from eight to fourteen and fails exactly two measurements,
the type count and the doubleton. That is the arm with the highest in-line MI in the lane, 0.307 to
0.316 against a floor of 0.272, and it is the arm wave 23 called the trap: held-out information
−0.0309, because an unsmoothed table asserts what it memorised. **The branch's fifteen are within
two measurements of being held by the one estimator its own criterion rejects.**

**Weight 0.95 is the only weight where the cap's bound decides the pass count.** It reads 12, 13,
12, 12, 12, 13 across the bounds; at 0.85 the count moves 10 to 12, at 0.90 it is flat at 11 or 12,
at 1.00 it is flat at 13. The surface's only interior structure is the 0.95 row.

**The in-line MI is a step in the weight and a flat in the bound.** It is held in no cell at 0.85,
in no cell at 0.90, in four of six cells at 0.95 and in all six at 1.00. Between bound eight and
fourteen at a fixed weight it moves by less than one seed range, which is wave 22's result
confirmed from a fourth direction: the cap does not touch the boundary measurement.

**The type count and the doubleton do pull opposite ways, but by less than the noise.** The type
count is held at bound eight at every weight and at no bound above nine; the doubleton is held at
one cell of thirty-three, `jm090_b12`, at bound twelve. Bound eight with weight 0.95 and 1.00 is
where both means are inside their bands at once, and that is the cell where the seed decides.

## 3. Measurement by measurement, which cells hold what

`tables/t03_per_measure.csv`, `data/e05_surface.json` (`per_measure`). Thirty-three cells: the
twenty-four of the grid, six Dirichlet cells, three deletion cells.

| measurement | band | B | cells held | worst margin |
|---|---|---|---:|---:|
| types | 1,235 - 1,571 | 1,403 | 4 | −0.28 |
| mean length | 4.811 - 5.284 | 4.997 | 33 | +0.02 |
| hapax | 0.659 - 0.719 | 0.666 | 32 | −0.03 |
| **doubleton** | **0.102 - 0.116** | **0.103** | **1** | **−1.47** |
| top-10 mass | 0.120 - 0.249 | 0.234 | 27 | −0.05 |
| top-100 coverage | 0.440 - 0.650 | 0.626 | 33 | +0.11 |
| breadth o4 | 1.568 - 1.918 | 1.608 | 33 | +0.12 |
| novel share | 0.151 - 0.350 | 0.174 | 33 | +0.01 |
| page types/token | 0.719 - 0.848 | 0.734 | 33 | +0.17 |
| `-m` law | 0.646 - 1.027 | 0.983 | 33 | +0.07 |
| in-line MI | 0.272 - 0.322 | 0.316 | 16 | −1.16 |
| cross-break MI | 0.079 - 0.464 | 0.123 | 23 | −0.04 |
| length-position | 1.219 - 2.260 | 2.140 | 33 | +0.09 |
| line-initial gallows | 0.139 - 0.357 | 0.164 | 32 | −0.01 |
| type-discovery slope | 0.565 - 0.821 | 0.673 | 33 | +0.24 |

**Eight of the fifteen are held everywhere.** Mean length, top-100 coverage, breadth, the novel
share, the page measure, the `-m` law, the length-position ratio and the type-discovery slope pass
in every cell of the surface, which is waves 10 to 16 standing confirmed from a fifth direction.

**Three are held nearly everywhere and miss on the axis's edge.** The hapax share misses at
(0.85, 8) where the cap is tightest; the line-initial gallows rate misses at (0.85, 9); the
cross-break MI misses in the weight-0.90 row, where it reads 0.076 to 0.121 across the cells
against a floor of 0.0786 and one seed in three below it. None of the three is a structural failure of the
combination, and each is a single-seed miss on one row.

**Four carry the surface's structure: the type count, the doubleton, the top-ten mass and the
in-line MI.** Those are the four wave 22 and wave 23 named, and they are the four the rest of this
report is about.

## 4. What the two requirements cost each other

`data/e05_surface.json` (`cost`, `frontier`), `tables/t05_relation.csv`.

**The type count's cells pay the doubleton.** In the four cells where the type count is held (bound
eight at every weight), the doubleton's worst margin averages −0.67 of a band width. In the one
cell where the doubleton is held, the type count misses by 0.26. The two never meet.

**The frontier of each, per weight, is narrow and does not overlap.**

| weight | bounds holding the type count | bounds holding the doubleton | bounds holding the in-line MI |
|---:|---|---|---|
| 0.85 | 8 | none | none |
| 0.90 | 8 | 12 | none |
| 0.95 | 8 | none | 9, 10, 12, 14 |
| 1.00 | 8 | none | 8 - 14 |

At no weight is there a bound holding both the type count and the doubleton, and at weight 0.90,
where both are held somewhere, they are held at opposite ends of the grid, eight and twelve.

**The coupling between the two is weak in the arms and tight in the corner.** Over the seventy-two
grid arm-seeds the doubleton falls 3.3 × 10⁻⁵ per type, with an r² of 0.04 and a residual of 0.0082
— 0.57 of a band width. So the doubleton is not a restatement of the type count across the surface;
the cap moves them independently. But at the type count's own ceiling the fitted line puts the
doubleton at 0.1146, which is 0.0014 inside its ceiling, a tenth of a band width. **Eighteen
arm-seeds sit under the type count's ceiling and only eight sit under both**, and the eight are
scattered one per cell rather than clustered in one.

**The top-ten mass is not in this fight.** Where the in-line MI is held, the top-ten mass averages
+0.04 of a band width; it is held in twenty-seven cells, misses at bound eight in all four rows and at
bounds nine and ten in the 0.85 row, and is the tightest of the four everywhere it passes. Wave 23's reading, that the boundary term fixes the top-ten mass from the other
side, is confirmed: the table takes it from 0.264 unbound to 0.238 to 0.248 everywhere, and it is
only the tightest bound at the highest weight that puts it back over.

## 5. The two readings of the pass count, and why they part

`data/e05_surface.json` (`single_seed`), `tables/t02_holds.csv`.

Wave 23's "fourteen of fifteen" is a count on a seed. On the reading this lane uses — a measurement
is held when all three replications are inside its band — the ceiling over ninety-nine arm-seeds is
thirteen, and the gap between the readings is three cells.

| cell | seed | passed | what the other two seeds failed |
|---|---:|---:|---|
| `jm095_b8` | 217 | 15 | the same cell reads 13 and 14 on seeds 15 and 116 |
| `jm100_b8` | 15 | 15 | reads 13 and 14 |
| `dir12_b9` | 15 | 15 | reads 14 and 14 |

**A profile satisfied by one draw in three is a draw, not an arm.** The three cells that reach
fifteen reach it on three different seeds, and no cell reaches it twice. That is not a coincidence
of the grid: it is the same fact as section 2's seed ranges. The doubleton's range inside a cell is
0.44 to 1.82 band widths, the in-line MI's 0.03 to 0.63 and the top-ten mass's 0.02 to 0.09, so the
doubleton is not only the widest of the three but the only one whose range crosses its own band. Where a
requirement's band is narrower than its own replication error, one seed in three will satisfy it.

**This is the branch's own rule applied to its own headline.** Wave 22 §9 and wave 23 §9 both say
the pass count is reported and is not the verdict, and both call out passes within one seed range
of an edge. This lane takes that rule literally and reports what the surface looks like when it is
applied: thirteen, and the name of what stops it.

## 6. Which of the fifteen to stop asking for

`tables/t03_per_measure.csv`, `tables/t05_relation.csv`, `data/e00_instrument.json`,
`tables/t07_objects.csv`.

**The recommendation is the doubleton share.** Four reasons, in order of strength.

**1. No arm holds it with the type count, and no arm holds it at all except one.** One cell of
thirty-three, against four for the type count, sixteen for the in-line MI and twenty-seven for the
top-ten mass. Its worst margin over the surface is 1.47 band widths, against 0.28 for the type
count and 0.05 for the top-ten mass. A requirement that no cell of a two-parameter surface meets is
not a requirement the surface is failing to find; it is a requirement outside the surface.

**2. Its band is narrower than the arm's own replication error.** The band is 0.0143 wide. The
seed range of the doubleton inside a single cell runs 0.0062 to 0.0261, 0.44 to 1.82 band widths, and
the residual of the arms about the type-count relation is 0.0082, 0.57 of a band width. No arm can
be shown to hold it at three replications by any mechanism, because the requirement is finer than
the sampling error of a 6,259-token stream.

**3. Its band is narrower than the disagreement between the two transcriptions of the same
pages.** Section B reads 0.10335 in ZL and 0.11286 in IT2a at the same 6,259 tokens, a difference
of 0.0095, two thirds of the band's width (`data/e00_instrument.json`, `objects`). Two readings of
the same ink differ by 0.66 of the interval the band allows. The doubleton is the measurement whose
band the branch cannot certify against its own transcriber, before any generator is involved.

**4. At the type count's own ceiling it has no room.** The fitted relation puts the doubleton at
0.1146 when the type count is at 1,571, a tenth of a band width inside its ceiling. So an arm that
uses the whole of the type count's band has nothing left for the doubleton, and the corner the
branch has been asking for, 1,571 types with 0.116 of doubletons, is the corner of the rectangle
and not a point the text's own tail supplies.

**Keep the type count.** It is held in four cells, all at bound eight, which is where the table's
own smoothing and the cap agree; it is the measurement that the hapax share, the page measure and
the type-discovery slope follow, so dropping it would move three others; and it is the only band in
the fifteen built on a different rule from the rest (B ± 12 per cent rather than the sections' range
widened 15 per cent, wave 22 §2), which makes it the one band a later wave can re-derive without
touching the record's other fourteen.

**What this says about the text and about the bands.** About the text: nothing in this lane says
Voynichese has no doubletons; B's own share is 0.103 and the whole branch's tail measurements sit
inside their bands everywhere. About the bands: the doubleton's band is a range across four
sections of one manuscript at four different sizes, widened 15 per cent, and it is finer than both
the transcription's disagreement and the generator's replication. A band that narrow is measuring
the instrument. The branch should record the doubleton as a description of B and stop scoring it.

## 7. What this changes in the record

**1. Wave 23's "the ceiling is fourteen of fifteen" is withdrawn as a property of the arms and
scoped to a seed.** On the rule that a measurement is held when all three replications are inside
its band, the ceiling over a two-parameter surface is thirteen, and fourteen is reached on two seeds
of three in one cell. The replacement: **the branch's fifteen are held at thirteen of fifteen by a
surface of ninety-nine arms, fifteen is reached by single seeds in three cells, and the difference
between the two readings is the doubleton's replication error.** Source: `tables/t01_grid.csv`,
`data/e05_surface.json`.

**2. Wave 22's "the doubleton is nobody's, and it is the measurement the record has never had an
arm hold" is withdrawn as stated.** One arm holds it: `jm090_b12`, 0.1087 / 0.1090 / 0.1151, inside
the band on three seeds, at bound twelve and weight 0.90. The replacement: **an arm holds the
doubleton, and no arm holds it with the type count, which misses by 0.26 of a band width in the
same cell.** Source: `tables/t02_holds.csv`, `tables/t01_grid.csv`.

**3. Wave 23's "the two mechanisms want opposite things and each fixes what the other breaks" is
scoped to the means and overruled inside the noise.** The opposition is real: the cap moves the
doubleton's mean by half a band width between bound eight and fourteen, and the type count by 0.4 of
a band width in the other direction. It is smaller than the arm's own seed range, 0.4 to 1.8 band
widths. The replacement: **at bound eight with weight 0.95 or 1.00 both means are inside their
bands, and what decides the cell is which of three marginal measurements a seed happens to land
inside.** Source: `tables/t01_grid.csv`, `tables/t05_relation.csv`.

**4. Wave 23 §7's "the two measurements pull in opposite directions in every arm of this lane" is
withdrawn for bound eight.** It is true from bound nine up. Source: `tables/t01_grid.csv`.

**5. Wave 22's "the cap does not touch the in-line boundary MI at any bound" stands, and wave 23's
central judgement is confirmed from the surface.** The in-line MI is held in no cell at weight 0.85
or 0.90 and in four of six cells at 0.95: the closure is available only above the held-out
likelihood optimum, and a reader who requires that optimum must record the measurement as failing.
Source: `tables/t03_per_measure.csv`, `data/e00_instrument.json`.

**6. Nothing in waves 4 to 16 is withdrawn.** Eight of the fifteen are held in every cell of the
surface, and the three that miss are single-seed misses on one row each. The line layer, the
character model, the page measure and the discovery curve stand.

**7. What replaces the open item.** Wave 23's open item 1 asked whether a single arm holds all
fifteen. It does not, and the measurement that stops it is named. What replaces it: **whether the
doubleton's band survives re-derivation from the branch's own objects, since it is the only band
whose width is smaller than the disagreement between two transcriptions of the same pages**, which
is a question about the bands and can be settled without generating anything.

## 8. Judgement calls

- **The all-three-seeds rule is this lane's, and it is what makes the ceiling thirteen.** Wave 22
  and wave 23 both reported the per-seed count and called out near-edge passes without adopting the
  rule. This lane adopts it and reports both, so a reader who prefers the per-seed reading gets wave
  23's fourteen back from `tables/t01_grid.csv` and no number is lost. The rule is the lane's
  central judgement.
- **Weight 1.00 is carried as an edge row and not as a candidate.** It is the maximum-likelihood
  table, it holds thirteen at every bound, and it is the arm the branch's own criterion rejects on
  held-out information. It is on the surface because a two-parameter surface without its edge would
  not show that the plateau is there.
- **The cap is imposed by redrawing, and the deletion is carried at three cells.** Wave 22 found the
  deletion scores higher at nine and named the redraw as the mechanism the record describes. The
  grid uses the redraw; the deletion reads 13, 12 and 12 at bounds 9, 10 and 11, the same shape, so
  the surface is not an artefact of the implementation.
- **The Dirichlet family is carried on a narrow strip, two concentrations by three bounds.** It is
  there to show the weight axis is not one family's artefact: at concentration 12 the arm holds
  thirteen at every bound and at concentration 35 it holds twelve, with the in-line MI failing at
  0.2633 asserted. It is not a second full surface.
- **The bands are wave 21's, unchanged and one-sided.** B sits at 0.12 or 0.88 of its own band for
  thirteen of the fifteen, so the type count's ceiling and the doubleton's ceiling are the two edges
  the surface is pushed against. The lane reports signed margins and does not re-centre.
- **The recommendation to drop the doubleton is a recommendation about the record's scoring, not
  about the text.** The measurement stays a description of B and of every arm; what changes is that
  it stops being one of the fifteen a generator must satisfy.
- **Three replications, wave 19's seeds, as in waves 22 and 23.** Every pass within one seed range
  of an edge is called out rather than counted, and section 5 makes that the lane's method.

## 9. Limits

- **Currier B prose only**, 745 lines and 6,259 tokens for every object, generated and real.
- **The surface is a grid, not a continuum.** The weight axis is four points and the bound axis six
  integers; the cap has no interior, so a bound of 8.5 does not exist in this mechanism, and the
  region that holds thirteen is a plateau of cells rather than a measured interval.
- **The weight axis is the Jelinek-Mercer family's.** A different prior at the same held-out
  likelihood asserts 0.013 more MI (wave 23 §4), and the Dirichlet strip shows it: at concentration
  12 the arm holds thirteen at bound nine with one seed at fifteen. A full Dirichlet surface could
  move the plateau, and this lane did not run one.
- **The doubleton's band is measured, not re-derived.** Section 6 says the band is narrower than
  the instrument and recommends re-deriving it; this lane does not re-derive it, because a lane that
  re-cut a band would be answering its own question.
- **The in-line MI is not comparable across sizes**, and every number here is at B's 6,259 tokens.
- **One transcription for every generated arm.** ZL is generated and IT2a is used only as a
  comparison object at the same size; the difference between them, 0.0095 on the doubleton and
  0.0100 on the hapax, is the subject of section 6 and not a control this lane ran.
- **No arm here is a process the branch would defend as a generator of Voynichese.** The table arms
  are wave 14's mechanism with a weight, the cap is wave 21's parameter, and the cells are the two
  of them together.
- Nothing here is a decipherment. No number here says what a word means.

## 10. Files and reproduction

```
wave24/armone/
├── README.md                  this report
├── code/
│   ├── w24lib.py              the two axes, the generator, the cell arithmetic
│   ├── w24run.py              check, repro, grid, dir, drop
│   ├── w24surface.py          the surface, the leave-one-out, the tables
│   └── run.sh                 the whole lane
├── data/
│   ├── e00_instrument.json    the bands, B, the 33 objects, the weights' held-out information
│   ├── e01_repro.json         wave 23's four arms through this lane's code path
│   ├── e02_grid.json          the 24 cells of the surface
│   ├── e03_dir.json           the Dirichlet strip
│   ├── e04_drop.json          the deletion implementation at three cells
│   ├── e05_surface.json       what holds, what binds, what the corner costs
│   └── parts/                 one file per arm and seed, so a run resumes
└── tables/
    ├── t01_grid.csv           the surface, cell by cell, with margins
    ├── t02_holds.csv          every cell of every family, holds and failures
    ├── t03_per_measure.csv    which cells hold which measurement
    ├── t04_leave_one_out.csv  dropping one measurement, cell by cell
    ├── t05_relation.csv       the type count against the doubleton
    ├── t06_repro.csv          wave 23's arms reproduced
    └── t07_objects.csv        the 33 objects scored on the fifteen
```

```bash
cd labs/instinct/wave24/armone/code
python3 w24run.py check            # ~2 s, the bands, the objects, the weights
python3 w24run.py repro            # ~50 s, wave 23's four arms reproduced
python3 w24run.py grid --budget N  # ~100 s a call, 24 cells, resumable
python3 w24run.py dir  --budget N  # ~90 s, the Dirichlet strip
python3 w24run.py drop --budget N  # ~40 s, the deletion at three cells
python3 w24surface.py              # ~1 s, every table and the surface
```

Python 3.10, numpy and scipy, one core, no network. Every arm and seed writes its own part file
before the next arm starts, so a stopped run leaves what it has, and each stage skips the parts that
exist.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi) and to the
Beinecke Rare Book and Manuscript Library, Yale University, which holds MS 408. The 28 real
corpora are public-domain sources named with URL and fetch date in
`wave17/register/data/PROVENANCE.json`. Page images are not redistributed here.
