# Wave 22 lane B: the headroom residual is one number for the text, and section B's head is not it

Wave 21 fitted the novel-form share on a headroom -- the fitted grammar's reach
(breadth times mean word length, in bits) minus log2 of the text's inventory --
across 33 objects at **R² 0.876**, and left the manuscript's four sections **0.07 to
0.10 of token share below the line**, in the direction of more saturation than their
grammar's reach predicts. It called that the lane's honest limit and said a form-space
mechanism would have to supply it. Wave 16 left B's head concentration as the one
section-level shape in the corpus, and wave 20 re-read it as a fact about the five
sections rather than about text.

This lane was given both. The answer is that the two are not the same thing, and that
neither is a mechanism.

**The residual is mostly the relation's own form, and what survives is a level shift.**
The line is mis-specified: within the 28 real corpora the residual falls as the headroom
rises at **Spearman −0.798**, and one extra parameter (a quadratic) takes the
leave-one-out error from **0.0613 to 0.0384**. Allowing curvature halves the manuscript's
residual, from **−0.090 to −0.031**. But the curvature estimated inside the real range does
not reach the manuscript: fitted on the 28 real corpora alone, every form tested
over-predicts the manuscript by **0.12 to 0.20** of token share. What is left is one number
for one text -- the four sections and the second transcription's B sit within **0.013** of
each other -- and no measured quantity in the branch accounts for it.

**B's head concentration is B's, it is not the residual, and the branch's own generator
reproduces half of it.** Measured on all five sections with one instrument: B reads
**1.42** in ranks 1 to 10 and **0.70** beyond rank 400, against **0.85 / 1.13** in S,
**0.81 / 1.11** in H, **0.87 / 1.01** in T and **0.93 / 1.14** in C, and IT2a's B reads
**1.50 / 0.69**. The null at B's size is **1.003 ± 0.033**, so B is 12.8 standard
deviations out. The residual, over the same five objects, has a range of **0.030** while
the head tilt's range is **0.69**: the residual is shared and the tilt is not, and across
33 objects the tilt predicts the residual at **R² 0.005**.

Everything here runs offline on Python 3, numpy and scipy, and imports the branch's
libraries unchanged. Nothing here is a decipherment. No number here says what a word means.

---

## Bottom line in ten sentences

1. **Wave 21's fit reproduces exactly.** 33 objects, `novel = 0.4512 + 0.0731 x headroom`,
   **R² 0.8764**, residual sd **0.0580**, and two objects re-measured from the corpora by
   wave 21's own battery land on its stored values to **0.000**
   (`data/e01_relation.json`, `tables/t01_relation.csv`).
2. **The line is the wrong form.** Within the 28 real corpora the residual is a function of
   the predictor at **Spearman −0.798** (p < 0.001); a quadratic reads **R² 0.9516** with a
   curvature of **−0.0094** (t −6.8) and cuts leave-one-out error from **0.0613 to 0.0384**,
   and a free-asymptote logistic reads **0.9475 / 0.0405** (`data/e02_form.json`).
3. **Curvature takes half the manuscript's residual.** The five manuscript objects move from
   **−0.090** (range −0.071 to −0.101) under the line to **−0.031** (range −0.001 to −0.070)
   under the quadratic, and to **−0.034** under the logistic (`tables/t02_forms.csv`).
4. **The reach's mean-length summary is the other half of the form problem.** Adding the
   long-word share as a second term reads **−1.358** (t −4.8) and takes the manuscript to
   **−0.037**; the headroom's equal-and-opposite weights are not rejected (**F 1.40, p 0.25**),
   so the product is fine and the mean inside the power is not (`data/e02_form.json`).
5. **A token-weighted reach is worse, not better.** Moving the mean inside the power by
   Jensen -- log2 of the token-weighted mean of `branching ** length` -- reads **R² 0.5425**
   and pushes the manuscript to **−0.130**. The mean-length reach is the better summary of the
   two (`tables/t02_forms.csv`).
6. **But the residual is not only form.** Fitted on the 28 real corpora alone, the linear form
   predicts **0.378 to 0.467** for the five manuscript objects against **0.174 to 0.327**
   observed: **−0.14 to −0.20**. The quadratic and the cubic still read **−0.12 to −0.15**,
   the logistic **−0.12 to −0.17**. The shortfall is real at the end of the range and it is
   larger than the 33-object fit reports (`data/e02_form.json`, section `extrapolate`).
7. **The 33-object number is small because the manuscript pulls the line.** The five
   manuscript objects carry **25.2 per cent** of the fit's leverage on 15 per cent of the
   objects, and the largest single leverage is one of them (**0.145**). The residual is
   **−1.24 headroom units**, 39 per cent of the manuscript's own novel share
   (`data/e02_form.json`, section `range`).
8. **What survives every form is one number for one text.** B −0.100, S −0.084, H −0.097,
   T −0.071 and IT2a's B −0.101 under the line: a within-manuscript sd of **0.013** against
   **0.045** across the 28 real corpora, whose residual range is **−0.106 to +0.075**. Only
   one of 28 real corpora sits below the manuscript's mean. Four sections whose inventories
   span 1,327 to 3,087 types and whose breadth spans 1.608 to 1.878 share one residual
   (`data/e01_relation.json`, `data/e02_form.json`).
9. **B's tilt is B's, and it replicates on the second transcription.** 1.42 / 0.70 against
   S 0.85 / 1.13, H 0.81 / 1.11, T 0.87 / 1.01, C 0.93 / 1.14, and IT2a's B 1.50 / 0.69,
   against a real range of 0.63 to 1.31 on the head and 0.76 to 1.35 on the tail, with a
   resampling null of **1.003 ± 0.033** at B's size (`data/e03_tilt.json`,
   `tables/t03_tilt.csv`).
10. **No process in the branch generates the tilt's tail.** S2 fitted on B reads head
    **1.48** (B 1.42) and tail **0.91** (B 0.70); the bounded and length-controlled variants
    read 1.57 / 0.81 and 1.26 / 0.89. The only arms that reach B's tail are the two closed
    inventories, which copy B's frequencies and which wave 21 already failed on five other
    measurements (`data/e04_mechanism.json`, `tables/t04_mechanism.csv`).

The branch can say what these are and where they sit. It cannot say what makes them.

---

## 1. The instrument, the objects, and what is being tested

Imported, not re-implemented: the parse and the corpus from
`wave10/linebreak/code/w10lib.py`; the instrument from `wave15/inventory/code/w15lib.py`;
the rank bands and the breadth measure from `wave16/repetition/code/w16lib.py`; the 28 real
corpora, the window and the paginator from `wave17/register/code/w17lib.py`; and wave 21's
battery, its generators and its per-object measurements from
`wave21/saturation/code/w21lib.py`. Nothing in those files is edited.

**The 33 objects are wave 21's**, in its order, at B's size (6,259 tokens) on its paginator
(329 tokens a page, 19 pages). The breadth column is wave 21's held-out order-four breadth
and the novel share is its held-out protocol (even pages train, odd pages generate, three
replications at seeds 15, 116 and 217). Those two columns are read from wave 21's per-object
parts rather than measured again, because a second instrument would make this lane's numbers
incomparable with the relation it is testing. The check is a live one: `ZL:B` and
`english_prayer` are re-measured here from the corpora through wave 21's own `battery`, and
both land on the stored values to **0.000** in breadth and novel share (`data/e01_relation.json`,
section `reproduction_gap`).

**Two quantities are added.** The first is the **token-weighted reach**, log2 of the mean over
tokens of `branching ** length` with branching 2^breadth, computed from each object's own word
length distribution; wave 21's reach is the same quantity with the mean length inside the
power instead of outside it. The second is the **tilt**, wave 16's observed-over-expected token
mass by reference-unigram rank band, measured on every object with one instrument: the
reference is the ZL corpus for the manuscript's sections and the language's own pool for a real
corpus, which is wave 17's convention.

**The tilt is measured here for eight objects and read from wave 17's data file for the rest.**
The eight are the five manuscript objects, `english_prayer`, `latin_nat` and `english_tech`;
their recomputed head and tail bands agree with wave 17's stored values to **0.000**, with one
documented exception. `ZL:S` reads **0.849** here against wave 17's **0.892**, because wave 17
measures a 6,259-token window of a 10,889-token section and this lane measures the section.
B, H, T and C are at or under the window size, so they agree to the digit
(`data/e03_tilt.json`, section `tilt`, field `stored_check`).

**The null.** The tilt is a ratio of observed to expected mass, so its expectation is not
1.00 at a finite n and its spread is the sampling noise any 6,259-token object carries. Two
hundred draws from the reference unigram at the object's own token count give the null:
**1.003 ± 0.033** on the head at B's size, **0.999 ± 0.019** on the tail beyond rank 400
(`data/e03_tilt.json`, section `null`).

---

## 2. The residual, form by form

`data/e02_form.json`, `tables/t02_forms.csv`. Every form is fitted on the same 33 objects. The
out-of-sample column is leave-one-out, which is the only score here that does not reward a form
for carrying more parameters.

| form | R² | LOO RMSE | manuscript residual, mean | range |
|---|---|---|---|---|
| linear (wave 21's) | 0.8764 | 0.0613 | **−0.090** | −0.071 to −0.101 |
| quadratic | **0.9516** | **0.0384** | **−0.031** | −0.001 to −0.070 |
| cubic | 0.9553 | 0.0377 | −0.027 | +0.016 to −0.078 |
| logistic, free asymptote | 0.9475 | 0.0405 | −0.034 | −0.015 to −0.058 |
| logistic, asymptote fixed at 1 | 0.8873 | 0.0581 | −0.088 | −0.068 to −0.100 |
| token-weighted reach | 0.5425 | 0.1185 | −0.130 | −0.061 to −0.171 |
| reach and log2 types, free weights | 0.8820 | - | −0.087 | −0.052 to −0.099 |
| headroom plus long-word share | 0.9305 | - | −0.037 | +0.002 to −0.061 |
| headroom plus a manuscript indicator | 0.9711 | - | 0.000 | by construction |

**The linear form is not merely a worse fit; its residual is a function of its own
predictor.** Across the 28 real corpora the residual falls as the headroom rises at
**Spearman −0.798** (p < 0.001). Across all 33 the same correlation is **−0.157** (p 0.38),
because the manuscript's five points sit at the low end where the line is already too high.
That is the signature of a curve read with a straight edge, and it is present inside the real
data alone, where no manuscript object contributes.

**Two of the three ways the form could be wrong are ruled out.** The headroom's
equal-and-opposite weights on the reach and on log2 of the inventory are not rejected: with
both coefficients free they read **0.0761** and **−0.1020**, a ratio of 1.34, and the
restriction costs **F 1.40, p 0.246**. And the reach's mean is in the right place: moving it
inside the power, which is what a token-weighted reach does, drops R² from 0.876 to 0.543 and
makes the manuscript's residual worse, not better. What the form gets wrong is that the
response is bounded and the relation bends, and that the mean word length is a lossy summary of
a length distribution whose tail carries 42 per cent of the novel mass (wave 21 §3).

**The tail term is the second half of the form problem.** A long-word share of 0.005 in the
manuscript against 0.019 to 0.15 in the real corpora is exactly the kind of fact a mean length
cannot carry, and adding it as a second term reads **−1.358** with **t −4.8** and takes the
manuscript from −0.090 to **−0.037** (`data/e02_form.json`, section `forms`,
`headroom_plus_tail`).

---

## 3. What the residual is not

**It is not a functional-form artefact, in the end.** Fitted on the 28 real corpora alone and
applied to the manuscript's five objects, every form over-predicts: the line by **0.14 to
0.20**, the quadratic and cubic by **0.12 to 0.15**, the free-asymptote logistic by **0.12 to
0.17**, the token-weighted reach by **0.19 to 0.33** (`data/e02_form.json`, section
`extrapolate`). The curvature measured inside the real range helps and does not close it,
because the manuscript sits below the real range as well as at the end of it: the real
headroom runs **−0.87 to +5.29** and the manuscript's runs **−2.42 to −0.73**, so two of its
five objects are within 0.4 headroom units of the nearest real corpus and three are more than a unit below it.

**It is not section B's head concentration.** Section 4 measures the tilt on all five sections
and the answer is unambiguous: B is tilted and the other four are not, while the residual is
shared by all five manuscript objects to within **0.013**. Across 33 objects the head tilt
predicts the residual at **R² 0.005** (p 0.70) and the tail tilt at **R² 0.007** (p 0.63).
Among the 28 real corpora alone the head tilt does predict it, at **R² 0.167** and slope
**+0.112** -- a heavier head goes with a *higher* residual, the opposite of what the
manuscript does, since it has the heaviest head in the set and the lowest residual of 32 of the
33 objects (`data/e03_tilt.json`, section `relations`).

**It is not the transcription.** IT2a's B reads −0.101 against ZL's B at −0.100, with a head
tilt of 1.50 against 1.42. The residual and the tilt both survive the second transcription;
neither is a transcription measurement, which is wave 20's result again on two new quantities.

**What it is, as plainly as the branch can put it.** A level shift of the manuscript's four
sections against the relation the 28 real corpora make among themselves, worth **0.12 to 0.15**
of token share under the forms tested and **0.09** under the 33-object line, shared by four
sections whose breadth differs by 0.27 bits, whose inventory differs by 2.3 times and whose
head tilt differs by 0.69. A quantity shared by objects that differ in everything the relation
measures is not a property of any of them. It is a property of the text they belong to, and the
relation has no term for "one text".

---

## 4. B's head, measured on five sections, with a null

`data/e03_tilt.json`, `tables/t03_tilt.csv`. Observed over expected token mass by
reference-unigram rank band, one instrument, every object:

| object | ranks 1-10 | 11-25 | 26-50 | 51-100 | 101-200 | 201-400 | beyond 400 | 401-800 |
|---|---|---|---|---|---|---|---|---|
| **ZL:B** | **1.42** | **1.17** | **1.07** | **1.13** | **0.98** | **0.89** | **0.70** | **0.68** |
| IT:B | 1.50 | 1.15 | 1.09 | 1.09 | 0.97 | 0.89 | 0.69 | 0.69 |
| ZL:S | 0.85 | 0.92 | 0.98 | 0.96 | 0.95 | 1.06 | 1.13 | 1.09 |
| ZL:H | 0.81 | 0.92 | 1.00 | 0.93 | 1.07 | 1.05 | 1.11 | 1.24 |
| ZL:T | 0.87 | 1.08 | 0.97 | 0.98 | 1.17 | 0.92 | 1.01 | 1.08 |
| ZL:C | 0.93 | 0.84 | 0.66 | 0.90 | 1.34 | 0.97 | 1.14 | 1.14 |
| *28 real corpora* | *0.63 - 1.31* | | | | | | *0.76 - 1.35* | |

The record's sentence stands as written and is now measured on every section rather than
argued from one: **B is the only section whose whole frequency profile is tilted**, it is
tilted in both directions at once (1.42 in the head, 0.70 in the tail), and the other four sit
inside the real corpora's range in both bands. The null says the tilt is not sampling noise:
**1.003 ± 0.033** on the head at 6,259 tokens, so B's 1.42 is **z +12.8**, and **0.999 ±
0.019** on the tail, so its 0.70 is **z −15.5**. For contrast, `english_prayer` -- the real
corpus with the most extreme head, 0.93 -- is **z −3.3**, and its tail 0.87 is **z −7.0**,
which is what a real text's register can do and how far it is from B
(`data/e03_tilt.json`, section `null`).

**The tilt is not the residual.** Over the five manuscript objects the residual's range is
**0.030** and the head tilt's is **0.69**. Over the 28 real corpora the head tilt correlates
with the residual at R² 0.167 and the tail tilt not at all (R² 0.007 over 33). The two
quantities are measuring different things: the residual is a distance from a relation that all
four sections sit below, and the tilt is a shape that only one section has.

**What the tilt does track is breadth.** Across the 28 real corpora the head band falls with
breadth at **−0.726 per bit (R² 0.217, p 0.013)** and the tail band rises at **+0.812 per bit
(R² 0.395, p < 0.001)**: a narrower grammar has a heavier head and a fuller tail, which is
wave 16 §4's observation in its general form. That is a description of the same narrow grammar
the breadth measures, not a second quantity, and it explains a fifth to two fifths of the tilt
across texts. It does not explain B's 1.42, which sits beyond the real maximum of 1.31.

---

## 5. Does any process the branch carries generate the tilt?

`data/e04_mechanism.json`, `tables/t04_mechanism.csv`. Six of wave 21's eight generators, one
seed each, at B's token count, with the tilt measured against the same ZL reference the
sections use:

| arm | head | beyond 400 | top-10 mass | breadth o4 | novel share |
|---|---|---|---|---|---|
| **ZL:B** | **1.42** | **0.70** | **0.234** | **1.608** | **0.174** |
| `s2_plain` | 1.48 | 0.91 | 0.267 | 1.595 | 0.187 |
| `s2_bound9` | 1.57 | 0.81 | 0.272 | 1.562 | 0.157 |
| `s2_lenctrl` | 1.26 | 0.89 | 0.225 | 1.632 | 0.162 |
| `lex_iid` | 1.41 | **0.68** | 0.234 | 1.608 | 0.202 |
| `lex_pos` | 1.44 | **0.70** | 0.241 | 1.622 | 0.194 |
| `template` | 0.00 | 3.35 | 0.129 | 1.654 | 0.222 |

**The head half of the tilt is a consequence of the fitted word frequencies and the tail half
is not.** S2 fitted on B reads 1.48 in the head -- slightly heavier than B's 1.42, and it
carries B's position vocabularies, so the head concentration is what its lexicon does. Its tail
is 0.91 against B's 0.70: it does not thin the rare end. The bound at nine glyphs makes the head
heavier (1.57) and the tail fuller (0.81) at once, and the length control does the reverse
(1.26 / 0.89). No setting of the branch's own generator reaches 1.42 / 0.70.

**Only copying reaches the tail, and copying is not a mechanism.** `lex_iid` reads 1.41 / 0.68
and `lex_pos` 1.44 / 0.70 because they draw from B's own forms at B's own frequencies: the tail
is right by construction. Wave 21 already scored them at 7 and 10 of 15 standing measurements,
and the failures are the frequency profile itself (1,032 and 1,041 types against 1,403, hapax
0.386 and 0.391 against 0.666). A process that reproduces the tail by copying the tail is not a
process that produces it.

So the tilt has no mechanism at the branch's resolution: the head is the fitted lexicon
restated, the tail is B's own rare-form profile restated, and the two are not one lever -- the
bound and the length control move them in opposite directions.

---

## 6. What this changes in the record

**1. Wave 21's sentence "That residual is what a form-space mechanism would have to supply" is
withdrawn.** The residual is shared by five objects whose inventories span 1,327 to 3,087 types
and whose breadth spans 1.608 to 1.878, and by the second transcription's B identically. A
quantity that four different form spaces share cannot be supplied by a form-space mechanism.
The replacement: **the residual is a level shift of the manuscript's sections against the
relation, between 0.09 and 0.15 of token share depending on the form, and no measured quantity
in the branch covaries with it.** Source: `data/e02_form.json`, `data/e03_tilt.json`.

**2. Wave 21's "the manuscript is at the bottom of a real continuum rather than off it" keeps
its numbers and loses its form.** The headroom numbers stand (−2.42, −1.98, −1.24, −0.73 against
a real −0.87 to +5.29). The sentence rests on a straight line whose residual is a function of
its own predictor at Spearman −0.798 inside the real corpora, and on a fit in which the
manuscript's five objects carry 25 per cent of the leverage. The replacement: **the manuscript
is 0.12 to 0.15 of token share below the relation the 28 real corpora make among themselves,
and 0.09 below the relation as fitted across all 33.** Source: `data/e02_form.json`, sections
`residual_shape`, `range`, `extrapolate`.

**3. Wave 21 §3's "0.07 to 0.10 below the line" is restated as a range with its form
attached.** The number is not a property of the text alone: it is 0.031 under the quadratic,
0.037 with the length tail in, 0.090 under the line, and 0.14 to 0.20 under any form fitted on
the real corpora alone. Anyone quoting one of them must quote which. Source:
`tables/t02_forms.csv`.

**4. SOK §4.5 closes, and it closes the way wave 20 suspected.** "Whether that is B's or the
manuscript's is not measured on the other four sections" is now measured: it is B's. The head
band reads 1.42 in B against 0.81 to 0.93 in S, H, T and C, the tail 0.70 against 1.01 to 1.14,
the null at B's size is 1.003 ± 0.033, and IT2a's B reproduces it at 1.50 / 0.69. The item moves
from §4 to §3.2: described, not explained, with the description now five sections wide.
Source: `data/e03_tilt.json`.

**5. Wave 16 §5 stands, and its numbers are reproduced by a second instrument.** "B is the only
section whose whole frequency profile is tilted", 1.42 in ranks 1 to 10 and 0.68 beyond rank 400
with the other four between 0.81 and 1.24 in every band: recomputed here for all five sections,
B 1.42 / 0.70, S 0.85 / 1.13, H 0.81 / 1.11, T 0.87 / 1.01, C 0.93 / 1.14. No withdrawal.

**6. Nothing in waves 4 to 15 is touched.** No form-level or line-level number is re-measured
here, and the one line-layer claim the tilt could have disturbed -- that the concentration is in
the body of the line and not at its edges (wave 16 §2.3) -- is a different measurement and is
not re-opened.

---

## 7. Judgement calls

- **The breadth and novel columns are wave 21's, not re-measured.** Re-running the battery on 33
  objects would be a second instrument, and this lane's question is about the relation those two
  columns make. The check is two objects re-measured live, both exact to 0.000.
- **The residual is defined against wave 21's linear fit** wherever the word "residual" appears
  without a form. That choice is what the lane is testing, so every table that quotes a residual
  also quotes the form it belongs to.
- **The tilt is measured on the full section for the manuscript and on a 6,259-token window for
  a real corpus.** That is the record's convention (wave 16 measured sections, wave 17 measured
  windows) and it is the reason `ZL:S` differs from wave 17's stored value by 0.043.
- **The tilt's null is the reference unigram, not the section's own frequency profile.** The
  null therefore includes the section-to-corpus frequency difference as signal, which is what
  the measurement is for; a null built from the section's own unigram would test only sampling.
- **The manuscript indicator is a label, not a mechanism.** It is reported because it says how
  much of the residual a single per-text offset absorbs (−0.177, t −9.9), not because "being the
  manuscript" explains anything.
- **The arms are one seed each.** Wave 21 ran two; the tilt is a coarse enough statistic that the
  head and tail bands move by less than 0.05 between seeds, and the comparison here is between
  arms that differ by 0.2 or more on the tail.
- **`template`'s head band is 0.00** because it realizes no form among the reference's 10
  commonest types; its 3.35 beyond rank 400 is the other side of the same fact. It is reported
  as measured and not as a near miss.

---

## 8. Limits

- **33 objects, four of them sections of one text.** The effective sample for "does the relation
  hold for texts" is 29, and the manuscript's sections are not independent draws. The lane says
  so by quoting both the 33-object fit and the fit on the 28 real corpora alone, and the two
  disagree by a factor of two on the size of the residual.
- **The curvature is confounded with language composition.** The 28 real corpora are English,
  Latin, German, Italian, Spanish, Arabic and Hebrew at different headrooms, and a language
  offset would produce an apparent curvature. With 28 objects in seven groups the two cannot be
  separated, and the lane does not claim the curvature is a property of the relation rather than
  of the sample.
- **The tilt's null is a unigram null.** It holds frequencies and destroys order and section
  structure, so it answers "is this more concentration than resampling this vocabulary gives"
  and not "is this more than a text of this register gives". Wave 17's register comparison is
  the instrument for the second question and it is not repeated here.
- **One length summary is replaced by one other.** The tail term is the long-word share; a
  two-parameter length model, or the full length distribution inside the reach, is untested.
- **The arms' tilt is measured on generated streams with B's break placement**, which is wave
  21's convention and makes the tilt comparable to B's but not to a real corpus's.
- **A Voynich word and an English word are not the same object**, and a band boundary at rank
  400 is not a linguistic category. The comparison is between symbol streams under one
  operation.
- Nothing here is a decipherment. No number here says what a word means.

---

## 9. Files and reproduction

```
wave22/headroom/
├── README.md                  this report
├── code/
│   ├── w22lib.py              the table, the forms, the tilt, the null
│   ├── w22run.py              the four experiments
│   └── run.sh                 the whole lane
├── data/
│   ├── e01_relation.json      the 33 objects, the headroom, and the reproduction check
│   ├── e02_form.json          nine forms, leave-one-out, the extrapolation, the range
│   ├── e03_tilt.json          the tilt on every object, its null, and the relations
│   └── e04_mechanism.json     six generators against B's tilt
└── tables/
    ├── t01_relation.csv       the 33 objects
    ├── t02_forms.csv          the nine forms and where each puts the manuscript
    ├── t03_tilt.csv           head and tail band by object
    └── t04_mechanism.csv      the arms and B
```

```bash
cd labs/instinct/wave22/headroom/code
python3 w22run.py e01     # ~11 s, the table and two live reproductions
python3 w22run.py e02     # ~1 s, the forms and the extrapolation
python3 w22run.py e03     # ~9 s, the tilt on 33 objects and two nulls
python3 w22run.py e04     # ~5 s, six generators
```

Python 3.10, numpy and scipy, one core, no network. Every stage writes its own JSON under
`../data` and its own CSV under `../tables`. `e01` must run before `e02`, `e03` and `e04`,
because they read its table; `e04` reads `e03`'s tilt.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi) and to the
Beinecke Rare Book and Manuscript Library, Yale University, which holds MS 408. The 28 real
corpora are public-domain sources named with URL and fetch date in
`wave17/register/data/PROVENANCE.json`. Page images are not redistributed here.
