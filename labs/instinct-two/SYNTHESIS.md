# Voynich open lab, branch instinct-two: what the swarm found

30 December 2026. Four lanes ran in parallel on one parser and one set of metric
definitions: content, structure, generator, visual. Twenty-five experiments, all
reproducible from the repository root, and the two earlier labs' headline numbers were
re-derived from one code path before any of this started.

Nothing here is a decipherment. Not one word has been read. What the branch does is settle
what kind of thing the text is.

---

## 1. The bottom line

The arrangement layer of the manuscript is reproducible without meaning. A generator built
from the agreed constraints reaches the manuscript's boundary statistics, its repeat rate and
its type count, and still cannot be pushed below a detection AUC of 0.71, with the plateau
caused by a coupling between line fill and word length rather than by a missing mechanism.

The page-association statistic that both earlier labs used as evidence of topical structure
is confounded: it is dominated by how much vocabulary pages share, and it cannot be nulled by
permutation without destroying the structure the null is meant to hold fixed.

The section layer looked like the one positive result about content, and then it took two
controls to place. Real pages separate by section at 0.817 on a held-out-quire split where a
section-free generator reaches 0.561, and the gap survives restricting to one hand (0.905
against 0.714). A layout control built on transcription-level line geometry wiped that out
(geometry alone 0.905, and words with the geometry regressed out fall to the baseline), but a
second control built on physical page geometry measured from the images does not: margins,
headroom, text-block size and ink density classify sections at 0.351, below chance, and the
split survives their removal (0.973 against a control at 0.730). So the split is not page
layout in Kummervold's sense. What separates sections is the pattern of the written lines,
which is partly a function of the words, and that is the intermediate case the branch hands
on: content in the weak sense, with the line-pattern layer still to be separated from the
word layer.

---

## 2. What the manuscript is, as far as this branch can say

**A small rule table, not syntax.** Boundary mutual information is 0.2468 bits within a line
against 0.0168 for the same words shuffled (Z = 186 over 1,000 permutations), but 90% of it
sits in 17 (last glyph, first glyph) cells. Effective cell count 16.8, against 78.3 for Latin
and 68.7 for Italian measured identically. (`EXP-45`)

**The junction rule is morphological and it belongs to running prose.** The `qo-` lift is
1.98 after `-dy`, 1.68 after `-ey`, 1.67 after `-ed`, and only 1.12 after a bare `-y`, so
conditioning on the last glyph understates and misnames it. It does not scale with line
length: short-line gap 42.02 against long-line 38.13, ratio 1.102 where the word-pair reading
needed 0.6, p = 0.694, replicated on IT2a at 1.025. It is close to absent in radial and
circular text (13.1 points against 38 to 43 in prose), which reads as a register difference
rather than a contradiction. (`EXP-45`, `EXP-57`)

**It stops at the line, and that is the strongest constraint on any mechanism.** Across a
continuing line break P(next starts `qo-` | this word ends `-y`) is 13.7%, below the 18.1%
corpus baseline, from 31.1% inside a line. A rule of a spoken language has no reason to stop
at a line end. A table read line by line does. (`EXP-45`)

**Adjacent repeats need their own mechanism.** The `-dy` class tops both the sandhi lift and
the repeat rate, but the rank correlation across ending classes is only 0.35, and a model
built from word table + junction + line position + repeat rule still misses the repeat rate.
(`EXP-45`, `EXP-50`)

**The type inventory is shared, and the sharing decays with distance.** 4,911 types against
3,588 expected from i.i.d. resampling of the same frequencies (ratio 1.369), with 52.1% of
the excess at word length 7 or more. Against the closed-codebook prediction, observed type
overlap falls from 0.777 at the same leaf to 0.579 at a distant section, slope -0.052 per bin.
Against a per-page model, near pages share more than independent tables predict (1.07 to
1.15) and distant pages less (0.80 to 0.83). So neither a fixed key nor an invented per-page
table: a codebook whose table is redrawn per section or per scribe. (`EXP-46`, `EXP-58`)

**A sheet is a production unit, not a content unit.** Conjugate bifolio symmetry survives
reading-order distance, hand, dialect, section and page length (adjusted coefficient +0.080 on
ZL3b, +0.085 on IT2a, p = 0.0002), and it is carried by letter 3-gram and function-word
profiles; rare content vocabulary adds nothing under joint control. Phrase-level parallelism
across sections is falsified. The signal is strong enough to recover a held-out quire's
physical collation from text alone, 34/38 and 31/38 against a chance of 9, with a placebo at
exactly chance. (`EXP-40`, `EXP-41`, `EXP-43`)

**Labels are a register of their own.** Only 7% of jar-label words occur anywhere in the
prose, against 55 to 80% for every other label type. The locus inventory matches Zandbergen
exactly, the 299 `Lz` loci equal the 299 surviving zodiac nymphs one for one, and the label
layer exists only where objects are itemised: 3 `Lp` in the whole herbal section against 194
`Lf` and 40 `Lc` in pharma. (`EXP-48`, `EXP-51`)

**The marginal stars are decoration; the f49v margin column is not.** Red and hollow stars
alternate without linguistic consequence, and the red/hollow distinction is not even a stable
colour across pages. The `f49v` column reproduces from the images: 26 original-ink glyphs,
lag-7 match 36.84% against a 7.76% null (p = 0.0001), no coupling to the line beside it
(p = 0.987). (`EXP-47`)

---

## 3. The three results that matter most

**1. The arrangement is reproducible without meaning.** Four pre-registered generator rounds
on fresh seeds: 0.779, 0.811, 0.763, 0.768 on the 15-feature protocol, against a target below
0.65. Best at all 0.714, on a tuning build. Round 3 came closest to a matched corpus: type
count 4,807 against 4,911 and boundary MI 0.243 against 0.247 inside their gates, line fill
failed at -0.060 against -0.197. Across four scored rounds and nine tuning rounds, line fill
cannot be moved toward -0.197 without mean word length leaving its band: the two are coupled
through one weight vector, so decoupling them needs a different model, not a parameter. The
nulls make the band meaningful: an i.i.d. draw from each page's own word frequencies is
separable from the real text at AUC 1.000, a global i.i.d. draw at 0.952 / 0.879. So 0.71 to
0.78 is real distance from a trivial process, and the plateau is a statement about this
generator family. (`EXP-44`, `EXP-53`, `EXP-54`, `EXP-55`, `EXP-56`)

Then the mechanism the family was missing. Kummervold reports the scribes stopping mid-word at
the wrapped right margin, which is exactly the line-fill/word-length coupling the branch had
diagnosed and never modelled. With margin truncation added and pre-registered, five fresh
seeds give A15 0.7989 and B15 0.8257, worse than round 3 on both protocols; line fill moves
from -0.05 to -0.104, a third of the way to the real -0.197, and boundary MI falls below its
gate. The mechanism is real, it is now in the generator, and it does not break the plateau.
The negative result is stronger for having survived it. (`EXP-66`)

**2. The page-association statistic is confounded.** Excess word-to-folio topic information
on this branch is 0.2483 bits on the 87-page Currier B prose set, not the 0.374 the earlier
labs published, so their number cannot be carried across. Against a generator matched as
closely as the family allows, the real text leads by +0.026 bits, half the pre-registered
margin and inside the generator's own seed spread of 0.051. And the sharper null cannot be
built: swapping word classes between pages keeps the count profiles but makes the
vocabularies disjoint, so the null overshoots to 0.41 bits against the real 0.248 and its
boundary MI collapses. Between-page vocabulary sharing is therefore a named confound in every
topic number on this branch. (`EXP-59`, `EXP-60`)

**3. The section result survives scribes and then falls to layout.** Real pages separate by
section at 0.817 on a held-out-quire split (CI 0.732 to 0.902) where the section-free
generator reaches 0.561; gap +0.256 (CI +0.134 to +0.378); permutation null 95th percentile
0.440; majority baseline 0.390. Restricted to Hand 2 it still holds: 0.905 against a control
at 0.714, gap +0.190 (CI +0.071 to +0.333). The control does not leak: the generator's five
per-page channels predict section at 0.268, below the null mean of 0.352. (`EXP-62`,
`EXP-63`, `EXP-64`)

Then the layout control. Kummervold reports that word choice in this manuscript is driven by
page geometry, so a page classifier could separate sections on layout alone. On the same
Hand-2 population, eight transcription-level geometry features (line count, characters per
line mean and sd, short-line share, first and last line length, drawing interruptions,
recto/verso) classify sections at 0.905, the same as the fifteen word features. With the
geometry component regressed out of the word features on each training fold, the real pages
fall to 0.500, the majority baseline, and the control to 0.262. By the pre-registered rule
that is INCONCLUSIVE, because the gap against the control stays at +0.238 while the absolute
accuracy falls below 0.75. Read alone, that says the Hand-2 section separation is layout.
(`EXP-65`)

Then the decisive version. Physical page geometry measured from the pinned images, with no
words in it at all (page box, headroom above the first text row, left and right margins,
text-block width and height, ink density, line count), on the herbal and balneological pages
where the images are measurable: 37 pages, held-out quire. Geometry alone classifies sections
at 0.351, below the two-class chance level, so physical layout carries no section information.
The word features reach 1.000 on this subset and 0.973 with the physical geometry regressed
out, against a control at 0.730, gap +0.243. (`EXP-67`)

The two controls disagree, and the disagreement is the finding. Transcription line geometry
(characters per line, short-line share) separates sections almost perfectly, and it is partly
a function of the words; physical margins and headroom do not separate them at all. So the
section split is not page layout in Kummervold's sense, and it is not pure word choice either:
it lives in the pattern of the written lines, which the branch cannot yet separate from the
lexicon. Content in the weak sense still stands, with that layer named.

---

## 4. What did not survive

- "9 of 9 quires positive": true in the `qeyi`-core representation, 8 of 9 in raw EVA on ZL3b.
- Cross-section parallel passages, single-word or phrase-level, once length is matched.
- The jar-label perplexity ratio as a unique signature of the label layer.
- The published red-versus-hollow star null: it used a fixed pixel threshold that does not
  hold across pages.
- The "topical source sheet" reading of bifolio symmetry: the halves of a sheet share
  orthography, not content.
- The generator target: below 0.65 on both protocols, in four rounds.
- The section result as pure content: the transcription-level layout control removes it
  (EXP-65) while the physical one does not (EXP-67), so what stands is content in the weak
  sense, confounded with the line-pattern layer.
- The earlier labs' ExMI of 0.374, which this branch's definition puts at 0.248.

---

## 5. What the 2026 literature changes

A comparison against the published work of 2026 (kept in the branch's reading notes) moves
three things.

**Where the field agrees with us.** Four independent groups now report the line as a closed
unit, the junction rule resetting at the line break, immediate repetition not being avoided,
and the page-association statistic being confounded by copying. Kummervold's eleven
functional sign classes and 24-link transition graph are a finer description of what this
branch measures as a 17-cell junction table; his boundary-memory reset is our cross-line
collapse; his "combinatorial grammar without lexical conservation" is our "small rule table,
not syntax". Our numbers are coarser but they were reached independently.

**Two of our exclusions are too strong.** Zhang and Sheng fit two-key ciphers, and ciphers
that encode only word classes, as well as copying does, so "verbose cipher" cannot be ruled
out in general; what the branch may say is that a codebook with one key, and the specific
generator families it tested, are excluded. And `EXP-58`'s codebook inference is
underdetermined: Chunaev's copy-transform process produces distance-decaying vocabulary
sharing with no table at all, so the branch compared two producers where there are three
(a table redrawn per section, a copying process, and continuous drift). The fix needs no new
data: run all three through the same measure and see which reproduces the -0.052 slope and
the near/distant asymmetry.

**The bifolio result survives a control codex, and comes back sharper.** Run on the Aberdeen
Bestiary, whose nesting is not in doubt, the branch's own estimator returns +0.008 (90%
interval -0.009 to +0.025, 11 quires, 247 pairs) against the Voynich's +0.080, and the design
had 80% power to detect 0.029. So the sheet effect is not ordinary nested-manuscript
behaviour. But the control turned up something better: in Aberdeen the relation that carries
continuity is the opening (adjacent leaves, +0.083, Z = 8.19), while in the Voynich the two
swap over (sheets +0.106, openings +0.023 and not significant). So +0.080 is roughly an
opening's worth of continuity attached to a sheet, which is what a singulion collation
predicts. That is consistent with the mis-binding hypothesis rather than proof of it, on one
control codex, and the calibration carries about +/-0.03 of implementation noise. A second and
third codex would turn a demonstration into an estimate.

One more, smaller: if Jeffares is right that Voynichese has no short function words in the
linguistic sense, then the branch's "function-word profile" is a convenience bucket of
frequent short tokens, and the sentence that attributes part of the bifolio effect to a
function-word layer should say so.

**The next round the literature implies, in order of what it settles.** First, the
generator with right-margin truncation: Kummervold reports the scribe stopping mid-word at
the margin, which is a mechanism for the line-fill wall that our generator does not have at
all, and if it drops the plateau below 0.65 the branch's central negative result changes
meaning. Second, a physical measurement of page geometry from the pinned IIIF images, to
settle `EXP-65` without text-derived proxies. Third, the three-producer head-to-head on the
`EXP-58` measure. Fourth, the bifolio statistic on known nested codices. Fifth, whether a
jar label predicts its page, which is the one test of meaning the branch left open.

---

## 6. What is left, and what would close it

**The gap is register versus meaning.** Section structure is real and not scribal, but
"section" in this manuscript bundles subject matter, register and illustration program. A
herbal entry, an astronomical page and a balneological recipe differ in how formulaic the
text is, not only in what it is about. A classifier on word statistics can separate them on
formula alone.

Three tests would close that gap, in increasing cost:

1. **Within one section, against the illustrations.** Take the herbal pages, where each page
   carries one plant, and ask whether page word statistics predict the illustration class or
   the plant's identity better than chance, with page length, quire and hand controlled. If
   they do, the word layer tracks the picture, which is meaning and not register.
2. **Within one section, against the labels.** The jar pages give 40 labels tied one-to-one
   to drawn objects. Test whether the prose on a jar page predicts which objects are drawn on
   it, using the label layer as the anchor. This is the same test at a much smaller scale but
   with an external ground truth.
3. **The residual, at last.** The 0.30 bits per word that survive the junction and the line
   position are unexplained. Ask whether that residue carries the section signal: strip the
   arrangement layer, then classify. If section survives stripping, the information is in the
   words themselves rather than in their arrangement.

Any of the three needs the same discipline this branch used: pre-register the threshold, hold
the quire out, and use the generator as the control for what word statistics do without
content.

---

## 7. Limitations, stated plainly

- Not one word is read. Everything above is about statistics and production.
- The section result rests on 82 Currier B prose pages in three sections. The hand-stratified
  version uses Hand 2 only: 42 pages, of which just 3 are astronomical, which is why its
  confidence interval is wide (0.071 to 0.333 on the gap). It is honest but it is not a large
  sample.
- The corpus is Currier B. Currier A was never fitted, and its sandhi is much weaker (49.7%
  against 78.1%). Anything claimed here may be a Currier B statement.
- The generator family's plateau means it cannot serve as a clean control for the content
  test. E3 is the casualty: no verdict, only a trend.
- The label results rest on 40 jar loci, 194 root labels and 299 nymph labels.
- Every visual claim rests on Yale's 2026 IIIF rendering, not the 2014 multispectral set, and
  the two differ in colour. The star result suffers most from that.
- The hand-stratified result (E7) and the channel control (E8) were run through the E6 pipeline
  without a committed driver of their own, so those two result files name their code but not a
  command that reproduces them. The other twenty-three experiments re-run from the repository
  root.
- Section, scribe and dialect overlap heavily across the manuscript as a whole. The
  hand-stratified result is what keeps this from being a scribal artefact, and it should be
  repeated on Hand 1 when there are enough pages.

---

## 8. Where the numbers live

| Lane | Experiments | Result files |
| --- | --- | --- |
| content | EXP-40, 41, 43 | `content-tests/results/` |
| structure | EXP-45, 46, 49, 50, 51, 57, 58 | `structure-codebook/results/` |
| generator | EXP-44, 52, 53, 54, 55, 59 to 64 | `generator-nulls/results/` |
| visual | EXP-47, 48 | `visual/results/` |
| coordinator | EXP-42 | `RECONCILE.md`, `tests/` |

Shared conventions, seeds and controls are pinned in `README.md`; the published numbers each
lane was measured against are reconciled in `RECONCILE.md`; the id registry is
`experiments/REGISTRY.md`. The branch is `instinct-two`, 16 golden tests pass, and every
experiment above re-runs from the repository root.
