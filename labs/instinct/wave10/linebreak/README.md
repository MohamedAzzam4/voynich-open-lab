# Wave 10 lane A: the line break was chosen. What chose it?

One lane, one question. Wave 8 and wave 9 established that the line break in the
Currier B prose corpus was placed rather than filled: the last word compensates
2.7 per cent of the remaining space, the length-position correlation is inverted
against all 23 real corpora the branch uses (1.66 against 0.04 to 1.07), and the
line-final class is a form rule. Nobody had modelled the procedure. This lane
builds the four candidate procedures as generators, scores each on the five
measurements the brief names, and runs the test that separates them.

Bottom line in eight sentences.

1. **It is not filling and it is not a count.** The character width of a line has
   a coefficient of variation of 0.277 on a mean of 47.7, against 0.10 for a
   typesetter filling to a margin; the last word's length regresses on the space
   already used at **-0.029**, where a measured filler gives -0.42; and the width
   correlates
   -0.31 with the line's mean word length and +0.17 with its glyph width, where a
   character budget gives -1 and 0 and a word budget gives 0 and +1. The observed
   pair is neither.
2. **The break is a hazard on the position in the line, and the position is
   counted in words.** A page-held-out logistic model on the position alone takes
   the log-loss from 0.333 to 0.243; the same model on characters-so-far instead
   gives 0.243 as well, and characters add 0.002 on top of words. The two
   variables are 0.95 correlated, so this corpus cannot sharply separate a word
   budget from a space budget, and the small tilt is to words.
3. **The form of the two words at the boundary decides the break, at every
   position.** Adding the left word's final glyph and the right word's onset to
   the position model takes the log-loss from 0.243 to **0.188**, better than
   either alone (position 0.243, form 0.258, constant 0.333). The effect is a
   multiplier on the position hazard and it is present in every position bucket:
   after a word in `-m` the break rate is 0.31 at positions 1 to 5 against 0.018
   for the rest, and 0.90 against 0.37 at positions 10 to 11. The fitted odds are
   ×6.9 for `-m`, ×3.4 for a gallows word ahead, ×0.13 for `ch-` and ×0.04 for
   `a-`.
4. **The break also avoids collocations, and that is a second, separate rule.**
   Pairs that occur once are broken 12.4 per cent of the time, pairs that occur
   six to twenty times 1.5 per cent, pairs that occur twenty-one times or more
   never (0 of 170). The gradient survives holding both words' frequencies fixed:
   among boundaries whose two words are both frequent, the break rate runs 0.077,
   0.056, 0.039, 0.015, 0.000 across the pair-count bands. Adding the pair count
   to the position-plus-form model improves the held-out log-loss from 0.18826 to
   0.18637 with a coefficient of -0.99.
5. **The collocation rule, not a line-scoped sandhi, is why the sandhi looks
   line-scoped.** The last word's final glyph and the next line's first glyph
   carry 0.076 bits across a break against 0.261 inside a line, the collapse wave
   4 measured. Breaks generated from position and form alone, on the same token
   stream, carry 0.246 to 0.286 across the break: form selection explains none of
   the collapse. Breaks generated with the pair count added carry 0.227. The
   writer did not break inside collocations, the `-y` to `qo-` pair is the
   strongest collocation in the text, and so it almost never spans a break. The
   avoidance is not specific to the sandhi class: non-`qo-` pairs show the same
   gradient (0.102, 0.055, 0.035, 0.013, 0.000).
6. **The `-m` law is not the collocation law and not the gallows law.** Breaking
   before gallows words, with the line-initial onset mix the corpus actually has,
   predicts a line-final `-m` share of 0.003 against 0.181 observed. And `-m`
   words have a *lower* successor entropy (8.06 bits) than the corpus average
   (9.79), so breaking after them is not breaking at an unpredictable joint. The
   `-m` coefficient rises from 1.93 to 2.16 when the pair count is added.
7. **The line is organised around its `-m` word, and that is why no local model
   reproduces it.** 481 lines contain exactly one `-m` word and 446 of them (93
   per cent) end at it. A whole-line procedure that ends the line at the first
   `-m` word in a window after a minimum length reproduces the `-m` share almost
   exactly (0.175 against 0.181) and the `-am` law (0.827 against 0.803), and it
   fails the width spread and the class, as every boundary-level model does. No
   memoryless hazard, even one that knows the position, both words' forms and the
   collocation strength, reproduces the class (0.29 coverage against 0.518) or the
   cross-break association (0.22 against 0.071).
8. **So the writer chose the break with the whole line in view, at a place the
   text itself marks.** Not at a comma: no line in either transcription ends at
   one, and the transcription censors a separator at a line end, so a comma-based
   rule is untestable there and the indirect test gives only a 0.09-nat edge. Not
   at a fixed count. Not by filling. What the measurements support is a word
   budget, a form preference applied to the word that ends the line, and a
   preference for joints the text leaves loose.

Nothing here is a decipherment. No number here says what a word means.

---

## 1. The instrument, and the check that it is the same instrument

The corpus is the branch's own: Currier B prose, 82 pages, 2,467 lines, 23,143
tokens, 4,823 types, line-final baseline 0.1066. The parse is wave 4's corrected
IVTFF parse extended to keep the separator marks and the paragraph tags, because
three of the four candidate procedures need them. In IVTFF 2.0 `.` is a word
space, `,` a comma, `<->` a drawing intrusion and `<~>` a gap, and vparse throws
that distinction away by replacing all four with a space. The extension changes no
token: it reproduces the canonical corpus **line for line** (every one of the 2,467
lines identical to `corpus_disc.corpora()['real']`), and the class statistics to
the digit.

| | ZL3b | IT2a |
|---|---|---|
| lines | 2,467 | 2,466 |
| tokens | 23,143 | 22,822 |
| types | 4,823 | 4,820 |
| line-final baseline | 0.1066 | 0.1081 |
| class types (wave 8 cut) | **803** | **771** |
| coverage of line-final slots | **0.5184** | **0.5174** |
| never interior | 670 | 628 |

803 types and 0.5184 is wave 8's number to the digit, and 771 / 0.5174 is wave 9's
IT2a number to the digit. That is the check.

**Separators.** Of the 20,676 interior word boundaries on ZL3b, 18,827 are plain
spaces (91.1 per cent), 1,630 commas (7.9) and 219 drawing gaps (1.1). IT2a
records **no commas at all**: its 5,215 commas are the locus-header commas, one per
line. Every comma statement below is therefore single-witness on ZL3b.

**Paragraph tags.** IVTFF's `<%>` marks the start of a paragraph and `<$>` its
end; there are 475 of each in this corpus. The locus codes (`+`, `@`, `=`, `*`) are
unreliable for this: only 10 lines carry `=` and 10 carry `*`, while 475 carry
`<$>`. The tags are what the paragraph test in section 7 uses.

---

## 2. The break-point distribution, and what it rules out

| | value |
|---|---|
| tokens per line | mean 9.381, sd 2.682, cv 0.286 |
| characters per line | mean 47.71, sd 13.22, cv 0.277 |
| characters, quantiles | 5% 22, 25% 40, 50% 50, 75% 58, 95% 65, 99% 69, max 73 |
| lines above 60 / 65 / 70 characters | 375 / 93 / 9 |
| corr(tokens, mean word length) | **-0.313** |
| corr(characters, mean glyph length) | **+0.171** |
| regression of the last word's length on the space used | **-0.029** |
| within-page sd of characters per line | 10.26 |
| between-page sd of the page's mean characters per line | 6.98 |

Four readings of that table.

**Not a typesetter filling to a margin.** A filled line puts its characters within
a few units of the capacity, and its last word is whatever fits in the residual, so
its length tracks the space left. Measured on the generator rather than asserted: a
greedy fill to a 48-character capacity gives a character cv of 0.103 and a
regression of the last word's length on the space already used of **-0.42**. The
corpus gives 0.277 and **-0.029**, an order of magnitude flatter, which is wave 9's
2.7 per cent compensation seen from the other side.

**Not a fixed count.** Breaking every ninth word gives a token sd of 0.83 against
the observed 2.68, and a character cv of 0.174.

**The width is not set by the page.** The within-page spread of characters per
line is 10.26, larger than the 6.98 between page means. If a page's ruling set the
width, the within-page spread would be the small number.

**The two budgets are not separable in this corpus.** Under a character budget
tokens per line track 1/mean word length, so corr(tokens, meanlen) is strongly
negative and corr(chars, meanlen) is zero; under a word budget the signs swap.
The observed pair (-0.31, +0.17) is in between and near neither. Section 3 shows
why: the position variable in words and the position variable in characters are
0.95 correlated here, so the corpus cannot separate them.

---

## 3. The hazard: position, form, and the collocation

Every interior word boundary in the corpus is a row (23,061 of them, 2,385 of them
line breaks inside a page). The break indicator is modelled as a logistic function
of the position in the line (one dummy per position, 14 standing for 14 or more),
the left word's final glyph (eight slots), the right word's onset class (eight),
both glyph lengths, and optionally the pair's count. The position dummies are
fitted jointly, so the score equation sets the predicted break count at each
position equal to the observed one and a corpus generated from the model
reproduces the width distribution by construction. Log-loss is page-held-out,
averaged over both directions of the split.

| model | held-out log-loss |
|---|---|
| constant | 0.3326 |
| position in words | **0.2426** |
| position in characters | 0.2427 |
| form only | 0.2536 |
| position in words + form | **0.1883** |
| position in characters + form | 0.1898 |
| position in words + form + characters | 0.1860 (character coefficient 2.05) |
| position in words + form + pair count | **0.1864** (pair coefficient -0.99) |

Three things follow.

**The budget is a position, not a space.** Characters-so-far predicts the break no
better than words-so-far (0.2427 against 0.2426), and adds only 0.002 once words
are in the model. The correlation between the two is 0.949, so this is a weak
test, but it does not favour space.

**Form adds a great deal, and it is a multiplier on the position hazard, not a
replacement for it.** The empirical table, break rate by position bucket:

| positions | all | next word gallows | next word `ch-` | left word `-m` | left word `-y` |
|---|---|---|---|---|---|
| 1-5 | 0.018 | **0.153** | 0.002 | **0.309** | 0.018 |
| 6-7 | 0.062 | **0.334** | 0.006 | **0.563** | 0.063 |
| 8-9 | 0.150 | **0.369** | 0.023 | **0.750** | 0.153 |
| 10-11 | 0.371 | **0.509** | 0.137 | **0.899** | 0.377 |
| 12-19 | 0.603 | **0.739** | 0.296 | **0.979** | 0.635 |

The form effect is present in every row, strongest where the position is earliest
and the sample is thin, and it fades as the position hazard rises, which is what a
multiplicative effect does. The joint fit's odds, relative to the reference form
and at the same position: `-m` ×6.9, `-y` ×0.25, gallows ahead ×3.4, `qo-` ×0.49,
`ch-` ×0.13, `a-` ×0.04, `d-` ×1.5, `other` ×1.4.

**The collocation adds on top, and it is not the form.** The pair-count
coefficient stays at -0.99 while the `-m` coefficient rises from 1.93 to 2.16, so
the two rules are separate. Section 5 shows the gradient survives holding both
words' frequencies fixed.

---

## 4. The line is organised around its `-m` word

The sharpest single table in the lane. Of 552 `-m` tokens in the corpus:

| position from the end of the line | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10+ |
|---|---|---|---|---|---|---|---|---|---|---|
| `-m` tokens | **446** | 35 | 17 | 13 | 8 | 6 | 8 | 7 | 6 | 6 |

and, by how many `-m` words a line contains:

| `-m` words in the line | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| lines | 1,952 | **481** | 32 | 1 | 1 |

So 481 lines hold exactly one `-m` word and 446 of those lines end at it, 92.7 per
cent. The writer did not sprinkle `-m` words across the line and break after them
with a probability; a line with an `-m` word in it ends at that word.

The same asymmetry appears from the other end. Within a line, the last word
against the words before it, paired so that the line is its own control:

| compare the last word with | last is `-m` | that word is `-m` | last is gallows | that word is gallows | last length | that length |
|---|---|---|---|---|---|---|
| the word before it | **0.182** | 0.014 | 0.045 | 0.067 | **4.75** | 5.06 |
| two before | 0.183 | 0.007 | 0.045 | 0.060 | 4.75 | 5.03 |
| three before | 0.184 | 0.005 | 0.046 | 0.062 | 4.73 | 5.10 |
| five before | 0.193 | 0.003 | 0.047 | 0.058 | 4.66 | 5.14 |

and at the line start, the first word against the later words of the same line:

| compare the first word with | first is gallows | that word is gallows | first is `ch-` | that word is `ch-` |
|---|---|---|---|---|
| the second word | **0.243** | 0.050 | **0.026** | 0.182 |
| the third | 0.244 | 0.055 | 0.026 | 0.165 |
| the fifth | 0.247 | 0.056 | 0.025 | 0.159 |

Nothing line-level can produce those two blocks: the last word differs from its
own neighbours, and the first word from its own neighbours, in the same line.

---

## 5. The collocation rule, and what it does to the sandhi

The lexical measure is the pair's count over every adjacent pair in the stream,
including the pairs that straddle a break, so the measure is not mechanically
lowered by the breaks it predicts. Break rate by pair count:

| pair occurs | 1 | 2 | 3-5 | 6-20 | 21+ |
|---|---|---|---|---|---|
| boundaries | 17,738 | 2,026 | 1,791 | 1,336 | 170 |
| break rate | **0.124** | 0.052 | 0.037 | 0.015 | **0.000** |

The gradient is not the words' rarity. Restrict to boundaries whose two words are
both in the corpus's top frequency band (at least 21 occurrences each, 8,485
boundaries) and it is unchanged:

| pair count, both words frequent | 1 | 2 | 3-5 | 6-20 | 21+ |
|---|---|---|---|---|---|
| break rate | 0.077 | 0.056 | 0.039 | 0.015 | 0.000 |

And it is not the sandhi class. Among boundaries whose left word is frequent,
split by whether the right word starts `qo-`:

| pair count | 1 | 2 | 3-5 | 6-20 | 21+ |
|---|---|---|---|---|---|
| right word starts `qo-` | 0.081 | 0.049 | 0.053 | 0.020 | - |
| right word does not | 0.102 | 0.055 | 0.035 | 0.013 | 0.000 |

**This is the mechanism wave 4 said did not exist.** The branch records the sandhi
as a description with no mechanism, and the line-scoping as a property that a
rule of a spoken language could not have. The break placement supplies one: the
writer did not break inside collocations, and the `-y` to `qo-` pair is the
strongest collocation in the text (`or aiin` 44 occurrences, 0 breaks; `ol shedy`
24, 0; `shedy qokedy` 21, 0). A dependency that is never broken looks exactly like
a dependency that does not cross the line.

Quantitatively: breaks generated on the same token stream from the position and
form hazard carry **0.249** bits across the break, against 0.261 inside a line;
the observed corpus carries **0.071**. Form selection explains none of the
collapse. Adding the pair count to the generator brings it to **0.227**; the
remainder is the part of the collocation structure a bigram count does not carry.
The same holds for the sandhi itself: the `-y` to `qo-` lift is 1.72 within a line
and 1.09 across a break, and the generators give 1.47 to 1.66.

| | pairs | MI raw | permutation null | MI adjusted | z | `-y`→`qo-` lift |
|---|---|---|---|---|---|---|
| inside a line | 20,676 | **0.2609** | 0.0113 | 0.2496 | 310 | 1.72 |
| across a break | 2,385 | **0.0760** | 0.0533 | 0.0227 | 4.7 | 1.09 |
| generated, position only | 2,492 lines | 0.2862 | - | 0.2279 | - | 1.66 |
| generated, form only | 2,478 lines | 0.2459 | - | 0.1842 | - | 1.53 |
| generated, position + form | 2,473 lines | 0.2485 | - | 0.1890 | - | 1.54 |
| generated, position + form + pair count | 2,461 lines | 0.2274 | - | 0.1678 | - | 1.47 |

The raw values reproduce wave 4's 0.246 and 0.074 within a thousandth of a bit,
which is the second check on the instrument.

---

## 6. The four procedures, as generators

Each procedure runs page by page on the real token stream, so only the break
positions are generated. The fill and count capacities are tuned to the corpus's
own mean width (48 characters, 9 words). "REAL" is the corpus.

| procedure | lines | tokens/line mean | sd | char cv | `-m` at end | `-am` rate | gallows at start | class | coverage | length ratio | MI across | `-y`→`qo-` across |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **REAL** | **2,467** | **9.38** | **2.68** | **0.277** | **0.181** | **0.803** | **0.241** | **803** | **0.518** | **1.66** | **0.071** | **1.07** |
| fill to 48 characters | 3,088 | 7.49 | 1.23 | 0.103 | 0.027 | 0.150 | 0.106 | 644 | 0.229 | 0.89 | 0.276 | 1.66 |
| every 9 words | 2,608 | 8.87 | 0.83 | 0.174 | 0.026 | 0.122 | 0.103 | 508 | 0.208 | 1.07 | 0.301 | 1.68 |
| fill to 48, break at the last comma | 3,306 | 7.00 | 1.46 | 0.189 | 0.018 | 0.105 | 0.123 | 651 | 0.218 | 1.33 | 0.382 | 1.82 |
| break at the first `-m` after 4 words | 590 | 39.23 | 41.1 | 1.048 | 0.876 | 0.938 | 0.224 | 236 | 0.919 | 2.28 | 0.285 | 0.00 |
| weakest joint in a 7-12 window | 3,121 | 7.42 | 0.93 | 0.182 | 0.028 | 0.152 | 0.112 | 645 | 0.225 | 0.97 | 0.197 | 1.43 |
| first `-m` in a 5-12 window, else 9 words | 2,572 | 9.00 | 1.26 | 0.202 | **0.175** | **0.827** | 0.111 | 579 | 0.335 | 1.15 | 0.292 | 1.76 |
| hazard, position only | 2,484 | 9.32 | 2.76 | 0.328 | 0.024 | 0.115 | 0.111 | 471 | 0.207 | 0.97 | 0.271 | 1.57 |
| hazard, form only | 2,485 | 9.31 | 8.66 | 0.934 | **0.180** | **0.825** | **0.250** | 573 | 0.347 | 1.31 | 0.230 | 1.48 |
| hazard, position + form | 2,478 | 9.34 | 3.17 | 0.354 | 0.124 | 0.559 | 0.227 | 538 | 0.285 | 1.13 | 0.243 | 1.51 |
| hazard, position + form + late interaction | 2,494 | 9.28 | 3.14 | 0.352 | 0.125 | 0.568 | 0.230 | 542 | 0.288 | 1.14 | 0.241 | 1.52 |
| hazard, position + form + pair count | 2,465 | 9.39 | 3.21 | 0.356 | 0.125 | 0.556 | 0.228 | 543 | 0.288 | 1.12 | 0.223 | 1.45 |

Read the table by column, not by row.

**The width distribution picks the position hazard.** The two hazard models that
carry the position reproduce the token sd (2.76 and 3.17 against 2.68) and the
character cv (0.33 and 0.35 against 0.277); the fill and the count do not (1.23
and 0.83, 0.10 and 0.17), and neither do the two window procedures (0.93 and 1.26).

**The form column picks the form.** Only the generators that carry the form get
`-m` at the line end (0.175 to 0.180 against 0.181); everything else sits at 0.02
to 0.03, which is the corpus rate for a word chosen at random. The `-am` rate
separates them the same way: 0.83 against 0.80 for the three that carry the rule,
0.10 to 0.15 for everything else. The pure `-m` rule overshoots it to 0.94, which
is what a rule applied without a budget does.

**The class and the cross-break association pick neither.** No procedure comes
near the class (the best is 0.288 coverage against 0.518) and none comes near the
cross-break MI (the best is 0.223, the observed is 0.071). The class needs the
`-m` rule and the frequent core together, and no memoryless boundary model
produces the frequent core; the association needs the collocation rule, and the
pair-count generator only recovers part of it.

That is the honest result of this section: **the break decision is not a
memoryless boundary decision.** The section 4 table says why. A model that decides
at each boundary cannot express "this line contains an `-m` word, so it ends
there", and the corpus does exactly that.

---

## 7. Widths: a page, a count, or neither

The character width of a line is 47.7 on average, sd 13.2. The right edge is soft
but real: 9 lines exceed 70 characters and none exceeds 73, while the median is 50
and the fifth percentile is 22. A typesetter's margin would put the mode against
that edge; this distribution has its mode a third of the way down from it and a
long left tail.

Three further measurements, and each one is against a physical page:

- **Within a page the spread is larger than between pages** (10.26 against 6.98).
- **Paragraph-final lines are much shorter**: 33.5 characters against 51.1, and
  6.59 words against 10.05, over 475 tagged paragraph ends. That is the one place
  a filled line must show, and it does. But it is also what a form-chosen break
  gives: the paragraph ends where the last sentence ends, whatever the space left.
  The two readings are not separable here.
- **Paragraph-final lines end in `-m` at 0.082 against 0.204** for other lines. The
  `-m` rule is a rule about the line, not about the sentence or the paragraph: at
  a real syntactic boundary it switches off.

The comparison with the 23 real corpora does not settle the width question,
because their line breaks are their source files' own (sentence, verse or
typesetter) and not a scribe's. Their character cv runs 0.354 to 0.972 against the
manuscript's 0.277, so the manuscript is the most regular of the 24, which is a
statement about the sources as much as about the manuscript. The internal
measurements above are the ones to quote.

**The answer to the brief's question 3**: the line widths are consistent with a
word budget and not with a physical margin. The hazard in words and the hazard in
characters are indistinguishable (0.2426 against 0.2427) because they are 0.95
correlated, so this corpus cannot put a number on which one the writer counted.
What it can say is that he did not fill to a page: no capacity explains a median
of 50 characters against a maximum of 73, and no capacity explains a slope of
-0.029.

---

## 8. The sharp test: does the last word predict the first?

The brief's test, stated exactly: if the break is at a syntactic boundary the two
should be less associated than an arbitrary adjacent pair; if the break is placed
by form alone they should be associated exactly as much as any adjacent pair.

The two are less associated: 0.076 bits against 0.261. And the form reading is
refuted: form-only generators on the same token stream give 0.231 to 0.270, not
0.076. So the break is not placed by form alone. It is placed where the text's
own joint is loose, and the section 5 gradient is the measurement of how loose.

What the measurements cannot separate is **why** the joint is loose there. Two
processes predict it equally: the writer chose a weak joint, or the process that
generates the word sequence stops at the break. The evidence leans to the first
because the avoidance is general (every collocation class, not only the sandhi
one) and graded (the stronger the collocation, the lower the break rate), and a
line-scoped rule would affect only the sandhi class. It does not settle it.

The conditional version of the test, MI between the two word *identities* given
both glyphs, gives 0.068 inside a line and 0.011 across a break, so the residual
is in the same direction: the words themselves are less tied across a break than
inside one.

---

## 9. Did he have a text in front of him?

The brief's question 4, and the honest answer is that this lane can narrow it but
not close it.

**Against copying a line-broken source.** If the source's line ends were being
copied, the breaks would carry the source's layout, and the writer's own form
preferences would not show. They show very strongly: `-m` ×6.9, gallows ahead
×3.4, `ch-` ×0.13, and 93 per cent of lines with an `-m` word ending at it. The
breaks are the writer's, not inherited.

**Against breaking at a visible punctuation mark.** No line in ZL3b ends at a
comma (0 of 5,385 lines, across all pages and both text types), and none starts
with one. The transcription writes a separator only between two words on the same
line, so a comma at a line end is invisible by construction and this is not
evidence about the manuscript, only about the transcription. The indirect test
does what it can: the line-initial word is better predicted by the distribution of
words after a comma than after a plain space, by 0.089 nats per word, and the
line-final word by the distribution before a comma, by 0.129. Both edges are small
and both are confounded with length (comma-adjacent words are short), and IT2a has
no commas, so this is a hint and not a result.

**What the measurements do support.** The break was placed by a procedure that
needs the whole line: a word budget, a form preference on the word that ends it,
and a preference for loose joints. A writer doing that is reading ahead to the end
of the line he is about to write. Whether the thing he was reading was a source or
his own composition is not in these numbers; what is in them is that he knew where
the line would end before he wrote the words that got there.

Two things would distinguish the readings and neither is available here. A
non-EVA witness with the commas intact would settle the punctuation question. And
a measure of association that does not come from this corpus would settle whether
the weak joints are chosen or produced; the second transcription cannot serve,
because it is the same text.

---

## 10. What this changes in the record

1. **Wave 4's line-scoped sandhi has a mechanism.** The collapse across the break
   (0.246 to 0.074) is not evidence of a rule that knows about lines. The writer
   did not break inside collocations, the sandhi pair is the strongest collocation
   in the text, and form selection alone does not produce the collapse (0.249
   generated against 0.076 observed). The branch's open item 3, "the sandhi rule
   is a description, not a mechanism", now has a candidate mechanism, and it is a
   statement about where the break went, not about the phonology.
2. **Wave 9's "the break was chosen, not filled" is right and its alternative is
   not a count either.** The position hazard is in words, the form decides the
   point, and the collocation decides whether the joint is acceptable. Three
   components, and the fill and count readings are excluded by the width
   distribution and by the form profile respectively.
3. **The `-m` law is a line-organising rule, not a sentence-final one.** It
   switches off at a paragraph end (0.082 against 0.204) and 93 per cent of lines
   that contain an `-m` word end at it. Any account of the morphology has to
   explain a rule that fires at the scribe's line and not at the text's sentence.
4. **No memoryless model reproduces the corpus, and that is a finding.** The best
   boundary model gets the width distribution and the line-initial gallows rate
   and misses the class (0.29 against 0.518 coverage) and the cross-break MI (0.22
   against 0.071). The gap is the whole-line information in section 4.
5. **The class statistic is not reachable from break placement alone.** 803 types
   at 0.518 coverage needs the frequent core, and the core needs the `-m` rule
   applied line after line with a consistent word table. That is a statement about
   the vocabulary, and this lane does not touch it.

## 11. Limits

- **Currier B prose only**, as the whole branch is: 2,467 lines, 23,143 tokens. A
  is not measured.
- **Commas are single-witness.** IT2a records none, so every comma statement is
  ZL3b only, and the line-end censoring means a comma-based rule cannot be tested
  directly at all.
- **The hazard models are marginal.** They reproduce the break count at each
  position but not the joint across positions, which is exactly why they miss the
  class and the MI. The failure is reported, not tuned away.
- **The pair count is measured on the corpus being explained.** It is a
  description of the text's collocation structure, not an independent measure, and
  section 8 says what that costs.
- **The 23 real corpora are not a width control.** Their lines are their sources',
  not a scribe's, so their width statistics are not comparable and are given only
  for completeness.
- **The generator comparison is a comparison of named procedures, not a search.**
  Each was implemented to the brief's description and tuned only on the mean
  width. A different parameterisation of any of them would move its row.
- Nothing here is a decipherment.

---

## 12. Files and reproduction

```
wave10/linebreak/
├── README.md                    this report
├── code/
│   ├── w10lib.py                parse with marks, corpus, forms, MI, hazard, generators
│   └── w10run.py                the experiments
├── data/
│   ├── e01_desc.json            section 1, 2, 4: corpus, widths, separators, gradients
│   ├── e02_hazard.json          section 3: the nested models and the 2-D table
│   ├── e03_models.json          section 6: every procedure as a generator, scored
│   ├── e04_mi.json              section 5, 8: MI, conditional MI, form-only generators
│   ├── e05_assoc.json           section 5: the collocation gradient
│   ├── e06_width.json           section 7: widths, paragraph tags
│   ├── e06_real.json            section 7: the 23 real corpora
│   ├── e07_reduce.json          sections 4, 6: the reduction test, break rates
│   └── e08_it.json              section 1: IT2a replication
└── tables/
    ├── position_gradients.csv
    ├── hazard_table.csv
    ├── model_scores.csv
    ├── boundary_mi.csv
    └── width_real.csv
```

```bash
cd labs/instinct/wave10/linebreak/code
python3 w10run.py desc      # ~2 s
python3 w10run.py hazard    # ~1 s
python3 w10run.py models    # ~18 s
python3 w10run.py mi        # ~26 s
python3 w10run.py assoc     # ~1 s
python3 w10run.py width     # ~2 s
python3 w10run.py reduce    # ~2 s
python3 w10run.py it        # ~3 s
python3 w10run.py real 0 8; python3 w10run.py real 8 16; python3 w10run.py real 16 24
python3 w10run.py merge_real
```

Python 3.10, numpy only. The parse, the corpus construction and the real-corpus
loader are imported from `wave4/generator/code` and `wave5/discriminator`, so the
corpora are the branch's own; the separator marks and the paragraph tags are the
only additions, and they are checked against the canonical corpus line for line.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi) and
to the Beinecke Rare Book and Manuscript Library, Yale University, which holds MS
408. Page images are not redistributed here.
