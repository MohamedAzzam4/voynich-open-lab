# Wave 11 lane B: what is the `-m` word?

One lane, one question. Wave 10 established that the Currier B line is organised
around its `-m` word: a word ending in the glyph `m` is line-final 81 per cent of
the time against a 10.7 per cent baseline, and 93 per cent of the lines that
contain exactly one of them were said to end at it. Nobody had asked what that
class of words is. This lane characterises it, tests the four grammatical
readings the brief names, and compares it with the same kind of class in the 24
real corpora the branch already uses.

Bottom line in eight sentences.

1. **The class is a form class, and the form is one ending.** 217 types, 552
   tokens, 446 of them line-final, 0.808 against a 0.1066 baseline, a lift of
   7.58. It is not a lexical list: 156 of the 217 types are hapaxes (72 per
   cent) and **the line-final rate is flat across the whole frequency range** —
   0.801 for the hapaxes, 0.875 at two tokens, 0.923 at three, 0.725 at 20 to 49,
   0.818 at 50 and over. A word he used once and never again, if it ends in `m`,
   is line-final 80 per cent of the time.
2. **The class is the `-am` family.** `-am` carries 468 of the 552 tokens at
   0.803, `-om` 47 at 0.872, `-im` 26 at 0.692, and every other `-m` ending 6
   tokens. So the "-m law" is the `-am`/`-om` arm of wave 3's six-ending law, and
   it is the only arm of that law that reaches this strength (`-ry` 0.678,
   `-ly` 0.537, `-an` 0.286, `-ls` 0.471).
3. **Wave 10's headline sentence is arithmetically wrong and the corrected number
   is still large.** 481 lines contain exactly one `-m` word; 418 of them end at
   it, **86.9 per cent, not 446 or 93 per cent**. 446 is the count of `-m` tokens
   in the last position of a line, and 28 of those sit in lines that hold two or
   more `-m` words. Corrected here in the open; the finding survives at 87.
4. **The identity of the `-m` word is not predictable from its line.** Held-out
   trigram log-loss for the line-final word: 14.95 bits for the `-m` words,
   14.93 to 15.12 for frequency-matched line-final controls, and every paired
   difference is under 0.18 bits on a 15-bit scale. On a pair-excluded PMI
   permutation test the `-m` words score z = +1.5 for the whole line against
   −0.1 to +3.7 for the controls, where the corpus's own interior words score
   +10.6. A grammatical particle would be strongly predicted by what precedes it;
   this is not.
5. **The `-m` words are interchangeable in their slot, and that is the sharpest
   result in the lane.** Swapping two of the 446 line-final `-m` tokens between
   their lines changes the line's association with its neighbours by **0.004
   bits, z = 0.54** — nothing. The same swap for frequency-matched line-final
   words costs 0.019 to 0.089 bits (z up to 2.9), and for interior words 0.42
   bits (z = 8.7), which is the positive control that says the instrument works.
   They are not content words fitted to their lines. Which `-m` word he used is
   free.
6. **No prose corpus has a class like this, and the one corpus that does is
   punctuation.** Across the 24 real corpora, the strongest final-letter class
   with at least 50 types runs 1.08 to 3.13 times baseline (best: `-r` in
   `latin_agri`), and the strongest final-bigram class 0.84 to 4.66 with a
   median of 1.66. The manuscript's 7.58 is 2.4 times the best prose letter
   class, and its `-am` bigram at 7.54 is 1.6 times the best prose bigram. One
   corpus exceeds it and it is verse: Hebrew, whose class is the sof pasuq `׃` at
   13.3, a verse-end punctuation mark, 933 types, 94 per cent line-final. The
   next closest is Arabic's `-ون` rhyme at 6.72, still below the manuscript and
   1.4 times the best prose bigram. So 81 per cent is not a language signature;
   the only real-text analogues at this strength are an explicit end-marker and a
   rhyme.
7. **Two facts pull against the sentence-final reading.** The law switches off at
   a paragraph end (0.082 against 0.204), and holding line length fixed the odds
   ratio is still 0.56 — a sentence-final particle would be enriched at a
   paragraph end, not depleted. And a line that opens on a gallows word ends in
   `-m` at 0.227 against 0.166 (z = 3.4): the line is framed at both ends, which
   is a layout fact, not a syntactic one.
8. **The `-m` law is not a Currier B law.** The branch has never measured Currier
   A. On the same parse A gives 171 of 331 `-m` tokens line-final, **0.517
   against a 0.137 baseline, lift 3.76**, and 141 of 212 one-`-m` lines ending at
   it, 0.665. The law is corpus-wide and graded: full strength in B, half
   strength in A.

Nothing here is a decipherment. No number here says what a word means.

---

## 1. The class, rebuilt, and the correction to wave 10

Same corpus as the whole branch: Currier B prose, 82 pages, 2,467 lines, 23,143
tokens, 4,823 types. The parse is wave 10's, which is wave 4's corrected IVTFF
parse extended to keep the separators; it reproduces the canonical corpus to the
line and the class statistics to the digit (803 class types, 0.5184 coverage).

| | ZL3b | IT2a |
|---|---|---|
| `-m` types | **217** | **223** |
| `-m` tokens | **552** | **578** |
| line-final `-m` tokens | **446** | **467** |
| P(line-final \| ends in `m`) | **0.8080** | **0.8080** |
| baseline P(line-final) | 0.1066 | 0.1081 |
| lift | **7.58** | **7.48** |
| share of all tokens | 0.0239 | 0.0253 |
| share of line-final slots | **0.1808** | 0.1894 |
| P(ends in `m` \| line-final) | 0.1808 | 0.1894 |
| P(ends in `m` \| interior) | **0.0051** | 0.0054 |
| ratio of the two | **35.3** | 35.0 |
| lines holding exactly one `-m` word | 481 | 503 |
| of those, ending at it | **418 (0.869)** | **435 (0.865)** |
| lines holding two or more | 34 | 36 |
| `-m` types that are hapaxes | 156 (0.719) | 154 (0.691) |

The IT2a column is the cross-transcription check: the rate agrees to three
decimals, the lift to 0.1, the corrected one-per-line rate to 0.004, the hapax
share to 0.03.

### The correction

Wave 10 wrote: "481 lines contain exactly one `-m` word and 446 of them end at
it, 93 per cent". Two different counts are in that sentence. 446 is the number of
`-m` tokens in the last position of a line, which is the number in wave 10's own
position table (446 at position 1 from the end, then 35, 17, 13, 8, …). The
number of lines that contain exactly one `-m` word and end at it is **418**. The
gap is 28 `-m` tokens that are line-final inside lines holding two or more of
them. On IT2a the same correction gives 435 of 503, 0.865, so the direction and
the size of the finding are unaffected and the arithmetic is fixed here.

### What the class is not

Four candidate readings, and what each would have to look like.

- **Not a closed grammatical class.** A closed class is the frequent end of the
  vocabulary. This is 217 types with 72 per cent hapaxes, a type-token ratio of
  0.39, and the top five types (`am` 55, `dam` 37, `otam` 37, `okam` 24,
  `qokam` 22) carry 31.7 per cent of the tokens. A particle set of that shape
  does not exist.
- **Not a suffix added at the line end.** If the writer appended `m` to the word
  he had just written, then `w[:-1]` would be an existing type. It is, in 0.157
  of the `-m` types, against 0.196 ± 0.025 for controls matched on frequency and
  glyph length. No evidence of suffixation. (The family test, below, says `-m` is
  an ending like any other, not a mark appended to a word.)
- **Not a page-local spelling.** Wave 9 already showed the never-interior types
  recur across pages at the frequency-matched rate; the section table below shows
  the law in all five sections.
- **Not a filler sized to the gap.** Wave 9's slope test (−0.027 against −0.031)
  and wave 10's character-budget test stand; nothing here revises them.

### Where the class sits in the ending system

`-m` is an ending in the corpus's own stem-and-ending morphology, not an isolated
shape. A type's *family* is the set of other endings its stem takes from the list
`y r l n s d dy in ir ol ar al or am om ey ain`; the family test asks whether the
stem appears with at least one of them.

| final glyph | types | tokens | share with a family |
|---|---|---|---|
| `-y` | 1,942 | 10,437 | 0.338 |
| `-m` | **217** | **552** | **0.627** |
| `-n` | 615 | 3,924 | 0.306 |
| `-l` | 547 | 3,263 | 0.580 |
| `-r` | 720 | 3,230 | 0.543 |
| `-s` | 242 | 549 | 0.744 |
| `-d` | 196 | 369 | 0.755 |
| `-o` | 159 | 522 | 0.805 |

Against controls matched on frequency *and* glyph length the `-m` types are
**more** stem-connected than average (0.627 against 0.490 ± 0.029), and against
controls restricted to words whose final glyph is not itself an ending they are
exactly average (0.627 against 0.635 ± 0.026). The `-m` words are ordinary words
that carry an ordinary ending. What is not ordinary is where that ending goes.

---

## 2. The frequency profile: the rate does not depend on the word

The single most informative table in the lane, and it rules out the lexical
reading before any model is fitted.

| tokens of the type | types | tokens | line-final | rate |
|---|---|---|---|---|
| 1 | 156 | 156 | 125 | **0.801** |
| 2 | 20 | 40 | 35 | 0.875 |
| 3 | 13 | 39 | 36 | 0.923 |
| 4-5 | 13 | 58 | 49 | 0.845 |
| 6-9 | 6 | 43 | 35 | 0.814 |
| 10-19 | 4 | 41 | 34 | 0.829 |
| 20-49 | 4 | 120 | 87 | 0.725 |
| 50+ | 1 | 55 | 45 | 0.818 |

A list of words that prefer the line end would show a frequent core with a high
rate and a rare tail with a low one. This is flat from the hapaxes to the top of
the distribution. The rule is attached to the ending, not to the word.

### By section and hand

| section | `-m` tokens | line-final | rate | `-m` per 1,000 tokens |
|---|---|---|---|---|
| B (balneological) | 59 | 58 | **0.983** | 9.4 |
| C | 19 | 17 | 0.895 | 43.4 |
| H (herbal) | 116 | 80 | 0.690 | 33.4 |
| S (stars) | 307 | 252 | 0.821 | 28.2 |
| T | 51 | 39 | 0.765 | 24.5 |

and by hand: 0.778 (hand 2), 0.788 (3), 1.000 (5, n=12), 0.798 (unmarked), 0.891
(X), 0.826 (Y), 1.000 (c, n=2). Every section is far above its baseline; H is the
weakest at 0.690 and B the strongest at 0.983. The rate is not a property of one
hand or one quire.

### The endings

| ending | types | tokens | line-final | rate |
|---|---|---|---|---|
| `-am` | 162 | 468 | 376 | **0.803** |
| `-om` | 27 | 47 | 41 | **0.872** |
| `-im` | 20 | 26 | 18 | 0.692 |
| `-ym`, `-lm`, `-gm`, `-dm` | 6 | 6 | 6 | 1.000 |

`-am` alone is 85.6 per cent of the tokens. So the law the branch has been
calling "the `-m` law" is one ending's positional preference, and wave 3's
six-ending law had it in the list already, ranked with `-om`; what is new here is
that this arm is five times stronger than `-ls` and that the strength does not
depend on which word carries it.

### Line length, paragraph position, page position

- **The rate rises with line length.** Among lines that are not paragraph-final
  it is 0.065 to 0.18 in lines of 5 to 7 words and 0.20 to 0.29 in lines of 10 to
  13. That is what a rule that fires when an `-m` word is available produces, and
  it is wave 11 lane A's business.
- **Paragraph-final lines end in `-m` at 0.082 against 0.204.** Paragraph-final
  lines are shorter (6.59 words against 10.05), so part of that is the length
  effect. Stratified by line length the Mantel-Haenszel odds ratio is **0.56**
  against a crude 0.35: length explains part of it and about half survives.
- **The first line of a page ends in `-m` at 0.122** (82 lines) against 0.183 for
  the rest, at the same mean length (9.60 against 9.37). A page-opening line is
  not an ordinary line for this rule.
- **Lines that open on a gallows word end in `-m` at 0.227** against 0.166 for
  the rest, difference 0.061, permutation z = **+3.39** (IT2a: 0.230 against
  0.176, z = 2.92). The same test on `-y` endings gives no difference at all
  (0.417 against 0.426). The line has a marked opening and a marked close, and
  the two are associated.

---

## 3. The grammatical hypothesis: is the identity predictable from the line?

The brief's measurement: is the `-m` word's identity predictable from the words
before it in its line, better than a frequency-matched control word's? A
grammatical particle is strongly predicted by what precedes it; a conventional
line-filler is not.

Two instruments, and a control that has to pass before either means anything.

### The control that matters

The naive version of this test is invalid and it took a run to see it. If a word
is substituted into a slot it did not occupy, its pairing with the slot's
neighbours is unattested, while the real word's pairing is attested by
construction, so the real word wins for **any** word. Measured with the evaluated
boundaries left in the table the `-m` class scored z = +6.2 against its own
permutation; measured with the `-m` arm's boundaries removed and the controls'
left in, the controls scored z = +66 on the same instrument. The fix is to build
the PMI table with every boundary of each arm's own lines removed: then neither
the real nor the permuted assignment is attested, and the comparison is fair.
Every number below is from the pair-excluded table, built separately for each
arm.

### Instrument 1: held-out trigram log-loss

A page-held-out interpolated trigram over the token stream, five folds, scored on
the identity of the line-final word given the two words before it.

| arm | mean log-loss (bits) | paired difference from `-m` |
|---|---|---|
| `-m` line-final | **14.950** | — |
| control, any final glyph | 14.978 | −0.028 ± 0.131 |
| control, `-y` | 14.969 | −0.019 ± 0.120 |
| control, `-l` | 14.934 | +0.016 ± 0.114 |
| control, `-n` | 15.034 | −0.084 ± 0.100 |
| control, `-r` | 15.123 | −0.173 ± 0.124 |

Every difference is under 0.18 bits on a 15-bit scale, and on IT2a the signs
flip (`-m` 15.009 against controls 14.803 to 15.038, paired differences +0.013 to
+0.206). The `-m` word is as predictable as an ordinary line-final word and no
more.

### Instrument 2: pair-excluded PMI permutation test

For every token in an arm, the association of the word with its line: the mean
PMI with the words before it (the whole-line measure), and separately with the
word at lag 1, 2, 3 and 4.

| arm | whole line z | lag 1 z | lag 2 z | lag 3 z |
|---|---|---|---|---|
| `-m` line-final | **+1.49** | **+1.21** | +0.13 | −0.59 |
| control, any | +1.49 | +1.27 | +1.98 | +1.27 |
| control, `-y` | +1.38 | +3.29 | +0.78 | +2.89 |
| control, `-l` | +0.08 | +2.53 | −0.19 | −1.84 |
| control, `-n` | +3.68 | +5.45 | −0.17 | +1.03 |
| control, `-r` | −0.10 | +1.28 | −1.24 | −2.33 |
| **interior words (positive control)** | **+10.61** | +3.11 | +4.34 | +5.50 |

The `-m` class is inside the control range on both measures, and far below the
corpus's own interior words, where the boundary dependency the branch already
knows about (the `-y` to `qo-` sandhi, the general collocation structure) makes
the identity predictable. IT2a repeats it: `-m` whole-line z = +0.15, controls
−0.80 to +2.64, interior +11.81.

**Answer to question 2: no.** The `-m` word is not better predicted from its line
than a frequency-matched control, on either instrument, on either transcription.

### One descriptive difference, and what it is

Before an `-m` word the previous word's final glyph is `-y` 0.381 of the time
against 0.454 for the corpus as a whole and 0.42 to 0.58 for the controls, and
`-n` 0.213 and `-r` 0.186 against 0.176 and 0.146. That is what the sandhi
predicts rather than a fact about `-m`: a word ending in `-y` is followed by a
`qo-` word, and only 14 of the 217 `-m` types begin `qo-` (45 tokens, 8 per
cent). It is a consequence of the corpus's boundary rule, not evidence about the
`-m` class.

---

## 4. The decisive test: are the `-m` words interchangeable?

Take the 446 line-final `-m` tokens. Swap two of them between their lines. If
they are a grammatical class sharing a slot, the swap costs nothing; if each is a
content word fitted to its line, it costs. The statistic is the mean association
of the line-final word with the word before it and with the first word of the
next line, on a table that excludes the arm's own lines.

| arm | tokens | swap cost (bits) | z | pairwise swap cost | share of pairs where the swap hurts |
|---|---|---|---|---|---|
| **`-m` line-final** | 446 | **0.004** | **0.54** | 0.009 | **3.5%** |
| control, any final glyph | 446 | 0.059 | 2.14 | 0.132 | 16.5% |
| control, `-y` | 446 | 0.089 | 2.90 | 0.155 | 20.4% |
| control, `-l` | 446 | 0.019 | 0.73 | −0.005 | 12.3% |
| control, `-n` | 446 | 0.030 | 1.24 | 0.105 | 13.7% |
| **interior words (positive control)** | 446 | **0.420** | **8.65** | 0.976 | 42.7% |

The instrument has the power it needs: swapping two interior words costs 0.42
bits at z = 8.7, and 43 per cent of individual swaps make the text fit worse. On
the `-m` words the same swap costs 0.004 bits, z = 0.5, and 3.5 per cent of
individual swaps hurt. They are the **most** interchangeable of every arm tested,
below even the frequency-matched line-final controls. IT2a: `-m` −0.007 bits
(z = −0.99), interior 0.516 (z = 11.14).

**Answer to question 3: yes, they are interchangeable.** Which `-m` word ends the
line carries no information about the line.

---

## 5. The comparison that decides: 24 real corpora

The brief's fourth question: does any real text show a class this strong, for a
class of this size and frequency? For each corpus the same instrument: every
final-letter and final-bigram class with at least 50 distinct types, at least 300
tokens and at least 1.5 per cent of the token mass, scored on its line-final
lift and on the one-per-line statistic.

| corpus | baseline | best class | types | hapax share | rate | lift | one-per-line | share of line ends |
|---|---|---|---|---|---|---|---|---|
| **manuscript ZL3b** | 0.107 | **`-m`** | **217** | **0.72** | **0.808** | **7.58** | **0.869** | 0.181 |
| hebrew | 0.070 | `׃` | 933 | 0.74 | 0.940 | **13.34** | 0.940 | 0.939 |
| latin_agri | 0.064 | `-r` | 743 | 0.76 | 0.199 | 3.13 | 0.276 | 0.182 |
| arabic | 0.081 | `-ن` | 982 | 0.62 | 0.226 | 2.79 | 0.532 | 0.521 |
| latin_law | 0.069 | `-r` | 400 | 0.57 | 0.166 | 2.42 | 0.274 | 0.124 |
| latin_arch | 0.075 | `-r` | 566 | 0.69 | 0.181 | 2.39 | 0.260 | 0.139 |
| latin_nat | 0.062 | `-r` | 335 | 0.69 | 0.124 | 2.00 | 0.168 | 0.069 |
| latin_recipes | 0.093 | `-s` | 484 | 0.59 | 0.171 | 1.83 | 0.417 | 0.515 |
| german_recipes | 0.214 | `-l` | 110 | 0.45 | 0.367 | 1.72 | 0.409 | 0.089 |
| english_recipes | 0.171 | `-r` | 107 | 0.27 | 0.281 | 1.64 | 0.358 | 0.130 |
| english_law | 0.151 | `-m` | 94 | 0.68 | 0.240 | 1.59 | 0.264 | 0.030 |
| english_pp | 0.138 | `-r` | 158 | 0.36 | 0.216 | 1.56 | 0.270 | 0.122 |
| german_pharm | 0.240 | `-l` | 224 | 0.63 | 0.374 | 1.56 | 0.393 | 0.040 |
| english_index | 0.145 | `-m` | 93 | 0.68 | 0.212 | 1.47 | 0.239 | 0.034 |
| italian | 0.151 | `-o` | 1,215 | 0.57 | 0.206 | 1.37 | 0.343 | 0.253 |
| english_recipes2 | 0.149 | `-s` | 684 | 0.58 | 0.200 | 1.34 | 0.320 | 0.168 |
| english_med | 0.131 | `-l` | 113 | 0.42 | 0.168 | 1.28 | 0.182 | 0.030 |
| english_herbal | 0.128 | `-s` | 645 | 0.50 | 0.161 | 1.26 | 0.259 | 0.182 |
| german_effi | 0.153 | `-g` | 229 | 0.69 | 0.191 | 1.25 | 0.202 | 0.026 |
| latin_conf | 0.186 | `-e` | 578 | 0.64 | 0.231 | 1.24 | 0.328 | 0.141 |
| spanish | 0.112 | `-a` | 908 | 0.63 | 0.137 | 1.23 | 0.241 | 0.212 |
| german_prozess | 0.155 | `-n` | 1,253 | 0.62 | 0.182 | 1.18 | 0.311 | 0.251 |
| italian_recipes | 0.131 | `-o` | 1,013 | 0.52 | 0.150 | 1.14 | 0.280 | 0.257 |
| english_tech | 0.115 | `-r` | 154 | 0.34 | 0.124 | 1.08 | 0.167 | 0.066 |

Three readings.

**On final letters, no prose corpus comes close.** The range is 1.08 to 3.13 and
the manuscript is at 7.58, 2.4 times the best of them (`latin_agri`'s `-r`). On
final bigrams the best prose class is `-ur` in the same corpus at 4.66 against
`-am` at 7.54. On the one-per-line statistic the prose corpora run 0.167 to 0.417
against the manuscript's corrected 0.869.

**The one corpus that beats it is marking its lines.** Hebrew's class is the sof
pasuq, the verse-end colon, written onto the last word of every verse; the corpus
is one verse per line, so 94 per cent of them are line-final and 94 per cent of
the lines that contain exactly one end at it. That is a **graphic end-marker**,
not a grammatical category, and it is the only class in 24 corpora that has this
shape at this type diversity (933 types, 74 per cent hapaxes) at a strength above
the manuscript's. The next closest is Arabic's `-ون` at 6.72, which is a rhyme
and still below the manuscript's `-am` at 7.54. Both are conventions of the line,
which is what the manuscript's `-m` looks like on every other measurement in
this lane.

**Two real corpora have an `-m` class and it is not this one.** `english_law` and
`english_index` both peak at `-m` (1.59 and 1.47), because English words ending in
`m` are long and long words end filled lines. The manuscript's `-m` class has the
opposite length profile (wave 9: the length model predicts fewer class types than
frequency alone), so the coincidence of the glyph is not a coincidence of
mechanism.

The unrestricted scan, which drops the 50-type requirement, finds two classes
above the manuscript and both are single symbols: `-p` in `latin_law` (412 tokens,
one type, every one line-final, lift 14.6) and in `latin_arch` (599 tokens, three
types, lift 13.2), which is an abbreviation written at line ends. A one-token
class is a symbol, not a form class; the manuscript's 217 types are. The closest
real analogue in shape rather than strength is `-k` in `german_prozess`: 29 types,
434 tokens, 0.793 line-final, one-per-line 0.810, and 324 of those tokens are the
single anonymisation initial `k`. So the nearest thing to the manuscript's law in
24 real corpora is an abbreviation convention, which is one of the four readings
the brief lists and the one the manuscript's own stem and join tests exclude.

---

## 6. Nulls

| null | value |
|---|---|
| real P(line-final \| `-m`) | **0.808** |
| breaks permuted inside each page, line-length sequence held | 0.1036 ± 0.0149, z = 47.3 |
| IT2a real | 0.808 |
| IT2a permuted | 0.1057 ± 0.0130, z = 53.8 |

The permutation keeps every page's token stream and its exact line-length
sequence and moves only where the breaks fall. It lands on the baseline, which is
what it should do, and the observed value is 47 standard deviations above it. The
law is not a consequence of word frequencies or of line lengths.

The paragraph test is the other null: an ordinary sentence-final marker should be
*more* common at a paragraph end. It is 2.5 times less common there, and holding
line length fixed it is still half as common (Mantel-Haenszel odds ratio 0.56).

---

## 7. Currier A

The branch has never measured the law outside Currier B. On the same parse, with
A pages taken from the `language A` comments in ZL3b:

| | Currier A | Currier B |
|---|---|---|
| lines | 1,557 | 2,467 |
| tokens | 11,330 | 23,143 |
| `-m` types | 162 | 217 |
| `-m` tokens | 331 | 552 |
| line-final | 171 | 446 |
| rate | **0.517** | **0.808** |
| baseline | 0.1374 | 0.1066 |
| lift | **3.76** | **7.58** |
| lines with exactly one `-m` | 212 | 481 |
| ending at it | 141 (**0.665**) | 418 (**0.869**) |
| hapax share of `-m` types | 0.704 | 0.719 |

So the law is not a Currier B law. It is present in A at 0.517 against a 0.137
baseline, a lift of 3.76, and the one-per-line statistic is 0.665. It is graded:
the same rule, applied less consistently in the other hand. Any account of the
manuscript's writing procedure has to explain a rule that holds at 0.52 in one
half of the corpus and 0.81 in the other, with the same form.

---

## 8. What this changes in the record

1. **Wave 10's 446 of 481 is wrong; the number is 418, 86.9 per cent.** 446 is
   the count of `-m` tokens at the last position of a line. The finding is
   unaffected; the arithmetic is corrected here, and the IT2a value is 435 of
   503.
2. **The `-m` law is the `-am` law.** 85.6 per cent of the class is `-am`, 8.6
   `-om`, 4.8 `-im`. Wave 3's six-ending law had `-am` and `-om` in its list;
   what this lane adds is that this arm is five times stronger than `-ls` and
   that its strength is independent of the word carrying it.
3. **The class is open and the rate is flat.** 217 types, 72 per cent hapaxes,
   0.801 line-final at one token and 0.818 at fifty. The rule attaches to the
   ending, not to a list of words, which is the opposite of the closed-class
   reading and the reason the class cannot be a particle set.
4. **The identity is not predictable from the line, and the words are
   interchangeable.** Held-out log-loss differences under 0.18 bits; whole-line
   PMI z = +1.5 against the interior control's +10.6; swap cost 0.004 bits
   against 0.42 for interior words. Question 2 answers no and question 3 answers
   yes: the `-m` slot is free.
5. **No prose corpus has a class this strong, and the one that beats it is
   marking its lines.** Hebrew's sof pasuq (13.3) is a graphic end-marker; the
   next closest class in any of the 24 corpora is Arabic's rhyme at 6.7, below
   the manuscript. The best prose class is 3.13. So 81 per cent is a writing
   convention, not a language signature.
6. **The law is not Currier B's.** A gives 0.517 at lift 3.76 and 0.665
   one-per-line. This is the first measurement of the law outside B and it makes
   it a corpus-wide graded rule.
7. **The line has two marked ends.** Gallows-initial lines end in `-m` at 0.227
   against 0.166 (z = 3.4, IT2a z = 2.9), while `-y`-final lines show no such
   association. Wave 10's line-initial gallows preference and this lane's
   line-final `-m` preference are the two ends of one frame.

---

## 9. Limits

- **Currier B prose is the main corpus**, 2,467 lines and 23,143 tokens, as
  everywhere in the branch. Currier A is added here (1,557 lines) but only for
  the class statistics, not for the predictability or swap tests.
- **552 tokens is a small class.** The predictability and swap tests are powered
  to about 0.01 bits on the PMI measures and about 0.1 bits on the held-out
  log-loss; a dependency much smaller than that would not show. The positive
  controls are what make the nulls interpretable: the instrument finds the
  interior words' dependency at 0.42 bits and z = 8.7.
- **The PMI instrument is fragile in a specific way** and the fragility is worth
  repeating: an arm whose own boundaries are left in the table scores at z = +66
  and an arm whose are removed scores at z = +1. The first version of this lane's
  test did exactly that and produced a confident wrong answer; section 3 records
  the fix. Any later lane using a substitution design on this corpus has to
  exclude the evaluated boundaries.
- **The family test depends on the ending list.** It is a crude morphological
  probe, and the choice of endings moves the absolute rates; the comparison
  between `-m` and the matched controls is what is being reported, not the level.
- **The real corpora are the branch's own**, cut to 23,143 tokens from the
  middle, with their sources' own line breaks. Their line definitions differ
  (verse in Hebrew and Arabic, typesetter wrapping in the rest), which is why the
  lift against each corpus's own baseline is the comparable quantity.
- **The corpora at the top of the real table get there for a reason that is
  visible in the text**: Hebrew's class is a punctuation mark, Arabic's is a
  rhyme. Neither is a grammatical class either, which is the point.
- Nothing here is a decipherment, and nothing here says what any word means.

---

## 10. Files and reproduction

```
wave11/mword/
├── README.md                    this report
├── code/
│   ├── w11lib.py                the class, the controls, the models, the swap, the real corpora
│   └── w11run.py                the experiments
├── data/
│   ├── e01_desc.json            sections 1, 2: the class, the bands, sections, hands, stems
│   ├── e01b_currierA.json       section 7: the law in Currier A and B
│   ├── e02_gram.json            section 3: held-out log-loss, PMI lags, the bag measure
│   ├── e03_swap.json            section 4: the swap test and its positive control
│   ├── e04_real.json            section 5: the 24 real corpora
│   ├── e05_nulls.json           section 6: break permutation, paragraph, the gallows frame
│   ├── e06_it_*.json            the same on IT2a
│   └── e07_misc.json            section 2: the ending families, the length profile
└── tables/
    ├── m_types.csv              all 217 types with tokens and line-final counts
    ├── class_bands_ZL.csv       the frequency profile
    ├── class_bands_IT.csv
    ├── final_glyph_ZL.csv       the final-glyph table
    └── real_ending_classes.csv  section 5
```

```bash
cd labs/instinct/wave11/mword/code
python3 w11run.py desc     # sections 1, 2, 7, ~1 s
python3 w11run.py misc     # section 2, ~1 s
python3 w11run.py gram     # section 3, ~22 s
python3 w11run.py swap     # section 4, ~3 s
python3 w11run.py real     # section 5, ~4 s
python3 w11run.py nulls    # section 6, ~1 s
python3 w11run.py it       # everything on IT2a, ~27 s
```

Python 3.10, numpy only. The parse, the corpus construction and the real-corpus
loader are imported from wave 10's `w10lib`, which imports wave 4's `vparse` and
wave 5's `corpus_disc`, so the corpora are the branch's own and nothing is
re-implemented except the class statistics, the controls and the two instruments.
The check that the instrument is the same instrument: 446 `-m` tokens at the last
position, 803 wave-9 class types, 0.5184 coverage, and 467 / 0.808 on IT2a.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi)
and to the Beinecke Rare Book and Manuscript Library, Yale University, which
holds MS 408. Page images are not redistributed here.
