# Wave 20 lane B: the page's mean word length, and the length-position ratio

Two items, both carried from earlier waves and both about word length. The first
is wave 16's page-scale serial correlation in mean word length, 0.369 against a
section null of 0.134, which died under a quire null at z 1.2 and was left on the
open list as "a hint that quires differ in register". Nine quires is a thin null,
so the branch's own next-steps list asks for a wider set of gatherings or a
within-quire design. This lane runs both. The second is wave 14's length-position
ratio under a form table, 1.664 in the corpus against 1.234 in one data file and
1.20 in the same lane's prose; the lane settles which arm owns which number and
then asks whether the drop is a cost of the mechanism or a fact about the text.

Bottom line in eight sentences.

1. **Quires differ in mean word length, and the difference is not the section
   mixture.** 0.397 of the page variance is between quires on ZL3b and 0.381 on
   IT2a, against 0.099 expected from exchangeable pages; F is 6.01 and 5.63; and
   after the section means are removed, 0.266 and 0.173 of what is left is still
   between quires (`data/e01_instrument.json`). That is what the quire null was
   buying, and it is real.
2. **The page-scale serial part does not become a general result on either
   design.** On wave 16's own corpus the within-cell correlation is **0.505**
   against a null of 0.320 (z 2.25, p 0.013) on ZL and **0.543** against 0.319
   (z 2.90, p 0.001) on IT2a, which looks like a result until the quires are
   taken apart: it is **quire M** and nothing else. M alone gives 0.514 and 0.556
   (p 0.009 and 0.006); dropping M leaves **−0.06 and +0.01**
   (`data/e03_within.json`).
3. **M is also the whole of section B**, nineteen of its twenty pages, so the one
   quire that carries the effect is the one quire that is a section. The design
   cannot separate "one gathering's internal drift" from "one section's internal
   drift", and with nine quires neither generalises.
4. **The wider set of gatherings gives a positive that is not one quire, and it
   is not the labelled corpus either.** The whole manuscript is 207 pages, sixteen
   quires and 155 within-cell pairs: 0.488 against 0.341 (z 2.54) on ZL and 0.426
   against 0.284 (z 2.58) on IT2a, and it survives dropping any single quire
   except I. On the 153 labelled pages it is **0.020** (z 1.63, p 0.055) and
   **0.046** (z 1.96, p 0.026), so the pooled positive leans on the eleven
   unlabelled astronomical and cosmological pages (`data/e02_wider.json`).
5. **Neither design can decide it, and the power says why.** 66 within-cell pairs
   detect a within-quire correlation of 0.20 four times in ten and one of 0.30
   seven times in ten; 155 pairs detect 0.20 six and a half times in ten. Below
   0.2 both designs are blind (`data/e03_within.json`, `tables/t03_power.csv`).
6. **So item 4.2 closes as a bound and not as a result.** Quires differ in level;
   there is no page-scale serial process in mean word length that any design here
   can demonstrate, and the wider labelled design excludes one above about 0.16.
   The number to quote is the quire structure, not a page process.
7. **The length-position ratio: 1.2344 is F2's value and 1.20 is S4's.** The six
   form-table arms run 1.202 to 1.251, so wave 14's "1.20" is the family's floor
   quoted as if it were every arm, and `e07_open.json`'s 1.2344 is the headline
   arm. Both files are right about their own arm (`data/e04_ratio.json`).
8. **The 1.664 is a fact about the text and the drop is a cost of the prefix, not
   of the boundary term.** Against the same character model with no form term
   (1.605 on ZL, 1.722 on IT2a), the prefix costs 0.39 and 0.47 of the ratio
   (1.213, 1.257); the same table imposed by substitution, at the same in-line
   MI, costs 0.05 and 0.05 (1.553, 1.676). And the reference itself is
   transcription-dependent: 1.664 on ZL3b against **1.524** on IT2a, a third of
   the gap the item is about.

Nothing here is a decipherment. No number here says what a word means.

---

## 1. The instrument

Imported, not re-implemented: wave 16's page table, block labels and both nulls;
wave 14's form table, score battery and generators; wave 12's character model,
width hazard and state machine; wave 10's parse, corpus and length-position
definition. The corpus reproduces: 82 pages, 2,467 lines, 23,143 tokens, 4,823
types on ZL3b, and 2,466 lines and 22,822 tokens on IT2a (`data/e01_instrument.json`).

Wave 16's three numbers reproduce to the digit:

| corpus | r | global null | section null | z | quire null | z | p |
|---|---:|---:|---:|---:|---:|---:|---:|
| ZL3b | 0.369 | −0.011 | 0.134 | 2.46 | **0.270** | **1.23** | 0.109 |
| IT2a | 0.374 | −0.010 | 0.205 | 2.03 | **0.265** | **1.42** | 0.084 |

`data/e01_instrument.json`, `nulls`. The wave's 0.369 / 0.134 / 2.5 and its
"dies under the quire null at z 1.2 and 1.4" are its own numbers.

Two instruments are added, and both are the point of the lane.

**The register label as a page field.** Wave 16 carried section, quire and hand.
The Currier label is added here because the wider corpus mixes registers and a
quire can hold pages of both: eleven pages of the manuscript carry no label at
all, and they are the astronomical and cosmological pages. A null built inside
(quire, section, register) cells is the only one that can separate a page-scale
process from a register boundary.

**The within-cell statistic.** Wave 16's statistic is the lag-1 correlation of
the whole 82-page series. That series has 81 adjacent pairs, 73 of them inside a
quire, and the permutation moves only those 73, so the eight cross-quire pairs
enter the correlation but not the null, and their noise dilutes the test. The
within-cell statistic computes the correlation over the pairs the null can
actually move, and nothing else:

| corpus | statistic | r | null | sd | z | p | pairs |
|---|---|---:|---:|---:|---:|---:|---:|
| ZL3b | whole series, quire null | 0.369 | 0.270 | 0.080 | 1.23 | 0.109 | 81 |
| ZL3b | within-cell, raw | 0.505 | 0.320 | 0.082 | **2.25** | 0.013 | 66 |
| ZL3b | within-cell, centred | 0.091 | −0.131 | 0.130 | 1.71 | 0.045 | 66 |
| IT2a | within-cell, raw | 0.543 | 0.319 | 0.077 | **2.90** | 0.001 | 66 |
| IT2a | within-cell, centred | 0.171 | −0.129 | 0.122 | 2.47 | 0.006 | 66 |

`data/e03_within.json`, `designs.*.same` and `designs.*.centred`. The raw and the
centred versions are the same quantity with and without the cell means in the
denominator; the centred null is negative by construction, about
−1/(n_cell−1), which is why every number here is quoted against its own
permutation and never against zero.

## 2. What the quire null is: quires differ in level

| | between-quire share | expected | F | p | quire-within-section share | split-half r | Spearman-Brown |
|---|---:|---:|---:|---:|---:|---:|---:|
| ZL3b | **0.397** | 0.099 | **6.01** | <0.001 | **0.266** | 0.536 | 0.698 |
| IT2a | **0.381** | 0.099 | **5.63** | <0.001 | 0.173 | 0.615 | 0.761 |

`data/e01_instrument.json`, `var_share_quire`, `expected_share_quire`,
`quire_F`, `nested_quire_in_section`, `split_half`. The expected share is
(k−1)/(n−1), what exchangeable pages produce on their own; the observed share is
four times it, and it survives removing the section means. Section alone explains
0.183 of the variance on ZL (0.258 on IT2a) against 0.049 expected, so the quire
is the finer level and it is doing more work than the section.

The quire means, from `tables/t01_quires.csv` (ZL3b, section in brackets):

| quire | D [H] | E [H] | F [H] | G [H] | H [H/T] | M [B/T] | N [C/T] | Q [H] | T [S] |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pages | 4 | 8 | 8 | 4 | 3 | 20 | 6 | 6 | 23 |
| mean chars/word | 4.910 | 4.562 | 5.065 | 4.746 | 5.354 | 4.987 | 4.905 | 5.050 | 5.237 |

Six quires of one section (H) run 4.56 to 5.35, which is the spread the quire
null is built on. **M holds 19 of the 19 pages of section B and one page of T**;
that identity matters in §3.

One caveat on the level test: a page mean is measured with error. Splitting each
page's words into two halves correlates the halves at 0.536 (ZL) and 0.615 (IT2a),
so the full page mean is worth 0.698 and 0.761 of itself, and part of the
between-page variance the F test uses is sampling noise. That makes the F test
conservative for "quires differ" and it attenuates every serial correlation here
by the same factor; the power simulation in §4 is run on series that carry the
same sampling noise, so its detection rates are in the same units as the
observed statistics.

## 3. The two designs

### 3.1 The within-quire design on wave 16's corpus

Cells are (quire, section, register): 12 cells, 66 adjacent pairs. The pooled
statistic is positive on both transcriptions (0.505 / 0.543, z 2.25 / 2.90), and
the per-quire breakdown takes it apart (`data/e03_within.json`, `per_quire`):

| quire | pairs | r, ZL | p, ZL | r, IT2a | p, IT2a |
|---|---:|---:|---:|---:|---:|
| M (section B) | 17 | **0.514** | **0.009** | **0.556** | **0.006** |
| T (section S) | 22 | −0.115 | 0.619 | 0.102 | 0.233 |
| E, F (section H) | 7, 7 | −0.134, 0.072 | 0.48, 0.27 | −0.131, −0.195 | 0.48, 0.55 |
| Q (section H) | 5 | −0.127 | 0.434 | −0.481 | 0.758 |

The per-quire column is the centred statistic, the same one whose pooled value is
0.091 on ZL and 0.171 on IT2a; the raw pooled value of 0.505 is the same pairs
with the cell means left in the denominator. The jackknife is the whole of it:
dropping quire M leaves **−0.062** (z 0.64) on
ZL and **0.010** (z 1.16) on IT2a, and dropping any other quire leaves the pooled
value between 0.07 and 0.25. One quire out of nine carries the statistic, and that
quire is section B. Since section B is one quire, the two are not separable here
at all: "quires differ in register" and "section B drifts inside itself" are the
same sentence about this corpus.

### 3.2 The wider set of gatherings

The whole manuscript, ZL3b and IT2a: 207 and 206 pages, sixteen quires, seven
section labels, 114 pages of register A, 82 of B and 11 unlabelled
(`data/e02_wider.json`).

| | ZL3b | IT2a |
|---|---:|---:|
| pages / quires / pairs | 207 / 16 / 155 | 206 / 16 / 156 |
| r, whole series | 0.385 | 0.343 |
| quire null | 0.256 ± 0.055 | 0.203 ± 0.055 |
| z, whole series | 2.32 | 2.55 |
| within-cell r (raw) | 0.488 | 0.426 |
| within-cell null | 0.341 ± 0.058 | 0.284 ± 0.055 |
| **z, within-cell** | **2.54** | **2.58** |
| within-cell r, centred | 0.106 | 0.084 |
| **labelled pages only (153 pairs)** | **0.020 (z 1.63, p 0.055)** | **0.046 (z 1.96, p 0.026)** |
| between-quire share / expected | 0.329 / 0.073 | 0.281 / 0.073 |

The wider design does what the brief asked of it: with 155 pairs instead of 66 it
turns the whole-series test from z 1.2 into z 2.3 and 2.5 on both transcriptions,
and it holds up under the jackknife: dropping any single quire leaves the pooled
z between 1.71 and 2.60, the weakest cases being quire I on ZL and quire M on
IT2a. But it does not
survive restricting to the 153 labelled pages: the excess falls to 0.020 on ZL
(z 1.63, p 0.055) and 0.046 on IT2a (z 1.96, p 0.026). The eleven unlabelled
pages are the astronomical and cosmological leaves; quire I holds seven of them,
and dropping that quire is what costs the pooled statistic the most on ZL.

The same battery on the same design, for the other page measures
(`data/e02_wider.json`, `battery`, within-cell centred, both corpora):

| series | r, ZL | z, ZL | r, IT2a | z, IT2a |
|---|---:|---:|---:|---:|
| chars/word | 0.106 | 2.45 | 0.084 | 2.42 |
| glyphs/word | 0.020 | 1.62 | −0.012 | 1.25 |
| chars/line | 0.166 | 2.06 | 0.148 | 2.05 |
| words/line | 0.139 | 1.82 | 0.128 | 1.83 |
| para-final share | 0.076 | 2.41 | −0.053 | 1.08 |
| type-token ratio | −0.004 | 1.40 | 0.004 | 1.43 |
| hapax share | −0.075 | 0.59 | −0.179 | −0.75 |
| `-m` line-final share | −0.017 | 1.14 | −0.111 | 0.10 |

Mean word length is not the only measure with a positive here: characters per line
carries the same excess at the same z on both transcriptions, which wave 16 did
not find within section on the 82-page corpus (z 0.5). The difference is the
design, not the text: 155 pairs see what 70 cannot.

## 4. What the designs can see

The detection rate for a within-cell AR(1) of size ρ, at the 5 per cent critical
value each design's own permutation null sets, on series that keep the real cell
means and the real within-cell spread (`data/e03_within.json`, `power`;
`tables/t03_power.csv`):

| ρ | 0.00 | 0.05 | 0.10 | 0.15 | 0.20 | 0.30 |
|---|---:|---:|---:|---:|---:|---:|
| 9 quires, 66 pairs | 0.04 | 0.10 | 0.21 | 0.29 | 0.41 | 0.69 |
| 16 quires, 155 pairs | 0.02 | 0.09 | 0.26 | 0.45 | 0.65 | 0.92 |

The false-positive rate at ρ = 0 is 0.04 and 0.02, so the nulls are honest. The
sensitivity is the finding. **At 80 per cent power the nine-quire design needs a
within-quire correlation of about 0.35 and the sixteen-quire design about 0.26.**
At the size the branch actually measures, 0.09 to 0.17 centred, the nine-quire
design detects it two times in ten and the sixteen-quire design three to four
times in ten, which is the whole reason the item could not be closed before and
is why it now closes as a bound.

## 5. What item 4.2 becomes

The item asked whether a wider set of gatherings or a within-quire design decides
whether the page's mean word length carries a page-scale process. The answer is
that neither decides it, and the numbers now say what is left:

- **Quires differ in level.** 0.397 / 0.381 of the page variance between quires
  against 0.099 expected, F 6.01 / 5.63, and 0.27 and 0.17 of the within-section
  variance is still between quires. This part of wave 16's reading stands, with a
  number.
- **No page-scale serial process is demonstrated.** The one quire that carries
  the within-quire statistic is M, which is also section B; the wider corpus's
  pooled positive is not there on its labelled pages; and the designs are blind
  below about 0.26.
- **The bound.** On the 153 labelled pairs of the wider design the within-cell
  correlation is 0.020 (ZL) and 0.046 (IT2a) with a null sd of 0.083, so a
  within-quire serial process in mean word length above about **0.16** is
  excluded at 95 per cent one-sided. That is the sentence item 4.2 should carry
  instead of the hint.

## 6. Item 4.4: which number is right

Read from the files, not from either lane's prose (`data/e04_ratio.json`, `arms`;
`tables/t04_arms.csv`):

| arm | len-pos ratio | source |
|---|---:|---|
| corpus, ZL3b | 1.6643 | `wave12/joint/data/e01_instrument.json` |
| corpus, IT2a | **1.5243** | `wave14/boundary/data/e06_it2a.json` |
| S2 (no form term) | 1.6676 | `wave12/joint/data/e02_S2.json` |
| S4 (8-class onset) | 1.2032 | `wave12/joint/data/e02_S4.json` |
| F1 | 1.2020 | `wave14/boundary/data/e03_generate.json` |
| **F2** | **1.2344** | `wave14/boundary/data/e03_generate.json` |
| F3 | 1.2056 | same |
| F2, held out | 1.2514 | same |
| F2, table across the break | 1.2408 | same |
| `e07_open.json`, "real" | 1.6643 | `wave14/boundary/data/e07_open.json` |
| `e07_open.json`, "best" (F2) | 1.2344 | same |

So the discrepancy is an arm label and not a measurement. **1.2344 is F2's own
value** and the open item's own "best" row names F2. **1.20 is S4's**, and F1 and
F3 sit at 1.202 and 1.206 with it. The six form-table arms run 1.202 to 1.251, so
wave 14's prose, "every model here, S4 included, drops the length-position ratio
from 1.664 to 1.20", is the floor of the family quoted as if it were the family,
and it understates F2 by 0.03. The state of knowledge's "1.234 (F2) and 1.20 under
S4" is right and needs no change.

There is a second number in that table the branch has not been quoting: **the
corpus's own ratio is 1.664 on ZL3b and 1.524 on IT2a**, a difference of 0.14,
which is a third of the 0.43 gap between the corpus and F2. Both are recorded
in the files (`wave14/boundary/data/e06_it2a.json`, `real.len_pos_ratio`) and
neither lane's prose mentions the second.

## 7. Item 4.4: a cost of the mechanism, or a fact about the text

Four arms on the same corpus, the same character model, the same width hazard and
the same position vocabularies, differing only in how the first glyph is imposed
(`data/e04_ratio.json`, `generated`; `tables/t05_impose.csv`; four replications on
ZL3b and three on IT2a, mean ± sd):

| arm | how the onset is imposed | len-pos, ZL | len-pos, IT2a | in-line MI, ZL |
|---|---|---:|---:|---:|
| corpus | nothing | **1.664** | **1.524** | 0.261 |
| S2 | not at all | 1.605 ± 0.099 | 1.722 ± 0.023 | 0.012 |
| F2 | prefix: the word starts at the imposed glyph | 1.213 ± 0.034 | 1.257 ± 0.035 | 0.204 |
| F2 by substitution | the word is generated whole, its first glyph replaced | **1.553 ± 0.048** | **1.676 ± 0.124** | **0.214** |
| O2, the oracle | a real word drawn from the corpus's own vocabulary, conditioned on the glyph | 1.056 ± 0.015 | 1.038 ± 0.027 | 0.204 |

The corpus row's in-line MI is wave 14's (`wave14/boundary/data/e01_instrument.json`);
the arms' are this lane's. The S2 row in §6 is wave 12's recorded run at 1.6676;
the S2 row here is this lane's re-run of the same arm at 1.605, and §7 uses the
re-run so that all four arms come from one corpus and one generator. Read by row.

**The character model has most of the ratio.** S2, which imposes nothing, gives
1.605 on ZL and 1.722 on IT2a against the corpus's 1.664 and 1.524: 0.06 below on
one transcription and 0.20 above on the other, which is the size of the
transcription difference itself and is why every comparison below is made against
S2 on the same corpus rather than against 1.664. So the line-final short-word
profile is not something the boundary term has to buy; it arrives with the
position vocabularies.

**The prefix is what costs it.** F2 gives 1.213 and 1.257, which is 0.39 below S2
on ZL and 0.47 below it on IT2a. The operation is arithmetic: `prefix` starts the
character model at the imposed glyph, so an in-line word is generated from a start
the model did not choose, and the words that change length are the short ones at
the line's end, which is exactly the class the ratio is built on. Prepending one
glyph to every non-initial word of the real corpus, with no model behind it, moves
the ratio from 1.664 to 1.470 on ZL and from 1.524 to 1.635 on IT2a
(`data/e04_ratio.json`, `real`), so the arithmetic alone does not fix the
direction on both transcriptions, and the model comparison is the sharper test.

**The same information does not cost it.** F2 by substitution imposes the same
first glyph from the same table, at the same in-line MI (0.214 against 0.204), and
keeps the ratio at 1.553 and 1.676, 0.05 below S2 on both transcriptions against
the prefix's 0.39 and 0.47. The word's interior does not match the imposed onset, so this
is a control and not a generator: it shows that the boundary information and the
length profile are compatible, and that what separates them in F2 is the length
distortion, not the term.

**And conditioning a vocabulary on the onset costs it too.** The oracle arm, which
draws real words from the corpus's own position vocabularies conditioned on the
imposed glyph, collapses to 1.056 and 1.038. That is the third mechanism and it
says the ratio lives in the joint of length and onset: force the onset and the
length follows it. It is the reason the item cannot be closed by "the table buys
MI and pays here": the table buys MI, and the two ways of imposing it each pay a
different price for the same reason.

So the answer to the brief's question: **1.664 is a fact about the text, and the
drop to 1.234 is a cost of the prefix, not of the boundary term.** The item's
"no arm in the branch has both" is true of the arms that exist, and it is an
artefact of the two implementations rather than a property of the mechanism: an
imposition that leaves the length distribution alone keeps the ratio and the MI.

## 8. Judgement calls

- **The primary design is the within-cell one, and it is reported raw and
  centred.** The raw version keeps the cell means in the correlation, which is
  what makes it comparable with wave 16's whole-series number; the centred version
  removes them, which is what makes the per-quire table readable. Both are in the
  data files and the verdict does not depend on which is quoted.
- **The cell is (quire, section, register).** Quire alone leaves section runs
  inside a cell, section alone leaves quires inside a section, and neither leaves
  the register boundary out. Hand is reported as a fourth, stricter variant and
  moves nothing: z 1.88 on ZL and 2.60 on IT2a against 1.71 and 2.47
  (`data/e03_within.json`, `hand_cells`).
- **The wider corpus is not the branch's corpus.** It is all 207 pages, both
  registers and the eleven unlabelled pages. It is used because the brief asks
  for a wider set of gatherings and because sixteen quires is the widest the
  manuscript offers; every claim drawn from it is reported with the labelled-only
  version beside it.
- **The power simulation assumes the effect is a within-cell AR(1).** A drift of
  another shape (a step, a slow trend) would have a different detection curve, so
  the floors in §4 are the floors for this shape. The nulls' false-positive rates
  at ρ = 0 (0.04 and 0.02) say the permutation itself is honest.
- **The length-position ratio is wave 10's definition to the letter**: the
  bottom third against the top third of word length, the cut recomputed on each
  corpus. It is a ratio of two rates over a third of a corpus each, so it is
  noisy: the substitution arm's sd is 0.048 on ZL and 0.124 on IT2a, and no
  difference below about 0.1 should be read.
- **The substitution control is not a generator.** It imposes the table's glyph
  on a word whose interior was generated for a different onset. It exists to
  separate the information from the length, and it should not be quoted as a
  model of the text.
- **Nothing here uses the images.** Whether quire M's internal drift is a change
  of content, of hand or of layout is outside what these numbers can say.

## 9. What this withdraws

- **Wave 16, `pagewidth` §4**, "It does not survive the quire null, 0.369
  against 0.270 on ZL (z 1.2) and 0.374 against 0.265 on IT2a (z 1.4), so most of
  it is quires differing in register rather than a page-scale process." The first
  clause stands and the second is now a number: quires differ in level (0.397 of
  the variance against 0.099 expected, F 6.01). "Rather than a page-scale
  process" is withdrawn in the sense that the nine-quire design could not have
  seen one: it detects a 0.2 process four times in ten.
- **Wave 16, `pagewidth` §10**, "the page-scale signal that survives within
  section is in mean word length, not in width, and it does not survive the quire
  null." Withdrawn. On the wider design characters per line carries the same
  excess as mean word length (z 2.06 and 2.45 on ZL, 2.05 and 2.42 on IT2a), so
  the specificity was the 82-page design's, and the within-quire statistic does
  not die at the quire null.
- **Wave 16, `README.md` open item 3**, "The page's mean word length, 0.369
  against a null of 0.134 at z 2.5 on ZL, which dies under the quire null at z 1.2
  and so is a hint about quire-level register, not a result." Closed as a bound:
  quires differ in level, no page-scale process is demonstrated, and the wider
  labelled design excludes one above about 0.16.
- **STATE_OF_KNOWLEDGE §4.2** ("It is a hint that quires differ in register, not
  a result, and it needs a quire-level test with more quires than nine to become
  one") and **§8 item 2** ("Nine quires is too few for the null it dies under; a
  wider set of gatherings, or a within-quire design, would decide whether it is a
  register hint or nothing"). Both are answered: the wider set exists and is
  sixteen quires, the within-quire design exists, and neither decides it. The
  replacement wording this lane proposes:

  > **4.2 The page's mean word length, closed as a bound.** Quires differ in mean
  > word length: 0.397 of the page variance is between quires on ZL3b (0.381 on
  > IT2a) against 0.099 expected from exchangeable pages, F 6.01 and 5.63, and
  > 0.266 and 0.173 of the within-section variance is still between quires. No page-scale
  > serial process in it is demonstrated. The within-quire correlation is 0.505
  > against 0.320 on ZL and 0.543 against 0.319 on IT2a, but it is quire M alone,
  > which is also the whole of section B; the wider sixteen-quire corpus gives
  > 0.488 against 0.341 and 0.426 against 0.284, and 0.020 and 0.046 on its
  > labelled pages. The nine-quire design detects a within-quire correlation of
  > 0.20 four times in ten and the sixteen-quire design six and a half, so a
  > process above about 0.16 is excluded and anything smaller is invisible.
  > Source: `wave20/wordlength §2-§5`; `data/e01_instrument.json`,
  > `data/e02_wider.json`, `data/e03_within.json`.

- **Wave 14, `boundary` §4**, "The table's cost is the length-position ratio, and
  it is inherited. Every model here, S4 included, drops the length-position ratio
  from 1.664 to 1.20, because prefixing a word with a chosen first glyph distorts
  its length." Withdrawn as an attribution and corrected as a number: the cost is
  the prefix, not the table, and the arms run 1.202 to 1.251 with F2 at 1.234.
- **Wave 14, `boundary` §10**, "A form table over a character model can only
  impose the first glyph by prefixing, which costs the length-position ratio (1.20
  against 1.66)." Withdrawn. Substitution imposes the same glyph at the same MI
  and keeps the ratio (1.553 and 1.676).
- **Wave 14, `README.md` open list**, "the length-position ratio under a form
  table (1.664 against 1.20, a cost of the mechanism)". Corrected to 1.664 against
  1.234 (F2), 1.202 to 1.251 across arms, and reattributed: a cost of the prefix.
- **STATE_OF_KNOWLEDGE §4.4** ("The table buys in-line MI and pays for it in the
  line-final short-word profile, and no arm in the branch has both") and **§8 item
  4** ("The table buys in-line MI and pays here, and no arm has both"). The
  observation is true of the arms that exist and false as a statement about the
  mechanism. Replacement wording:

  > **4.4 The length-position ratio under a form table, closed as a cost of the
  > prefix.** The corpus's ratio is 1.664 on ZL3b and 1.524 on IT2a. The six
  > form-table arms run 1.202 to 1.251, with F2 at 1.234, and the whole drop is
  > the prefix: against the same character model with no form term (1.605 and
  > 1.722) the prefix costs 0.39 and 0.47, while the same table imposed by
  > substitution, at the same in-line MI of 0.21, costs 0.05 and 0.05. The ratio
  > and the boundary information are not in conflict; the prefix's length
  > distortion is the price, and an imposition that leaves the length
  > distribution alone does not pay it. Whether a coherent generator
  > can hold both is untested; wave 13's word-table machine is where to try.
  > Source: `wave20/wordlength §6-§7`; `data/e04_ratio.json`.

- **Not withdrawn.** Wave 16's section-mixture result for the width (chars per
  line at 0.260 against a section null of 0.225) stands as a statement about the
  82-page corpus. This lane adds that the same series carries a within-cell excess
  of 0.166 at z 2.06 on the 207-page corpus, which is a power limit of the smaller
  design and not a contradiction: 0.166 is inside the 0.17 bound wave 16 set.

## 10. Limits

- **n is 66 within-cell pairs on nine quires and 155 on sixteen.** The floors in
  §4 are the floors at those n; nothing here rules out a page-scale process of
  0.1, and the lane does not claim to.
- **Section B and quire M are the same pages.** 19 of B's 19 pages sit in M. No
  design on this corpus can separate a section's internal drift from a
  gathering's, and the lane does not try.
- **The wider corpus mixes registers**, and the register boundary inside a quire
  is where the eleven unlabelled pages enter; seven of them are in quire I. The
  labelled-only row is the honest one and it is borderline on both transcriptions.
- **The page mean is measured with error.** Split-half reliability is 0.536 (ZL)
  and 0.615 (IT2a), so every correlation here is attenuated; the power simulation
  carries the same noise, so the comparison between designs is fair but the
  absolute values are lower bounds on the true serial correlation.
- **The length-position ratio is noisy and cut-dependent.** The thirds are
  recomputed on each corpus, the substitution arm's sd is 0.048 (ZL) and 0.124
  (IT2a), and the corpus's own value differs by 0.14 between transcriptions.
- **The substitution and oracle arms are controls, not models.** Neither is a
  candidate generator of the text.
- Nothing here is a decipherment.

## 11. Files and reproduction

```
wave20/wordlength/
├── README.md                 this report
├── code/
│   ├── w20blib.py            page corpora, both statistics, both nulls, the power
│   │                         simulation, the three ways to impose a first glyph
│   └── w20brun.py            the experiments, e01 to e05
├── data/
│   ├── e01_instrument.json   §1, §2: the corpus, wave 16 reproduced, the quire level
│   ├── e02_wider.json        §3.2: the whole manuscript, sixteen quires
│   ├── e03_within.json       §3.1, §4: the within-quire design, the per-quire table, power
│   ├── e04_ratio.json        §6, §7: the arms, the arithmetic, the three impositions
│   └── e05_verdict.json      §5, §9: the two verdicts assembled
└── tables/
    ├── t01_quires.csv        §2: quire, section, register, pages, mean chars/word
    ├── t02_perquire.csv      §3.1: the per-quire within-cell statistic
    ├── t03_power.csv         §4: detection rate by effect size and design
    ├── t04_arms.csv          §6: every recorded length-position ratio, with its file
    └── t05_impose.csv        §7: the four impositions
```

```bash
cd labs/instinct/wave20/wordlength/code
python3 w20brun.py instrument   # ~15 s
python3 w20brun.py wider        # ~40 s
python3 w20brun.py within       # ~15 s
python3 w20brun.py ratio        # ~60 s, the generators
python3 w20brun.py verdict      # ~1 s
```

Offline, python3 plus numpy and scipy. The page table, block labels and both
nulls are wave 16's; the form table, score battery and generators are wave 14's;
the character model, width hazard and state machine are wave 12's; the parse,
corpus and length-position definition are wave 10's. Nothing is re-implemented
except the within-cell statistic, the power simulation, the substitution variant
and the arithmetic control.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi)
and to the Beinecke Rare Book and Manuscript Library, Yale University, which
holds MS 408. Page images are not redistributed here.
