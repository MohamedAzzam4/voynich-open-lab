# Wave 11 lane A: the look-ahead line model

One lane, one question. Wave 10 built eleven break procedures and none reproduced
the corpus, and its own diagnosis was the gap: the line is organised around its
`-m` word, and nothing computed within a line can produce that. This lane builds
the procedures that can — a writer who plans the line as a unit — scores them on
the same measurements, and tests what look-ahead predicts that a left-to-right
hazard does not.

Bottom line in eight sentences.

1. **Wave 10's headline number is wrong and is withdrawn here.** "446 of 481
   lines (93 per cent)" divides the corpus's total line-final `-m` tokens by the
   number of lines containing exactly one `-m` word. Those are counts of
   different things. The rate is **418 of 481, 86.9 per cent**, and 28 of the 34
   lines holding two or more `-m` words also end at one (82.4 per cent). The
   marginal is **P(line-final | -m) = 0.808**, and it is 0.808 on IT2a to the
   digit.
2. **The `-m` law is a position gradient, not a switch.** P(line-final | -m at
   position k) runs 0.00 at k = 1–2, 0.31 at 3, 0.45 at 5, 0.68 at 8, 0.89 at 10,
   1.00 at 14. And `-m` words are not merely broken at late positions: they are
   *placed* there. They are 0.16 per cent of the tokens at position 1 and 19 per
   cent of the tokens at position 13, against 2.4 per cent of the corpus.
3. **A memoryless hazard gets 60 per cent of the law once it can see the right
   word's final glyph**, which wave 10's model could not. That feature — do not
   break *before* a `-m` word — has coefficient −3.05 and lifts P(line-final |
   -m) from 0.54 to 0.60 against 0.81. So "nothing computed within a line can
   produce that" is too strong, and the correct statement is that a boundary
   model gets most of the way and stops.
4. **The look-ahead procedures reproduce the law and break everything else.**
   Anchor-first with a minimum of nine words gives P(line-final | -m) 0.819,
   line-final `-m` share 0.186, `-am` rate 0.818, single-`-m` rate 0.873 — four
   statistics inside a point of the corpus, from two parameters — and then gives
   a token sd of 1.83 against 2.68, a line-initial gallows rate of 0.110 against
   0.241, a class coverage of 0.342 against 0.518 and a cross-break MI of 0.317
   against 0.071.
5. **The two families are complementary, and that is the residual.** The law and
   the width distribution are in tension: any procedure that stops at `-m` words
   gets the law and loses the width, and any hazard that gets the width stops too
   rarely at `-m` words to get the law. No model in this lane reproduces the
   corpus, and section 6 says which measurement each one misses.
6. **The `-m` word is not chosen for its context.** Its joint with the word before
   it is identical whether it ends a line or sits inside one (PMI 7.27 against
   6.73, within-type null 7.29, z = −0.49). The line-final position selects the
   form; the form does not select the line end.
7. **The unit the writer planned is the line, not a clause, verse or list.** After
   an interior `-m` word the next word is `ch-`/`o-` and gallows-poor (gallows
   0.009 against 0.058 for an ordinary boundary); at a line start it is
   gallows-rich (0.241). The two are opposite, so an interior `-m` closes nothing.
   The length distribution is smooth and unimodal at ten words, with no metrical
   quantisation, and consecutive lines are not parallel. What does survive is
   serial dependence: within a page, corr(length[i], length[i+1]) is 0.344
   against a shuffle null of 0.221, z = 7.8.
8. **So the answer to the brief's question 3 is narrow.** Nothing in the text
   needs units larger than a word except the line itself, and the only planning
   signature left standing is the run-structure of consecutive line lengths, which
   no boundary model produces.

Nothing here is a decipherment. No number here says what a word means.

---

## 1. The instrument, and the check that it is the same one

The parse, the corpus, the class cut, the MI with its permutation null and the
logistic hazard are **imported from wave 10's library**, not re-implemented
(`w11lib.py` puts `wave10/linebreak/code` on the path and calls it). The corpus
is the same: Currier B prose, 82 pages, 2,467 lines, 23,143 tokens, 4,823 types,
line-final baseline 0.1066, class 803 at coverage 0.5184. IT2a gives 2,466 /
22,822 / 4,820 / 771 / 0.5174. Every number in this report that also exists in
wave 10 reproduces to the digit, which is the check.

Two additions to the instrument, both in `w11lib.py`.

**Form resolution at three glyphs.** Wave 10's hazard carries the left word's
final glyph, the right word's onset class and both lengths. Wave 9 established
that the line-final class is a form rule on the **last three glyphs**, so this
lane carries the left word's last-3-glyph key (98 keys occurring 30+ times, with
a backoff to the final glyph: 123 slots).

**The right word's final glyph.** This is the feature wave 10 did not have, and
it is what a writer needs in order not to start a line with a word he wants at
the end of one. It costs eight columns.

One note on wave 10's code, recorded because this lane hit it. The version of
`w10lib.gen_hazard` in the archive this lane worked from appends each page's last
line twice: it breaks out of the loop after appending `cur`, then appends `cur`
again after the loop, which puts 82 duplicate lines (3.3 per cent) and about 750
duplicate tokens into a generated corpus. **That is already fixed on the branch.**
Wave 10's own lane caught it and shipped a replacement zip, the fix is on
`Instinct` at commit `65e6325`, and the generated line counts wave 10 publishes
are the corrected ones. So nothing in wave 10's report is inflated and none of its
numbers are recomputed here. `w11lib.gen_hazard` is this lane's own copy without
the bug, and every number in this report uses it.

## 2. The `-m` law, restated

| | ZL3b | IT2a |
|---|---|---|
| `-m` tokens | 552 | 578 |
| line-final `-m` tokens | 446 | 467 |
| **P(line-final \| -m)** | **0.8080** | **0.8080** |
| lines with exactly one `-m` | 481 | 503 |
| … ending at it | **418 (0.869)** | 435 (0.865) |
| lines with two or more `-m` | 34 | 36 |
| … ending at one | **28 (0.824)** | 32 (0.889) |
| lines by number of `-m` words | 1952 / 481 / 32 / 1 / 1 | 1927 / 503 / 34 / 1 / 1 |

Wave 10's "446 of 481, 92.7 per cent" is 446 (a count of tokens) over 481 (a
count of lines). The line-level rate is 86.9 per cent and the token-level rate is
80.8 per cent, and they are different facts. The correction does not weaken the
law — it replicates at 0.808 on the other transcription — but the line-level
statistic is 6 points less extreme than the branch has been quoting.

The law as a function of position, which is the form every model has to hit:

| position in the line | 1–2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P(line-final \| `-m` here) | 0.00 | 0.31 | 0.43 | 0.45 | 0.50 | 0.62 | 0.68 | 0.81 | 0.89 | 0.91 | 0.98 | 0.98 | 1.00 |
| `-m` tokens at this position | 9 | 13 | 14 | 22 | 18 | 32 | 37 | 62 | 98 | 102 | 81 | 43 | 21 |
| share of tokens here that are `-m` | 0.002 | 0.005 | 0.006 | 0.009 | 0.008 | 0.015 | 0.019 | 0.037 | 0.071 | 0.110 | 0.157 | 0.190 | 0.186 |
| P(the line ends here), all words | 0.006 | 0.011 | 0.026 | 0.047 | 0.060 | 0.064 | 0.118 | 0.186 | 0.322 | 0.443 | 0.561 | 0.642 | 0.717 |

Two readings of the last two rows. The `-m` share of tokens rises by two orders of
magnitude from position 1 to position 13, while the unconditional token position
distribution is flat over the first four positions. And P(line-final | length = k)
rises with k: 0.078 at length 4, 0.064 at 6, 0.105 at 8, 0.157 at 9, 0.196 at 10,
0.225 at 11, 0.273 at 12, 0.290 at 13. Lines that end in `-m` are longer (10.35
words, sd 2.26) than lines that do not (9.17, sd 2.72), on both transcriptions.

## 3. The memoryless family

Every model is fitted on all 23,061 interior boundaries and then run page by page
on the real token stream, so only break positions are generated. Four
replications, one random stream per replication.

| model | tok sd | char cv | `-m` at end | `-am` | gallows at start | class | coverage | P(final\|`-m`) | single-`-m` | len of `-m` lines | MI across |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **REAL** | **2.68** | **0.277** | **0.181** | **0.803** | **0.241** | **803** | **0.518** | **0.808** | **0.869** | **10.35** | **0.071** |
| constant | 8.56 | 0.948 | 0.023 | 0.106 | 0.104 | 493 | 0.207 | 0.106 | 0.126 | 8.95 | 0.276 |
| position only | 2.79 | 0.332 | 0.026 | 0.117 | 0.106 | 474 | 0.205 | 0.116 | 0.116 | 9.27 | 0.271 |
| position + form (wave 10) | 3.30 | 0.364 | 0.124 | 0.552 | 0.230 | 525 | 0.282 | 0.555 | 0.588 | 7.89 | 0.245 |
| position + last-3 form | 3.64 | 0.394 | 0.121 | 0.526 | 0.231 | 620 | 0.336 | 0.533 | 0.571 | 8.15 | 0.214 |
| **+ right word's final glyph** | 3.45 | 0.379 | 0.136 | 0.597 | 0.232 | 636 | 0.345 | **0.602** | 0.645 | 8.83 | 0.208 |
| + position × `-m` interaction | 3.65 | 0.394 | 0.125 | 0.544 | 0.234 | 618 | 0.325 | 0.549 | 0.589 | 9.15 | 0.211 |
| + pair count | 3.55 | 0.385 | 0.136 | 0.596 | 0.233 | 638 | 0.353 | 0.602 | 0.643 | 8.87 | 0.201 |
| saturated (position × `-m`) | 2.82 | 0.330 | 0.081 | 0.363 | 0.107 | 497 | 0.225 | 0.358 | 0.368 | 8.86 | 0.296 |

Four things this table says.

**The width distribution is reachable and nothing else is.** The position hazard
reproduces the token sd (2.79 against 2.68) and then every model that carries form
information destroys it (3.45 to 3.65). That is the central tension of the lane
and section 6 comes back to it.

**The class is a form-resolution problem, not a line problem.** Moving from wave
10's single final glyph to the last three glyphs takes the class from 525 to 620
and coverage from 0.282 to 0.336. The remaining gap to 803 / 0.518 is the
short-word-at-line-end preference: the best model's length-position ratio is 1.33
against 1.66.

**The right word's final glyph is worth 0.05 on the law.** P(line-final | `-m`)
goes 0.533 → 0.602 and the single-`-m` rate 0.571 → 0.645, with a fitted
coefficient of −3.05 on a right word ending in `-m`. The writer avoided breaking
immediately before a `-m` word, which is a one-word look-ahead and the smallest
piece of planning in the corpus. It is not enough.

**Saturating the `-m` cell makes it worse, not better.** A model that takes the
empirical break rate in each (position, ends-in-`-m`) cell straight from the
corpus — 28 free parameters, no line-level term at all — reproduces the width
(2.82) and gets P(line-final | `-m`) = 0.358. Fitted marginally, the `-m` cells
are right at every position, and generation still puts `-m` words at positions
1–6 where the corpus has almost none: 59 of its lines have a `-m` word second
against 5 in the corpus. The marginal cell rates are not a fixed point of the
generating process. This is the cleanest demonstration in the lane that the law is
not a property of the boundary.

## 4. The look-ahead family

Four procedures, each a concrete generator, each run page by page on the real
token stream.

- **LA1, anchor first.** Scan forward from the start of the line for a word ending
  in `-m`; the first one at or after a minimum length and inside a window is where
  the line will end, and the line is the material up to it. With none in the
  window, the line ends at the target length.
- **LA2, target length.** Decide the length first, then end the line at the `-m`
  word nearest that length inside a window.
- **LA3, clause.** End the line at a `-m` word that is also a joint the text
  leaves loose (a pair attested once or not at all); failing that at the first
  `-m` word in the window; failing that at the target.
- **LA4, line state.** A position hazard for the ordinary boundary, plus a hard
  stop at any `-m` word once the line holds a minimum number of words.

| procedure | tok sd | `-m` at end | `-am` | gallows at start | class | coverage | P(final\|`-m`) | single-`-m` | len of `-m` lines | MI across |
|---|---|---|---|---|---|---|---|---|---|---|
| **REAL** | **2.68** | **0.181** | **0.803** | **0.241** | **803** | **0.518** | **0.808** | **0.869** | **10.35** | **0.071** |
| LA1, minimum 5 | 1.84 | 0.208 | 0.923 | 0.111 | 571 | 0.364 | 0.922 | 0.956 | 11.72 | 0.304 |
| LA1, minimum 7 | 1.83 | 0.205 | 0.912 | 0.109 | 574 | 0.364 | 0.908 | 0.948 | 11.82 | 0.306 |
| **LA1, minimum 9** | **1.83** | **0.186** | **0.818** | **0.110** | **553** | **0.342** | **0.819** | **0.873** | **12.31** | **0.317** |
| LA1, minimum 10 | 1.79 | 0.163 | 0.718 | 0.108 | 549 | 0.324 | 0.719 | 0.779 | 12.75 | 0.325 |
| LA2, target 9 ± 2 | 1.00 | 0.125 | 0.581 | 0.110 | 550 | 0.291 | 0.580 | 0.614 | 9.99 | 0.305 |
| LA2, target 10 ± 2 | 1.20 | 0.123 | 0.509 | 0.110 | 527 | 0.294 | 0.518 | 0.554 | 10.80 | 0.285 |
| LA2, target 9 ± 4 | 1.46 | 0.201 | 0.923 | 0.111 | 581 | 0.355 | 0.922 | 0.970 | 10.15 | 0.313 |
| LA3, minimum 9 | 1.83 | 0.186 | 0.818 | 0.110 | 553 | 0.342 | 0.819 | 0.873 | 12.31 | 0.317 |
| LA4, minimum 9 | 2.53 | 0.053 | 0.235 | 0.104 | 506 | 0.217 | 0.239 | 0.246 | 9.51 | 0.298 |

Read by column.

**LA1 at a minimum of nine words is the only model in the lane that gets the `-m`
law.** Line-final `-m` share 0.186 against 0.181, `-am` rate 0.818 against 0.803,
P(line-final | `-m`) 0.819 against 0.808, single-`-m` rate 0.873 against 0.869.
Four statistics inside a point, from two parameters (a minimum of 9 and a target
of 9), fitted by eye and not by search. On IT2a the same procedure gives 0.1976 /
0.817 / 0.818 / 0.878 against 0.1894 / 0.800 / 0.808 / 0.865.

**And it fails four other measurements.** The token sd is 1.83 against 2.68: a
window rule makes every line land inside the window, so the width distribution
becomes a plateau with sharp edges instead of the corpus's long left tail. The
line-initial gallows rate is 0.110 against 0.241, because the procedure knows
nothing about the word that starts the next line. Coverage is 0.342 against 0.518.
MI across the break is 0.317 against 0.071, the worst in the lane.

**LA2 is the same trade in the other direction.** Planning the length first gives
the tightest width distribution of anything here (sd 1.00 to 1.46) and the `-m`
law only when the window is wide enough to catch a `-m` word (target 9 ± 4:
P(final | `-m`) 0.922), which is LA1 with extra steps.

**LA3 adds nothing, and that is a result.** The clause variant scores identically
to LA1 because the collocation filter almost never fires: of the `-m` words LA1
would stop at, nearly all already sit at joints the pair count calls loose, so the
filter changes no cut. The "compose a clause and end it at its `-m` word" procedure
is LA1 on this corpus.

**LA4 fails by construction, and the failure is informative.** Putting the hard
`-m` stop on top of a position hazard gets `-m` at the line end of 0.053: the
hazard ends the line before it ever reaches the `-m` word, so the rule fires 130
times instead of 446. The law and the width are not merely hard to get together;
they pull against each other.

## 5. What look-ahead predicts that left-to-right does not

Four predictions, each stated before the measurement.

**(a) The words before the `-m` word should be conditioned on it rather than the
reverse.** If the writer chose the anchor first and filled around it, the material
before it would be unconstrained and the anchor's joint with its predecessor would
be looser at a line end than inside a line. It is not. For the 217 `-m` types,
comparing their line-final occurrences with their interior occurrences and using
the type as its own control, the mean PMI of (predecessor, `-m` word) is **7.269
at a line end against 6.726 inside a line**, and the within-type permutation null
is 7.290 with sd 0.043, **z = −0.49**. The anchor's left joint is exactly as tight
when it ends a line as when it does not. The prediction fails, and with it the
"fill the line around the anchor" reading.

**(b) The distance back to the start of the line should be more regular than the
distance forward.** The forward distance is zero by construction when the line ends
at the anchor, so the only content in this prediction is the regularity of the
`-m` word's position from the start. Lines ending in `-m` are longer and *more*
regular (10.35 words, sd 2.26) than other lines (9.17, sd 2.72), on both
transcriptions. That is a real asymmetry and the look-ahead family reproduces its
direction (LA1: 12.31, sd 2.23, against 8.86, sd 0.87) but overshoots both numbers.

**(c) The `-m` word should be predictable from the line's own content better than
from what precedes the line.** Page-held-out, with a unigram backoff: the
line-final word costs 7.193 nats under the unigram, 3.133 given the word before it.
The control — the second-to-last word of the same line, given its own
predecessor — costs 3.030. So the line-final word is *not* specially predictable
from the line; it behaves like any word in its left context. This prediction also
fails.

**(d) The successor side.** PMI(anchor, the next line's first word) is 8.474
against 7.082 for an interior successor, which looks like a break at a *tighter*
joint and contradicts wave 10. It is a marginal-distribution artefact: the
line-initial position is drawn from a concentrated distribution (gallows, `x-`,
`d-`), so cross-break pairs repeat, and PMI is not comparable across pairs with
different marginals. The measurement is reported here so it is not mistaken for a
result.

Two of the four predictions fail outright and one is uninformative. What survives
is (b): lines ending at a `-m` word are longer and more regular than the rest.

## 6. If he planned each line, what was he writing?

The brief's question 3, taken as four candidates and tested one at a time.

**A clause, or a unit of meaning.** If the `-m` word closed a clause, then the
material after an interior `-m` word should start a new unit, and it should look
like the material at a line start. It does the opposite:

| onset of the next word | gallows | `qo-` | `ch-` | `sh-` | `o-` | `a-` | `d-` | other |
|---|---|---|---|---|---|---|---|---|
| after an interior `-m` (n = 106) | **0.009** | 0.085 | **0.311** | 0.094 | 0.358 | 0.028 | 0.047 | 0.066 |
| after an ordinary word (n = 20,570) | 0.058 | 0.183 | 0.160 | 0.093 | 0.238 | 0.072 | 0.056 | 0.140 |
| at a line start (n = 2,467) | **0.241** | 0.124 | **0.026** | 0.035 | 0.108 | 0.005 | 0.154 | 0.306 |

The `-m` word inside a line is followed by a `ch-` or `o-` word and almost never by
a gallows word; a line start is gallows-rich and `ch-`-poor. The two distributions
are close to opposite. An interior `-m` closes nothing: the text runs on, and it
runs on in the way ordinary text runs on. Whatever the `-m` word marks, it marks
it at the line and not in the text. That is the strongest single result in the
lane for the units question, and it is against the clause reading.

**A verse form.** The line length distribution is 0.006, 0.005, 0.013, 0.031,
0.050, 0.057, 0.057, 0.096, 0.129, **0.180**, 0.167, 0.117, 0.059, 0.024, 0.006,
0.002 for 1 to 16 words. Smooth, unimodal at ten, no spike at eight or twelve and
no secondary mode. A metrical line would put mass on one length and a tail on the
rest; this is a soft target with a long left tail. No verse form.

**A list or a table.** If consecutive lines were items, they would be parallel.
Thirteen consecutive pairs share their first word against 10.8 expected under a
within-page shuffle (sd 3.3), z = 0.7. They are not parallel.

**A length budget.** This is the one that survives, and not in the form the brief
proposed. Within a page, corr(length[i], length[i+1]) is **0.344** against a
within-page shuffle null of **0.221** (sd 0.016), **z = 7.8**. Consecutive lines
are more alike in length than lines drawn from the same page, so the writer's line
lengths come in runs. A position hazard is memoryless in exactly this respect: its
generated corpora have no run structure, and the shuffle null is the same for them.
Run structure is the one measurement in this lane that no model of either family
produces, and it is the only positive evidence for planning a length.

**What that leaves.** The unit larger than a word that the data supports is the
line, and the only planning signature is that consecutive lines share a length.
Everything else the brief offered — a clause boundary he could see, a table, a
verse form — is contradicted by a measurement.

## 7. Null controls

**Exchangeable breaks.** Keep every page's own line lengths, permute which words
get them, 30 replications. This is the null for every statistic that depends on
which words land at line ends.

| | real | exchangeable breaks |
|---|---|---|
| class types | 803 | 474 |
| coverage | 0.518 | 0.204 |
| P(line-final \| `-m`) | 0.808 | 0.124 |
| single-`-m` rate | 0.869 | 0.124 |
| `-m` at the line end | 0.181 | 0.028 |
| `-am` rate | 0.803 | 0.123 |

So the class statistic carries real information — 0.518 against 0.204 with the
width distribution held exact — and the memoryless family's 0.34 to 0.35 is a
genuine partial fit, not an artefact of the width. And the `-m` law is not a
consequence of the width either: random breaks give 0.124.

**A positive control for the discriminating statistic.** P(line-final | `-m`) is
the measurement on which the two families separate, so it has to be shown to
separate them on data whose answer is known. It does: 0.124 under exchangeable
breaks, 0.602 for the best memoryless hazard, 0.819 for LA1, 0.808 for the corpus.
The statistic is monotone in the amount of `-m`-specific structure and the corpus
sits at the top of it, not in the middle.

**Within-type permutation** is the null used for the asymmetry test in section 5,
and it is the reason that test is worth anything: the `-m` types differ in
frequency and in how strongly they collocate, so comparing line-final with interior
occurrences across types would confound the two. Permuting within type holds both
fixed.

## 8. Cross-transcription

| | ZL3b | IT2a |
|---|---|---|
| P(line-final \| `-m`), real | 0.808 | 0.808 |
| single-`-m` rate, real | 0.869 | 0.865 |
| class / coverage, real | 803 / 0.518 | 771 / 0.517 |
| LA1: P(line-final \| `-m`) | 0.819 | 0.818 |
| LA1: single-`-m` rate | 0.873 | 0.878 |
| LA1: token sd | 1.83 | 1.88 |
| LA1: line-initial gallows | 0.110 | 0.117 |
| LA1: coverage | 0.342 | 0.372 |
| memoryless: P(line-final \| `-m`) | 0.602 | 0.606 |
| memoryless: token sd | 3.45 | 3.28 |
| memoryless: line-initial gallows | 0.232 | 0.233 |

Every qualitative statement in this report replicates on the second transcription,
including every failure. The two transcriptions are the same text, so this is a
check on the transcription and not on the language.

## 9. What this changes in the record

1. **Wave 10's 93 per cent is withdrawn and replaced by 86.9 per cent.** The
   arithmetic conflated a token count with a line count. The law itself survives
   and replicates at 0.808 on IT2a.
2. **"Nothing computed within a line can produce that" is too strong.** A
   memoryless hazard carrying the right word's final glyph reaches 0.602 against
   the corpus's 0.808, from 0.124 for a hazard without it. The law is a boundary
   property up to about three quarters and a line property for the rest.
3. **Wave 10's class failure is a form-resolution failure.** Last-3-glyph form
   raises coverage from 0.282 to 0.345 without any line-level term. Its residual is
   the short-word-at-line-end preference, not planning.
4. **The look-ahead models reproduce the law and break the width, and the reverse
   holds for the memoryless models.** That is the honest state of the branch: two
   families, each with a different half of the corpus, and no model with both.
5. **The `-m` word is a line-end form, not an anchor.** Its left joint is unchanged
   by being line-final (z = −0.49), it is no more predictable from its line than an
   ordinary word, and an interior `-m` is followed by ordinary text. What selects
   it is the line end.
6. **One planning signature survives: consecutive line lengths are correlated**
   (0.344 against a shuffle null of 0.221). No model in either family produces it.
   That is where the next lane should start.

## 10. Limits

- **Currier B prose only**, 2,467 lines, as the whole branch is.
- **Break-position generators only.** Every procedure here keeps the real token
  stream and generates only where the lines end. That is what makes the comparison
  with wave 10 exact, and it is also the limit of what this lane can say: a model
  that also generated the words could place `-m` words at line ends without any
  break rule at all, and nothing here rules that out.
- **LA1's parameters were set by eye**, not searched, on the same corpus it is
  scored against. A search would fit it better and prove less; the point of the
  row is that a two-parameter look-ahead procedure gets the law and still misses
  four other measurements.
- **The pair count is measured on the corpus being explained**, so LA3's
  collocation filter is not an independent test.
- **PMI comparisons across different marginal distributions are not valid**, as
  section 5(d) says; only the within-type comparison in 5(a) is used as evidence.
- **The 0.95 correlation between position in words and position in characters**
  is wave 10's finding and this lane inherits it: no number here separates a word
  budget from a space budget.
- Nothing here is a decipherment.

## 11. Files and reproduction

```
wave11/lookahead/
├── README.md                 this report
├── code/
│   ├── w11lib.py             the instrument: form slots, extended scoring,
│   │                         the memoryless family, the look-ahead generators
│   └── w11run.py             the experiments
├── data/
│   ├── e01_corpus.json       section 1, 2: corpus, the -m law restated, IT2a
│   ├── e02_memoryless.json   section 3: every memoryless model, scored
│   ├── e03_lookahead.json    section 4: every look-ahead procedure, scored
│   ├── e04_asym.json         section 5: the four asymmetry tests
│   ├── e05_units.json        section 6: clause, verse, list, serial dependence
│   ├── e06_nulls.json        section 7: exchangeable breaks
│   └── e07_it.json           section 8: cross-transcription
└── tables/
    ├── e02_memoryless.csv
    └── e03_lookahead.csv
```

```bash
cd labs/instinct/wave11/lookahead/code
python3 w11run.py corpus       # ~3 s
python3 w11run.py memoryless   # ~14 s
python3 w11run.py lookahead    # ~8 s
python3 w11run.py asym         # ~1 s
python3 w11run.py units        # ~2 s
python3 w11run.py nulls        # ~3 s
python3 w11run.py it           # ~12 s
```

Python 3.10, numpy only. The parse, the corpus, the class cut, the MI and the
logistic fit are imported from `wave10/linebreak/code/w10lib.py`, which imports
`wave4/generator/code` and `wave5/discriminator`.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi)
and to the Beinecke Rare Book and Manuscript Library, Yale University, which
holds MS 408. Page images are not redistributed here.
