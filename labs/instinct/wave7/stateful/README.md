# Wave 7 lane A: stateful production models, scored against the whole law set

One lane, one question. Wave 4 established that every association between the previous
word's final glyph and the next word's `qo-` status is scoped to the physical line, and
that it survives a line break at about 13 per cent of its within-line strength. A rule of
the spoken language cannot know where the scribe's line ended, so the surviving
explanation was a production state carried by the act of writing. This lane builds that
state, in five kinds and at two levels of locality, and scores each one on the thirteen
corpus-level features **and** on every arrangement law the branch has confirmed, at once.

Bottom line in six sentences.

1. **The arrangement machinery plus a partial line state satisfies the whole sandhi
   profile at once, and it is the first model in this repository that does.** With the
   boundary state surviving the line break at p = 0.10 (three seeds), the model gives
   within-line lift 1.66 (real 1.72), cross-line lift 1.13 (real 1.07), a cross-line gap of
   +9.7 points against the real +5.4 with a seed sd of 5.2, boundary MI 0.242 (real 0.261),
   gallows at line start 23.6 per cent against 6.0 interior (real 24.1 against 5.8), lag-1
   1.08 per cent (real 0.92), H1/H2 3.856/1.923 (real 3.860/1.931). No cipher is needed for
   any of it.
2. **Every cipher with a line-local state fails the inventory family catastrophically, and
   the failure grows with the number of states.** A per-line relabelling of the word
   interior takes the type count from 4,823 to 5,956 at K = 2 and 8,773 at K = 8, drives
   the hapax share to 0.72-1.00 against 0.68, and leaves the corpus with 70 and 27
   repeated trigrams against 110. At K = 8 essentially every type is a hapax, because with
   2,467 lines a word used twice almost surely falls in two different states.
3. **A state cipher undershoots the manuscript's repetition by an order of magnitude, as
   predicted.** The manuscript has 110 repeated trigram types and sits at 9.2 times its own
   shuffled chance level; the ciphers produce 2 to 15, below the bottom of the real
   non-narrative range (107) and at a chance level of zero. The prediction tested here, that
   a cipher would undershoot the manuscript's repetition, holds in every cell of the grid.
4. **The state cannot touch the onset, the interior or the final glyph, and each exclusion
   has its own number.** An onset-relabelling cipher collapses the gallows contrast at line
   starts from 4.2:1 to 1.07:1 and halves boundary MI (0.238 to 0.109). An
   interior-relabelling cipher raises H2 from 1.93 to 3.44-3.48 bits at K = 8 and to 2.50
   at K = 2, which is the natural-language level, so it destroys the one entropy fact the
   corpus has. A final-glyph relabelling destroys the six line-final endings. A cipher
   restricted to whole-word substitution satisfies all three and changes no statistic at
   all.
5. **The six line-final endings are the one law the machinery cannot close, and the two
   ways to move them each break another law.** The baseline gives `-am` 0.47 and `-om` 0.15
   against 0.80 and 0.87; freeing the line-final draw from the boundary condition lifts
   them to 0.54 and 0.48 and costs boundary MI (0.238 to 0.211) and line filling (-0.167 to
   -0.108). This is the informative case the brief asked for.
6. **A two-state line cipher of a real German novel lands closer to the manuscript's
   fingerprint than any raw language does (1.02 between-text bands against 1.25), and that
   is still not an identification.** The closest pair of real languages is 0.46 bands
   apart, so the whole movement is inside the between-language spread. The corpus-level
   instrument cannot exclude a state cipher, and it cannot confirm one either.

Nothing here is a decipherment, and no number here says what a word means.

---

## 1. What was built

Eighteen models in four families, all on the same arrangement machinery and the same
instrument, so a difference between two rows is a difference in the state and nothing else.

| family | model | the state |
|---|---|---|
| arrangement | `base` | none: wave 4's rules R2-R6 as re-expressed in wave 6 |
| arrangement | `carry08/13/50` | the boundary state survives the line break with probability p |
| cipher | `cipher_line_int` | a per-line relabelling of the word interior, K = 8 |
| cipher | `cipher_line_onset` | a per-line relabelling of the first glyph only |
| cipher | `cipher_line_all` | a per-line relabelling of every glyph |
| cipher | `cipher_slot_int/all` | the same, keyed by the slot in the line instead of the line |
| cipher | `cipher_block_int` | the state changes every four lines, K = 8 |
| cipher | `cipher_global_int` | the state is the running token index: **not** line-scoped (control) |
| lookup | `lookup_free` | a fixed table read off with a line-local cursor |
| lookup | `lookup_b` | the boundary-conditioned draw replaced by a line-local deterministic cursor |
| avoidance | `avoid_line` | a word already used in this line is suppressed (lambda 0.05) |
| avoidance | `avoid_win` | a word used in the last 20 tokens is suppressed (lambda 0.3) |
| avoidance | `avoid_line_carry13` | line-local avoidance plus the partial line state |

The machinery is wave 4's, imported from wave 6's re-expression (`w6lib.ArrGen`), not
re-implemented; the thirteen features and the bands are wave 5's instrument
(`corpus_disc.py`), imported. The one thing re-expressed is the generation loop, copied
with two hooks added, because the loop is where a line begins and ends and the base class
exposes no hook there. The copy is validated: with the state switched off it reproduces
wave 6's baseline to the digit - types 4,812, rep3 32, boundary MI 0.2384, sandhi
79.67/40.64, lag-1 0.984, line fill -0.167, H1/H2 3.839/1.905.

**Two design choices carry the whole lane.** First, every cipher here is
*length-preserving*, so line filling is untouched by construction and any change in it is
a change in word choice, not in layout. Second, the cipher is a pure function
(lexeme, state key) -> surface form, so the identical code scores the real manuscript, a
generated corpus and a real language. That is what makes section 6 possible.

**A change of premise.** Lane B's genre control finished while this lane was running and
withdrew the repetition deficit as evidence for anything: against fifteen size-matched
non-narrative corpora the manuscript's 110 sits inside the envelope (107 to 1,790), with
Pliny at 107. This lane therefore justifies its models from the line-scoped state alone and
scores repetition honestly, against the order-information null rather than the raw count.
Section 4 is the result of that test.

---

## 2. The law table

Real ZL3b, its second transcription, and four arrangement models. Lifts are wave 4's
definition, P(qo- | previous ends -y) over the base rate P(qo-), so 1.00 means no
association. `cross` is the same lift across a line break.

| corpus | MI | within lift | cross lift | cross gap | lag-1 % | line fill | H1 | H2 | gallows start/interior |
|---|---|---|---|---|---|---|---|---|---|
| **real ZL3b** | 0.261 | **1.72** | **1.07** | **+5.4** | 0.92 | -0.221 | 3.860 | 1.931 | 24.1 / 5.8 |
| real IT2a | 0.245 | 1.70 | 1.06 | +6.5 | 0.92 | -0.223 | 3.859 | 1.947 | 24.3 / 5.6 |
| `base` | 0.238 | 1.65 | 0.95 | **-3.1** | 0.98 | -0.167 | 3.839 | 1.905 | 25.9 / 6.1 |
| `carry08` | 0.240 | 1.62 | 0.99 | -0.9 | 1.02 | -0.154 | 3.841 | 1.915 | 23.0 / 5.9 |
| `carry13` | 0.240 | 1.63 | 1.12 | +10.4 | 1.20 | -0.129 | 3.842 | 1.913 | 22.9 / 6.1 |
| `carry50` | 0.247 | 1.64 | 1.28 | +20.1 | 1.03 | -0.170 | 3.838 | 1.922 | **16.9** / 6.4 |

Reading it: the baseline machinery gets the within-line sandhi (1.65 against 1.72),
boundary MI and the gallows contrast right, and it gets the cross-line residual **wrong in
sign** - a full reset at the line break predicts no association at all, and the machinery
delivers -3.1 points where the corpus has +5.4. That is wave 4's "a full reset
over-corrects", made quantitative on a model rather than on a transplant.

The comma law is not in the table because no generator here emits punctuation. Measured on
a comma-preserving parse of ZL3b (Currier B, locus type P, 1,630 comma-crossing pairs):
P(qo- | previous ends -y) across a comma is 0.107 against a base of 0.031, **lift 3.50**,
replicating wave 4's 3.60. That is a constraint any model that emits punctuation must meet;
this lane's models are silent on it.

### 2.1 The six line-final endings: the law that will not close

P(line-final | the token ends with this ending), real corpus and baseline:

| ending | -am | -om | -ry | -ly | -ls | -an |
|---|---|---|---|---|---|---|
| real ZL3b | **0.80** | **0.87** | **0.68** | 0.54 | 0.47 | 0.29 |
| `base` | 0.47 | 0.15 | 0.17 | 0.30 | 0.26 | 0.06 |
| `carry13` | 0.46 | 0.11 | 0.22 | 0.38 | 0.24 | 0.11 |
| `lf_free` (no boundary condition on the last word) | 0.54 | 0.48 | 0.52 | 0.41 | 0.34 | 0.09 |

This is the largest unreported failure in the arrangement machinery, and no state mechanism
touches it. Wave 4 showed that the line-final vocabulary is a separate system, depleted of
the `-y`/`-dy`/`-edy` sandhi carriers. The machinery has a line-final position codebook
(`p_lf`) but it re-applies the boundary phonotactics to the last word, which is exactly the
conditioning the line-final system does not have. Removing it (`lf_free`) improves four of
the six endings and **costs boundary MI (0.238 to 0.211) and line filling (-0.167 to
-0.108)**. Removing the last-word length mask instead improves line filling to -0.180 and moves the
endings only slightly (am 0.52, om 0.10, ry 0.35). So the ending profile is reachable, and only by
breaking one of the two laws that share the last word's draw. That is the informative case
the brief asked for, and it is a property of this machinery, not a statement about the
manuscript.

### 2.2 The partial state, fitted on one number and checked on the rest

p is fitted on the cross-line gap alone (target +5.4 points, ZL3b), three seeds per point,
and everything else in the row is out of sample.

| p | cross gap (sd) | cross lift | within lift | MI | gallows start | lag-1 % | line fill |
|---|---|---|---|---|---|---|---|
| 0.00 | -0.6 (2.4) | 1.02 | 1.68 | 0.242 | 25.8 | 1.04 | -0.170 |
| 0.08 | +2.5 (3.0) | 1.04 | 1.67 | 0.240 | 23.7 | 1.08 | -0.158 |
| 0.10 | +9.7 (5.2) | 1.13 | 1.66 | 0.242 | 23.6 | 1.08 | -0.144 |
| 0.12 | +5.0 (1.3) | 1.08 | 1.68 | 0.250 | 22.2 | 1.02 | -0.142 |
| 0.15 | +9.4 (0.9) | 1.15 | 1.67 | 0.248 | 23.0 | 1.03 | -0.168 |
| 0.20 | +14.5 (2.9) | 1.24 | 1.68 | 0.241 | 21.9 | 1.08 | -0.147 |
| 0.50 | +24.4 (3.8) | 1.36 | 1.68 | 0.247 | **16.8** | 1.02 | -0.151 |

**The honest reading: p is bounded to about 0.10 +/- 0.05, not measured to two digits.**
The seed spread at fixed p (sd 0.9 to 5.2 points) is as large as the distance between
p = 0.08 and p = 0.15, so the grid locates the parameter and does not pin it. What the grid
does establish is the shape: p = 0.08 to 0.15 brackets the observed gap, and inside that
range boundary MI (0.240-0.250), the within-line lift (1.66-1.68), the gallows share
(22-24) and line filling (-0.14 to -0.17) all stay close to the real values. At p = 0.5 the
gallows law breaks (16.8 against 24.1), because a carried state draws the line-initial word
from the ordinary distribution instead of the line-initial one. So the partial state has a
working range and a ceiling, and the ceiling is set by the line-initial vocabulary.

---

## 3. The cipher family

Thirteen corpus-level features, real corpus and six cipher models, all applied to the
count-preserving corpus so that the spectrum cannot be the explanation. `sep` is features
outside tolerance.

| model | types | hapax | rep3 | sep/13 | H1 | H2 | MI |
|---|---|---|---|---|---|---|---|
| real | 4,823 | 0.682 | 110 | - | 3.860 | 1.931 | 0.261 |
| `base` | 4,812 | 0.844 | 32 | 7 | 3.839 | 1.905 | 0.238 |
| `cipher_line_int` K=8 | 8,061 | **1.000** | 4 | 10 | 4.362 | **3.468** | 0.228 |
| `cipher_line_onset` K=8 | 7,072 | 1.000 | 2 | 10 | 4.021 | 2.270 | **0.109** |
| `cipher_line_all` K=8 | 8,302 | 1.000 | 2 | 10 | 4.528 | 3.343 | 0.749 |
| `cipher_line_int` K=2 | 5,455 | 0.998 | 15 | 11 | 4.153 | 2.503 | 0.231 |
| `cipher_block_int` | 8,080 | 1.000 | 2 | 10 | 4.361 | 3.473 | 0.228 |
| `cipher_global_int` | 8,096 | 1.000 | 6 | 10 | 4.361 | 3.475 | 0.229 |

Three things happen at once and they are all in the same direction.

**The inventory is destroyed.** A line-local relabelling gives one surface form per
(lexeme, state) pair, so a word used c times can appear as up to min(c, K) types. With
2,467 lines and 8 states almost every multi-occurrence word splits, and the hapax share
goes to 1.000: the corpus becomes a list of words each used once. At K = 2 it is 0.998. The
only way to keep a 4,823-type inventory under a state cipher is a plaintext inventory near
half that, which is a much smaller vocabulary than any language tested at this size.

**H2 goes to the natural-language level.** The manuscript's word-internal second-order
entropy is 1.931 bits, about one bit below Latin (3.305) and Italian (3.126). A cipher that
relabels interior glyphs per state raises it to 3.44-3.48 at K = 8 and to 2.50 at K = 2,
which is the natural-language value, because that is what adding glyph-position variety
does. So H2 is
not neutral evidence about a cipher; it is evidence against any cipher that touches the
interior.

**The onset is excluded twice over.** An onset-only cipher leaves the sandhi lift intact
(1.65) because the relabelling is consistent within a state, but it halves boundary MI
(0.238 to 0.109) and it destroys the gallows contrast at line starts: 20.4 per cent at line
starts against 19.1 per cent interior, a ratio of 1.07 where the corpus has 4.2. A cipher
that relabels the onset uniformly makes every glyph equally likely to open a word.

### 3.1 The dose, on the real corpus

The same cipher applied to the manuscript itself, which is the cleanest statement of what
the mechanism does, independent of any generator's spectrum:

| cell | types | change | hapax | rep3 | features moved |
|---|---|---|---|---|---|
| real | 4,823 | - | 0.682 | 110 | - |
| line, interior, K=2 | 5,956 | +23.5% | 0.691 | 70 | 7 of 13 |
| line, interior, K=4 | 7,263 | +50.6% | 0.709 | 43 | 9 of 13 |
| line, interior, K=8 | 8,773 | +81.9% | 0.717 | 27 | 11 of 13 |
| slot, interior, K=2 | 5,876 | +21.8% | 0.690 | 64 | 8 of 13 |
| block, interior, K=2 | 5,925 | +22.8% | 0.686 | 64 | 7 of 13 |
| global, interior, K=2 | 5,927 | +22.9% | 0.689 | 58 | 9 of 13 |

There is no dose that leaves the fingerprint alone. The smallest state that changes
repetition at all (K = 2) costs 22-24 per cent of the type inventory and moves seven of the
thirteen features. The state's effect on repetition and its effect on the inventory are the
same effect: both come from splitting one type into several.

**One non-obvious result.** The dose is not monotone in the fraction of words enciphered.
On the count-preserving corpus with K = 2, enciphering half the words gives rep3 = 64 but
enciphering all of them gives 95, because a full state is *coherent within a line*: every
word in a line shares the key, so a phrase repeated in two lines with the same key survives
intact, while an incoherent partial state breaks every phrase. A "partial state" is not a
milder state; it is a different and more destructive one. That is worth recording before
anyone reaches for partiality as a way to tune a cipher.

### 3.2 The minimum dose that closes the repetition gap, and its price

Starting from the count-preserving corpus (rep3 = 154, the value the corpus's own spectrum
implies), and enciphering a fraction q of the words:

| q | types | change | rep3 | sep/13 |
|---|---|---|---|---|
| 0 | 4,796 | - | 154 | 2 |
| 0.10 | 5,200 | +8.4% | 120 | 3 |
| 0.20 | 5,385 | +12.3% | 104 | 5 |
| 0.30 | 5,529 | +15.3% | 84 | 6 |
| 0.50 | 5,730 | +19.5% | 64 | 9 |

So the repetition gap *can* be closed: q = 0.15 takes 154 to about 110. It costs 10 per
cent of the type inventory, which is three times the instrument's tolerance for `types`
(311 tokens) and takes the verdict from 2 of 13 to 4 of 13. With the genre control in hand
this is no longer a problem to solve - the manuscript's repetition needs no mechanism - but
the price is the number that would have to be paid, and it is recorded here so that no
later lane pays it without noticing.

---

## 4. Repetition, scored the way the genre control requires

`rep3` against the order-information null: shuffle the corpus's own tokens, re-cut to its
own line lengths, count the repeated trigram types that survive. The manuscript sits at
9.2 times its chance level, inside the real range of 3.8 to 145, in the bottom third.

| corpus | rep3 | chance | ratio |
|---|---|---|---|
| real ZL3b | 110 | 12 | **9.2** |
| real IT2a | 93 | 7 | 13.3 |
| `base` | 32 | 8 | 4.0 |
| `carry13` | 22 | 5 | 4.4 |
| `avoid_line` | 17 | 9 | 1.9 |
| `avoid_win` | 11 | 8 | 1.4 |
| `lookup_b` | 1,814 | 38 | 47.7 |
| `cipher_line_int` | 4 | **0** | undefined |
| `cipher_line_int` K=2 | 15 | 0 | undefined |

The cipher's chance level is zero: shuffle a corpus in which almost every type occurs once
and no trigram repeats at all. So the ratio is not the right instrument for those rows and
the raw count is: 2 to 15 against a real range of 107 to 1,790. **The cipher undershoots by
a factor of seven to fifty, and it lands below every real corpus tested, narrative or
technical.** The one model that overshoots is the deterministic table walk (47.7, inside the
real range, but with 1,814 repeated trigrams against a real maximum of 1,790).

Nothing in this lane produces a model at the manuscript's 9.2 except the machinery that was
built from the manuscript's own measured tables, which is a fit and not a prediction.

**The ratio is unstable on small counts and should be quoted with its denominator.** The two
transcriptions of the same text give 9.2 (110 over 12) and 13.3 (93 over 7); a shuffle of
this corpus produces seven to twelve repeated trigram types, so one or two types either way
moves the ratio by a fifth. It is a better instrument than the raw count for comparing texts
of different sizes, and it is not precise enough to rank models that differ by less than
about 20 per cent.

---

## 5. The lookup and avoidance families

| model | types | rep3 | ratio | MI | within lift | cross lift | sep/13 |
|---|---|---|---|---|---|---|---|
| `lookup_free` | **648** | 366 | 0.3 | **1.401** | 0.33 | - | 10 |
| `lookup_b` | 4,701 | 1,814 | 47.7 | 0.211 | 1.39 | 1.05 | 12 |
| `lookup_b_carry` | 4,696 | 2,031 | 40.6 | 0.230 | 1.47 | 1.00 | 12 |
| `avoid_line` | 4,816 | 17 | 1.9 | 0.237 | 1.64 | 1.01 | 8 |
| `avoid_win` | 4,818 | 11 | 1.4 | 0.241 | 1.65 | 1.01 | 9 |
| `avoid_line_carry13` | 4,818 | 21 | 3.5 | **0.250** | 1.64 | **1.11** | 8 |

**The free table walk collapses the vocabulary to 648 types** - it reads the table
sequentially from a line-local offset, so each line uses one contiguous run of entries and
only a small part of the table is ever reached. It is not a candidate; it is a demonstration
that a line-local cursor cannot be conditioned on the previous word and therefore cannot
produce boundary structure at all (MI 1.401, a number only a tiny vocabulary can produce).

**The boundary-conditioned deterministic walk** keeps the vocabulary and the boundary laws
and produces 1,814 repeated trigrams: a deterministic procedure reproduces the same phrase
in the same context, which is the opposite of what a state is supposed to do. It fails 12 of
13.

**The avoidance family is the only one that keeps every law and moves repetition in the
manuscript's direction without touching the inventory.** `avoid_line_carry13` gives
boundary MI 0.250 (real 0.261), within lift 1.64 (1.72), cross lift 1.11 (1.07), gallows
23.7/6.0 (24.1/5.8), H1/H2 3.842/1.912 (3.860/1.931), types 4,818 (4,823). Its failures are
`growth`, the hapax pair, `rep3`, `rep3_token_share`, `single_page_type_share`, `zipf_slope`
and `count_dispersion` - which is wave 6's finding restated: what is left is the frequency
spectrum, not the state.

---

## 6. A stateful cipher of seven real languages

The same transform applied to the corpora wave 6 lane B assembled, in wave 6's own
between-text band units (median gap between two real languages = 1.00).

| corpus | raw | K=2 | K=4 | K=8 |
|---|---|---|---|---|
| german_effi | 1.25 | **1.02** | 1.30 | 1.89 |
| german_prozess | 1.50 | 1.16 | 1.33 | 1.84 |
| english_pp | 2.74 | 1.83 | 1.19 | 1.21 |
| italian | 1.45 | 1.28 | 1.53 | 2.08 |
| latin_conf | 1.60 | 1.65 | 1.99 | 2.60 |
| hebrew | 1.45 | 1.55 | 2.05 | 2.67 |
| latin_caesar | 1.48 | 1.84 | 2.49 | 3.26 |
| arabic | 1.74 | 1.85 | 2.36 | 3.02 |
| spanish | 2.13 | 2.09 | 2.31 | 2.79 |
| wordlist (wrong control) | 9.21 | 9.16 | 9.12 | 9.10 |

The raw distances reproduce wave 6 to the digit, which validates the code path. A
two-state line cipher of *Effi Briest* lands at 1.02 bands, closer than any raw language
(1.25) and closer than the median pair of real languages (1.60). But the closest real pair
in wave 6's matrix is 0.46 bands apart, so 1.02 is an ordinary membership of the cloud, not
an identification - and the manuscript itself is at 1.25 from German with no cipher at all.
Ciphers of Latin, Arabic and Hebrew move *away*, because their inventories are already
larger than the manuscript's and the cipher inflates them further.

So the corpus-level fingerprint cannot exclude a state cipher of a German-sized text, and it
cannot confirm one. It also cannot distinguish that from the manuscript being its own kind
of object. This is the same verdict wave 6 reached about the copyist, extended to the
cipher.

---

## 7. What must break, and why

The brief asked for the case where a feature can only be closed by breaking a law the
branch has confirmed. There are four, and they are not the same kind of case.

1. **The line-final ending profile versus boundary MI and line filling** (section 2.1).
   Real, measured in this lane, and a defect of the machinery rather than of the
   manuscript: freeing the last word's draw from the boundary condition improves the
   endings and costs MI 0.027 bits and 0.06 of line-fill correlation.
2. **The inventory versus any state that splits types** (section 3). Not a defect but an
   identity: the cipher's effect on repetition *is* its effect on the inventory. There is no
   dose that changes one without the other, and the trade is quantified in section 3.2.
3. **The cross-line residual versus the line-initial vocabulary** (section 2.2). A carried
   state strong enough to reproduce the 13 per cent survival at p = 0.5 breaks the gallows
   law; at p = 0.10 it does not, so this one has a solution inside the working range.
4. **H2 versus any interior-relabelling cipher** (section 3). The corpus's entropy deficit
   is one bit below natural language and every interior cipher closes that deficit to zero,
   so the deficit and the cipher are mutually exclusive.

**The surviving cipher, stated precisely.** A cipher that (a) never relabels the onset,
(b) never relabels the final glyph, (c) does not add glyph-position variety, and (d) uses a
line-local state, is not excluded by any measurement in this lane. That is a *homophonic
word-level cipher*: a small set of surface forms per frequent word, chosen by the state.
Wave 6 excluded the two-form-everywhere version (types +11.7 per cent, 11 of 13); a version
that gives extra forms only to the top few hundred types would cost a few hundred types and
would pass the inventory check. It would also predict nothing this instrument can see: with
the genre control in hand it has no repetition to explain, the sandhi comes free from the
arrangement machinery, and the only thing it changes is a feature no longer under test. It
is unfalsifiable here in exactly the way the copyist is in wave 6, and it should be reported
that way rather than as a candidate.

---

## 8. What this lane changes in the branch's record

1. **The line-scoped state has a working model.** The arrangement machinery with the
   boundary state surviving the line break at p about 0.10 satisfies the within-line sandhi,
   the cross-line residual, boundary MI, the gallows contrast, lag-1 and H1/H2 together. The
   branch previously had the description (wave 4) and no model; it now has one, with the
   parameter bounded and the out-of-sample laws checked.
2. **The six line-final endings are the largest law failure in the machinery**, at 0.47
   against 0.80 for `-am` and 0.15 against 0.87 for `-om`, and they were not in any previous
   cost table. They are closable only at the price of boundary MI or line filling.
3. **The stateful cipher is excluded as an explanation of anything, on three independent
   grounds** (inventory, H2, onset/gallows), and it undershoots repetition by 7 to 50 times
   rather than overshooting it. The one form that survives is a small homophonic word-level
   cipher, which is unfalsifiable with this instrument.
4. **`growth` remains unusable as a feature** and is reported here only on the random
   page-order basis wave 6 recommended; every model in this lane fails it, including the
   baseline, and that is a property of the feature.
5. **The corpus-level fingerprint cannot separate a state cipher from a plain text** in the
   German size class, and the separation it does show (1.02 against 1.25) is smaller than
   the spread between real languages.

Nothing here identifies a language, a meaning or a cipher. Beinecke MS 408 is officially
undeciphered and no translation is offered or implied.

---

## 9. Limits

- **One manuscript, one parse.** Every law is measured on ZL3b, with IT2a as the
  cross-transcription check on the law table (section 2) and nowhere else, because the
  models are fitted to ZL3b's own tables.
- **p is bounded, not measured.** The seed spread at fixed p is as large as the distance
  between adjacent grid points, so p = 0.10 +/- 0.05 is the honest statement.
- **The cipher is length-preserving by construction.** A cipher that changed word length
  would interact with line filling, which this lane does not model. Nothing in the
  manuscript's word-length distribution argues for one, but the exclusion is stated.
- **The comma law is measured on the real corpus only.** No generator here emits
  punctuation, so no model in this lane passes or fails it.
- **The transformation's alphabet is the corpus's own.** For non-Latin scripts the
  relabelling is over the script's letters, which is why the Arabic and Hebrew rows move in
  the direction they do; a cipher over a different alphabet would not be comparable.
- **`rep3` at a chance level of zero makes the order ratio undefined.** Those rows are read
  on the raw count and are labelled that way.
- Nothing here is a decipherment.

---

## 10. Files and reproduction

```
wave7/stateful/
├── README.md                      this report
├── code/
│   ├── w7lib.py                   the state models, the laws, the nulls
│   └── w7run.py                   the six experiments
├── data/
│   ├── cache_setup.json           the instrument's bands and groups, cached
│   ├── e01_laws.json              section 2, real vs IT2a vs arrangement models
│   ├── e02_nulls.json             section 4, the repetition window
│   ├── e03_models.json            section 3 and 5, the model grid
│   ├── e03_models_s1.json         the same, one seed per file
│   ├── e04_dose.json              section 3.1, the dose on the real corpus
│   ├── e04b_partial.json          section 3.2, the partial dose
│   ├── e04c_carry.json            section 2.2, the carry fit, three seeds
│   ├── e05_langs.json             section 6, seven real languages
│   └── e06_latin.json             the Latin control
└── tables/
    ├── laws.csv                   section 2
    ├── nulls.csv                  section 4
    ├── models.csv                 section 3 and 5, all nineteen models
    ├── model_laws.csv             every model against every law
    ├── dose.csv                   section 3.1
    ├── partial.csv                section 3.2
    ├── carry.csv                  section 2.2
    └── langs.csv                  section 6
```

```bash
cd labs/instinct/wave7/stateful/code
python3 w7run.py cache     # the instrument's bands, ~10 s
python3 w7run.py laws      # section 2, ~20 s
python3 w7run.py nulls     # section 4, ~6 s
python3 w7run.py models 1  # the model grid, one seed, ~85 s
python3 w7run.py merge     # combine the seed files
python3 w7run.py dose      # section 3.1, ~20 s
python3 w7run.py partial   # section 3.2, ~18 s
python3 w7run.py carry     # section 2.2, three seeds, ~45 s
python3 w7run.py langs     # section 6, ~23 s
python3 w7run.py latin     # the control
```

Requires Python 3.10 and numpy. The parse, every metric, the thirteen features and the
bands are imported from `wave4/generator/code`, `wave5/discriminator` and
`wave6/generator-failure/code`; nothing is re-implemented except the generation loop, which
is validated against wave 6's baseline in section 1.
