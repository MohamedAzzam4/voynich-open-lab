# Wave 14 lane A: the boundary form term

One lane, one question. Wave 12 showed that an 8x8 table of P(onset class | the
previous word's final glyph) closes 70 per cent of the in-line mutual information
and 88 per cent of the sandhi gap, and wave 13 concluded from two larger MI
values that the table was coarse rather than wrong. This lane builds the finer
table, says where its ceiling is, tests whether the collocation filter is what
makes the sandhi look line-scoped, and states what is still open.

Bottom line in nine sentences.

1. **Wave 13's two numbers are withdrawn, and the error is definitional.** "The
   same MI on two-glyph contexts is 0.546 and on three-glyph contexts 1.49" is
   the diagonal of a grid in which the context width *and* the output width both
   grow. Widening only the context gives 0.342 and 0.494 raw, 0.284 and 0.311
   permutation-corrected, and 0.240 and 0.244 under five-fold cross-validation.
   The 0.546 and 1.49 reproduce exactly as `ctx2->first2` and `ctx3->first3`, on
   both transcriptions.
2. **Wave 12's table was limited by its alphabet, not by its context.** The MI
   between the final glyph and the 8-class onset is 0.229, so no 8-class output
   can reach the corpus's 0.261. And the one class the mechanism left
   unconstrained is `x`, the 15-glyph tail that carries 14 per cent of onsets,
   which is how S4 lands at 0.182.
3. **With the actual first glyph as the output and one glyph of context, the
   term nearly closes.** A generated corpus gives in-line MI 0.211 against 0.261
   (81 per cent) and the sandhi gap 0.363 against 0.401 (91 per cent); five-fold
   cross-validated, the table carries 0.228 bits about lines it was not estimated
   on, against a bias-corrected corpus value of 0.250 (91 per cent).
4. **More context is real information and does not reach the statistic.** The
   cross-validated information rises 0.228, 0.240, 0.244 for one, two and three
   glyphs, while the generated MI *falls*, 0.211, 0.204, 0.197: the extra context
   is information about the second glyph, and the character model's word-internal
   distribution is where it is lost.
5. **The ceiling is 0.250, and a finite table's price is the smoothing.** No
   table conditioned on the previous word's end can exceed the corpus's own
   bias-corrected 0.250; the whole previous word, at 4,153 cells and five pairs
   per cell, gives 0.283, and that is a lexicon rather than a form table. The
   honest table delivers 0.21 to 0.24 of it, and the remainder is estimation cost.
   An under-smoothed table reproduces 0.2609 to the digit, and that is the trap
   rather than the closure: MI measured on generated text is a property of the
   model, not of its accuracy.
6. **The sandhi's line-scope needs no collocation filter.** Pairing the real
   line-final words with the real line-initial words at random gives a cross-line
   gap of -0.000 +/- 0.042 and a cross MI of 0.052 +/- 0.005; the corpus's 0.054
   and 0.071 are 1.3 and 4 standard deviations above that. The line-scope is the
   absence of the term across the break, not an avoidance of it.
7. **The collocation filter does not do the work wave 10 gave it.** On the real
   token stream, breaks from position and form carry the cross-line gap at 0.337;
   adding the pair count takes it to 0.304, against the corpus's 0.054. The
   gradient in the break rate by pair count is real (0.124, 0.052, 0.037, 0.015,
   0.000) and the `-y` to `qo-` boundary is broken at 4.5 per cent against a base
   rate of 10.3 per cent, but a rule that reads the pair count cannot turn 0.337
   into 0.054.
8. **The form table is line-scoped by construction, and applying it across the
   break breaks the line layer.** With the table applied to line-initial words as
   well, the cross-line gap goes to 0.330 and the line-initial gallows rate
   collapses from 0.241 to 0.056, because the prefix overrides the opening
   vocabulary. The term belongs to the in-line joint and stops at the break.
9. **What is left is five things, and none of them is the boundary.** The type
   inventory (5,746 against 4,823, hapax 0.735 against 0.682), the content of the
   phrase stock (0 or 1 of 110 types), the line-length serial correlation within a
   page (0.344 against 0.00 in every joint model), the word-length distribution
   (line character cv 0.277 against 0.33) and the distributional signal wave 12
   lane B measured (unrelated collocation 1.68 bits against 2.69 to 11.20 in real
   corpora).

Nothing here is a decipherment. No number here says what a word means.

---

## 1. The instrument

Imported, not re-implemented: wave 10's parse, Currier B corpus, class cut, MI
with its permutation null and the boundary rows; wave 11's `-m` law, form keys
and logistic hazard; wave 12's character word model, width hazard, joint
generator and measurement battery; wave 13's corpus with quire labels and its
trigram machinery.

The corpus reproduces to the digit: 2,467 lines, 23,143 tokens, 4,823 types,
line-final baseline 0.1066, 803 class types, coverage 0.5184, in-line MI 0.2609,
cross-line MI 0.0707, sandhi gap 0.4006 in-line and 0.0540 across the break.
IT2a at its own 22,822 tokens and 4,820 types: MI 0.2448, sandhi 0.3986 and
0.0649.

Three new instruments, all stated with their definitions.

**The context ladder.** MI between the last *k* glyphs of the left word and the
first glyph of the right word, for k = 1 to 4, with the permutation null at each
width. A merged-glyph context is left-padded with a start marker so that a word
shorter than *k* keeps its own key.

**The form table.** P(first glyph of the right word | the last *k* glyphs of the
left word), as a chain of empirical tables mixed by Jelinek-Mercer weights that
are fitted by five-fold cross-validation over lines and on nothing the corpus is
scored on. `model_joint` computes the MI and the sandhi gap the table's own joint
asserts at the corpus's context distribution, which is what a generated corpus
will show; `cv_table` computes the conditional log-loss on held-out lines, which
is what the table delivers.

**The output decomposition.** MI from the final glyph to the 8-class onset (the
ceiling of wave 12's alphabet), to the first glyph under a uniform draw inside
the class (what S4's prefix machinery actually does), and to the first glyph
itself.

## 2. The ladder, and the withdrawal of wave 13's two numbers

`data/e01_instrument.json`, `tables/t01_ladder.csv`.

| measure | raw | permutation-corrected | null | cells | pairs/cell |
|---|---:|---:|---:|---:|---:|
| ctx1 -> first glyph | **0.2609** | 0.2496 | 0.0112 | 24 | 861 |
| ctx2 -> first glyph | 0.3424 | 0.2835 | 0.0588 | 174 | 119 |
| ctx3 -> first glyph | 0.4942 | 0.3108 | 0.1834 | 620 | 33 |
| ctx4 -> first glyph | 0.7077 | 0.3186 | 0.3891 | 1,497 | 14 |
| last glyph -> first 2 | 0.3425 | 0.2787 | 0.0638 | - | - |
| last glyph -> first 3 | 0.4657 | 0.2854 | 0.1803 | - | - |
| last glyph -> onset class | 0.2294 | 0.2240 | - | 8 | - |
| previous word -> first glyph | 1.1676 | 0.2825 | - | 4,153 | 5.0 |

The grid, in which wave 13's two numbers are the diagonal:

| context \ output | first 1 | first 2 | first 3 |
|---|---:|---:|---:|
| last 1 | **0.261** | 0.343 | 0.466 |
| last 2 | 0.342 | **0.546** | 0.841 |
| last 3 | 0.494 | 0.915 | **1.493** |

IT2a gives 0.2448 / 0.5029 / 1.4764 on the same diagonal, so the identity is not
a property of one transcription.

Two readings.

**The fine-context MI is mostly plug-in bias.** At k = 4 the permutation null is
0.389 bits against an observed 0.708, and the corrected value 0.319 is barely
above the k = 1 value of 0.250. Cross-validation says the same more sharply: a
table at k = 4 carries 0.244 bits about new text against 0.228 at k = 1, so two
to three extra glyphs of context are worth 0.012 to 0.016 bits, not the 0.23 the
raw ladder suggests. Wave 13's inference from 0.546 and 1.49 was drawn from a
statistic that mostly measures how many cells the sample can fill.

**The ceiling of the whole family is 0.250 to 0.283.** The 8-class alphabet caps
MI at 0.229; the exact first glyph at 0.261 (0.250 corrected); the whole previous
word, which is a lexicon rather than a form table, at 0.283 corrected with five
pairs per cell. So the boundary form term has at most 0.03 bits of headroom above
the corpus's own bias-corrected value, and that headroom is bought by conditioning
on word identities.

## 3. The table, held out

`data/e02_tables.json`, `tables/t02_table.csv`, `tables/t02_sweep.csv`.

Five-fold cross-validation over lines, weights chosen per fold, then refitted on
the whole corpus. H(first glyph) is 3.2119 bits.

| k | weights | CV log-loss (bits) | CV MI | model MI | model sandhi gap | cells |
|---|---|---:|---:|---:|---:|---:|
| 1 | 0.9 | 2.9838 | **0.228** | 0.208 | 0.360 | 24 |
| 2 | 0.8 / 0.4 | 2.9715 | 0.240 | 0.199 | 0.352 | 174 |
| 3 | 0.9 / 0.2 / 0.2 | 2.9682 | 0.244 | 0.226 | 0.375 | 620 |
| 4 | 0.9 / 0.3 / 0.1 / 0.05 | 2.9678 | 0.244 | 0.228 | 0.376 | 1,497 |

"CV MI" is what the table knows about lines it was not estimated on. "Model MI"
and "model sandhi gap" are what its own joint asserts, which is what a generated
corpus will show. They differ by the smoothing, and the difference is the point
of section 5.

## 4. Generation: what closes and what does not

`data/e03_generate.json`, `tables/t03_models.csv`. Two replications each on the
character machine, so the comparison with S2 and S4 is like for like: same three
position vocabularies, same width hazard, same battery.

| model | MI1 | MI2 | sandhi in | sandhi cross | types | hapax | lf `-m` | li gallows | coverage | len-pos | char cv | rep3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **REAL** | **.261** | **.342** | **.401** | **.054** | **4823** | **.682** | **.181** | **.241** | **.518** | **1.664** | **.277** | **110** |
| S4 (wave 12) | .182 | .223 | .355 | .018 | 5605 | .738 | .169 | .238 | .496 | 1.203 | .328 | 42 |
| F1, one glyph | **.211** | .256 | **.363** | -.002 | 5762 | .734 | .172 | .232 | .499 | 1.202 | .333 | 30 |
| F2, two glyphs | .204 | **.262** | .349 | -.044 | 5746 | .735 | .174 | .235 | .492 | 1.234 | .330 | 32 |
| F3, three glyphs | .197 | .251 | .342 | .002 | 5703 | .737 | .174 | .246 | .489 | 1.206 | .329 | 34 |
| F2, held out | .203 | .262 | .351 | -.020 | 5733 | .728 | .173 | .233 | .486 | 1.251 | .329 | 34 |
| F2, table across the break | .199 | .255 | .347 | **.330** | 5642 | .735 | .174 | **.056** | .497 | 1.241 | .332 | 36 |

Read by column.

**The first glyph as the output is worth 0.029 bits.** S4's 0.182 and F1's 0.211
differ only in the output alphabet and the within-class draw, and the corpus's
own 8-class ceiling is 0.229, so S4 was at 79 per cent of what its alphabet
allowed. The uniform draw inside the class costs almost nothing in theory (0.227
against 0.229); the loss is the `x` class, the 15-glyph tail that carries 14 per
cent of the onsets and got an empty prefix, so those words were unconstrained;
unconstraining 14 per cent of the contexts costs about 0.14 x 0.26 = 0.037 bits,
which is the bulk of S4's remaining gap.

**The generated MI does not rise with the context width, and the CV information
does.** F1, F2 and F3 give 0.211, 0.204 and 0.197 while the CV information rises
0.228, 0.240, 0.244. A table conditioned on three glyphs asserts 0.226 bits at
the corpus's context distribution, but the character model's words do not have
the corpus's distribution over three-glyph contexts, so the assertion is not
realised. Conditioning on the last glyph is where the form term is stable; the
extra context is information about the second glyph, which this machine cannot
use.

**The table's cost is the length-position ratio, and it is inherited.** Every
model here, S4 included, drops the length-position ratio from 1.664 to 1.20,
because prefixing a word with a chosen first glyph distorts its length. That is a
defect of the mechanism rather than of the term, it is present in wave 12's S4 at
1.203, and it is the second item in the open list.

**Everything else holds.** The line layer, the `-m` law (0.802, 0.794, 0.801 for
F1 to F3 against 0.808), the class, the coverage, the width and the doubleton
share are where S2 and S4 had them, so the finer table buys the boundary term
without paying for it elsewhere.

## 5. The ceiling, and the trap of an under-smoothed table

The smoothing sweep at one glyph of context (`tables/t02_sweep.csv`):

| weight on the context | CV log-loss | CV MI | model MI | model sandhi gap |
|---|---:|---:|---:|---:|
| 0.50 | 3.0359 | 0.176 | 0.065 | 0.200 |
| 0.70 | 2.9997 | 0.212 | 0.125 | 0.280 |
| 0.85 | 2.9852 | 0.227 | 0.185 | 0.340 |
| **0.90** | **2.9838** | **0.228** | 0.208 | 0.360 |
| 0.95 | 2.9856 | 0.226 | 0.234 | 0.380 |
| 0.98 | 2.9905 | 0.221 | 0.250 | 0.392 |
| 1.00 | 3.1027 | 0.109 | **0.261** | **0.400** |

The maximum-likelihood table, with no smoothing at all, reproduces the corpus's
MI and sandhi gap to three decimals, and it is the worst model in the table on
held-out text (3.10 bits against 2.98) because 0.4 per cent of held-out pairs
fall in a cell their fold does not contain, and a zero there costs the fold more
than every other cell earns it. That is the trap this lane had to avoid: **MI measured on generated text
is a property of the model, not of its accuracy**, so a boundary term can be made
to "close" by fitting it harder. The defensible closure is the one at the
cross-validated optimum, and it is 0.228 bits of information, a generated MI of
0.211 and a sandhi gap of 0.363.

Where the ceiling is, then, in three statements. The corpus's 0.261 contains
0.011 bits of plug-in bias, so the target is 0.250. A table conditioned on the
previous word's end can reach 0.250 and no more, whatever its context width,
because that is the information the previous word's end carries. The table built
here delivers 0.228 of it on new text (91 per cent) and 0.211 in a generated
corpus (84 per cent), and the remaining 0.02 to 0.04 bits is the price of
smoothing 24 contexts out of 20,676 pairs, not a missing mechanism. The only way
past it is to condition on word identities, which is 0.283 bits and a lexicon.

## 6. The line-scope: the collocation filter does not do the work

`data/e05_collocation.json`, `tables/t04_collocation.csv`.

The corpus's sandhi profile is a gap of 0.401 inside the line and 0.054 across
the break. Wave 10 attributed the collapse to the writer not breaking inside
collocations. Three tests.

**The null.** Pair the real line-final words with the real line-initial words at
random, 200 times:

| | corpus | independent line starts |
|---|---:|---:|
| cross-line sandhi gap | 0.054 | **-0.000 +/- 0.042** |
| cross-line MI | 0.071 | **0.052 +/- 0.005** |

The gap is 1.3 standard deviations above the null and the MI is four. So the
line-scope is what the two marginal distributions do when the term is absent
across the break: the line-final word ends in `-y` 42 per cent of the time
whatever follows, and the line-initial word is drawn from the opening vocabulary.
There is a weak real cross-break association left (0.019 bits above the null), and
it is not the sandhi.

**The filter.** Breaks generated on the real token stream, per page:

| break model | sandhi in | sandhi cross | cross MI |
|---|---:|---:|---:|
| position only | .375 | .373 | .281 |
| form only | .383 | .313 | .197 |
| position + form | .382 | .337 | .214 |
| position + form + pair count | .385 | **.304** | .203 |
| **corpus** | **.401** | **.054** | **.071** |

The pair-count rule moves the cross gap from 0.337 to 0.304, one tenth of the
distance to 0.054. The gradient it is fitted to is real (break rate 0.124, 0.052,
0.037, 0.015, 0.000 across the pair-count bands, reproduced here to the digit),
and the `-y` to `qo-` boundary is broken at 4.5 per cent against a base rate of
10.3 per cent. But the avoidance is far too weak to produce the collapse, and
wave 10's sentence "the collocation rule, not a line-scoped sandhi, is why the
sandhi looks line-scoped" is not supported by the sandhi gap. What the rule does
explain is the shape of the break-rate gradient, which is a different claim about
a different measurement.

**The joint machine.** With the corpus's own position vocabularies, the form
table and the pair-count break rule together:

| model | sandhi in | sandhi cross | MI in | MI cross | tok sd |
|---|---:|---:|---:|---:|---:|
| form table, no filter | .359 | .031 | .215 | .045 | 2.83 |
| + hard filter (no break inside pairs seen 21+ times) | .358 | .036 | .214 | .047 | 2.84 |
| + graded filter (the fitted pair coefficient) | .348 | -.011 | .208 | .064 | 2.56 |
| **corpus** | **.401** | **.054** | **.261** | **.071** | **2.68** |

All three land inside the null band on the cross gap, and the filter changes
nothing that matters. The cross gap in the joint machine is right because the
form table is not applied at line starts, which is the mechanism the corpus
shows: the term is a property of the in-line joint. Applying it across the break
(F2_cross) puts the cross gap at 0.330 and destroys the line-initial gallows rate,
0.056 against 0.241, because the prefix overrides the opening vocabulary.

So the answer to the brief's question 2 is neither of its two options. The form
table does not reach the line-scope and neither does the collocation filter: the
line-scope is the line boundary itself, and the number that shows it is the null
of independent line starts, not a mechanism inside the line.

## 7. The second transcription

`data/e06_it2a.json`. IT2a, 22,822 tokens, 4,820 types.

| | ZL3b | IT2a |
|---|---:|---:|
| in-line MI, ctx1 | .2609 | .2448 |
| in-line MI, ctx2 / ctx3 | .3424 / .4942 | .3170 / .4709 |
| grid diagonal | .2609 / .5457 / 1.4928 | .2448 / .5029 / 1.4764 |
| 8-class ceiling | .2294 | .2169 |
| sandhi in / cross | .4006 / .0540 | .3986 / .0649 |
| F1 generated MI1 | .2113 | .1970 |
| F1 generated sandhi in | .3626 | .3485 |
| pair-count break rule, cross gap | .304 | .308 |
| corpus cross gap | .054 | .065 |

Every qualitative statement replicates: the diagonal identity, the alphabet
ceiling, the closure at one glyph of context, the failure of the collocation
filter. The generated MI is 3 points lower on IT2a and the corpus's own value is
1.6 points lower, so the fraction closed is the same (81 per cent against 80).

## 8. What is still open

`data/e07_open.json`. The shortest list, each item with the number that shows it
is open, after this lane and wave 13.

| open | corpus | best model | source |
|---|---:|---:|---|
| the type inventory and the hapax share | 4,823 / .682 | 5,746 / .735 (F2) | this lane |
| the content of the phrase stock | 110 types | 0 or 1 of 110 | wave 13 lane B |
| the line-length serial correlation in a page | r = .344 (null .222, z 7.2) | r = -.02 to .00 | this lane, wave 11 |
| the word-length distribution (line character cv) | .277 | .330 (F2) | this lane |
| the length-position ratio under a form table | 1.664 | 1.20 (every arm, S4 included) | this lane, wave 12 |
| the distributional signal beyond form | 1.68 bits unrelated collocation | real range 2.69 to 11.20 | wave 12 lane B |

And what this wave closes, for the index: the line layer (wave 12), the
section-scale clustering and the doubleton share (wave 13 lane A), the phrase
count (wave 13 lane B), the boundary form term (this lane: 81 per cent of the
measured MI, 91 per cent of the bias-corrected information, 91 per cent of the
sandhi gap) and the sandhi's line-scope (this lane: it is the line boundary, and
the corpus value is inside the independent-line-start null).

## 9. What this lane withdraws, and what it does not claim

1. **Withdrawn: wave 13's 0.546 and 1.49.** They are `ctx2->first2` and
   `ctx3->first3`, not the same statistic at a wider context. The corrected
   ladder is 0.261, 0.342, 0.494 raw and 0.228, 0.240, 0.244 cross-validated.
2. **Withdrawn: wave 10's "the collocation rule is why the sandhi looks
   line-scoped".** The rule moves the cross-line gap from 0.337 to 0.304 against
   0.054, and the corpus's gap is inside the null of independent line starts. The
   rule's own gradient stands; its role in the sandhi does not.
3. **Corrected: wave 12's reading of the 8x8 table as "coarse rather than
   wrong".** The alphabet is the binding constraint (ceiling 0.229), and the
   unconstrained 15-glyph `x` class, 14 per cent of onsets, is the rest of the
   gap.
4. **Not claimed: that the boundary term is closed to the digit.** It is 81 per
   cent of the measured MI and 91 per cent of the bias-corrected information; the
   residual is smoothing cost, and it can be made to vanish only by an
   under-smoothed table that is worse on held-out text.
5. **Not claimed: that a 2- or 3-glyph table is an improvement.** It carries
   0.012 to 0.016 more information and generates less MI on this machine.
6. **Not claimed: that the phrase stock or the inventory are reachable here.**
   They are untouched by the boundary term.

## 10. Limits

- **Currier B prose only**, 2,467 lines and 23,143 tokens, as the whole branch is.
- **20,676 in-line pairs.** The 24-cell table has 861 pairs per context, which is
  why one glyph of context is well estimated and three is not (33 per cell).
- **The prefix mechanism is a compromise.** A form table over a character model
  can only impose the first glyph by prefixing, which costs the length-position
  ratio (1.20 against 1.66). A word-table machine would not pay that, and wave
  13's P0 is the place to try it.
- **The cross-validated MI is a cross-entropy functional, not a sample MI.** It
  measures what the table knows about new text; the model MI measures what its own
  joint asserts. Both are reported because a generated corpus shows the second and
  the branch's 0.261 is an estimate of the first.
- **The independent-line-start null keeps the real line lengths and the real word
  order inside lines.** It tests the cross-break joint only, which is what the
  sandhi's line-scope is about.
- Nothing here is a decipherment.

## 11. Files and reproduction

```
wave14/boundary/
├── README.md                 this report
├── code/
│   ├── w14lib.py             the context ladder, the interpolated table, the
│   │                         cross-validation, the model joint, the generator
│   └── w14run.py             the experiments
├── data/
│   ├── e01_instrument.json   corpus, the ladder, the grid, the ceilings
│   ├── e02_tables.json       the table per width, the sweep, the decomposition
│   ├── e03_generate.json     S4, F1, F2, F3, held out, across the break
│   ├── e04_oracle.json       the same table on the corpus's own vocabulary
│   ├── e05_collocation.json  the null, the break rules, the joint instrument
│   ├── e06_it2a.json         the second transcription
│   └── e07_open.json         the open list
└── tables/
    ├── t01_ladder.csv        the MI ladder, both transcriptions
    ├── t02_table.csv         the table per context width
    ├── t02_sweep.csv         the smoothing sweep
    ├── t03_models.csv        the generation score table
    └── t04_collocation.csv   the break rules and the joint instrument
```

```bash
cd labs/instinct/wave14/boundary/code
python3 w14run.py instrument    # ~40 s, both transcriptions
python3 w14run.py tables        # ~40 s
python3 w14run.py generate      # ~45 s, six models, two replications
python3 w14run.py oracle        # ~10 s
python3 w14run.py collocation   # ~30 s
python3 w14run.py it2a          # ~30 s
python3 w14run.py open          # ~1 s
```

Python 3.10, numpy and scipy. The parse, corpus, class cut, MI, permutation null
and boundary rows come from `wave10/linebreak/code/w10lib.py`; the form keys, `-m`
law and logistic hazard from `wave11/lookahead/code/w11lib.py`; the character
word model, width hazard, joint generator and battery from
`wave12/joint/code/w12lib.py`; the quire labels from
`wave13/wordterm/code/w13lib.py`. Nothing is re-implemented except the context
ladder, the table, its cross-validation and the generation variants this lane
adds.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi)
and to the Beinecke Rare Book and Manuscript Library, Yale University, which
holds MS 408. Page images are not redistributed here.
