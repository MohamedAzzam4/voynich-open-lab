# Wave 9 lane A: the line-final sub-lexicon

One lane, one question: wave 8 found that 803 types, 16.6 per cent of the Currier B
prose vocabulary, are used mostly line-finally, that they fill 51.8 per cent of
line-final slots, and that 670 of them never appear interiorly. Nobody had asked what
that class is. This lane asks, with four instruments and four nulls, and the answer is
not the one the numbers look like at first.

Bottom line in eight sentences.

1. **The class reproduces to the digit, and a third of it is the definition.** 803
   types, 1,516 tokens, 51.8 per cent of line-final slots, 670 never interior, 790
   tokens on ZL3b; 771 / 51.7 / 628 on IT2a. But a type used once is line-final for
   free 10.7 per cent of the time, and 475.8 of the 803 types are expected on that
   basis alone. The excess is 327 types, not 803.
2. **The 670 never-interior types are 609 hapaxes and 61 types used twice, both times
   at a line end.** There is no third category: 26 of them are used three times or
   more. A closed grammatical class is frequent and recurrent; this is a frequency
   tail.
3. **What the class is, is a form class.** Against a frequency-matched control it is
   short (4.97 glyphs against 6.08), gallows-free (5.5 per cent of its tokens start
   with a gallows against 13.9), `ch`-free (19.1 against 39.8), `o-`- and
   `a-`-initial (28.1 and 13.7 against 18.7 and 3.0), and it ends in `-m` or `-y`
   (34.0 and 36.8 per cent of tokens, against 0.5 and 47.6). Every one of those
   replicates on IT2a.
4. **Its final trigram predicts 72 per cent of the type excess and its length predicts
   none of it.** A backed-off model on the last three glyphs expects 566 class types
   against 803 observed and 476 from frequency alone; a model on length alone expects
   432, i.e. fewer than frequency alone. The `-am` family alone carries 125 of the 327
   excess types, `-ry` 31, `-ly` 29, `-om` 19.
5. **It is not a closed class and it is not page-local.** Never-interior types recur
   across pages, sections and hands at exactly the frequency-matched rate (every z
   between -1.6 and +2.1), so they are not a copyist's local spellings; but they are
   91 per cent hapaxes, so they are not a grammatical class either. It is the same
   class in every section: the section-to-section overlap of the class sets is 1.2 to
   2.7 times chance on ZL3b and 1.0 to 2.9 on IT2a.
6. **It is not an artefact of the transcription, and it is not a line-filler.** A
   line-final word joined to the next line's first word forms an existing type at
   exactly the chance rate (0.0146 against 0.0146), so it is not a split word. The
   regression of the last word's length on the space already used is -0.027 for class
   words and -0.031 for the rest, so class words are not sized to the gap; a filler
   would give about -1.
7. **Every real corpus the branch uses has a class of the same size, and every one of
   them is produced by a mechanism the manuscript does not use.** On their own lines
   the 23 real corpora run 1.55 to 4.04 times their exchangeable null, with the
   manuscript's 2.52 inside that range. But their class is the length channel of
   mechanical line filling: re-wrap them at the manuscript's line widths and they all
   fall to 1.0. The manuscript's length channel is empty (432 class types expected
   against 476 from frequency alone), and its length-position correlation runs the
   other way: short words end its lines (ratio 1.66 on ZL3b, 1.52 on IT2a) while every
   one of the 23 real corpora ends lines on long words (0.04 to 1.07).
8. **So the class neither helps nor hurts the real-language hypothesis; it removes
   itself as evidence either way.** A positional class of this size is what any text
   with short lines has, so its existence says nothing. What is specific to the
   manuscript is that the class is defined by the word's form and chosen by the
   writer, not by the space left on the line. That is a statement about the writing
   procedure, and it is the one thing about this class that is specific to the
   manuscript.

Nothing here is a decipherment, and no number here says what a word means.

---

## 1. The class, rebuilt

Same corpus as the whole branch: Currier B, prose lines, 2,467 lines, 23,143 tokens,
4,823 types. Wave 8's definition: a type is in the class if at least half its uses are
line-final.

| | ZL3b | IT2a |
|---|---|---|
| types in class | **803** | **771** |
| share of the vocabulary | 16.6% | 16.0% |
| tokens in class | 1,516 | 1,541 |
| line-final slots they fill | 1,279 of 2,467 | 1,276 of 2,466 |
| **share of line-final slots (coverage)** | **51.8%** | **51.7%** |
| never interior | 670 | 628 |
| tokens on never-interior types | 790 | 758 |
| share of line-final slots from never-interior types | 32.0% | 30.7% |

Every number reproduces wave 8 exactly, which is the check that the instrument is the
same instrument.

### What the definition gives for free

A hapax is line-final with probability equal to the corpus's baseline, 0.1066, and the
class cut is 0.5, so any hapax that lands at a line end is in the class. The right null
is therefore per type: its line-final occurrences are an exchangeable subset of its
occurrences, so its count of line-final uses is hypergeometric with the corpus's own
marginals. That null was not in wave 8.

| frequency | types | in class | expected | excess | share of line ends |
|---|---|---|---|---|---|
| 1 | 3,288 | 609 | 350.5 | **+258.5** | 24.7% |
| 2 | 526 | 105 | 106.2 | -1.2 | 5.7% |
| 3 | 253 | 28 | 8.0 | +20.0 | 2.9% |
| 4-5 | 237 | 26 | 9.4 | +16.6 | 3.5% |
| 6-9 | 191 | 16 | 1.7 | +14.3 | 3.4% |
| 10-19 | 136 | 11 | 0.1 | +10.9 | 3.7% |
| 20-49 | 117 | 7 | 0.0 | +7.0 | 6.2% |
| 50+ | 75 | 1 | 0.0 | +1.0 | 1.8% |
| **total** | **4,823** | **803** | **475.8** | **+327.2** | 51.8% |

The row at frequency 2 is the tell: 105 observed against 106.2 expected, dead on
chance, because at two tokens the cut is "at least one of them is line-final" and that
is a coin the baseline already flips 21 per cent of the time. Enrichment starts at
three tokens and runs at 3.5x there, 2.8x at four to five, 9.4x at six to nine and 110x
at ten to nineteen, which is what a real positional preference looks like once the
definitional floor is subtracted.

Monte Carlo over the whole null (200 replicates): 477.7 class types, sd 21.1;
coverage 20.58 per cent, sd 0.95. Observed coverage 51.84 per cent is 33 standard
deviations above it. IT2a: null 21.07 per cent, observed 51.74.

### What the line-final slot is

The reason the hapax row is so large is not subtle once it is measured: the last word
of a line is the least predictable position in the corpus.

| | line-final slot | interior slot |
|---|---|---|
| slots | 2,467 | 20,676 |
| distinct types | 1,152 | 4,153 |
| type-token ratio | **0.467** | **0.201** |
| share of tokens that repeat an earlier token | 0.533 | 0.799 |
| share of tokens that are hapaxes | **0.247** | **0.130** |
| mean length | 4.76 | 5.13 |

A line-final token is 2.3 times more likely to be a new type and half as likely to be a
repeat. IT2a: 0.459 against 0.206, hapax share 0.228 against 0.131. That is the whole
of the hapax excess in the table above, and it is a fact about the last slot, not about
a list of words.

---

## 2. What the class is made of

### Against a frequency-matched control

For every class type, a control type with the same token count drawn from outside the
class, 300 replicates. Token-weighted profiles:

| property | class | matched control | z |
|---|---|---|---|
| mean length | **4.97** | 6.08 | -11.7 |
| share of tokens starting with a gallows (`p t k f`) | **0.055** | 0.139 | -4.9 |
| share starting `ch` | **0.191** | 0.398 | -6.4 |
| share starting `o` | **0.281** | 0.187 | +4.9 |
| share starting `a` | **0.137** | 0.030 | +12.1 |
| share starting `d` | **0.112** | 0.042 | +9.7 |
| share starting `qo` | 0.071 | 0.112 | -2.4 |
| share ending `m` | **0.340** | 0.005 | +159.9 |
| share ending `y` | 0.368 | 0.476 | -4.6 |
| share ending `iin` | 0.028 | 0.067 | -3.2 |
| share ending `dy` | 0.128 | 0.200 | -2.3 |
| share ending `ol` | 0.013 | 0.049 | -2.8 |

Every sign replicates on IT2a (length -13.7, gallows -4.8, `ch` -5.8, `o` +2.7,
`a` +6.3, `d` +6.9, `m` +197.7). The class is short, plain-onset, and `-m`/`-y`-final. It is a shape,
not a list.

### Where the excess sits, by ending

Per final bigram, observed class members against the exchangeable expectation:

| ending | types | tokens | P(line-final \| ending) | members | expected | excess |
|---|---|---|---|---|---|---|
| `-am` | 162 | 468 | 0.803 | 141 | 15.7 | **+125.3** |
| `-ry` | 61 | 118 | 0.678 | 37 | 6.1 | **+30.9** |
| `-ly` | 76 | 216 | 0.537 | 37 | 7.5 | **+29.5** |
| `-dy` | 810 | 5,497 | 0.084 | 98 | 75.7 | +22.3 |
| `-om` | 27 | 47 | 0.872 | 22 | 3.1 | **+18.9** |
| `-im` | 20 | 26 | 0.692 | 14 | 2.0 | +12.0 |
| `-ky` | 89 | 454 | 0.181 | 19 | 8.6 | +10.4 |
| `-ls` | 27 | 51 | 0.471 | 12 | 2.5 | +9.5 |
| `-al` | 241 | 1,346 | 0.110 | 32 | 24.4 | +7.6 |
| `-sy` | 26 | 34 | 0.471 | 10 | 2.8 | +7.2 |
| `-ey` | 441 | 2,641 | 0.042 | 12 | 40.8 | **-28.8** |
| `-ar` | 346 | 1,834 | 0.056 | 25 | 35.4 | -10.4 |
| `-ir` | 131 | 380 | 0.018 | 3 | 13.2 | -10.2 |

The six endings wave 8 named carry 221 of the 327 excess types between them; adding
`-im`, which is third on wave 8's own ranking, brings it to 233. Three endings are
*depleted*. The class is the ending law with a scatter
around it, and the scatter is not uniform: `-dy`, the largest family in the corpus and
one with a below-baseline rate, still produces 22 more class types than chance, which
means there is type-level structure inside `-dy` that the bigram does not carry.

### How much of it is form

A backed-off model (each finer form key shrunk towards its parent, m = 20) so that
every one of the 4,823 types is covered and the models are comparable:

| model | expected class types | share of the 327 excess explained | expected coverage |
|---|---|---|---|
| frequency only | 475.8 | 0% | 20.5% |
| length only (backed off) | 431.7 | none (worse than frequency) | 18.7% |
| last 2 glyphs | 613.1 | 58% | 38.3% |
| last 3 glyphs | 566.0 | **72%** | 34.0% |
| length + last 3 glyphs | 566.4 | 72% | 34.5% |

IT2a: 618.9 / 567.2 / 564.9 against a frequency expectation of 484.9 and 771 observed,
so 71 to 72 per cent again.

So form explains about 72 per cent of the type excess but only 43 per cent of the
coverage excess (34.0 per cent expected against 51.8 observed and 20.5 from frequency
alone). The gap is the frequent core: the form model gives every `-am` type the
family's average rate of about 0.77, while the observed class contains `am` itself at
0.82 over 55 tokens, `oly` at 0.78 over 46, `dam` at 0.70 over 37. The most-used types
are more line-final than their own form family, and that is what carries the coverage.

The core, for the record, is 89 types used at least three times: 40 end in `-m`, 32 in
`-y`, 17 in something else. They are 11 per cent of the class and supply 530 of the
1,279 line-final slots, 21.5 per cent of the total coverage.

---

## 3. The grammatical hypothesis, tested

If the class were a grammatical category, it should behave like one. Four tests, all
of which a genuine enclitic set, abbreviation set or positionally-conditioned allomorph
set should pass.

**Stems.** If the class were a set of positionally-conditioned forms, a class type's
stem would exist as a type elsewhere. It does, more often than chance: 0.517 of class
types have `w[:-1]` or `w[:-2]` as an existing type, against 0.345 for controls
matched on frequency *and* length (z = +11.9 on ZL3b, +11.9 on IT2a). That is the strongest piece
of evidence for a morphological reading in this lane, and it survives inside the
ending families: among `-am` types, 0.567 of class members have an existing stem
against 0.333 of non-members; among `-dy`, 0.490 against 0.298. But it also survives
in the `-in` family with the *opposite* sign (0.016 against 0.058), and the families
where it is strong are the ones where the class is strong, so the honest reading is
that class types are built out of familiar stems more often than rare words of the same
shape and frequency are, not that the class is a morphological category.

**Fragments.** If the class were words split across the line break, the last word of a
line and the first word of the next would join into an existing type more often than
chance. They do not: 36 of 2,466 joins are existing types against 36 for the same last
words paired with a random line's first word, exactly the chance rate (0.0146 against
0.0146); restricted to class last words it is 2 of 1,278 against 2 expected. The
transcription marks only 10 continuation lines in 2,467, and this says the unmarked
ones are not there either.

**Fillers.** If a class word were a filler sized to the remaining space, its length
would track the space used, with a slope near -1. The regression of the last word's
length on the width already used gives **-0.0272** for class last words against
-0.0305 for the rest. There is no difference and no filling. IT2a: -0.0267 against
-0.0300.

**Abbreviations.** Wave 8 refuted the expanding-abbreviation mechanism on the corpus's
own numbers (0.406 of `-am` tokens have an existing stem against 0.500 for random
words). This lane's stem test agrees in direction for the class as a whole but not for
`-am`, and the fill test above is the decisive one: an abbreviation that expands to
fill would show the slope.

None of the four grammatical readings survives. What survives is a form-defined
positional preference: the writer ended lines on short, plain-onset, `-m`/`-y`-final
words, and 91 per cent of the types that produced are words he used once.

---

## 4. Is the class closed?

| | class (803) | never interior (670) | frequency-matched null for the never set |
|---|---|---|---|
| hapaxes | 609 | 609 | - |
| used twice | 105 | 61 | - |
| used 3+ | 89 | 26 | - |
| mean pages a type appears on | 6.65 | 1.71 | 1.66 (z +2.1) |
| share appearing on 1 page | 0.407 | 0.773 | 0.775 (z -0.4) |
| share appearing on 3+ pages | 0.458 | 0.137 | 0.133 (z +0.8) |
| share in 2+ sections | - | 0.057 (38 of 670) | 0.059 |
| share in 2+ hands | - | 0.067 (45 of 670) | - |

The never-interior set is not page-local: it recurs across pages, sections and hands at
precisely the rate a frequency-matched ordinary word recurs, on both transcriptions
(worst |z| = 2.1). That is the good news for anyone who suspected a per-page spelling
convention: there is none. The bad news for the closed-class reading is the top of the
table. 609 of the 670 are hapaxes and 61 are doubletons; 26 are used three times or
more. A closed grammatical class is the frequent end of the vocabulary, and this is the
rare end.

The class is nevertheless the same class everywhere:

| section | types | in class | coverage | of the class, `-m` / `-y` / hapax |
|---|---|---|---|---|
| B (balneological) | 1,403 | 249 (17.7%) | 52.3% | 0.15 / 0.49 / 0.70 |
| C | 281 | 43 (15.3%) | 82.5% | 0.21 / 0.42 / 0.77 |
| H (herbal) | 1,327 | 176 (13.3%) | 59.2% | 0.23 / 0.36 / 0.78 |
| S (stars) | 3,087 | 484 (15.7%) | 61.4% | 0.28 / 0.31 / 0.74 |
| T | 854 | 105 (12.3%) | 62.1% | 0.27 / 0.31 / 0.83 |

and the section-to-section overlap of the class sets is 1.2 to 2.7 times what random
selection of the same size gives on ZL3b and 1.0 to 2.9 on IT2a, for every pair with
enough shared vocabulary (the weakest pair, B-C, is 1.34 on ZL3b and 1.03 on IT2a on 137 and 141 shared
types). So the writer applied one positional rule across the whole manuscript, and the
rule is a form rule.

---

## 5. The line-break nulls

Four ways of keeping the words and moving the breaks. Coverage of line-final slots, and
the share of line ends that end in `-am`:

| variant | class types | coverage | P(line ends `-am`) |
|---|---|---|---|
| **real ZL3b** | **803** | **51.8%** | **0.152** |
| breaks at random token widths, i.i.d. | 473 | 20.6% | 0.018 |
| greedy fill to random character widths | 501 | 20.9% | 0.021 |
| every token shuffled | 506 | 21.5% | - |
| line-final word replaced by a random type of the same length | 370 | 17.1% | 0.025 |
| **real IT2a** | **771** | **51.7%** | **0.152** |
| i.i.d. token widths | 495 | 21.4% | 0.021 |
| greedy fill | 519 | 21.9% | 0.019 |

Chance for `-am` at a line end is 468/23,143 = 0.020, so all four nulls sit at or near chance
and the real corpus sits 7.5 times above it. The last row is the one that matters for
this lane: replacing the line-final word with a random type *of the same length* does
not reproduce the class, it destroys it. The class is about which words, not about how
long they are.

---

## 6. The real corpora

The same statistic on the 23 real texts the branch already uses (wave 6's nine
languages plus wave 7's fifteen non-narrative corpora), each cut to the manuscript's
23,143 tokens from its middle (all but `latin_recipes`, which is shorter than that and
is used whole), plus the exchangeable null for each.

| corpus | p(line-final) | class types | coverage | null coverage | ratio | re-wrapped ratio |
|---|---|---|---|---|---|---|
| english_recipes | 0.171 | 343 | 30.4% | 7.5% | 4.04 | 0.90 |
| hebrew | 0.070 | 893 | 97.0% | 25.3% | 3.83 | 0.97 |
| german_recipes | 0.214 | 709 | 48.7% | 15.2% | 3.21 | 0.95 |
| latin_law | 0.069 | 367 | 55.5% | 17.4% | 3.18 | 1.00 |
| arabic | 0.081 | 884 | 90.0% | 30.3% | 2.97 | 0.97 |
| **manuscript** | **0.107** | **803** | **51.8%** | **20.6%** | **2.52** | - |
| latin_arch | 0.075 | 588 | 76.5% | 30.6% | 2.50 | 0.95 |
| english_herbal | 0.128 | 468 | 28.0% | 11.7% | 2.40 | 1.02 |
| english_law | 0.151 | 621 | 39.5% | 16.9% | 2.34 | 1.11 |
| latin_recipes | 0.093 | 168 | 56.8% | 25.1% | 2.26 | 0.99 |
| english_recipes2 | 0.149 | 538 | 34.2% | 15.4% | 2.22 | 1.09 |
| english_med | 0.131 | 424 | 24.2% | 11.6% | 2.08 | 0.90 |
| english_pp | 0.138 | 521 | 27.9% | 13.7% | 2.03 | 1.03 |
| italian_recipes | 0.131 | 562 | 30.8% | 15.6% | 1.97 | 1.02 |
| english_tech | 0.115 | 281 | 18.4% | 9.6% | 1.93 | 0.93 |
| german_pharm | 0.240 | 1,665 | 64.1% | 33.4% | 1.92 | 0.98 |
| latin_agri | 0.064 | 896 | 69.7% | 36.8% | 1.90 | 0.99 |
| german_prozess | 0.155 | 722 | 33.7% | 18.7% | 1.80 | 0.97 |
| italian | 0.151 | 1,007 | 36.4% | 21.0% | 1.74 | 1.07 |
| english_index | 0.145 | 892 | 42.8% | 25.0% | 1.71 | 0.89 |
| latin_conf | 0.186 | 1,147 | 43.9% | 26.1% | 1.68 | 0.94 |
| spanish | 0.112 | 700 | 32.0% | 20.1% | 1.59 | 1.00 |
| german_effi | 0.153 | 910 | 32.1% | 20.3% | 1.58 | 1.02 |
| latin_nat | 0.062 | 832 | 66.2% | 42.7% | 1.55 | 0.99 |

Two things in that table, and they point in opposite directions.

**On size, the manuscript is ordinary.** Its 51.8 per cent coverage is mid-pack: eight
of the 23 real corpora have a larger class by coverage, and its ratio to its own null,
2.52, is sixth of 24. Wave 8's headline number, read as a size, says nothing about the
manuscript that it does not say about a German recipe book.

**On mechanism, the manuscript is alone.** Re-wrapping each real corpus at the
manuscript's own line-width distribution, with breaks drawn independently of the words,
takes every one of them to a ratio of 0.89 to 1.11. Their classes are entirely the
length channel of mechanical line filling: a typesetter fills to a margin, the word
that fits the residual is short, and the short words therefore look line-final. The
manuscript's class is not that, and the direction of the length effect shows it:

| corpus | P(line-final \| short third) | P(line-final \| long third) | ratio |
|---|---|---|---|
| **manuscript ZL3b** | **0.143** | **0.086** | **1.66** |
| **manuscript IT2a** | **0.126** | **0.083** | **1.52** |
| english_law | 0.153 | 0.150 | 1.02 |
| german_pharm | 0.250 | 0.234 | 1.07 |
| latin_arch | 0.082 | 0.090 | 0.91 |
| german_prozess | 0.150 | 0.179 | 0.84 |
| latin_conf | 0.156 | 0.227 | 0.69 |
| german_effi | 0.107 | 0.199 | 0.54 |
| italian | 0.090 | 0.203 | 0.44 |
| hebrew | 0.015 | 0.105 | 0.15 |
| arabic | 0.006 | 0.150 | 0.04 |

In a filled line a long word is *more* likely to end it, because a long word that just
fits leaves no room for the next one; every real corpus shows that, from 0.04 to 1.07.
The manuscript shows the reverse, and only the manuscript does. Its line ends are
short-word-biased by a mechanism that cannot be space filling.

That is the same conclusion wave 8 reached from the 2.7 per cent compensation, arrived
at from the other side, and it is the reason its own `random_breaks` null gave 0.150
against the real 0.803 on `-am` rather than collapsing: greedy filling to a width puts
long words at the break, so the null cannot reproduce a short-word bias at all.

### The length channel, measured

For each corpus, the class size expected from frequency alone, and from the corpus's own
per-length line-final rates:

| corpus | observed class | frequency alone | length alone |
|---|---|---|---|
| **manuscript** | **803** | **475.8** | **433.8** |
| german_effi | 910 | 637.0 | 848.3 |
| italian | 1,007 | 650.9 | 949.1 |
| latin_conf | 1,147 | 978.7 | 1,157.8 |
| english_herbal | 468 | 299.5 | 409.9 |
| english_med | 424 | 300.9 | 366.7 |
| english_tech | 281 | 222.9 | 249.1 |
| german_recipes | 709 | 592.1 | 881.4 |
| spanish | 700 | 481.7 | 658.8 |
| latin_nat | 832 | 594.5 | 710.3 |

In the real corpora the length model closes 45 to 106 per cent of the gap between
frequency and observation. In the manuscript it closes none: 433.8 is *below* 475.8, so
adding length to the model makes the prediction worse. This is the cleanest single
number in the lane. The class in a typeset corpus is a length artefact; the class in the
manuscript cannot be.

### The never-interior share

Wave 8 reported 670 types never interior as a striking number. It is 13.9 per cent of
the vocabulary. Against each corpus's own expectation under the exchangeable null:

| corpus | never-interior share | expected | ratio |
|---|---|---|---|
| hebrew | 0.145 | 0.044 | 3.26 |
| arabic | 0.114 | 0.054 | 2.12 |
| **manuscript** | **0.139** | **0.074** | **1.88** |
| latin_agri | 0.079 | 0.044 | 1.82 |
| italian | 0.148 | 0.094 | 1.57 |
| german_effi | 0.139 | 0.099 | 1.40 |
| german_pharm | 0.197 | 0.159 | 1.24 |
| english_tech | 0.067 | 0.052 | 1.29 |

The manuscript is at the top of the prose range and below both verse corpora. So the
number is real but not distinctive: 1.9 times the definitional expectation is what a
text with 68 per cent hapaxes and 10.7 per cent line-final slots gives when its line
ends attract rare words, and that is what the line-final slot does in every corpus
measured here.

---

## 7. What this changes in the record

1. **The class is 327 types, not 803.** 475.8 of the 803 are what the definition
   produces from a hapax-heavy vocabulary and 10.7 per cent line-final slots. Wave 8's
   three numbers (803 types, 51.8 per cent of slots, 670 never interior) are correct
   and are not evidence of anything until they are set against that floor.
2. **The 670 never-interior types are 609 hapaxes and 61 doubletons.** Not a closed
   class, and not page-local either: they recur across pages at exactly the
   frequency-matched rate. The closed-class reading is dead on the frequency profile,
   not on the recurrence.
3. **The class is a form class, and form explains 72 per cent of its excess.** Short,
   gallows-free, `ch`-free, `o-`/`a-`/`d-`-initial, `-m`/`-y`-final. The `-am` family
   alone carries 125 of the 327 excess types; three endings are depleted.
4. **It is not a fragment, not a filler, not an abbreviation.** Joins across the break
   are at chance; the fill slope for class words is the same as for the rest (-0.027
   against -0.031).
5. **Its size is unremarkable and its mechanism is unique.** Every real corpus the
   branch uses has a class of the same size (ratio 1.55 to 4.04 against the manuscript's
   2.52). Every one of those is the length channel, and re-wrapping at the manuscript's
   line widths removes it. The manuscript's length channel is empty, and its
   length-position correlation is inverted relative to all 23.
6. **Wave 8's filling null keeps a length channel, so its verdict is right for a reason
   worth stating.** Its `random_breaks` variant fills greedily to a random character
   width, which is how a typesetter works, and that is exactly the mechanism that
   produces the class in every real corpus measured here (section 6). It collapses the
   law to 0.150 against the real 0.803, which is the correct verdict. What this lane
   adds is that the collapse does not show the manuscript's own line ends are random;
   it shows that a filling null cannot produce a short-word bias, and the manuscript has
   one.
7. **What is left unexplained is small and named.** 237 types beyond what form predicts
   (72 per cent explained), and 18 points of coverage (43 per cent explained),
   concentrated in the frequent core (89 types used 3+, 81 per cent of them `-m` or
   `-y`) and in `-dy` (+22 excess types at a below-baseline family rate).

---

## 8. Limits

- **The corpus is Currier B prose**, as the whole branch's is. Every number here is
  against 2,467 lines and 23,143 tokens. Currier A is not measured.
- **The class definition is wave 8's**, a line-final share of at least 0.5, and it is
  arbitrary at the margin. The band table makes the arbitrariness visible: at two
  tokens the cut is "at least one of two", which is why that row sits exactly at chance.
  A stricter cut (0.9) would leave 671 types and a smaller halo; the conclusions do not
  depend on the cut, but every count in this report does.
- **The exchangeable null is exact for the marginals and destroys all type-level
  position preference.** It is the right null for "is there a class at all" and the
  wrong null for "how big is the class", because the class is defined by an extreme
  order statistic of the same counts. Both are reported.
- **The real corpora are cut to the manuscript's token count from their middle**, which
  is the branch's own convention, and their line breaks are the source files' own
  (typesetter wrapping, or verse, or sentence, depending on the corpus). The `p_lf`
  column shows how different those line definitions are, which is why the ratio to each
  corpus's own null is the comparable quantity and raw coverage is not.
- **The length-position ratio uses terciles of each corpus's own length distribution**,
  so it is comparable across languages with different word lengths. The two verse
  corpora (Hebrew, Arabic) are at 0.04 and 0.15 because their line ends are rhymed or
  formulaic, which is a third mechanism, not filling; they are in the table for
  completeness and are not prose comparators.
- **The stem test depends on the parse.** `w[:-1]` and `w[:-2]` are crude stems, and
  the `-in` family shows the opposite sign to the rest, so the morphological reading is
  a signal and not a demonstration.
- Nothing here is a decipherment.

---

## 9. Files and reproduction

```
wave9/sublexicon/
├── README.md                     this report
├── code/
│   ├── w9lib.py                  the class, the nulls, the form models, the properties
│   └── w9run.py                  the experiments
├── data/
│   ├── e01_class.json            section 1: the class, the bands, the slot diversity
│   ├── e02_form.json             section 2: the form models, the stem tests
│   ├── e03_props.json            section 2 and 3: properties, fragments, fill slope
│   ├── e04_closed.json           section 4: recurrence and sections
│   ├── e05_nulls.json            section 5: the four line-break nulls
│   ├── e06_real.json             section 6: the 23 real corpora, own and re-wrapped
│   └── e07_realform.json         section 6: the length channel and the never share
└── tables/
    ├── class_by_band.csv
    ├── class_by_suffix.csv
    ├── class_core.csv
    ├── form_models.csv
    ├── props.csv
    ├── recurrence.csv
    ├── sections.csv
    ├── nulls.csv
    ├── real_corpora.csv
    └── real_form.csv
```

```bash
cd labs/instinct/wave9/sublexicon/code
python3 w9run.py class      # section 1, ~7 s
python3 w9run.py form       # section 2, ~2 s
python3 w9run.py props      # sections 2-3, ~2 s
python3 w9run.py closed     # section 4, ~2 s
python3 w9run.py nulls      # section 5, ~1 s
python3 w9run.py realform   # section 6, length channel, ~2 s
python3 w9run.py real 0 6   # section 6, real corpora, ~35 s per six
python3 w9run.py real 6 12
python3 w9run.py real 12 18
python3 w9run.py real 18 23
python3 -c "import w9run; w9run.merge_real()"
```

Python 3.10 and numpy. The parse, the corpus construction and the real-corpus loader are
imported from `wave4/generator/code`, `wave5/discriminator` and the wave 8 lane B
sources, so the corpora are the branch's own; nothing is re-implemented except the class
statistic and the nulls, and the class statistic reproduces wave 8's three numbers to
the digit as the check.
