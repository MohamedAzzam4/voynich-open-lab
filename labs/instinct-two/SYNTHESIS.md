# What the branch establishes, and what is left

`instinct-two`, 30 December 2026. Four lanes ran in parallel on the same parser and the
same metric definitions: content, structure, generator, visual. Fourteen experiments are
recorded in `experiments/REGISTRY.md`, every one reproduces from the repository root, and
the two earlier labs' headline numbers were re-derived from one code path before any of
this started (`RECONCILE.md`).

Nothing here is a decipherment. Not one word has been read. What the branch does is narrow
the mechanism: it says what the text is not, what kind of rule system its arrangement
obeys, and where the only remaining room for meaning is.

---

## 1. What is now established

**The arrangement is a small rule table, not syntax.** The boundary mutual information is
real (0.2468 bits within a line against 0.0168 for the same words shuffled, Z = 186 over
1,000 permutations), but 90% of it sits in 17 (last glyph, first glyph) cells. Its effective
cell count is 16.8, against 78.3 for Latin and 68.7 for Italian measured identically.
Latin spreads 0.052 bits over ~78 cells; the manuscript puts 0.247 bits into ~17. Syntax
does not look like that. A table does. (`EXP-45`)

**The junction rule is morphological, and it is line-internal.** Conditioning on the last
glyph understates it: the `qo-` lift is 1.98 after `-dy`, 1.68 after `-ey`, 1.67 after
`-ed`, and only 1.12 after a bare `-y`. And the rule does not merely weaken at a line
break, it inverts: P(next starts `qo-` | this word ends `-y`) is 31.1% inside a line,
13.7% across a continuing line break, below the 18.1% corpus baseline. A rule of a spoken
language has no reason to stop at a line end. A table read line by line does. (`EXP-45`)

**The rule is applied at every word boundary, not by the line.** The formal version of the
test: short-line gap 42.02 points against a long-line gap of 38.13, ratio 1.102 where the
pre-registered threshold for the word-pair reading was 0.6, difference 3.89 against a
stratified null of -0.29 +/- 9.86, p = 0.694, and IT2a replicates at a ratio of 1.025. The
short-line half-width of 17.04 points is enough to exclude the 10-point gap that the per-line
generator reading needed. Radial and circular text gives 13.1 points (58 `qo-` targets,
half-width 13.23) against 38 to 43 in prose, which reads as a register difference rather than
a contradiction: the junction rule is a property of running prose. (`EXP-57`)

**Adjacent repeats need their own mechanism.** The `-dy` class tops both the sandhi lift
and the repeat rate, but the rank correlation across ending classes is only 0.35, and a
model built from word table + junction + line position + repeat rule still misses the
repeat rate. Repeats are not a by-product of the wall. (`EXP-45`, `EXP-50`)

**The sheet is a production unit, not a content unit.** Conjugate bifolio symmetry survives
every confound that can be built for it: reading-order distance, hand, dialect, section and
page length (adjusted coefficient +0.080 on ZL3b and +0.085 on IT2a, p = 0.0002, 5,000
pairing permutations), and it survives deleting the innermost sheet. But it is carried by
letter 3-gram and function-word profiles; rare content vocabulary adds nothing under joint
control. Phrase-level parallelism across sections is falsified: Herbal and Quire 20 pairs
share fewer n-grams than length-matched cross-section pairs, and no pair in the manuscript
carries a shared four-word run across sections. The only phrase continuity is between the
recto and verso of one leaf. The signal is strong enough to recover a held-out quire's
physical collation from text alone, 34/38 and 31/38 against a chance of 9, with a placebo
at exactly chance. (`EXP-40`, `EXP-41`, `EXP-43`)

**The type inventory is shared, and the sharing decays with distance.** Against the closed
codebook prediction, observed overlap is 0.777 at the same leaf, 0.711 within a quire, 0.589
at an adjacent quire and 0.579 at a distant section: a slope of -0.052 per bin, with the two
predictions separated by 35%. Against the per-page model, near pages share more than
independent tables predict (1.07 to 1.15) and distant pages share less (0.80 to 0.83). So
neither a single fixed key nor an invented per-page table is right. There is a shared
component that decays with distance, which is what a per-section or per-scribe codebook
looks like, and that downgrades `EXP-46`'s earlier "mild drift" reading. (`EXP-46`,
`EXP-51`, `EXP-58`)

**Labels are a register, and isolation is the strong form of the result.** Only 7% of
jar-label words occur anywhere in the prose, against 55 to 80% for every other label type.
The 2.1x prose-perplexity ratio reproduces at 2.18, but another label type reaches 2.24, so
perplexity is the weaker instrument. The locus inventory matches Zandbergen exactly, the
299 `Lz` loci equal the 299 surviving zodiac nymphs one for one, and the label layer exists
only where objects are itemised: 3 `Lp` in the whole herbal section against 194 `Lf` and
40 `Lc` in pharma. (`EXP-48`, `EXP-51`)

**The marginal stars are decoration, the f49v column is not.** Red and hollow stars alternate
without linguistic consequence; the red/hollow distinction is not even a stable colour
across pages, and stars are not one per paragraph. The `f49v` margin column reproduces to
the digit from the images: 26 original-ink glyphs, lag-7 match 36.84% against a 7.76% null
(p = 0.0001), and it does not couple to the line beside it (p = 0.987). (`EXP-47`)

**The generator family has a measured boundary, and it is not where the mechanism was
missing.** Four pre-registered rounds, scored on fresh seeds: 0.779 (round 1), 0.811
(round 2), 0.763 (round 3), 0.768 (round 4) on protocol A, against a target below 0.65.
The best score the family reached at all is 0.714, on a tuning build. Round 3 came
closest to a matched corpus: type count 4,807 against 4,911 and boundary MI 0.243 against
0.247 inside their gates, line fill failed at -0.060 against -0.197. Round 4 fixed mean
word length exactly (5.093 against 5.079) and left line fill at -0.072, then lost boundary
MI to 0.148 when the boundary-table sampler replaced the lift multiplier. Across four
scored rounds and nine tuning rounds, line fill cannot be moved toward -0.197 without
pushing mean length out of band. That is a coupling between two constraints, not a missing
mechanism, and it is the family's boundary. (`EXP-44`, `EXP-53`, `EXP-54`, `EXP-55`,
`EXP-56`)

**The content test could not be run cleanly, and that is itself a result.** E3 asked
whether the real text carries topic structure a matched generator cannot. The generator
could not be brought inside the line-fill gate (it reached -0.054 to -0.108 against a
required -0.20 to -0.16) and the sandhi gap failed with it, so under the pre-registered rule
there is no verdict. The trend, reported as a trend: real excess topic information is 0.2483
bits against a matched generator at 0.2222, a difference of +0.026 bits, half the
pre-registered margin and inside the generator's own seed spread of 0.051. (`EXP-59`)

**Section structure exists in the real text and not in the generator, and that asymmetry is
the branch's clearest positive lead.** The pre-registered cross-test failed: a classifier
trained on the synthetic corpus and tested on real pages reaches 0.512 against a permutation
band whose 95th percentile is 0.562, so no content reading by the rule. But the
within-corpus pair is striking: real pages separate by section at 0.878 on 15 word-level
features, and the generator's pages at 0.512, which is what a corpus with no section
mechanism should do. The cross-test fails because the training side carries no signal, not
because the real side lacks one. (`EXP-61`)

**The lead now has one result that clears its pre-registered bar.** E6 repeated the
section test the right way: train on real pages from some quires, test on real pages from
held-out quires, with the generator as the control for what 15 word-level features achieve
without any section channel. Real accuracy 0.817 (CI 0.732 to 0.902), generator control
0.561, gap +0.256 (CI +0.134 to +0.378), permutation null 95th percentile 0.440, majority
baseline 0.390. All three pre-registered conditions hold. Two caveats, both stated before
the run and both load-bearing: the control is not at chance, so a section-free corpus still
carries section-correlated structure at 0.561, and section is not automatically meaning. The
honest label is content in the weak sense, page-level structure the arrangement model does
not contain. Whether that structure is scribal, register or semantic is not decided here.
(`EXP-62`)

**That lead has a named confound, and it is a big one.** In this manuscript section
coincides almost exactly with scribe and dialect: the herbal section is Currier A in hand 1,
the recipes are Currier B in hand 3, the balneological pages are hand 2. A classifier that
separates sections on word-level features may be separating scribes, and the branch has
already established that scribal and per-page orthography dominates everything else it
measures. The 0.878 is therefore not yet evidence of topical content. The variant that can
separate the two is a cross-quire split inside one hand and one dialect.

**The topic metric is sharing-dominated, which blocks the sharper null.** E4 tried to build
a null that keeps within-page repeats and destroys only page association, by swapping word
classes between pages. It cannot be built that way: the swap leaves count profiles intact
but makes the vocabularies disjoint, so the null overshoots to 0.41 bits against the real
0.248 and its boundary MI collapses. Between-page vocabulary sharing is therefore a named
confound in every excess-topic-MI number on this branch, including the residual word-order
result. (`EXP-60`)

**The nulls are what make the AUC band meaningful.** An i.i.d. draw from each page's own
word frequencies is separable from the real text at AUC 1.000, and a global i.i.d. draw at
0.952 / 0.879, so 0.72 to 0.78 is genuine distance from a trivial process, not a
classifier floor. The page-oracle control holds at 1.000 on every round's corpus.

**No single model survives both blocks.** A constrained grammar with junction, line-edge and
repeat rules reproduces the whole arrangement block and fails the lexicon (types 2x, H2
+0.4). Every codebook variant reproduces the lexicon and fails the arrangement block. The
post-hoc two-mechanism model gets boundary MI, sandhi, line-final `-m`, H2, mean length and
top-10 share, and still misses the type count and the repeat rate. (`EXP-49`, `EXP-50`)

---

## 2. What did not survive

- "9 of 9 quires positive": true in the `qeyi`-core representation, 8 of 9 in raw EVA on
  ZL3b. The published wording needs the qualifier.
- Cross-section parallel passages, single-word or phrase-level, once length is matched.
- The jar-label perplexity ratio as a unique signature of the label layer.
- The published red-versus-hollow star null: it was measured with a fixed pixel threshold
  that does not hold across pages, and the result here is inconclusive rather than a
  replication.
- The "topical source sheet" reading of bifolio symmetry. The halves of a sheet share
  orthography, not content.
- The generator target itself: below 0.65 on both protocols was not reached in four rounds,
  and the family's boundary is now measured rather than suspected.

---

## 3. The two surviving explanations

**(A) A glyph-group or syllabic encoding of real language**, written sheet by sheet, with a
small junction table applied line by line.

**(B) A grammar-generated pseudo-text**, a hoax or an art object, produced by a line-filling
mechanism over a fixed word table.

| Established fact | What (A) must explain | What (B) must explain |
| --- | --- | --- |
| 17-cell junction table | a syllable cipher needs a boundary rule; a small table is plausible but the rule must be morphological (`-dy`, `-ey`, `-ed`) not glyph-level | natural: a junction table is exactly this |
| Sandhi inverts across a line break | the encoder or scribe must reset per written line, which is a property of the writing act, not of the language | natural for a line-filling generator, but the gap is flat across line lengths, so it cannot be the line-length mechanism (EXP-57) |
| Repeats independent of the wall | needs a second repetition device on top of the cipher | natural: a repeat rule |
| Sheet = production state, no shared content | the same scribe encoded unrelated content on the two halves of one sheet while holding orthography constant | natural |
| Shared inventory with local drift | natural: one codebook, with per-scribe or per-section variation | natural if the table is fixed; the drift is not required |
| Labels isolated, object-bound | natural: names | natural: a separate channel |
| Section structure: 0.817 cross-quire against a 0.561 generator control | natural: sections carry different subject matter | the gap is real and the generator produces no section structure at all, which is (B)'s largest remaining gap (`EXP-62`); the scribe/register/semantic split is unresolved |
| 0.30 bits/word residual order | this is where the meaning would be; it is small (11% of Latin) but not zero | the hardest item: a hoax generator must produce that residue as noise. Note that the topic metric built on this residue is sharing-dominated, so it cannot yet separate topic from vocabulary reuse (`EXP-59`, `EXP-60`) |

After `EXP-49`, `EXP-57` and `EXP-58`, one shape survives both tests: a syllabary-like code
with local variation in its word table, applied by a boundary rule that stops at line ends
and at the label layer. A per-line generator is dead, because the junction gap does not
scale with line length. A single fixed codebook is dead, because type sharing decays with distance in the shape a
per-section or per-scribe codebook predicts. What is left is closer to (A) than to (B), but it
is a codebook with local drift rather than one key, and the absence of shared content across
a sheet still has to be explained by whoever holds (A).

---

## 4. Three experiments that could separate them

Each is cheap, each has a pre-registerable threshold, and each gives a binary answer.

**E1. The line-unit test. DONE, `EXP-57`: flat, so the per-line reading is dead and the boundary-rule reading stands.** The wall resets at the written line. If the unit is the line,
the rule should be absent or weak in short lines (labels, radial text, two-word recipe
lines) and full-strength in long ones, and it should depend on position in the line rather
than on the word pair. If the unit is the word pair, the wall should be the same at any line
length.
*Threshold:* a wall below 10 points in short lines against above 30 in long lines, after
controlling for ending class, supports (B). A wall of the same size in both supports (A).

**E2. The codebook-consistency test. DONE, `EXP-58`: local drift, so a single fixed codebook is dead.** A syllabic mapping is shared: distant pages should
share types at the rate a closed codebook predicts. A per-page generator should drift.
`EXP-46` already measured the drift and found it mild, which leans (A), but it did not test
the prediction directly.
*Threshold:* type overlap between distant page pairs at or above 90% of the closed-codebook
prediction supports (A); overlap tracking a per-page process supports (B).

**E3. The content-residue test. RUN, `EXP-59`: no verdict, the generator cannot reach the match gates, and the trend is +0.026 bits against a 0.05 margin. E4 and E5 followed from it: `EXP-60` showed the sharper null cannot be built by permutation, and `EXP-61` found the section asymmetry and left the cross-quire variant as the next run.** Meaning, if it exists, lives in the 0.30 bits/word that
survive the junction and the line position. Measure excess word-to-folio topic information
for the real text and for the best generator, matched on boundary MI, sandhi, line fill and
H2. If the real text carries topic structure the generator does not, there is content.
*Threshold:* a pre-registered margin of +0.05 bits of excess topic MI at matched arrangement
statistics supports (A). Equality supports (B), and would be the strongest single result
this branch could produce, because it would mean the manuscript's apparent topical
structure is a property of the mechanism.

---

## 5. Open edges, stated plainly

- Not one word is read. Every claim above is about statistics and production, not meaning.
- The generator gap may be a fitting problem, not an epistemic one. A better generator
  could close it without the text meaning anything, and that would prove nothing about (A)
  or (B).
- Every content test is confounded by the production state, because the manuscript's
  variance is dominated by orthographic drift between pages and sheets. E3 is the first
  design that tries to hold that constant, and it could not reach its match gates.
- Section, scribe and dialect are nearly the same variable in this manuscript, so the 0.878
  section separation is not yet evidence of topic. A cross-quire split inside one hand and
  one dialect is the test that would settle it.
- The corpus is Currier B. Currier A was never fitted, and its sandhi is much weaker
  (49.7% against 78.1%). Anything claimed here may be a Currier B statement.
- The label results rest on 40 jar loci, 194 root labels and 299 nymph labels. They are
  real effects on small samples.
- The excess-topic-information figure on this branch (0.248 bits on the 87-page Currier B
  prose set) is not the figure the earlier labs published (+0.374). Any comparison against
  their number has to be recomputed, not carried over.
- Every visual claim now rests on Yale's 2026 IIIF rendering, not the 2014 multispectral
  set, and the two differ in colour. The star result is the one that suffers most from this.

---

## 6. Where the numbers live

| Lane | Experiments | Result files |
| --- | --- | --- |
| content | EXP-40, 41, 43 | `content-tests/results/` |
| structure | EXP-45, 46, 49, 50, 51 | `structure-codebook/results/` |
| generator | EXP-44, 52 (nulls), 53 | `generator-nulls/results/` |
| visual | EXP-47, 48 | `visual/results/` |
| coordinator | EXP-42 | `RECONCILE.md`, `tests/` |

Shared conventions, seeds and controls are pinned in `README.md`; the published numbers
each lane was measured against are reconciled in `RECONCILE.md`.
