# Wave 19 lane A: the residual and the character-level disagreement are two different things

Wave 16 left the 1.06 to 1.20 residual open: fitted on its own held-out pages, the
character machine lands B 1.11, S 1.14, H 1.06 and T 1.20 of the real type count,
and nothing in the branch said why a section-fitted model is 6 to 20 per cent over.
Wave 17 left a disagreement open: on the word measure section B is ordinary at its
own size, eleven of 28 real corpora at or below it, and on the character measure
its next-glyph breadth is 1.63 bits at order four and 0.83 at order one against
2.33 to 2.88 and 1.09 to 1.19 in every real corpus.

The question this lane was given is whether those are one phenomenon or two. The
answer is that they are two, and the test that separates them is the same test that
closes the first one: run the branch's own instrument on 28 real corpora. The
residual is not the character model's over-production. It is a text measurement,
and the manuscript sits at the bottom of a real range that runs 1.24 to 3.13. The
breadth is a text measurement too, but it belongs to the corpus and not to B. And
across real texts the two move in opposite directions, so no one mechanism produces
both.

Everything is offline, Python 3, numpy and scipy, importing wave 10's parse and
corpus, wave 12's character model and weights, wave 15's instrument, page budgets
and length control, wave 16's section slicing, fits and breadth measure, and wave
17's 28 real corpora and paginator. Nothing is re-implemented except the
comparisons below.

Nothing here is a decipherment. No number here says what a word means.

---

## Bottom line in nine sentences

1. **The residual is not the instrument's.** Fitted on its own even pages and
   generating its odd pages, a real corpus over-produces its own held-out type
   count by **1.24 to 3.13**, mean 1.75, on all 28 corpora. The manuscript's four
   sections give **1.05 to 1.26**, and no real corpus is at or below B, S or H
   (`data/e03_real.json`).
2. **At a matched held-out inventory the separation needs no regression.** Where
   a real corpus's odd pages hold 673 to 932 types it gives 1.82 to 2.82; B's hold
   848 and give 1.11, H's 769 and give 1.05 (`tables/t04_matched.csv`).
3. **What the residual measures is the novel-form share.** The generated stream's
   share of forms the text never uses is **0.17 to 0.33** in the manuscript's
   sections and **0.42 to 0.77** in all 28 real corpora, no overlap. Across the 28,
   the generated type count is predicted by that share at **R² 0.825**
   (`data/e03_real.json`).
4. **The breadth belongs to the corpus, not to section B.** At order four the
   manuscript's five sections run **1.53 to 1.88** and the 28 real corpora **2.33
   to 2.78**; at order one 0.82 to 0.88 against 1.08 to 1.19. Zero of 28 corpora
   is below any section, and B is not the extreme of its own corpus: C is at 1.53
   (`data/e01_sections.json`).
5. **The two numbers move in opposite directions across real texts.** Across the
   28, the residual falls as breadth rises, **R² 0.645, slope −3.30, Spearman
   −0.87**, and it holds inside English (R² 0.51, ρ 0.71) and inside Latin (R²
   0.90, ρ 0.93) (`data/e03_real.json`).
6. **So the manuscript sits off that relation at both ends.** It has the narrowest
   breadth of all 33 objects and the lowest residual of 32 of them, which no
   monotone extension of the real relation reaches. Two numbers that order texts
   oppositely are not one phenomenon (`data/e03_real.json`).
7. **The alphabet is not the cause of either.** Merging a real corpus's 36 symbols
   into 21 moves its breadth 2.406 to 2.405 and its residual 3.13 to 3.19; merging
   Latin's 23 into 14 moves them 2.745 to 2.703 and 1.279 to 1.276
   (`data/e04_alphabet.json`).
8. **The word-versus-character disagreement is not a contradiction.** A stream
   generated from the manuscript's own character model, at B's size and page
   budgets, lands at **0.841 to 0.855** types per token at 100 on the word measure,
   inside the real range of 0.547 to 0.903, and at **1.835 to 1.867** bits of
   breadth, outside the real range of 2.33 to 2.78. One process, both numbers
   (`data/e05_generated.json`).
9. **Wave 16's pooled 1.52 is not an extreme either.** The same pooled arm on 25
   real corpora gives **1.20 to 3.10**, mean 1.94, and 5 of the 25 are at or below
   1.52. The model misses every text by more than it misses B
   (`data/e03_real.json`).

Three sentences in waves 16 and 17 are withdrawn below, and one open item closes.
What the lane does not do is separate any of this from the transcription, and that
is now the first thing on the list rather than the last.

---

## 1. The instrument, the protocol, and what is being compared

Imported, not re-implemented: wave 10's parse and Currier B corpus (2,467 lines,
23,143 tokens, 4,823 types, 82 pages, 5 sections), wave 12's three
position-conditioned character models with the held-out Jelinek-Mercer weights
(0, 0.2, 0.2, 0.4, 0.2) and its two-parameter width hazard, wave 15's
`fit_instrument`, page budgets and length control, wave 16's `section_rows`,
`split_pages`, `fit_and_generate`, `grammar_breadth` and `novel_share`, and wave
17's 28 real corpora at B's size, its paginator and its page measure.

**The protocol is wave 17's, so that one paginator serves everything.** Every
object is cut to 6,259 tokens and paginated at 329 tokens a page, 19 pages. Even
pages train, odd pages are generated at their own token and page budgets, three
replications at seeds 15, 116 and 217. The type ratio is generated types over the
odd pages' real types. The manuscript's sections are reported twice: on their own
pages, which is wave 16's protocol and the reproduction check, and on the common
paginator, which is the comparison.

The five arms, all on the same training split:

| arm | fitted on | weights |
|---|---|---|
| `own_in` | the whole object | wave 12's |
| `own_held` | its even pages | wave 12's |
| `own_held_len` | its even pages, corpus's own word lengths imposed | wave 12's |
| `own_held_tuned` | its even pages | re-tuned on its own training pages |
| `pooled` | another corpus or a language mixture | wave 12's |

The tuned arm exists because wave 12's weights were tuned on the manuscript, and
applying them unchanged to English is not a null for English. The pooled arm is
wave 16's third column: for a real corpus the analogue of "every page except the
test pages" is the other corpora of its own language at B's size, capped at 23,143
tokens, which is the size of wave 16's 20,207-token pooled training set. Spanish,
Arabic and Hebrew have one corpus each in the set and get no pooled arm.

**The reproduction check passes.** On its own pages section B gives 1.112 against
wave 16's 1.113, S 1.128 against 1.14, H 1.053 against 1.06 and T 1.259 against
1.20 (`data/e01_sections.json`). The two sections that move do so because this lane
runs three replications where wave 16 ran two, and T is the one section whose
held-out half is two pages: its replication sd is 11.5 types on 431, so T's 1.20
and 1.26 are the same number read twice. Everything below that depends on T is
reported with that caveat.

---

## 2. The null first: 28 real corpora through the same instrument

`data/e03_real.json`, `tables/e03_real.csv`. Every real corpus at 6,259 tokens,
19 pages of 329, even pages train, odd pages generate. Sorted by the residual:

| corpus | held-out types | generated | ratio | novel share | breadth o4 |
|---|---|---|---|---|---|
| `arabic` | 1,583 | 1,959 | **1.237** | 0.509 | 2.778 |
| `latin_agri` | 1,827 | 2,335 | 1.278 | 0.758 | 2.681 |
| `latin_nat` | 1,821 | 2,329 | 1.279 | 0.770 | 2.745 |
| `hebrew` | 1,355 | 1,747 | 1.289 | 0.449 | 2.673 |
| `latin_plin_ep` | 1,705 | 2,229 | 1.307 | 0.746 | 2.698 |
| `latin_caesar` | 1,589 | 2,186 | 1.376 | 0.758 | 2.611 |
| `latin_arch` | 1,443 | 2,022 | 1.401 | 0.674 | 2.575 |
| `english_index` | 1,256 | 1,806 | 1.438 | 0.577 | 2.608 |
| `spanish` | 1,046 | 1,604 | 1.533 | 0.523 | 2.533 |
| `italian` | 1,078 | 1,662 | 1.541 | 0.516 | 2.558 |
| `german_effi` | 1,165 | 1,799 | 1.544 | 0.598 | 2.468 |
| `german_pharm` | 1,278 | 2,072 | 1.621 | 0.664 | 2.584 |
| `english_recipes2` | 1,010 | 1,689 | 1.673 | 0.547 | 2.506 |
| `english_law` | 966 | 1,647 | 1.705 | 0.525 | 2.510 |
| `italian_recipes` | 1,005 | 1,716 | 1.707 | 0.566 | 2.460 |
| `german_prozess` | 1,081 | 1,903 | 1.760 | 0.648 | 2.484 |
| `english_herbal` | 888 | 1,617 | 1.821 | 0.541 | 2.516 |
| `english_imitation` | 859 | 1,602 | 1.865 | 0.538 | 2.480 |
| `english_pp` | 894 | 1,684 | 1.883 | 0.559 | 2.550 |
| `english_catalogue` | 911 | 1,722 | 1.890 | 0.535 | 2.586 |
| `latin_conf` | 1,036 | 1,974 | 1.905 | 0.663 | 2.494 |
| `english_med` | 892 | 1,713 | 1.920 | 0.573 | 2.505 |
| `english_prayer` | 673 | 1,293 | 1.921 | 0.417 | 2.453 |
| `latin_law` | 1,033 | 2,016 | 1.952 | 0.678 | 2.465 |
| `english_tech` | 780 | 1,579 | 2.025 | 0.542 | 2.453 |
| `latin_recipes` | 932 | 2,047 | 2.197 | 0.716 | 2.395 |
| `german_recipes` | 693 | 1,951 | **2.815** | 0.684 | 2.332 |
| `english_recipes` | 568 | 1,779 | **3.133** | 0.604 | 2.406 |

The distribution: mean 1.751, sd 0.428, 10th percentile 1.286, 90th 2.076.

The other arms, as distributions over the same 28:

| arm | n | min | mean | max |
|---|---|---|---|---|
| `own_held` | 28 | 1.237 | 1.751 | 3.133 |
| `own_held_len` | 28 | 1.273 | 1.823 | 3.280 |
| `own_held_tuned` | 28 | 1.307 | 1.942 | 3.523 |
| `own_in` | 28 | 1.344 | 2.056 | 3.591 |
| `pooled` | 25 | 1.200 | 1.940 | 3.102 |

Two things follow before any manuscript number is read. The residual is not a
constant of the instrument: it runs over a factor of 2.5 across real texts, so a
single value is a property of the text and not of the machinery. And the arm that
matters least is the tuned one: re-tuning the weights on each corpus raises the
mean from 1.75 to 1.94 and does not compress the range, so the spread is not a
weight-calibration artefact.

The length control moves the mean by 0.07 and the range not at all, which is wave
15's result confirmed at corpus level: the length tail is real and small.

---

## 3. The residual is not the character model's over-production

`data/e01_sections.json`, `tables/e01_sections.csv`. The manuscript's sections,
both protocols:

| section | tokens | types | own pages | common paginator | length-controlled | tuned weights | breadth o4 | breadth o1 |
|---|---|---|---|---|---|---|---|---|
| **B** | 6,259 | 1,403 | **1.112** | 1.098 | 1.073 | 1.127 | **1.608** | **0.821** |
| S | 10,889 | 3,087 | 1.128 | 1.067 | 1.109 | 1.132 | 1.839 | 0.867 |
| H | 3,476 | 1,327 | **1.053** | 1.075 | 1.045 | 1.480 | 1.878 | 0.883 |
| T | 2,081 | 854 | 1.259 | 1.178 | 1.130 | 1.632 | 1.818 | 0.871 |
| C | 438 | 281 | - | - | - | - | 1.527 | 0.826 |

Where the four fittable sections sit among the 28:

| section | ratio | real corpora at or below | z against the 28 |
|---|---|---|---|
| H | 1.053 | **0 of 28** | −1.63 |
| B | 1.112 | **0 of 28** | −1.49 |
| S | 1.128 | **0 of 28** | −1.45 |
| T | 1.259 | 1 of 28 (`arabic`, 1.237) | −1.15 |

Wave 16's judgement call said the residual "is the character model's own
over-production, the same in every section once the section is fitted on itself".
The first half of that is now measured and false: a model fitted on a real corpus's
own even pages over-produces by 1.24 to 3.13, so the machinery's own
over-production is not 1.06 to 1.20, it is not constant, and the manuscript's value
is the smallest in the set. The second half, that it is the same in every section,
is true and was never the interesting part: four sections give 1.05 to 1.26 because
they are four sections of one corpus.

The tuned-weight column is the sharpest warning in the lane. Re-tuning on each
corpus's own training pages leaves B and S where they were (1.127, 1.132) and moves
H from 1.053 to 1.480 and T from 1.259 to 1.632. The residual is sensitive to the
weight vector, so the fixed-weight arm is the primary comparison and the tuned arm
is the check that the fixed weights are not doing the work. They are not: the fixed
weights give the manuscript its lowest numbers, and the real corpora stay above it
under both.

---

## 4. Matched inventory: the comparison that needs no regression

`tables/t04_matched.csv`. The residual is a ratio, so a text with few types can
look over-produced without much over-production. The fair comparison holds the
denominator roughly fixed. Real corpora whose odd pages hold 673 to 932 types, with
the manuscript's three comparable sections:

| object | held-out types | ratio | novel share |
|---|---|---|---|
| **section H** | **769** | **1.053** | **0.264** |
| **section B** | **848** | **1.112** | **0.174** |
| `english_prayer` | 673 | 1.921 | 0.417 |
| `german_recipes` | 693 | 2.815 | 0.684 |
| `english_tech` | 780 | 2.025 | 0.542 |
| `english_imitation` | 859 | 1.865 | 0.538 |
| `english_herbal` | 888 | 1.821 | 0.541 |
| `english_med` | 892 | 1.920 | 0.573 |
| `english_pp` | 894 | 1.883 | 0.559 |
| `english_catalogue` | 911 | 1.890 | 0.535 |
| `latin_recipes` | 932 | 2.197 | 0.716 |

At B's own inventory, nine real corpora give 1.82 to 2.82 and B gives 1.11. The
separation is not a size effect and does not need a model.

**What the residual is measuring.** The novel share is the share of generated
tokens whose form the text never uses. In the manuscript's sections it is 0.174 to
0.327; in all 28 real corpora 0.417 to 0.770. Across the 28, the generated type
count is predicted by the novel share at R² 0.825 (slope 2,360 types per unit
share), and the residual is generated over real, so the residual is the novel share
divided by the inventory. That is the whole mechanism of the number: how much of
what the model emits is form the text does not use. Nothing in the branch had
measured it against real text before.

---

## 5. The breadth belongs to the corpus, not to section B

`data/e01_sections.json`, `data/e03_real.json`. Held-out breadth, the model fitted
on the even pages and scored on the odd ones, which is wave 16's estimator; wave
17's in-sample form is reported beside it in the data file, and the in-sample number runs
0.00 to 0.14 bits higher, mean 0.05, against a gap of 0.7 to 1.25 bits to the real
corpora.

| object | breadth o4 | breadth o1 | alphabet | real corpora at or below (o4) | z |
|---|---|---|---|---|---|
| **C** | **1.527** | 0.826 | 20 | **0 of 28** | −9.72 |
| **B** | **1.608** | 0.821 | 21 | **0 of 28** | −8.93 |
| T | 1.818 | 0.871 | 21 | **0 of 28** | −6.92 |
| S | 1.839 | 0.867 | 22 | **0 of 28** | −6.72 |
| H | 1.878 | 0.883 | 20 | **0 of 28** | −6.35 |
| *28 real corpora* | *2.332 - 2.778* | *1.082 - 1.185* | *22 - 65* | - | - |

Wave 17 measured B, IT2a's B and ZL's S. Measured on all five sections, the
character-level result is not about B at all: every section of the manuscript is
outside every real corpus, at both orders, and B is not even the extreme, C is.
The rank order inside the manuscript (B narrowest of the four fittable sections at
order four by 0.2 bits) is a fact about which section is most constrained, and it
is a much smaller fact than the one the section shares with the other four.

Wave 16's ordering of the sections by breadth (B 1.61, T 1.81, S 1.84, H 1.87)
reproduces to 0.01 on this lane's estimator, so nothing here disputes that table.
What changes is the scope of the sentence built on it.

---

## 6. The two numbers move in opposite directions across real texts

`data/e03_real.json`, section `link`. Across the 28 corpora, with the manuscript's
five sections added where the point is about all 33:

| relation | n | R² | slope | Spearman |
|---|---|---|---|---|
| residual ~ breadth o4, 28 real | 28 | **0.645** | −3.30 | **−0.869** |
| residual ~ breadth o4, English only | 11 | 0.509 | −5.14 | −0.709 |
| residual ~ breadth o4, Latin only | 8 | 0.897 | −2.83 | −0.929 |
| residual ~ breadth o4, German only | 4 | 0.741 | −4.92 | −0.400 |
| residual ~ held-out inventory, 28 real | 28 | 0.645 | −0.001 | −0.891 |
| breadth o4 ~ held-out inventory, 28 real | 28 | **0.738** | +2,765 | +0.787 |
| residual ~ mean word length, 28 real | 28 | 0.006 | −0.05 | −0.154 |
| residual ~ novel share, 28 real | 28 | 0.002 | −0.20 | −0.047 |
| residual ~ breadth o4, all 33 | 32 | 0.036 | +0.29 | +0.262 |

Two readings, and the lane gives both because 28 corpora cannot separate them. The
residual is predicted by breadth (R² 0.645) and equally by the held-out inventory
(R² 0.645), and those two predictors are themselves collinear at R² 0.738: a text
with a broader next-glyph distribution also has more types. Whichever of the two is
the driver, the sign is negative, and it holds inside English and inside Latin
rather than only across languages.

The manuscript then sits off the relation at both ends. It has the lowest breadth
of all 33 objects (1.53 to 1.88 against a real minimum of 2.33) and the lowest
residual of 32 of them (1.05 to 1.26 against a real minimum of 1.24). A relation in
which a narrower grammar goes with a larger residual predicts the opposite of what
the manuscript does, and no monotone extension of it reaches both of the
manuscript's numbers. That is the separation: the two statistics are not two
readings of one quantity, because real texts order them one way and the manuscript
orders them the other.

What that leaves is a question the lane can state and not answer: the manuscript's
breadth is what a narrow grammar looks like, and its residual is what a saturated
form space looks like, and the manuscript has both. Those are two facts about one
writing system rather than one fact seen twice, and the branch should stop treating
either as a number that explains the other.

---

## 7. The alphabet is not the cause of either

`data/e04_alphabet.json`, `tables/e04_alphabet.csv`. The obvious third variable is
the alphabet: 20 to 22 glyphs against 22 to 65 symbols in the real corpora, and
wave 17's own caveat named alphabet size as a confound. The control merges a
corpus's k−1 commonest glyphs to themselves and every other glyph to one rare
symbol, leaving word boundaries and word lengths untouched, and re-runs both
measurements.

| corpus | k | alphabet | glyph tokens merged | ratio | breadth o4 | breadth o1 |
|---|---|---|---|---|---|---|
| `english_recipes` | all | 36 | 0.000 | 3.133 | 2.406 | 1.120 |
| `english_recipes` | 21 | 21 | 0.026 | 3.194 | **2.405** | 1.118 |
| `latin_nat` | all | 23 | 0.000 | 1.279 | 2.745 | 1.139 |
| `latin_nat` | 21 | 21 | 0.009 | 1.281 | 2.746 | 1.140 |
| `latin_nat` | 14 | 14 | 0.102 | 1.276 | 2.703 | 1.109 |

Neither number is an alphabet-size effect: taking an English corpus from 36 symbols
to 21 moves its breadth by 0.001 bits and its residual by +0.06, and taking Latin
from 23 to 14 moves them by −0.04 and −0.003. So the manuscript's two numbers are
not what a 21-symbol alphabet produces. What they are is consistent with what a
tight conditional structure produces, and the control that would test that directly
is the one this lane did not run: merging frequent *pairs* of letters into single
symbols, which is what EVA does with `ch`, `sh` and the rest, rather than merging
rare ones.

That is a limit and it is the important one. See section 10.

---

## 8. One process, two levels: what the word-versus-character disagreement is not

`data/e05_generated.json`. Eight streams from wave 12's S2 fitted on the whole
corpus, generating section B's own token and page budgets, 6,259 tokens over 19
pages. Each stream is then put through both measures, exactly as the manuscript's
sections were.

| | page types per token at 100 | breadth o4 | breadth o1 | types | hapax | doubleton |
|---|---|---|---|---|---|---|
| generated, 8 streams | **0.841 - 0.855** | **1.835 - 1.867** | **0.860 - 0.867** | 2,190 - 2,273 | 0.743 - 0.759 | 0.085 - 0.109 |
| section B | 0.734 | 1.608 | 0.821 | 1,403 | 0.666 | 0.103 |
| 28 real corpora | 0.547 - 0.903 | 2.332 - 2.778 | 1.082 - 1.185 | - | - | - |

The generated streams are inside the real range on the word measure and outside it
on the character measure, at the same time, by construction, because they come from
one process: the manuscript's fitted character grammar. That is what the wave 17
disagreement is. A narrow grammar produces a repetitive word profile and a narrow
next-glyph distribution together, and a measurement at one level cannot be evidence
against a measurement at the other.

What the generated streams do not do is reproduce B's word-level number: 0.850
against B's 0.734. That is wave 15's known over-production at corpus level showing
up again (generated types 2,190 to 2,273 against B's 1,403), and it is the reason
the branch's generator is a diagnostic rather than a replacement. The claim the
table supports is the weak one and it is the one that matters here: ordinary at the
word level and outside at the character level is a consistent pair, not a
contradiction to be resolved by finding a cause that produces one and not the
other.

---

## 9. What this changes in the record

**1. Wave 16's judgement call on the residual is withdrawn in its second half.**
The sentence reads "The 1.06 to 1.20 residual is not explained here. It is the
character model's own over-production, the same in every section once the section
is fitted on itself, and wave 15's length-tail account of it stands." The first
clause stands as a statement about wave 16. "It is the character model's own
over-production" is withdrawn: the same machinery on 28 real corpora over-produces
by 1.24 to 3.13, so the over-production is a measurement of the text and not a
property of the model, and the manuscript's 1.05 to 1.26 is the smallest in the
set. The length-tail clause stands and is a tenth of the movement.

**2. Wave 17's character-level sentence is withdrawn as scoped to B.** Bottom line
7 and section 4 read "B's next-glyph breadth is 1.63 bits at order 4 and 0.83 at
order 1, against 2.33 to 2.88 and 1.09 to 1.19 in the real corpora, so B is outside
every real text on the measure that wave 16 used to explain its head." Every number
stands. The scope does not: S is 1.839, H 1.878, T 1.818 and C 1.527 at order four,
0.867, 0.883, 0.871 and 0.826 at order one, and every one of them is outside every
real corpus. The sentence is about the manuscript's character grammar, not about
section B's.

**3. Wave 16's pooled number is re-read, not withdrawn.** "Fitted on every other
page, it gives 1,287, a ratio of 1.52" and "B is the only section the model misses
by half" are wave 16's; this lane reproduces the held-out arm beside them (B 1.112
on its own pages, 1.098 on the common paginator) and did not re-run the pooled arm
on the sections. What the 28 corpora add is the scale for that arm: on 25 real
corpora it gives 1.20 to 3.10, mean 1.94, and 5 of the 25 are at or below 1.52. "The
model misses B by half" is true and is not remarkable; the model misses every text
by more.

**4. Open item 4.1 closes, and 4.2 is untouched.** The residual is not an
unexplained 6 to 20 per cent. It is the novel-form share divided by the inventory:
0.17 to 0.33 in the manuscript against 0.42 to 0.77 in every real corpus, with the
generated type count predicted by that share at R² 0.825. The open item should be
replaced by the transcription question in section 10, which is the same
measurement with one confound still in it.

**5. Nothing in wave 15 needs withdrawal.** Its length control is confirmed at
corpus level (mean 1.751 to 1.823, range unchanged) and its type-count measurements
are untouched.

**6. Wave 16 section 4 stands as written, including its direction.** "A narrow
character grammar leaves the least open per glyph, so at a fixed token budget it can
emit the fewest distinct forms" is confirmed across the 28: generated types rise
with breadth, R² 0.212, slope 1,078 types per bit. The inversion in section 6 above
is in the ratio, not in the generated count: the denominator moves faster than the
numerator, which is why the ratio and the count carry opposite signs across texts.
That distinction is the one thing this lane would add to wave 16's sentence.

### Judgement calls

- **One paginator, and the sections reported both ways.** B's own pages vary and a
  real corpus has no pages, so everything is cut to 6,259 tokens at 329 a page and
  the sections are also reported on their own pages as the reproduction check. The
  two protocols differ by at most 0.08 in the ratio (T: 1.259 own pages, 1.178
  common), which is smaller than the gap to any real corpus.
- **Three replications, not wave 16's two.** The extra replication moves T from
  1.20 to 1.259 and leaves the other three sections within 0.01. T's held-out half
  is two pages and its sd is 11.5 types on 431, so T is quoted with both values.
- **The tuned-weights arm is reported although it flatters the manuscript's
  neighbours.** Wave 12's weights were tuned on the manuscript, so a real corpus
  scored with them is scored with a model calibrated elsewhere. The tuned arm is
  the fair null and it does not change the conclusion; it does show that H and T
  are weight-sensitive (1.05 to 1.48, 1.26 to 1.63), which the record should carry.
- **The pooled arm for a real corpus is its language's other corpora at B's size,
  capped at 23,143 tokens.** There is no exact analogue of "the manuscript minus
  the test pages" for a corpus that has no siblings; the language mixture is the
  nearest object, and the three single-corpus languages get no pooled arm.
- **The breadth estimator is wave 16's, held out on the even pages.** Wave 17 used
  the in-sample form. Both are in the data file; the in-sample number is 0.001 to
  0.144 bits higher, which does not change any ordering or any comparison, and the
  held-out form is the one quoted because it is the one wave 16 used.
- **The alphabet control merges rare glyphs.** That is the only direction that can
  be run on a real corpus without inventing a transcription. The direction that
  matters, splitting EVA digraphs, cannot be run on English and is section 10.
- **"Residual" throughout means the held-out type ratio, not a regression
  residual.** Where a regression residual appears it is named as one.

---

## 10. Limits, and the one that is now first on the list

- **Currier B prose only**, 2,467 lines and 23,143 tokens, and the real comparison
  is one transcription (ZL). Wave 16's IT2a control stands for B (1.13 section-
  fitted, 1.55 pooled); this lane did not re-run the 28-corpus comparison on a
  second transcription, and no second transcription of the English corpora exists.
- **Both character-level facts may be transcription facts.** EVA merges `ch`, `sh`,
  `ct` and the rest into single glyphs and splits some others, which shrinks the
  form space and tightens the measured bigram structure. If the digraph conventions
  account for the manuscript's breadth and its novel share, then both numbers are
  about the transcription and neither is about the language. This lane's alphabet
  control merges rare glyphs and cannot answer it. The test is to merge the
  commonest letter *pairs* of a real corpus into single symbols and re-run both
  measurements; if an English corpus with five digraphs merged lands at breadth 1.6
  and novel share 0.2, the whole character level is a transcription measurement and
  open item 4.6 owns it. That is the first thing the next wave should run, and this
  lane's numbers should be quoted with that caveat until it does.
- **The residual is a ratio and the ratio has a small denominator in a repetitive
  text.** Section 4 holds the denominator roughly fixed, which is why it is the
  table the claim rests on; the regression in section 6 does not, and the two
  predictors there are collinear at R² 0.738.
- **28 corpora, four languages, one text per register in most cases.** The
  within-language relations in section 6 rest on 11, 8 and 4 corpora and the German
  one is not monotone (ρ 0.40).
- **The real corpora are 6,259-token windows, not whole texts.** A whole text of
  that size would have a slightly smaller inventory, which raises its ratio; the
  direction is against the manuscript, so the separation is not affected.
- **A Voynich word and an English word are not the same object**, and the character
  model is a character model over whatever the transcription calls a glyph.
- Nothing here is a decipherment. No number here says what a word means.

---

## 11. Files and reproduction

```
wave19/laneA/
├── README.md                 this report
├── code/
│   ├── w19alib.py            the paginator, the five arms, the breadth measure,
│   │                         the alphabet control
│   └── w19arun.py            the experiments
├── data/
│   ├── e01_sections.json     the manuscript's sections, two protocols, five arms
│   ├── e03_real.json         the 28 corpora, five arms, breadth, the links
│   ├── e04_alphabet.json     the alphabet control
│   ├── e05_generated.json    eight streams from the manuscript's own model
│   └── parts/                one file per corpus, so a run resumes
└── tables/
    ├── e01_sections.csv
    ├── e03_real.csv
    ├── e04_alphabet.csv
    └── t04_matched.csv       the matched-inventory comparison
```

```bash
cd labs/instinct/wave19/laneA/code
python3 w19arun.py e01                  # ~150 s, the five sections, both protocols
python3 w19arun.py e02 english_pp ...   # ~15 s a corpus, one part per corpus
python3 w19arun.py e03                  # ~2 s, the null table and the links
python3 w19arun.py e04 english_recipes k=21   # ~20 s a point
python3 w19arun.py e04m                 # ~1 s, the alphabet table
python3 w19arun.py e05                  # ~30 s, the generated streams
```

Python 3.10, numpy and scipy, one core. The parse and the corpus are imported from
`wave10/linebreak/code/w10lib.py`, the character model and the weights from
`wave12/joint/code/w12lib.py`, the instrument, the page budgets and the length
control from `wave15/inventory/code/w15lib.py`, the section slicing, the fits and
the breadth measure from `wave16/repetition/code/w16lib.py`, and the 28 real
corpora, the paginator and the page measure from `wave17/register/code/w17lib.py`.
Nothing is re-implemented except the comparisons above, and `w19alib.fit_gen` is
wave 16's `fit_and_generate` with the weight vector and the length control passed
through to wave 15's instrument.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi) and
to the Beinecke Rare Book and Manuscript Library, Yale University, which holds MS
408. Page images are not redistributed here.
