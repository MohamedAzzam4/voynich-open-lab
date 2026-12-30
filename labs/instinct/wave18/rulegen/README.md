# Wave 18 lane A: the rule-built generator arm, re-measured

One lane, one arm. Wave 12 lane B measured two texts on one statistic and read the
difference as a result: pairs sharing no glyph bigram and no first or last glyph
collocate at **1.68 bits** in the manuscript against **0.59** in the rule-built
generator, so "the form generator sits at the shuffle floor" and the association the
manuscript carries is not a form artefact. Wave 17 then showed the 1.68 was partly
arithmetic, took the manuscript to 1.13, and left the generator arm standing in the
data and withdrawn in the prose, because re-running it was a separate measurement.
This lane makes that measurement. Same corpora, same parse, same form split, same
statistic, same thresholds, same five rungs, same nulls. The only thing that changes
is the expectation.

Nothing here is a decipherment. No number here says what a word means, and none
identifies the manuscript's language.

---

## Bottom line in eight sentences

1. **The published numbers reproduce exactly, on both arms and both transcriptions.**
   Wave 12's own function gives 1.679 against 0.594 on ZL3b and 1.411 against 0.584 on
   IT2a, and the generator text this lane measures is line-for-line the surrogate wave
   12 measured (`data/e01_reproduce.json`).
2. **With the exact expectation the generator rises off the floor and the manuscript
   comes down, so the ratio holds while the gap halves.** The generator reads 0.970 raw
   against a null of 0.575, an excess of **0.395**, not 0.59; the manuscript reads
   **1.130**, not 1.68. The ratio is 2.86 against the published 2.83, and the gap is
   **0.735 bits** against 1.09 (`data/e01_reproduce.json`).
3. **The generator was never at the shuffle floor.** Its excess is **8.0 standard
   errors** above its own null. Wave 12's 0.59 was itself an excess, 0.594 above a null
   of 0.445, compared against the manuscript's excess and read as though the smaller of
   the two were a floor (`data/e01_reproduce.json`).
4. **The null chain moves both arms in the same proportion.** Manuscript 1.135, 1.039,
   1.003, 0.626, 0.497 across iid, section, page, line, edge; generator 0.387, 0.379,
   0.357, 0.258, 0.194. The ratio runs **2.43 to 2.93** at every rung and the gap
   narrows from 0.748 bits to 0.303 (`data/e02_chain.json`).
5. **The arm cannot discriminate, and the cross-corpus frame is where that shows.** In
   the 24 real corpora each text's own generator keeps **12 to 50 per cent** of its
   excess (median 17 per cent at the iid rung); the manuscript's keeps **35 per cent**,
   more than 23 of the 24. The manuscript's ratio of 2.86 is rank **2 of 25** inside a
   real range of **2.00 to 8.49** (`data/e03_cross.json`).
6. **The generator's own seed spread is the width of the arm.** On ZL3b the iid excess
   runs **0.330 to 0.519** over eight seeds (mean 0.436, sd 0.061), so the ratio is
   **2.18 to 3.42** from seed choice alone. Wave 12's generator number was one draw
   (`data/e04_seeds.json`).
7. **What the arm measures is the completeness of the branch's form model, and by that
   measure the manuscript is the best-explained text in the set, not the worst.** The
   one qualitative difference that survives is in kind: the generator's excess sits
   more on form-related pairs (0.484) than on unrelated ones (0.395), and the
   manuscript's the other way round (0.890 against 1.130) (`data/e05_controls.json`).
8. **The comparison is put to rest, and not because it is zero.** It is 0.39 against
   1.13 and that difference is real. It is put to rest because it says nothing about
   the manuscript: every real corpus sits 2.0 to 8.5 times above its own generator, and
   the manuscript sits at the bottom of that range for the reason wave 17 already
   established, that its excess is the smallest in the set.

The one-sentence answer: **with the exact expectation the generator is 0.39 bits and
the manuscript 1.13, the ratio survives at 2.9 while the gap falls from 1.09 to 0.74
bits, and the arm cannot carry an inference about the manuscript, because a real text
carries 2 to 8.5 times its own form generator's association and the manuscript is
merely at the low end of that range.**

---

## 1. What is imported, and the two things that changed

Imported, not re-implemented: the corpora and the parse through `w12lib`, the
manuscript's pages and sections through `w10lib`, wave 4's `RuleGen` unchanged, wave
12's statistic unchanged, and wave 17's exact expectations, five rungs, shuffles and
pair table through `w17blib`. The generator text is built by the same code path wave
12 used, `w12lib.rulegen` for ZL3b and `w12lib.rulegen_for` for every other corpus,
with one difference: the lines are returned with the page and section they were
generated for instead of flattened, so a generated text can be put on the same rungs
as a real one. `check_manu` asserts the flattened text is identical to the published
surrogate, and it is, on both transcriptions (`data/e01_reproduce.json`,
`_check_manu`).

Two things changed, and both are the point of the lane:

    assoc = sum over pairs with O >= 5 of  O * log2(O / E) / sum(O)

**`E` is the closed form, not five shuffles.** `E[a,b] = 2 p_a p_b q^2 sum_lines (L-1)`
under the iid shuffle, and the grouped versions wave 17 built. On the manuscript this
moved the excess from 1.679 to 1.130; on the generator it moves it from 0.594 to
0.395, and the two moves come from different places. The manuscript's five-shuffle `E`
was zero for four of its 330 attested pairs, which carried 16.5 per cent of its
published sum; the generator's five-shuffle `E` was zero for **none** of its 194
(`data/e01_reproduce.json`, `buckets`). Its published number was not inflated by
arithmetic. Its raw value falls (1.039 to 0.970) and its null rises (0.445 to 0.575),
and the null is where the whole 0.20 of the change is.

**The null is the rung's own.** Wave 12 subtracted one shuffle value, the global one.
The generator's excess is now measured at the five rungs wave 17 built, each with its
own exact `E` and its own 200-surrogate null, so the same question is asked of it that
is asked of the manuscript.

| ZL3b, d = 1, thr 5, form-unrelated | published | exact E, iid rung |
| --- | --- | --- |
| manuscript raw | 2.053 | 1.659 |
| manuscript null | 0.374 | 0.529 |
| **manuscript excess** | **1.679** | **1.130** |
| generator raw | 1.039 | 0.970 |
| generator null | 0.445 | 0.575 |
| **generator excess** | **0.594** | **0.395** |
| ratio | 2.83 | **2.86** |
| gap, bits | 1.085 | **0.735** |

IT2a runs the same way: 1.411 to 1.093 for the manuscript, 0.584 to 0.352 for its
generator, ratio 2.42 to 3.10 (`data/e01_reproduce.json`).

## 2. The generator is not at the floor, and never was (e01)

The sentence wave 12 wrote, "the form generator sits at the shuffle floor, 0.59
against the manuscript's 1.68", is wrong twice. 0.59 was not a floor: it was an excess,
the same quantity the manuscript's 1.68 was, and the floor it was being compared to
was 0.445. And with the exact `E` the generator's excess is **0.395 against a null of
0.575 with a standard deviation of 0.049**, which is 8.0 standard errors above zero on
a 40-shuffle null and 7.3 on the 200-shuffle null this lane reports in the chain
(`data/e01_reproduce.json`, `data/e02_chain.json`).

The same holds on IT2a: 0.929 raw, 0.577 null, 0.352 excess, 6.0 standard errors.

So the generator was always producing a third of the manuscript's association, and the
reading that it produced none came from comparing an excess to an excess and calling
the smaller one a floor. That is the whole of the error, and it is worth naming plainly
because the branch carried it for six waves.

## 3. The chain, both arms (e02)

Five rungs, each a null that keeps more of the text and permutes the rest, each with
its exact `E` and 200 surrogate texts. ZL3b, d = 1, form-unrelated pairs
(`data/e02_chain.json`):

| rung | manuscript | its null | generator | its null | gap | ratio |
| --- | --- | --- | --- | --- | --- | --- |
| iid | **1.135** | 0.524 | **0.387** | 0.583 | 0.748 | 2.93 |
| section | 1.039 | 0.525 | 0.379 | 0.587 | 0.660 | 2.74 |
| page | 1.003 | 0.521 | 0.357 | 0.586 | 0.646 | 2.81 |
| line | 0.626 | 0.372 | 0.258 | 0.420 | 0.368 | 2.43 |
| edge | 0.497 | 0.207 | 0.194 | 0.258 | 0.303 | 2.56 |

IT2a: 1.102, 1.010, 0.976, 0.636, 0.492 for the manuscript and 0.345, 0.317, 0.315,
0.222, 0.182 for its generator, ratio 3.20, 3.19, 3.10, 2.86, 2.71.

Three readings, and the third is the one that matters.

1. **The gap survives every null.** At the finest rung the manuscript still carries
   0.303 bits more adjacency than a nonsense text built from its own measured form
   laws, and the manuscript's excess is 18.4 standard errors above its floor while the
   generator's is 5.4 above its own.
2. **The two arms have the same composition profile.** Both lose about half their
   excess to the line rung, so the gap narrows in proportion rather than closing.
3. **Neither arm is a zero.** The branch's form model leaves 0.39 bits unexplained on
   its own nonsense text, which is a floor for what "form alone" means, and the
   manuscript is 0.30 to 0.75 bits above that floor depending on the rung.

## 4. The cross-corpus frame, and the end of the comparison (e03)

The question the arm was quoted for is whether a nonsense text with the confirmed form
laws reproduces the manuscript's distributional measures. The question it can actually
answer is comparative: how much of a text's excess does its own form generator keep,
and where does the manuscript sit among real texts on that. Every corpus in the branch's
set gets its own generator, `rulegen_for` fitted to it, on 82 arithmetic pages and 5
contiguous sections, which is the construction wave 12 used (`data/e03_cross.json`):

| | manuscript (ZL3b) | real corpora, 24 | median |
| --- | --- | --- | --- |
| excess, iid | 1.130 | 1.526 to 3.595 | 2.55 |
| its generator, iid | 0.395 | 0.242 to 1.612 | 0.421 |
| **ratio, iid** | **2.86** | **2.00 to 8.49** | **5.85** |
| **retention, iid** | **0.350** | **0.118 to 0.500** | **0.171** |
| ratio, line | 2.44 | 1.95 to 8.83 | 4.48 |
| retention, line | 0.409 | 0.113 to 0.514 | 0.223 |

The manuscript is rank 2 of 25 on the ratio at both rungs, second lowest after Hebrew,
z −1.70 at the iid rung and −1.33 at the line rung, and −1.91 and −1.77 after log
inventory size is regressed out across the 24 real corpora. Rank 2 of 25 reads like
separation until the retention column is read: the manuscript's form generator keeps
**more** of its association than 23 of the 24 real generators keep of theirs. The
manuscript is low on the ratio because its total is the smallest, which is wave 17's
result, not because form explains less of it. On this measure form explains more of it
than of almost any real text in the set.

That is the end of the comparison as evidence. A real text's association is 2.0 to 8.5
times what its own form generator produces; the manuscript's is 2.9 times. The arm was
never measuring whether the manuscript is different in kind. It was measuring how much
of any text the branch's form machinery fails to reproduce, and it fails on Latin law
and on Arabic far worse than on the manuscript.

## 5. The width of the arm: eight seeds (e04)

Wave 12's generator number is one draw from a stochastic generator. Eight seeds on
ZL3b, five rungs each, 40-surrogate nulls (`data/e04_seeds.json`):

| rung | min | max | mean | sd | ratio to the manuscript |
| --- | --- | --- | --- | --- | --- |
| iid | 0.330 | 0.519 | 0.436 | 0.061 | 2.18 to 3.42 |
| line | 0.216 | 0.344 | 0.282 | 0.040 | 1.82 to 2.90 |
| edge | 0.157 | 0.285 | 0.225 | 0.045 | 1.74 to 3.17 |

IT2a over four seeds: 0.306 to 0.425 at the iid rung, 0.219 to 0.273 at the line rung.

The arm's own width is 1.6-fold on the iid rung and 1.6-fold on the line rung, which is
most of the lower half of the real range in section 4. Any statement of the form "the
manuscript is N times its generator" carries that width and wave 12's numbers carried
none of it.

## 6. Controls (e05)

ZL3b, both arms, 40-surrogate nulls (`data/e05_controls.json`):

| variant | manuscript iid | generator iid | manuscript line | generator line |
| --- | --- | --- | --- | --- |
| thr 3 | 0.844 | 0.297 | 0.474 | 0.201 |
| **thr 5 (primary)** | **1.130** | **0.395** | **0.628** | **0.257** |
| thr 10 | 1.423 | 0.695 | 0.872 | 0.465 |
| distance 2 | 0.306 | 0.065 | 0.085 | 0.041 |
| distance 4 | 0.021 | 0.162 (seed 1) | −0.038 | 0.110 (seed 1) |
| form-related pairs | 0.890 | 0.484 | 0.351 | 0.225 |
| all pairs | 1.037 | 0.435 | 0.522 | 0.242 |

Three things follow. The threshold moves both arms together, so the ratio is not an
artefact of the cut: 2.84 at thr 3, 2.86 at thr 5, 2.05 at thr 10. The distance profile
is the same in both arms, adjacency at distance one and nothing at distance four, with
one caveat: seed 1's distance-four value of 0.162 is a single-draw wobble, and seeds 2
and 5 give −0.031 and −0.015 there, so the generator has no long-range association
either. And the class split is the one place the two arms differ in kind rather than in
size: the generator's excess sits **more** on form-related pairs than on unrelated ones
(0.484 against 0.395), because its rules are form rules, and the manuscript's sits the
other way round (0.890 against 1.130).

The line geometry is close by construction and is not a confound here: the generator's
lines average 9.15 tokens against the manuscript's 9.38, and its 2,529 lines carry the
same 23,143 tokens (`data/e05_controls.json`).

## 7. The sentences this forces the branch to withdraw

`data/e06_withdraw.json` lists them with the number that forces each.

1. **`wave12/semantics §3`, `§7` and `§8` verdict row 4: "the form generator sits at
   the shuffle floor, 0.59 against the manuscript's 1.68."** The generator's excess is
   0.395, not 0.594, and it is 8.0 standard errors above its own null. It was never at
   a floor; 0.59 was an excess read as a floor.
2. **`wave12/semantics §7`, the row "rulegen value for the same: 0.59 | 0.58."** With
   the exact `E` those are 0.395 and 0.352 (`data/e01_reproduce.json`).
3. **`wave12/semantics §3`, "the form generator produces 0.59 bits of unrelated
   collocation where the manuscript produces 1.68", and the ratio 2.8.** The ratio
   survives at 2.86 and holds at every rung (2.43 to 2.93), but both numbers move and
   the gap narrows from 1.09 to 0.735 bits.
4. **`wave12/semantics §8` verdict row 4, the inference that the generator's low value
   is evidence of something beyond form in the manuscript.** The manuscript's ratio is
   rank 2 of 25 inside a real range of 2.00 to 8.49, and its form generator keeps more
   of its association than 23 of the 24 real generators do. The arm does not separate
   the manuscript from a real text.
5. **`wave12/semantics §1` and `§2` wherever the rulegen surrogate is a single draw.**
   Eight seeds span 0.330 to 0.519 on the iid rung; every generator number is a draw
   from that distribution.
6. **`wave17/distributional §8`, the limit "this lane fixes `E` and adds nulls, it does
   not re-derive the generator arm."** It is now re-derived, and `wave17/README.md`'s
   open item 1 comes off the list. `wave17/distributional §7` item 3 is answered here.
7. **`STATE_OF_KNOWLEDGE §1.8` and `§3.2`'s row "the distributional residue, 1.68 bits
   ... last of 25"** carry the generator comparison in the same sentence as the 1.68.
   The replacement for both numbers belongs in the wave 18 rewrite of that document;
   this lane supplies the numbers and does not edit it.

Two things this lane does **not** touch, and says so rather than letting them ride: the
neighbourhood arm of `wave12/semantics §1` (0.1294 for the generator against 0.1416 for
the manuscript) is a different statistic and is not re-measured here, and wave 6's
13-feature score of the generator is untouched.

## 8. Judgement calls

1. **One seed is the headline, eight seeds are the width.** Seed 1 is wave 12's, so the
   comparison with the published number is like for like; the spread is reported beside
   it rather than averaged into it. Averaging would have changed the comparison and
   hidden the width.
2. **ZL3b's generator runs on the manuscript's real page layout; every other corpus's
   runs on 82 arithmetic pages and 5 contiguous sections.** Wave 12's construction,
   kept, so the only change is the expectation. The consequence is named: the ZL3b
   generator sees real section frequencies and the real corpora's see block
   frequencies.
3. **IT2a's generator goes through `rulegen_for`, not the manuscript layout,** because
   that is what wave 12's `surrogate()` did for every tag except voynich. Only ZL3b
   ever had the real-layout generator.
4. **A generated text gets labels the same way its source corpus does:** its own
   generated pages for ZL3b, arithmetic blocks elsewhere. Anything else would have run
   the section and page rungs on labels the text does not have.
5. **"At the floor" is defined here as an excess within two standard errors of zero,**
   because wave 12 never defined it. The generator fails that test by a factor of four.
6. **The form split is recomputed on each generated text's own types at cmin 5,** as it
   is for every corpus. The generator's inventory is 641 types against the manuscript's
   613, and its attested pair table is smaller: 194 pairs and 1,496 tokens of mass
   against 330 and 3,010.
7. **200 surrogate nulls for the chain, 40 for the cross-corpus pass and the seeds.**
   Wave 17 used 40. The 40-pass is stored beside the 200-pass for the chain and the two
   agree to under 0.01 bits.

## 9. Limits

- **The generator fitted to the manuscript is the best-fitting generator in the set.**
  It is built from the manuscript's own measured laws, so a high retention on ZL3b is
  partly the fit and not the text. That cuts against the reading in section 4 and it is
  the main reason the arm cannot carry an inference about the manuscript in either
  direction: the comparison is between a model fitted to its target and models fitted
  to other texts.
- **The generator's pair table is smaller than the manuscript's.** 194 attested pairs
  against 330, 1,496 tokens of mass against 3,010. The statistic is per attested token,
  so the levels are comparable, but the generator's number rests on fewer pairs.
- **One generator draw per corpus in the cross-corpus frame.** The seed spread is
  measured on the two manuscript arms only, so the real corpora's ratios carry a width
  this lane does not report.
- **The threshold is a choice and it moves the ratio.** 2.84 at thr 3, 2.86 at thr 5,
  2.05 at thr 10. The wave's convention is 5 and the number belongs to it.
- **24 real corpora is the whole comparison set**, chosen for register, including two
  German novels and one corpus at a fifth of the size. A different set moves the range.
- **Nothing here says what a word means.** The lane measures how much of one statistic
  a form-law nonsense text reproduces, and how that share compares across texts. A weak
  broad lift that a form table reproduces a third of is consistent with a fixed
  lexicon, with formulaic repetition, and with a cipher whose table is positional. The
  branch still cannot separate those.

## 10. Files and reproduction

```
wave18/rulegen/
├── README.md                    this report
├── code/
│   ├── w18alib.py               the generator with its labels, wave 12's E, the
│   │                            ratio and retention statistics
│   ├── w18arun.py               the six experiments and the tables
│   └── run.sh                   the whole lane, in order
├── data/
│   ├── e01_reproduce.json       published against exact E, both arms, both
│   │                            transcriptions, and the zero-expectation buckets
│   ├── e02_chain.json           the five rungs, both arms, 200 and 40 nulls
│   ├── e03_cross.json           every corpus's own generator, iid and line, with
│   │                            ratios, retention and the inventory-size control
│   ├── e04_seeds.json           eight generator seeds on ZL3b, four on IT2a
│   ├── e05_controls.json        threshold, distance, form class, line geometry
│   └── e06_withdraw.json        the sentences, with the number that forces each
└── tables/
    ├── t01_reproduce.csv
    ├── t02_chain.csv
    ├── t03_cross.csv
    ├── t04_seeds.csv
    └── t05_controls.csv
```

```bash
cd labs/instinct/wave18/rulegen/code
python3 w18arun.py e01        # reproduction and the exact E, about 15 s
python3 w18arun.py e02        # the chain, both arms, about 60 s
python3 w18arun.py e03 0 26   # the cross-corpus frame, about 2 min, resumes
python3 w18arun.py e03s       # the ratio summary, from e03
python3 w18arun.py e04        # the seeds, about 45 s
python3 w18arun.py e05        # the controls, about 55 s
python3 w18arun.py e06        # the withdrawal list
python3 w18arun.py t          # every CSV table, from the data files
```

Every experiment resumes: a corpus already in the file is skipped. Python 3.10, numpy,
no other dependency. The corpora, the parse, the form split and the generator are wave
12's and wave 4's through `w12lib`; the exact expectations, the rungs, the shuffles and
the statistic are wave 17 lane B's through `w17blib`. Nothing is re-implemented and no
earlier number is recomputed except the one this lane is about.
