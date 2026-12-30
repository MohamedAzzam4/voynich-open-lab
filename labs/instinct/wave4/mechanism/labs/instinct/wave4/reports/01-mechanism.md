# The -y → qo- sandhi is line-scoped: a mechanism result

Wave 4, lane C, part 1. Every number below was recomputed from `data/ZL3b-n.txt` and
`data/IT2a-n.txt` with this wave's own parser and code (`code/mechanism/`), not taken
from an earlier report. The branch's canonical parse is reproduced exactly on the
primary transcription: 38,982 word tokens, 8,163 types, `daiin` 849.

The question this report answers is the branch's open item 3: *why* does a word
starting `qo-` follow a word ending `-y`? The branch had the description and no cause.
The answer below is a negative one that carries real weight: **the association is not a
property of the language being written. It is a property of the act of writing a line,
and it dies at the physical line break.** That removes the sandhi from the list of
linguistic laws and puts it in the codicological bucket, with consequences for anything
built on it (the register correlation in wave 3, the generator target in lane A).

---

## 1. The profile to be explained, recomputed

Currier B, running text (locus types P, C, R). "Ordinary space" means the separator
before the next word is a plain word space; commas and `<->` drawing gaps are counted
separately.

| boundary before the next word | n | base P(qo-) | P(qo- \| prev ends -y) | lift |
|---|---:|---:|---:|---:|
| ordinary space (within a line) | 19,316 | 0.193 | 0.320 | **1.66** |
| mid-paragraph line break | 2,413 | 0.126 | 0.138 | **1.09** |
| comma | 1,679 | 0.030 | 0.109 | 3.60 |
| `<->` drawing gap | 224 | 0.071 | 0.083 | 1.17 |

IT2a, same measurement: 1.71 within a line, 1.08 across a line break, 1.06 across a
drawing gap. (Takahashi's transcription carries no commas.)

The backward numbers the branch quotes reproduce on my parse as well: P(prev ends -y |
next starts qo-) = 0.782 against P(prev ends -y | next starts bare o-) = 0.384 within a
line, and 0.452 against 0.387 across a line break.

Boundary mutual information I(last glyph; first glyph) within a line is **0.2464 bits**;
a within-line word shuffle gives 0.0171. That number is the branch's headline, and it is
worth decomposing before it is used again: deleting the `q-` layer from the corpus
(`qoX → oX`) and leaving everything else in place drops it to **0.188 bits**. About
three-quarters of the 0.246 is ordinary boundary structure that has nothing to do with
the sandhi; the sandhi's own contribution is roughly 0.06 bits.

### The conditioning set is exactly the two descenders

P(next starts qo-) by the previous word's final character (within-line, ZL3b):

| final char | -y | -d | -l | -m | -n | -r |
|---|---:|---:|---:|---:|---:|---:|
| n | 9,541 | 333 | 3,038 | 115 | 3,715 | 3,180 |
| P(qo-) | 0.310 | 0.240 | 0.086 | 0.078 | 0.067 | 0.050 |
| lift | 1.73 | 1.34 | 0.48 | 0.44 | 0.38 | 0.28 |

The attractor class is `{-y, -d}`, the two EVA glyphs that descend below the baseline,
and nothing else. Not a vowel class, not a suffix class: `-edy` and `-eedy` carry the
same final glyph as `-y` and behave the same way.

### The whole `q-` onset system is line-scoped, not just the `-y` rule

The same collapse happens on the repelling side of the matrix. Within a line, a previous
word ending `-n`, `-r` or `-l` suppresses a following `qo-` to 0.36×, 0.29× and 0.52× of
its base rate. Across a line break those become 0.81×, 1.08× and 1.32×: the suppression is
gone as completely as the attraction is. `data/a6.json` has the full table by final
character for both onset classes.

So this is not a quirk of `-y`. Every association between the previous word's final glyph
and the next word's `qo-` status is a within-line association. The boundary mutual
information falls from 0.246 bits inside the line to 0.074 across a break, about 30% of
its within-line value, and the part that survives is the part that is not about `qo-` at
all. The bare-`o-` side of the matrix is too weak to resolve this way (lifts 1.27 to 1.40,
and `-r` holds at 1.33 across the break), so I do not claim the whole two-class matrix is
line-scoped; I claim the `q-` column is.

### The effect lives in the first glyph, not in the word

I(previous final glyph; next word) = 0.80 bits, of which I(previous final glyph; next
first glyph) = 0.217. The remaining 0.584 bits look like whole-word selection, so I ran
the control: the same two quantities using a *random interior glyph* of the previous word
instead of its final glyph give 1.09 bits total and 0.081 for the onset, leaving 1.01
beyond the onset. The final glyph carries *less* beyond-onset information than an
ordinary interior glyph does. There is no evidence of a boundary-conditioned choice
among whole words; the dependency is on the onset class.

### The line-final vocabulary is a separate system, and it is depleted of sandhi carriers

Line-final rate by ending (Currier B, my parse; baseline line-final rate 0.105):

| -am | -om | -ry | -ly | -ls | -an | -y | -dy | -edy |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.796 | 0.840 | 0.661 | 0.532 | 0.471 | 0.267 | 0.099 | 0.083 | 0.057 |

This reproduces the branch's six-ending result with independent code, and it also shows
the separation sharply: the endings that carry the sandhi are the ones *depleted* at line
ends. `-edy` is the strongest sandhi carrier and the most strongly avoided at a line end
(0.54× the baseline).

### Line starts are a selected position, but that is not what breaks the sandhi

The first word of a line is drawn from a different distribution: gallows onsets (`p t k
f`) are 24.0% of line-initial words against 4.7% of interior words (`p-` alone 12.0% vs
0.5%, 22×). Line-initial `o-` is depleted to 0.47× and `c-` to 0.17×.

So I tested whether the line-initial selection explains the collapse. It does not: after
removing every crossing pair whose line-initial word starts with a gallows, the gap is
still 6.6 points against 39.3 for free within-line pairs. The collapse is not caused by
the word that opens the line.

---

## 2. Candidate mechanisms, each built and scored

Design: a **rule transplant**. The real Currier B token sequence is kept exactly — same
words, same line lengths, same commas, same drawing gaps, same bigram structure — but the
`q-` prefix is stripped from every `qo-` word. Each candidate mechanism then decides,
gap by gap, whether to put the `q` back. Each candidate gets two free parameters, the
insertion rate after a word ending `-y` and the rate elsewhere, fitted to the within-line
profile only. Everything a candidate predicts about line breaks, commas and drawing gaps
is out of sample. Code: `code/mechanism/sim2.py`, raw output `data/sim2.json`.

| mechanism | within-line lift | across a line break | across a comma | across a drawing gap |
|---|---:|---:|---:|---:|
| **observed** | **1.66** | **1.09** | **3.60** | **1.17** |
| C0 no rule (q layer deleted) | – | – | – | – |
| C1 phonological sandhi on the final segment, applied at every boundary | 1.81 | **1.78** | 2.59 | 1.54 |
| C2 cipher state, reset at every line start | 1.79 | **0.00** | 2.54 | 1.59 |
| C4 writing-act state, reset at line start and at a drawing gap | 1.77 | **0.00** | 3.81 | **0.00** |
| C5 lexical-class trigger, no line scope | 1.81 | **1.78** | 2.59 | 1.54 |

### Ruled out, on numbers

1. **A phonological sandhi or allomorphy rule of the underlying language.** C1 fits the
   within-line profile by construction and then predicts lift 1.78 across a line break;
   the observed value is 1.09. The trigger is present in 41% of crossing pairs, so this
   is not dilution: given a word ending in `-y`, the next word starts `qo-` at 13.8%
   across the break against 32.0% inside the line. A rule of the spoken language cannot
   know where the scribe's line ended. The comma result closes the remaining escape
   hatch: a comma is a stronger linguistic boundary than a line break, and the rule is
   fully alive across it.
2. **Syntactic or lexical selection (a clitic particle written as a prefix, a word class
   conditioned on its neighbour).** C5, same failure, and for the same reason. It also
   has to explain the onset-only finding above, which it cannot: a particle or a class
   selection would condition the whole word.
3. **A glyph-mechanical rule with no line scope.** C1 is also this: it predicts 1.66
   across the break, the same as inside the line.
4. **A full reset at the line start** ("each line begun fresh"). C2 and C4 predict *no*
   `qo-` at all at line starts; the observed lift is 1.09, not 0. And the rule is back at
   full strength immediately: the first within-line pair of a new line has lift 2.02
   (n=2,481) and the second 1.65.
5. **A ligature or transcription artefact** (`-y` and `q` being one pen stroke that EVA
   splits). A token containing `yq` occurs 12 times in 38,982 tokens (0.03%), and 5 times
   in 37,886 in IT2a: both transcribers consistently place a word space there. The space
   is real. Caveat: both transcriptions use EVA conventions, so a shared convention is
   not excluded by this test alone.

### Ruled in

6. **A production state carried by the act of writing, scoped to the physical line.**
   Fitting the survival of the boundary state at each kind of interruption gives:
   ~13% survives a line break, ~25% (ZL3b) and ~9% (IT2a) survives a drawing gap, and the
   state is intact (in fact enhanced, 3.6×, on a smaller base) across a comma.

Two mechanisms inside that class fit every number above equally well: a cipher state that
is reset per line, and a copyist's hand/eye state that is interrupted whenever the pen
leaves the line. They are not equivalent in principle — a cipher state has no reason to
reset at a drawing gap, since the text simply continues after the illustration, whereas a
writing act does — and the gap measurement leans that way (survival 0.25 and 0.09 against
0.13 at a line break, n=224 and 217). I am not claiming the gap measurement decides it:
the samples are small and the two transcriptions disagree on the size.

---

## 3. What this changes

- **The sandhi is not a linguistic law.** It should be reported as a line-scoped
  production effect. The wave 3 result that sandhi strength tracks the `-edy` register
  survives as a correlation, but its interpretation changes: a register that correlates
  with sandhi strength may be a register that correlates with how the line was written.
- **bMI 0.246 is not "the sandhi".** Three-quarters of it is ordinary boundary structure;
  the sandhi layer contributes about 0.06 bits. Any model scored against bMI as if it
  were a sandhi target is being scored against the wrong thing.
- **The line, not the word and not the sentence, is the unit.** Line-initial words are
  chosen for tall glyphs (24.0% gallows against 4.7%), line-final words from a separate
  six-ending set, and the boundary rule runs only between them. A Voynich "language
  model" that treats the text as a word sequence is missing the strongest structural fact
  in the corpus.

## 4. Limits

- One mechanism verdict rests on 224 and 217 drawing-gap pairs; treat the comma/gap
  ordering as suggestive, not settled.
- The page-stratified heterogeneity test (`data/diag.json`, `stratified_chi2`) leaves
  chi2 805 on 588 df for per-word-type variation in the `-y` class, so there is a modest
  residual lexical component beyond page composition; the segmental account is the
  dominant one, not the whole story.
- Nothing here identifies a language, a meaning or a cipher. It identifies what kind of
  object the sandhi is.
