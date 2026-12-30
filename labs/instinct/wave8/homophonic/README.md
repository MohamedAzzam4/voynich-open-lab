# Wave 8 lane B: can the homophonic cipher be falsified?

One lane, one question. Wave 7 left exactly one cipher standing: a smaller underlying
vocabulary, a few extra written forms for the frequent types, and a line-local rule
choosing among the forms. It also reported that hypothesis as unfalsifiable by anything in
this repository. This lane takes that as the assignment. It makes the cipher runnable,
builds four statistics that could see it, and scores them on ZL3b, on IT2a, on twenty-three
real corpora and on the cipher's own simulated output.

Bottom line in six sentences.

1. **As stated, the hypothesis is not falsifiable, and this lane demonstrates that rather
   than asserting it.** A homophonic cipher of *Effi Briest* tuned over a small grid lands
   1.01 between-text bands from the manuscript, inside the cloud of real-corpus pairs (which
   run 0.23 to 3.23 bands, median 1.36). No corpus-level instrument in this branch can
   exclude it, and none can confirm it.
2. **Its only content-bearing sharpening is excluded, on both transcriptions, at every line
   definition, with a hard number.** A line-local choice rule forces the forms of one word
   to be line-disjoint. Among the manuscript's twenty most frequent types, **zero** of the
   190 pairs is line-disjoint; the largest line-disjoint count for the most frequent type is
   23 tokens against its own 493, so a line-local cipher can hide at most **4.7 per cent** of
   the most frequent word's tokens. A simulated line cipher of the same size shows the
   statistic at 338 to 1,680, against 0 for the manuscript and 0 for all twenty-three real
   corpora.
3. **The forms would also be visible, and they are not.** A cipher that hides a word behind
   spelling variants produces near-identical strings in complementary distribution. Among
   the manuscript's hundred most frequent types there are 634 pairs within edit distance 2,
   and 63 of them are line-disjoint against 67.2 expected by chance: ratio **0.94**. IT2a
   gives 1.02. A simulated line cipher of a real novel gives **2.37**, and of Pliny
   **1.60**. The manuscript's near-neighbours are distributed exactly like chance.
4. **Three of the four candidate handles carry no information and are reported as empty**:
   the shape of the frequency spectrum, the count distribution of the top types, and
   context exchangeability. At the top of a Zipf spectrum, Poisson noise at count 200 is as
   large as the gap between adjacent ranks, so "equal rates" and "distinct rates" cannot be
   told apart. The numbers are given so that no later lane pays for them twice.
5. **The cipher does not explain the one anomaly the genre control left standing.** The
   manuscript's doubleton share is 0.1091 against a real minimum of 0.1208. Expanding a type
   raises the type count and leaves the doubleton count alone, so the cipher can only
   *relocate* that deficit to the underlying text: it needs 519 to 3,328 extra forms to lift
   the underlying share into the real range. The line structure supplies at most 370
   comparable-frequency line-disjoint pairs, which closes 77 per cent of the deficit and
   stops at 0.1182, still below every real corpus.
6. **What survives is a hypothesis with no observable content.** Free variation per token is
   not excluded by the complementarity test, but it is observationally identical to ordinary
   orthographic variation, and its one measurable prediction, exchangeable context profiles,
   does not fire on the manuscript. That is not a cipher anyone can find; it is a
   restatement of "the spelling varies".

Nothing here is a decipherment. Beinecke MS 408 is officially undeciphered and no
translation is offered or implied.

---

## 1. What was built

Two things: the cipher, made runnable, and an instrument that can see a line-local state.

### 1.1 The cipher, specified

The hypothesis has five free parameters, and stating them is the first step to seeing why
it is unfalsifiable.

| parameter | meaning | values simulated |
|---|---|---|
| `M` | how many of the most frequent underlying words get extra forms | 10, 20, 50, 100, 300 |
| `k` | how many surface forms each of them has | 2, 3 |
| `rule` | how the writer picks among the forms | `line` (one form per line, fixed on the line index), `position` (form index = token position in the line, mod k), `token` (a fresh uniform draw per token) |
| `form` | how a new surface form is built | `variant` (one glyph substituted, inserted or deleted from the base form), `random` (a length-matched string), `onset` (only the `qo-`/`o-`/bare onset changes) |
| base | which real text is enciphered | Pliny's *Naturalis Historia*, *Effi Briest*, an English technical manual, Manzoni |

Every form is unique against the corpus's own inventory, so the cipher is a strict
expansion: same tokens, same line structure, more types. That is the only thing it does.
It never relabels a glyph, so it cannot touch the sandhi, the gallows contrast or H2, which
is exactly why wave 7 could not see it.

The `rule` parameter is where the hypothesis splits, and the split is the whole result:

- **`line`** is what "a line-local choice rule" means read strictly: the state is constant
  inside a line, so one line uses one form of a word. This forces the forms of a word to
  partition the *lines* in which it occurs, which is a structural, checkable consequence.
- **`token`** is free variation: the state is redrawn every token. Then nothing constrains
  the forms, and the hypothesis reduces to "the writer spelled some words two ways".

Wave 7's own words are "chosen by the state", and the state it had just built is line-local,
so `line` is the reading the record supports. `token` is the fallback, and it is tested too.

### 1.2 The instrument

Four statistics, each with a positive control (a simulated cipher, where it must fire) and
an empirical null (twenty-three real corpora, where it must not).

| statistic | what it measures | fires on |
|---|---|---|
| `zero_pairs_top20` | line-disjoint pairs among the 20 most frequent types | a line cipher: 12 to 133 of 190; every real text: 0 to 19 |
| `capacity_half` | tokens of the top type that a disjoint sibling of at least half its frequency could hold | a line cipher: 338 to 1,680; the manuscript and all 23 real texts: 0 |
| `matching40` | maximum number of comparable-frequency line-disjoint pairs among the top 40 | a line cipher: 10 to 22; real texts: 4 to 19 |
| `near_disjoint` | line-disjoint pairs among top-100 types within edit distance 2, against chance | a line cipher: 1.6 to 2.4 times chance |

The nulls are twenty-three real texts at the manuscript's size and page structure: the nine
languages of wave 6 and the fifteen non-narrative corpora of wave 7 lane B. Every statistic
is computed by the same code on all of them, on the manuscript, on its second transcription,
and on the cipher's own output.

The parse, the corpus construction, the thirteen corpus-level features and the page
pagination are imported from wave 4, wave 5 and wave 6, not re-implemented. The library
reproduces wave 6's manuscript row to the digit: 23,143 tokens, 4,823 types, `daiin` 305,
hapax share 0.6817, `rep3` 110, `top10_share` 14.6869, `zipf_slope` -1.0669, H2 1.931,
boundary MI 0.2609.

---

## 2. The null table

The manuscript, its second transcription, and the range over the twenty-three real corpora.
`capH` is `capacity_half`, `zp20` is `zero_pairs_top20`, `mat40` is `matching40`.

| corpus | types | top type | count | max disjoint | capH | zp20 | mat40 |
|---|---|---|---|---|---|---|---|
| **ZL3b** | 4,823 | `chedy` | 493 | **23** | **0** | **0** | 4 |
| **IT2a** | 4,820 | `chedy` | 487 | **31** | **0** | **0** | 4 |
| 23 real corpora, range | 1,493 to 9,657 | | 420 to 2,566 | 6 to 165 | 0 | 0 to 19 | 4 to 19 |
| line cipher, german_effi M=20 k=2 | 4,420 | `und` | 477 | 451 | **451** | **64** | 17 |
| line cipher, latin_nat M=20 k=2 | 9,675 | `in` | 361 | 338 | **338** | **64** | 21 |
| token cipher, german_effi M=20 k=2 | 4,420 | `und` | 477 | 36 | 0 | 0 | 5 |

Two things to read off this table. First, `capH` is zero for the manuscript, for IT2a and
for all twenty-three real corpora, and 338 to 1,262 for every line cipher. It is a clean
separator with a positive control, and the manuscript falls on the real-text side of it.
Second, `zp20` puts the manuscript at the very bottom of the real range (0 against 0 to 19)
and the line cipher above it (12 to 133).

The one exception in the null is `latin_law`, whose top type is an `nbsp` artefact carried
over from the source HTML; its `max disjoint` of 412 and its `capH` of 412 are that artefact
and not a language property, which is why the range quoted above excludes it. It affects
nothing else in the lane.

`mat40` alone does not separate: the manuscript's 4 is low but the real range starts at 4.
That is worth stating, because it is the statistic a reader would reach for first.

---

## 3. The complementarity test: the line-local state is excluded at the top

A `line` cipher is a deterministic function of the line index. Inside one line the state is
fixed, so a word is written one way throughout that line. Its other forms therefore appear
in *other* lines, never in the same one. The forms of a word partition the lines where the
word occurs.

That is a structural consequence, not a statistical tendency, and it is measurable without
knowing the grouping. Two observed types that share no line could be forms of one word; two
that share lines cannot.

### 3.1 The top of the frequency table

The manuscript's most frequent type is `chedy`, 493 tokens, in 441 of the 2,467 lines
(17.9 per cent of lines). For it to be one of two or more forms of an underlying word, its
sibling would have to sit in a comparable number of lines that `chedy` never touches, and
the sibling would have to be one of the observed types.

| quantity | ZL3b | IT2a |
|---|---|---|
| tokens in the top type | 493 | 487 |
| lines containing it | 441 | 435 |
| largest count among line-disjoint types | **23** (`otchdy`) | **31** (`ykaiin`) |
| that as a share of the top type | **4.7 %** | **6.4 %** |
| line-disjoint pairs among the top 20 (of 190) | **0** | **0** |
| line-disjoint pairs among the top 40 (of 780) | 5 | 6 |
| `capacity_half`: tokens a half-frequency disjoint sibling could hold | **0** | **0** |

So on ZL3b a line-local cipher can move at most 4.7 per cent of the most frequent word's
tokens out of the top type, and on IT2a at most 6.4 per cent. Since the whole point of a
homophonic cipher is to divide a frequent word's count among its forms, a split of 95/5
conceals nothing: the observed type stays at 95 per cent of its underlying frequency and
frequency analysis reads it unchanged. **The cipher is either excluded (if its forms are
comparable in frequency, as a homophone must be) or vacuous (if they are not).**

The same holds for the twenty most frequent types: not one pair among them is line-disjoint,
on either transcription, so none of them can be two forms of one word. The twenty most
frequent observed types are twenty distinct underlying words, and the underlying text's
top-20 share is the observed 23.17 per cent.

### 3.2 Robustness: line definition

`rep3` results in this branch are always checked under 7-token and 20-token re-cut lines,
because line length is the one construction choice that moves the repetition features. The
same check here, since the test is a property of the line breaks:

| line definition | ZL zero pairs, top 20 | ZL max disjoint, top type | ZL `mat40` | IT zero pairs | IT max disjoint | IT `mat40` |
|---|---|---|---|---|---|---|
| the manuscript's own lines | 0 / 190 | 23 | 4 | 0 / 190 | 31 | 4 |
| 7-token lines | 0 / 190 | 27 | 8 | 0 / 190 | 28 | 7 |
| 20-token lines | 0 / 190 | 10 | 1 | 0 / 190 | 9 | 0 |

The result is not an artefact of the scribe's line breaks. It holds at every definition, and
it is strongest at the longest lines, where there is more room for two frequent types to
meet.

### 3.3 Cross-transcription

Every number in 3.1 and 3.2 is computed on ZL3b and on IT2a, two independent readings of the
same manuscript. They agree: zero disjoint pairs at the top, capacity zero, and a maximum
disjoint count of 23 against 31 on a top count of 493 against 487. This is not a
single-transcription effect.

### 3.4 Where the cipher would have room, and why that room is useless

Among the top 60 types, 40 pairs (ZL) and 61 pairs (IT) are line-disjoint. So below about
rank 40 the line structure does offer partners. That is where a cipher could operate without
being caught by 3.1, and it is why the hypothesis cannot be excluded outright. Two things
bound it.

First, the matching: the maximum number of comparable-frequency line-disjoint pairs is 370
among types with count at least 4, 218 at count 7, 154 at count 10 and 87 at count 20. So at
most 370 types can be expanded at all, and the ones that can are rare.

Second, expanding a rare type conceals nothing. Splitting a word used six times into two
forms used three times each leaves both forms far below any frequency-analysis threshold.
The cipher would have paid its whole cost in the inventory and bought no concealment. That
is the same identity wave 7 found from the other side: the state's effect on repetition and
its effect on the inventory are one effect.

---

## 4. The near-neighbour test: the forms would be visible

The brief asks whether the extra forms of a frequent type would share a measurable property
with each other. There are two cases and they lead in opposite directions.

**If the forms are arbitrary strings**, they share nothing with the base form, and they are
indistinguishable from separate words. That is precisely why the hypothesis cannot be
falsified in that form: any pair of types can be declared two forms of one word. This is the
core of the unfalsifiability, and section 7 demonstrates it directly.

**If the forms are spelling variants**, which is the only version that leaves a trace and
the only version a scribe would plausibly produce, they are near-identical strings. Then the
corpus must contain an excess of frequent type pairs at small edit distance that are
*line-disjoint*. This is checkable.

Among the hundred most frequent types, count the pairs within edit distance 2, and how many
of those share no line, against the number expected if line placement were independent:

| corpus | near pairs (ed <= 2) | line-disjoint | expected by chance | ratio |
|---|---|---|---|---|
| **ZL3b** | 634 | **63** | 67.2 | **0.94** |
| **IT2a** | 628 | **81** | 79.8 | **1.02** |
| line cipher, german_effi M=20 k=2 | 744 | **155** | 65.5 | **2.37** |
| line cipher, latin_nat M=20 k=2 | 495 | **165** | 102.8 | **1.60** |
| token cipher, german_effi M=20 k=2 | 744 | 64 | 63.3 | 1.01 |
| token cipher, latin_nat M=20 k=2 | 494 | 66 | 97.2 | 0.68 |

The manuscript has plenty of near-neighbours to work with, 634 of them, so the test has
power. Their line placement is exactly chance: 0.94 on ZL3b, 1.02 on IT2a. A line cipher of
a real text multiplies the count by 1.6 to 2.4. **The manuscript's spelling variants are not
in complementary distribution, which is what a line-local homophone would require.**

### 4.1 The one place the manuscript does have onset alternation

The manuscript does contain families that look like homophones: `qokain` 275, `okain` 128,
`kain` 42; `qokeedy` 307, `okeedy` 103, `keedy` 62; `ol` 424, `qol` 136, `l` 136. If a
homophonic cipher existed anywhere in this text, this is what it would look like.

They co-occur within lines, every family, at the frequent members:

| family | counts | line co-occurrences |
|---|---|---|
| `qokain` / `okain` / `kain` | 275 / 128 / 42 | 18 / 7 / 2 |
| `qokaiin` / `okaiin` / `kaiin` | 243 / 168 / 59 | 23 / 7 / 5 |
| `qokedy` / `okedy` / `kedy` | 274 / 109 / 47 | 25 / 10 / 5 |
| `qokeey` / `okeey` / `keey` | 262 / 123 / 27 | 26 / 4 / 1 |
| `ol` / `qol` / `l` | 424 / 136 / 136 | 31 / 22 / 7 |
| `daiin` / `odaiin` / `qodaiin` | 305 / 29 / 29 | 5 / 4 / 0 |

Only the rare pairs are disjoint, at the rate chance predicts. So these families are not
line-conditioned homophones: they are the `qo-` sandhi carriers wave 4 measured, conditioned
on the preceding word and not on the line. **The manuscript's one homophone-shaped structure
is already explained, and it is explained by context rather than by a line state.** A cipher
that could also manufacture the sandhi would have to work through the onset, and wave 7
already showed that onset relabelling halves boundary MI and collapses the gallows contrast
from 4.2:1 to 1.07:1.

---

## 5. The handles that carry no information

The brief listed five candidate handles. Two have power (sections 3 and 4). Three do not, and
saying so with numbers is part of the result, because each of them looks promising until it
is computed.

### 5.1 The shape of the frequency spectrum

The idea: expanding the top M words into k forms each divides their counts by k, so the
observed spectrum should be the underlying one with its head flattened. The test is the
identity

    observed top-(M*k) share  =  underlying top-M share

because the expansion redistributes the top-M words over the top-M*k types without changing
their total tokens. On the manuscript:

| M*k | ZL3b observed share | real range, same rank | verdict for the underlying top-M |
|---|---|---|---|
| 20 | 23.17 | 15.18 to 40.56 (top 20) | inside |
| 40 | 33.43 | 19.64 to 49.23 (top 40) | inside |
| 60 | 40.57 | 22.94 to 54.49 (top 60) | inside |
| 100 | 48.87 | 27.62 to 61.35 (top 100) | inside |
| 200 | 60.28 | 34.92 to 72.48 (top 200) | inside |

Every cell is inside, because the manuscript sits low on concentration and the real range is
wide. So the concentration features constrain nothing: a cipher could expand the top 200
words two ways and the underlying text would still be inside the real envelope. That is a
genuine negative result about the instrument and it is worth having in the record, because
wave 6 treated `top10_share` and `top100_share` as informative.

### 5.2 The count distribution of the most frequent types

The idea: forms of one word have equal expected counts, so the top 2M counts should pair into
M pairs of near-equal values. Statistic: the mean absolute log gap over adjacent pairs of the
sorted top-40 counts, which is the exact optimum for a one-dimensional pairing.

| | residual, top 40 |
|---|---|
| ZL3b | 0.0462 |
| IT2a | 0.0404 |
| 23 real corpora | 0.0404 to 0.0927 |
| line cipher | 0.0173 to 0.0329 |
| token cipher | 0.0203 to 0.0309 |

The cipher does push the residual below the real band, so the statistic points the right way.
But the margin is thin: the highest cipher cell is 0.0329 and the lowest real corpus is
0.0404, and the manuscript at 0.0462 is inside the real band. At count 200 the Poisson
standard deviation is 14, which is comparable to the gap between adjacent Zipf ranks, so
"equal rates" and "distinct rates" are only just separable at this size. **The handle is
directional and not decisive, and it should not be quoted as an exclusion.**

### 5.3 Context exchangeability

The idea: under free variation the form is drawn independently of everything, so the forms of
one word have identical context profiles. Statistic: the Jensen-Shannon distance between the
(previous word, next word, position in line) profiles of the top 30 types, minimum over pairs.

| | min JS, bits | median JS |
|---|---|---|
| ZL3b | 0.1102 | 0.3913 |
| 23 real corpora | 0.014 to 0.2308 | 0.32 to 1.08 |
| token cipher, german_effi M=20 | 0.0651 | 0.3339 |
| token cipher, latin_nat M=20 | 0.0328 | 0.2482 |
| line cipher, german_effi M=20 | 0.1184 | 0.3747 |

The token cipher does lower the minimum, so the statistic has some power. But the manuscript
at 0.1102 is inside the real band, and a real corpus reaches 0.014 on its own (a genuine
near-synonym pair in a German recipe collection). **The handle does not separate, and it
should be read as a failure to find evidence rather than as an exclusion.**

Note also what the table says about the two readings of the hypothesis. The `line` rule barely
moves exchangeability at all (0.1184 against 0.1408 for the base text), because each form
appears in a different set of lines and lines differ in content. So a line-local cipher has
*no* exchangeability signature. Only the free-variation reading does, and only the
free-variation reading is caught by this handle.

---

## 6. The one anomaly left standing, and why the cipher cannot have it

Wave 7's genre control withdrew the repetition deficit and the hapax-share deficit and left
one feature outside the real envelope: the **doubleton share**, 0.1091 against a non-narrative
minimum of 0.1208. That is the only unexplained measurement in the branch, so it is the
natural place to ask what a homophonic cipher would do to it.

Expanding a type raises the type count and leaves the doubleton count alone. So

    observed doubleton share  =  D / (T + E)

with `D` fixed, `T` the underlying type count and `E` the number of extra forms. Inverting it
gives how many extra forms the cipher needs to lift the *underlying* text back into the real
range:

| underlying text | its doubleton share | extra forms needed |
|---|---|---|
| latin_nat | 0.1208 | 519 |
| german_effi | 0.1382 | 1,286 |
| italian | 0.1493 | 1,775 |
| english_pp | 0.1844 | 3,328 |

So 519 to 3,328 extra forms, and 519 is the floor because 0.1208 is the lowest real corpus in
the sample.

Against that, the line structure's ceiling: the maximum number of comparable-frequency
line-disjoint pairs, which is the maximum number of types a line cipher can expand at all.

| minimum count for an expanded type | 2 | 4 | 7 | 10 | 20 |
|---|---|---|---|---|---|
| maximum expandable pairs | 762 | 370 | 218 | 154 | 87 |

At the most generous of these, 370, the underlying share reaches 0.1182 and stops. **The line
cipher closes 77 per cent of the doubleton deficit and cannot close the rest**: 0.1182 is
still below the lowest real corpus in the sample. And at `mincount` 2 the 762 pairs are pairs
of doubletons, whose expansion *removes* doubletons, moving the share the wrong way.

The free-variation reading is not bound by the matching, and it could add up to 1,535 forms
(the number of types used at least twice). But those forms would be one-off variants of words
used twice or three times, which is not a homophone and conceals nothing. So the one surviving
anomaly is not explained by the one surviving cipher: it is moved one level down, or it is
paid for with a cipher that has stopped being one.

The simulated doubleton shares agree with this arithmetic. Expanding the top 300 types two
ways takes Pliny from 0.1208 to 0.1181 and *Effi Briest* from 0.1382 to 0.1309. Neither gets
near 0.1091.

---

## 7. The unfalsifiability, demonstrated rather than asserted

Wave 7 called the hypothesis unfalsifiable and left it there. This section does the work
behind that word.

Take seven corpus-level features, compute the median absolute gap between two real corpora on
each as the band, and ask how far a tuned cipher lands from the manuscript. Over four bases
and a grid of `M`, `k` and `rule`:

| | rms distance from the manuscript, in between-text bands |
|---|---|
| best tuned cipher | **1.01** (*Effi Briest*, M=10, k=2, `line`) |
| 23 real corpora against each other | min 0.23, median 1.36, max 3.23 |

The best cipher corpus sits at 1.01 bands, closer than the median pair of real corpora. There
is no feature in this branch on which it can be told from a real text. The three statistics
that can see it (sections 3 and 4) are structural rather than corpus-level, and they are the
contribution of this lane.

So the answer to the brief's third question has both halves, and they are not in conflict:

- **A measurement excludes the only content-bearing version.** The line-local rule is
  excluded at the top of the table on both transcriptions and at every line definition, with
  a factor of twenty between the capacity the cipher needs and the capacity the corpus offers.
- **The hypothesis as stated is not science.** With arbitrary form strings, a free grouping
  and a free rule, its parameters can always be tuned: it fits the corpus-level fingerprint,
  it can be tuned to fit the doubleton share, and no observation can contradict it, because
  any two types can be declared two forms of one word.

The honest resolution is to state the hypothesis in the one form that has content, test that,
and record the rejection. A hypothesis that is unfalsifiable in its loose form and false in
its strict form should be reported as false in the strict form.

---

## 8. What this changes in the branch's record

1. **The homophonic cipher is no longer an open item.** Wave 7's sentence "it is unfalsifiable
   here in exactly the way the copyist is in wave 6" is replaced by a test, a positive
   control, an empirical null on twenty-three corpora, and a rejection of the line-local
   version at 0/190 pairs on two transcriptions.
2. **Four statistics enter the instrument set**, with values on 23 real corpora, ZL3b, IT2a
   and the cipher grid: `zero_pairs_top20`, `capacity_half`, `matching40`, `near_disjoint`.
   Any future claim of a line-local state has to pass them.
3. **Three handles are recorded as empty** so they are not re-derived: the concentration
   identity is satisfied by every parameter setting, and the equal-rate and exchangeability
   statistics are directional at best.
4. **The doubleton deficit is now bounded from both sides.** It needs 519 or more extra forms
   to be explained by expansion, and the line structure supplies at most 370. It is the one
   anomaly left, and it is now known not to be a homophone artefact.
5. **The manuscript's onset families are context-conditioned, not line-conditioned.** This
   closes the one place where the corpus itself looks like a homophone, and it is a positive
   result about the sandhi: `qokain` and `okain` co-occur in 18 lines, so they cannot be forms
   of one word chosen by line.

---

## 9. Limits

- **One manuscript, two readings.** Every law is measured on ZL3b with IT2a as the
  cross-transcription check. IT2a carries 22,822 tokens rather than 23,143, so its counts are
  about 1.4 per cent lower throughout; the shares, not the counts, are the comparison.
- **The cipher is length-preserving by construction.** A homophone that changed word length
  would interact with line filling, which this lane does not model. Nothing argues for one,
  but the exclusion is stated.
- **`capacity_half` and `matching40` assume the forms are comparable in frequency.** That is
  the homophonic requirement, not an extra assumption: a cipher whose forms are 95/5 hides
  nothing. The bounds are given at several thresholds so a reader can apply a different one.
- **The 23-corpus null is 23 texts, not a population.** The real range on `zp20` runs 0 to 19
  and on `min_js` 0.014 to 0.231, so those two statistics have wide nulls. That is stated in
  the tables rather than smoothed over.
- **`latin_law` carries an `nbsp` artefact** from the source HTML, which is why its top type
  is not a word. It is left in the null and flagged rather than removed.
- **The equal-rate and exchangeability statistics are reported with their margins** and are
  not used to carry a verdict. Where a statistic is directional but not decisive, it is
  labelled that way.
- Nothing here is a decipherment, and no number here says what a word means.

---

## 10. Files and reproduction

```
wave8/homophonic/
├── README.md                      this report
├── code/
│   ├── w8lib.py                   the cipher, the statistics, the corpus loaders
│   └── w8run.py                   the nine experiments
├── data/
│   ├── e01_real.json              section 2, the null table
│   ├── e02_capacity.json          section 3, per-type capacity and the line re-cuts
│   ├── e03_grid.json              section 2, the cipher grid, 80 cells
│   ├── e04_onset.json             section 4.1, the onset families
│   ├── e05_spectrum.json          section 5.2, the equal-rate residual
│   ├── e06_exchange.json          section 5.3, context exchangeability
│   ├── e07_fit.json               section 7, the tuned fit
│   ├── e08_doubleton.json         section 6, the doubleton bound
│   └── e09_formprop.json          section 4, the near-neighbour test
└── tables/
    ├── e01_real.csv               section 2
    ├── e02_capacity.csv           section 3.1
    ├── e03_grid.csv               sections 2 and 7, all 80 cells
    ├── e04_onset.csv              section 4.1
    ├── e05_spectrum.csv           section 5.2
    ├── e06_exchange.csv           section 5.3
    ├── e07_fit.csv                section 7
    ├── e08_doubleton.csv          section 6
    └── e09_formprop.csv           section 4
```

```bash
cd labs/instinct/wave8/homophonic/code
python3 w8run.py e01      # the null table, 23 real corpora, ~9 s
python3 w8run.py e02      # per-type capacity and the line re-cuts, ~2 s
python3 w8run.py e03      # the cipher grid, 80 cells, ~40 s
python3 w8run.py e04      # the onset families, <1 s
python3 w8run.py e05      # the equal-rate residual, ~5 s
python3 w8run.py e06      # context exchangeability, ~5 s
python3 w8run.py e07      # the tuned fit, ~30 s
python3 w8run.py e08      # the doubleton bound, ~3 s
python3 w8run.py e09      # the near-neighbour test, ~1 s
```

Requires Python 3.10 and numpy. Every number in this report comes from one of the nine JSON
files. The parse, the thirteen features, the pagination and the corpus construction are
imported from wave 4, wave 5 and wave 6; nothing is re-implemented except the cipher and the
four statistics this lane introduces. The feature code is validated by reproducing wave 6's
manuscript row to the digit.
