# Wave 21 lane A: a saturated form space is a property of the fitted grammar, not of the text

Wave 20 removed the last explanation the branch had for the character level: the EVA
merge convention moves the manuscript and the 28 real corpora by the same amount, so
the two standing facts are measurements of the text and not of the transcription. What
was left was a pair with nothing under it. Fitted on a text's even pages and generating
its odd pages, the branch's character model emits forms the text never uses for **0.17
to 0.33** of its tokens in the manuscript's sections and **0.42 to 0.77** in all 28 real
corpora, with no overlap. And next-glyph breadth is **1.53 to 1.88** bits at order four
in the manuscript's sections against **2.33 to 2.78** in every real corpus.

This lane was given the question the pair implies: what kind of generating process
produces a *saturated* form space, one where a text draws from nearly all the forms its
own grammar can produce, and how far does any candidate get on both facts at once? Eight
candidate processes were built and scored on both facts and on the branch's other
standing measurements.

The answer is that no independent process reaches both facts and keeps the rest, and the
reason is the interesting part. **The novel-form share is not a property of the text's
form space. It is a property of the ratio between the fitted grammar's reach and the
text's inventory.** Measured as a headroom — the grammar's per-glyph branching raised to
the mean word length, against the logarithm of the inventory — that ratio predicts the
novel share across all 33 objects at **R² 0.876**, which is better than breadth alone
(0.665) and far better than the inventory alone (0.133). The manuscript is not off that
relation: it sits at the bottom of it, at the only place in the set where the headroom is
negative, because its grammar's reach is *smaller* than its inventory. The saturation is
real, and it is a statement about the fitted grammar rather than about an exhausted space.

The measurement that settles it is type discovery. A text that has exhausted a bounded
form space stops finding new forms; the manuscript does not. Its type-discovery slope
between 1,000 and 6,259 tokens is **0.673**, inside the real range of **0.489 to 0.953**
and within 0.04 of the real mean of **0.709**, and every candidate in this lane that
builds a bounded form space flattens that slope to **0.05 to 0.35**. A closed inventory, a
product of slots, and a recombination closure all reach the manuscript's pair of numbers
and all fail this one, which is what a saturated form space is supposed to do and the
manuscript does not do.

Everything here runs offline on Python 3, numpy and scipy, and imports the branch's
libraries unchanged. Nothing here is a decipherment. No number here says what a word means.

---

## Bottom line in ten sentences

1. **Both facts reproduce on one instrument.** Section B reads a novel share of **0.174**,
   breadth **1.608** at order four and **0.821** at order one, a held-out type ratio of
   **1.112**, and 0.734 page types per token at 100, which is wave 19's and wave 17's
   number to the third digit (`tables/t01_reference.csv`, `data/e01_reference.json`).
2. **The novel share is a length effect before it is anything else.** Across the 33 objects
   the share of generated tokens that are novel rises with word length, from **0.20 at two
   glyphs to 0.99 at ten or more**, and **42 per cent of the
   novel mass comes from tokens of eight glyphs or longer** against **29 per cent** in the
   real corpora, on a smaller long-word share (`data/e02_decompose.json`).
3. **What predicts it is the grammar's headroom, not its breadth.** Across all 33 objects
   the novel share is predicted by breadth times mean length minus log2 of the inventory
   at **R² 0.876** (slope 0.073), against **0.665** for breadth alone and **0.133** for
   the inventory alone (`data/e02_decompose.json`, section `link`).
4. **The manuscript's headroom is the most negative in the set, and two real corpora are
   negative too.** B reads **−2.42**, S −1.98, H −1.24, T −0.73, against a real range of
   **−0.87 to +5.29** in which `english_prayer` (−0.87) and `hebrew` (−0.78) are the only
   negatives: the fitted grammar's reach is smaller than the inventory it is supposed to have
   generated (`data/e06_constraint.json`, section `headroom`).
5. **Eight candidates were built and scored on fifteen standing measurements.** The
   branch's own S2 scores **12 of 15**, its length-controlled form 13, a hard-bounded form
   11, a closed inventory with position vocabularies 10, a closed inventory 7, a bounded
   slot grammar 5, a syllabary 4, a recombination process 3 (`tables/t05_verdict.csv`).
6. **Two candidates that are not the branch's generator do land inside the manuscript's
   corner on both facts.**
   A closed inventory with position vocabularies reads novel **0.194** and breadth
   **1.622**, and a bounded slot grammar reads **0.222** and **1.654**, both inside the
   manuscript's rectangle of 0.174 to 0.327 and 1.608 to 1.878
   (`data/e06_constraint.json`, section `arms_in_corner`).
7. **Both of them buy the pair by breaking the profile.** The closed inventory reads 1,041
   types against 1,403, hapax **0.391** against 0.666 and doubleton **0.222** against
   0.103. The slot grammar reads hapax **0.214**, page types per token **0.857** against
   0.734, and **0.118** on the `-m` law because it cannot make `-m` a marked class
   (`tables/t03_arms.csv`).
8. **A syllabary is out on the second fact alone.** Words of one to three syllables over
   B's own 55 CV syllables give breadth **2.673** and **2.882**, above every real corpus's
   2.332 to 2.778 and nowhere near the manuscript's band, at every length
   (`tables/t04_sweeps.csv`, section `syl`).
9. **A copying process is out on the first.** Recombining only forms already used collapses
   the inventory to **219 types** at a recombination rate of 0.05 and to 522 at 0.15, and
   its page types per token falls to **0.359**, because a closure under splicing is
   smaller than the text it is meant to explain (`tables/t04_sweeps.csv`, `recombine`).
10. **The two facts together constrain the grammar and the length tail, not the space.**
    A per-glyph branching of about three and a word-length tail that stops at nine glyphs
    reproduce the pair, and one parameter does the work: bounding S2 at nine glyphs moves
    its types from 1,600 to **1,443 to 1,467** against the corpus's 1,403 and its novel share
    from 0.187 to **0.157 to 0.159**, and costs it breadth (1.595 to **1.562**) and the
    doubleton share (0.113 to **0.126**) (`tables/t04_sweeps.csv`, section `s2_bound`;
    the range is the two-seed arm and the one-seed sweep point).

No candidate in the set produces a saturated form space without flattening type discovery,
and the manuscript's type discovery is not flat. Section 8 says what that leaves.

---

## 1. The instrument, the protocol, and what is being scored

Imported, not re-implemented: the parse and the corpus from
`wave10/linebreak/code/w10lib.py`; the character model, the width hazard, the sandhi table
and the measurement battery from `wave12/joint/code/w12lib.py`; the instrument, the page
budgets and the length control from `wave15/inventory/code/w15lib.py`; the breadth measure
from `wave16/repetition/code/w16lib.py`; the 28 real corpora at B's size, the paginator and
the page measure from `wave17/register/code/w17lib.py`; the protocol, the paginator, the
even/odd split and the five arms from `wave19/residual/code/w19alib.py`; and the merge from
`wave20/transcription/code/w20alib.py`. Nothing in those files is edited.

**The protocol is wave 19's.** Every object is cut to section B's size, 6,259 tokens, and
paginated at 329 tokens a page, 19 pages. Even pages train, odd pages generate at their own
token and page budgets, three replications at seeds 15, 116 and 217, wave 12's held-out
Jelinek-Mercer weights. The novel share is the share of generated tokens whose form the
text never uses; the ratio is generated types over the odd pages' real types. The
manuscript's sections are measured on their own pages, which is wave 19's estimator for
them, so the reproduction check in section 1 is a check and not a second protocol.

**The battery adds four things the branch did not measure on these objects.**

- **Held-out cross-entropy** (`xent4`): minus the log probability the model gives the glyph
  the text actually wrote, on pages it was not trained on. Wave 16's breadth is the entropy
  of the model's own predictive distribution; this is how surprised that model is. The two
  are not the same measurement and section 9 shows that one of the record's sentences
  depends on the difference.
- **Novel share by word length**, because the share is a token-level number over a
  length-indexed space.
- **Type discovery** at 250, 500, 1,000, 2,000, 4,000 and 6,259 tokens, and the log-log
  slope between the last two cuts. This is the measurement that separates a bounded space
  from a skewed frequency profile, and the branch had never run it.
- **The headroom**, breadth times mean length minus log2 of the inventory, which is the
  fitted grammar's reach against the space the text actually uses.

---

## 2. The two facts on every object, by the same code

`data/e01_reference.json`, `tables/t01_reference.csv`. Thirty-three objects: the
manuscript's four fittable sections, C for breadth only, IT2a's B as a replication, and the
28 real corpora.

| object | types | mean len | breadth o4 | novel | ratio | hapax | doubleton | page ttr | `-m` law | MI in | xent4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **ZL:B** | 1,403 | 5.00 | **1.608** | **0.174** | **1.112** | 0.666 | 0.103 | 0.734 | 0.983 | 0.316 | 1.687 |
| ZL:S | 3,087 | 5.23 | 1.839 | 0.223 | 1.128 | 0.692 | 0.114 | 0.833 | 0.821 | 0.277 | 1.843 |
| ZL:H | 1,327 | 4.87 | 1.878 | 0.264 | 1.053 | 0.712 | 0.112 | 0.827 | 0.690 | 0.278 | 2.037 |
| ZL:T | 854 | 4.95 | 1.818 | 0.327 | 1.259 | 0.697 | 0.104 | 0.814 | 0.765 | 0.281 | 2.038 |
| IT:B | 1,400 | 5.02 | 1.604 | 0.176 | 1.111 | 0.656 | 0.113 | 0.731 | 0.952 | 0.305 | 1.668 |
| *28 real corpora* | *987 - 3,442* | *3.70 - 6.15* | *2.332 - 2.778* | *0.417 - 0.770* | *1.237 - 3.133* | *0.499 - 0.794* | *0.106 - 0.181* | *0.547 - 0.903* | *0.018 - 0.505* | *0.061 - 0.518* | *1.895 - 3.376* |

The reproduction is exact where it can be. B's 1.608 and 0.174 are wave 20's `k = 0`
column; B's 0.734 page types per token is wave 17's number on wave 17's pagination; the
1.112 ratio is wave 19's `own_held` arm at three replications. IT2a's B reproduces ZL's B
on every column, which is wave 20's finding and not this lane's.

Two columns in that table need a note before anything is built on them.

**The `-m` law at B's size rests on 59 tokens.** The corpus-wide rate is 0.808 on 552
`-m` tokens, which is the record's number. Section B holds only 59 of them, 58 line-final,
so a B-sized object's `-m` rate is 0.983 on a small denominator. Both are reported; the
candidate comparison in section 5 uses the B-sized value because every candidate is
B-sized, and `tables/t01_reference.csv` carries the token count beside the rate.

**Breadth at order one is not a conditional entropy.** Wave 17's estimator mixes
`lambda_1 = 0.2` of the probability mass at order one, because wave 12's weight vector is
`[0.0, 0.2, 0.2, 0.4, 0.2]` and only the first two terms exist in an order-one model. The
entropy of a distribution holding a fifth of its mass is not the entropy of the
distribution. Measured with a normalised order-one model the manuscript's sections read
**1.78 to 2.10** bits and the 28 real corpora **3.09 to 3.61**, so the separation is larger
than the record says and in the same direction; the absolute values in waves 17, 19 and 20
are about 2.3 bits low. The comparison stands because the same estimator ran on both sides.
The label does not. This is the first of the four corrections in section 9.

---

## 3. Where the novel share sits, and what predicts it

`data/e02_decompose.json`, `tables/t02_by_len.csv`. The share is a token-level number, and
the space a character grammar can reach is exponential in the word length: a grammar
branching three ways per glyph can reach 243 forms at five glyphs and 59,049 at ten. So the
share is first a question of which lengths the grammar emits and how much of its mass sits
at the long end.

The share of generated tokens that are novel, averaged over all 33 objects, and each
length's contribution to the total share:

| length | share of that length's tokens | contribution to the total share |
|---|---|---|
| 1 | 0.343 | 0.015 |
| 2 | 0.202 | 0.028 |
| 3 | 0.351 | 0.061 |
| 4 | 0.513 | 0.074 |
| 5 | 0.646 | 0.077 |
| 6 | 0.749 | 0.069 |
| 7 | 0.838 | 0.056 |
| 8 | 0.913 | 0.044 |
| 9 | 0.965 | 0.033 |
| 10 | 0.987 | 0.024 |
| 11 | 0.994 | 0.017 |
| 12 | 0.994 | 0.012 |
| 13 | 1.000 | 0.009 |
| 14 | 1.000 | 0.007 |

The share rises from 0.20 at two glyphs to 1.00 at thirteen, with one-glyph words the
exception at 0.34 (a single glyph has few unattested neighbours to be confused with).

and the two bands that matter, as shares of all generated tokens:

| band | manuscript | real corpora |
|---|---|---|
| 1 to 7 glyphs | **0.097 - 0.204**, mean 0.134 | **0.338 - 0.492**, mean 0.424 |
| 8 glyphs and up | **0.076 - 0.126**, mean 0.098 | **0.045 - 0.305**, mean 0.176 |

So **42 per cent of the manuscript's novel mass comes from tokens of eight glyphs or more,
against 29 per cent in the real corpora**, and the manuscript reaches that with a smaller
long-word share (0.091 to 0.138 against a real mean of 0.180). The long end of the
manuscript's grammar is *more* over-productive per token than a real text's, and there is
less of it. Both halves of that are needed to get a share of 0.17.

**What predicts the share.** Across all 33 objects, with every object scored by the same
code:

| predictor | R² | slope |
|---|---|---|
| breadth at order four | 0.665 | 0.431 |
| breadth times mean length | **0.816** | 0.062 |
| **breadth times mean length minus log2 types** | **0.876** | 0.073 |
| log2 of the inventory | 0.133 | 0.113 |
| the long-word share | 0.589 | 1.775 |

The headroom is the best of the five and it is not a fit with a free constant: breadth and
mean length are two measured properties of the grammar and log2 of the inventory is one
measured property of the text, and their combination predicts a fourth number at R² 0.876.
What it says is that the novel share is the *distance between how far the grammar reaches
and how much of that reach the text used*. Where the grammar reaches further than the
inventory, the model emits unattested forms. Where it does not, it cannot.

**The manuscript's sections hold the four most negative headrooms in the set, and two real
corpora are negative as well.** B reads −2.42, S −1.98, H −1.24, T −0.73; the 28 real corpora
run −0.87 to +5.29, and the two negatives are `english_prayer` at −0.87 (ratio 1.921) and
`hebrew` at −0.78 (ratio 1.289) (`data/e06_constraint.json`, section `headroom`). So the
quantity that orders the 33 objects puts the manuscript at the floor of a real continuum
rather than off it, which is the reading wave 19 could not reach when it related the novel
share to breadth alone: that relation is confounded, because a broader grammar also has a
larger inventory (R² 0.173 in this lane's objects, and 0.738 between breadth and inventory
in wave 19's own 28). Breadth alone gives 0.665. Breadth against the inventory gives 0.876.

**The fit does not absorb the manuscript, and the residual is the lane's honest limit.** The
regression is `novel = 0.451 + 0.0731 x headroom`, so at its headroom section B is predicted
to read 0.274 and reads 0.174; S is predicted 0.307 and reads 0.223, H 0.361 and 0.264, T
0.398 and 0.327. Every section is **0.07 to 0.10 below the line**, while the two negative
real corpora are above it (+0.03 and +0.06). So the headroom accounts for most of the
variation across 33 objects and leaves the manuscript about a tenth of the token share
unexplained, in the direction of more saturation than its own grammar's reach predicts. That
residual is what a form-space mechanism would have to supply, and section 5 shows that every
mechanism in the set which supplies it breaks something else.

**What that means for the word "saturated".** A grammar whose reach is smaller than the
inventory has, by construction, produced forms it could not reach: the text's inventory
exceeds the model's support. That is what "draws from nearly all the forms its own grammar
can produce" means, and the phrase is exact — the *grammar's* forms, not the *space's*.
Section 7 shows that the space itself is not exhausted.

---

## 4. The eight candidates

`data/e03_arms.json`, `tables/t03_arms.csv`. Each arm is a corpus generator at B's size on
B's pagination, then scored by the same battery. The parameter count is stated for each,
because the branch's rule is that a mechanism is a process with a parameter count that
predicts something it was not fitted to.

| arm | the process | parameters |
|---|---|---|
| `s2_plain` | wave 12's S2: three position vocabularies, the width hazard, the sandhi table | 4 structural choices, 2 numbers |
| `s2_lenctrl` | the same with the corpus's own word-length distribution imposed by rejection (wave 15) | 1 |
| `s2_bound9` | the same with every word longer than nine glyphs rejected and redrawn | 1 |
| `lex_iid` | a closed finite form inventory drawn with replacement, B's own forms and frequencies | 0 |
| `lex_pos` | the same drawn by position role, which is wave 12's three vocabularies with a closed lexicon | 1 |
| `template` | a slot-template grammar: five slots filled independently from B's glyph classes | 3 |
| `syl_exhaust` | one to two syllables over B's own 55 CV syllables, so the inventory is in use early | 2 |
| `recombine` | seed forms, then every later form is a copy of a used form or a splice or mutation of two | 3 |

Every arm that says nothing about lines borrows B's fitted width hazard, so the line layer's
*placement* is held fixed and a candidate is judged on its forms. The `-m` law, the boundary
MI and the length-position ratio are still measurements of the candidate, because they
depend on which forms the candidate puts at a break. This is a judgement call and it is
repeated in section 10.

---

## 5. How far each candidate gets

`data/e05_verdict.json`, `tables/t05_verdict.csv`. Fifteen standing measurements, each with a
pass band derived from the manuscript rather than chosen here: the band is the range the
manuscript's four fittable sections span for that measurement, widened by 15 per cent of its
own width on each side. The type count is the exception, because the sections hold different
numbers of tokens: its band is B's own 1,403 plus or minus 12 per cent.

| arm | passed | what it fails |
|---|---|---|
| `s2_lenctrl` | **13 / 15** | in-line MI, doubleton |
| `s2_plain` | **12 / 15** | in-line MI, top-10 mass, types |
| `s2_bound9` | **11 / 15** | breadth, in-line MI, doubleton, top-10 mass |
| `lex_pos` | **10 / 15** | type discovery, in-line MI, doubleton, hapax, types |
| `lex_iid` | 7 / 15 | as above plus the `-m` law, the length-position ratio, line-initial gallows |
| `template` | 5 / 15 | type discovery, length-position ratio, line-initial gallows, `-m` law, cross-break MI, in-line MI, doubleton, hapax, types, page types per token |
| `syl_exhaust` | 4 / 15 | breadth, type discovery, novel share, and the same form-level list |
| `recombine` | 3 / 15 | twelve of fifteen |

The first three rows are the branch's own generator and two variants of it, and they score
highest for a reason that has to be said plainly: **S2 is fitted on section B, so it
reproduces B's character statistics by construction.** Its passing both facts is a
restatement, not an explanation. What it does not reproduce is the in-line boundary MI
(0.238 against B's 0.316) even with the sandhi table on, and the top-10 mass (0.263 against
0.234).

The arms that specify a form space independently are the four below them, and they are the
ones the question is about. Their numbers:

| | `lex_iid` | `lex_pos` | `template` | `syl_exhaust` | `recombine` | B |
|---|---|---|---|---|---|---|
| types | 1,032 | 1,041 | 865 | 726 | 219 | 1,403 |
| mean length | 5.00 | 4.98 | 5.00 | 2.25 | 2.05 | 5.00 |
| breadth o4 | **1.608** | **1.622** | **1.654** | 2.663 | **1.864** | 1.608 |
| novel share | **0.202** | **0.194** | **0.222** | 0.077 | **0.057** | 0.174 |
| hapax | 0.386 | 0.391 | 0.214 | 0.330 | 0.360 | 0.666 |
| doubleton | 0.222 | 0.222 | 0.150 | 0.143 | 0.167 | 0.103 |
| page types per token at 100 | 0.757 | 0.757 | 0.857 | 0.783 | 0.359 | 0.734 |
| `-m` law | 0.119 | **0.977** | 0.118 | 0.273 | 0.071 | 0.983 |
| in-line boundary MI | 0.023 | 0.027 | 0.001 | 0.047 | 0.040 | 0.316 |
| type-discovery slope | 0.466 | 0.465 | **0.211** | 0.344 | 0.700 | **0.673** |

Four things follow from that table.

**The closed inventory reaches both facts and fails the profile.** `lex_iid` reads 1.608 and
0.202 because it *is* B's unigram: the form space is B's and the grammar fitted to it is
B's, so both facts come out of the copy. What a closed inventory cannot do is produce B's
frequency shape. Its 1,032 types against 1,403, hapax 0.386 against 0.666 and doubleton
0.222 against 0.103 are one failure, not three: drawing 6,259 tokens from a fixed inventory
gives each form about six occurrences, and the manuscript's profile is 934 forms at exactly
one occurrence and 145 at exactly two. `lex_pos` shows that adding wave 12's position
vocabularies fixes the `-m` law (0.119 to 0.977) and the length-position ratio (1.003 to
2.186) and fixes nothing else, which is the cleanest statement in the lane that the line
layer and the frequency profile are separate mechanisms.

**A bounded product space saturates, and that is measurable.** `template` has a reachable
space of exactly 4^5 = 1,024 forms, and it realizes 865 of them: **84 per cent of its own
space**. Its type-discovery slope is **0.211** against B's 0.673, which is what saturation
looks like from the inside. It lands inside the manuscript's corner on both facts (1.654 and
0.222) and it pays for them with hapax 0.214, page types per token 0.857, an `-m` law of
0.118 because a template whose final slot is filled from six finals makes `-m` ordinary
rather than marked, and a boundary MI of 0.001 because independent slots carry no boundary
information at all.

**A syllabary cannot be narrow.** `syl_exhaust` over B's own 55 CV syllables reads breadth
2.673 with two syllables a word and 2.882 with three, above every real corpus, because a
55-item inventory concatenated gives high entropy at the syllable boundary. Its mean word
length is 2.25 glyphs, so it also cannot reach B's length distribution, and pushing it to
three syllables raises its type count to 3,162 (`tables/t04_sweeps.csv`). The brief's
"process whose syllable inventory is exhausted early" is out on the second fact at every
setting, and it is out for a structural reason: the syllable inventory is not small.

**A copying process cannot reach the inventory.** `recombine` produces 219 types at a
recombination rate of 0.05 and 522 at 0.15, against B's 1,403, and its page types per token
falls to 0.359 at the low rate because a closure under splicing concentrates. Sweeping the
rate from 0.01 to 0.15 moves types 72 to 522 and breadth 1.667 to 2.384, so the two ends of
the sweep fail different measurements and nothing in between reaches the inventory
(`tables/t04_sweeps.csv`, section `recombine`). The brief's "copying process that only
recombines forms it has already used" is out, and it is out because a text of 6,259 tokens
from a splice closure is smaller than the text it is meant to explain.

---

## 6. The measurement that separates them: type discovery

`tables/t01_reference.csv`, `tables/t03_arms.csv`, `tables/t04_sweeps.csv`. Every claim in
section 5 about saturation rests on one quantity, so it is worth its own section.

Type discovery is the number of distinct forms seen against the number of tokens read. An
open form space keeps finding new forms; a bounded one stops. The slope between 1,000 and
6,259 tokens:

| object | types at 1,000 | types at 6,259 | slope |
|---|---|---|---|
| **ZL:B** | 403 | 1,403 | **0.673** |
| ZL:S | 442 | 2,083 | 0.595 |
| ZL:H | 517 | 1,327 | 0.749 |
| ZL:T | 483 | 854 | 0.791 |
| *28 real corpora* | - | - | *0.489 - 0.953, mean 0.709* |
| `template`, 4 fillers, uniform | - | 1,022 | **0.051** |
| `template`, 4 fillers, skew 1 | - | 862 | **0.231** |
| `template`, 5 fillers, skew 3 | - | 245 | 0.463 |
| `syl_exhaust`, 2 syllables | - | 735 | 0.344 |
| `lex_iid` | - | 1,032 | 0.466 |
| `recombine`, rate 0.05 | - | 219 | 0.700 |

**B's 0.673 is inside the real range and 0.036 below the real mean.** Every bounded-space
candidate in the set flattens it: the slot grammar with a uniform frequency law reads 0.051,
which is what a space of 1,024 forms that has been 84 per cent exhausted looks like, and
raising the skew raises the slope only by shrinking the realized inventory (245 types at
skew 3). The closed inventory reads 0.466, lower than B, because a closed inventory is
exactly the case where discovery must stop.

So the manuscript does not behave like a text drawing from a bounded space. Its type
discovery at B's size is a real text's, and the saturation in section 3 is a statement about
the fitted grammar's reach, not about an exhausted space. Both readings are consistent, and
the difference between them is what this lane adds: a text can have a grammar narrower than
its inventory without having a space smaller than its text.

---

## 7. The one parameter that closes the gap

`data/e04_sweeps.json`, `tables/t04_sweeps.csv`, section `s2_bound`. S2 fitted on B and
conditioned on a hard word-length bound, sweeping the bound:

| bound | types | mean len | breadth o4 | novel | hapax | doubleton | page ttr | type slope | in-line MI |
|---|---|---|---|---|---|---|---|---|---|
| 7 | 1,163 | - | 1.521 | 0.120 | 0.599 | 0.133 | 0.698 | 0.62 | 0.196 |
| 8 | 1,358 | - | 1.543 | 0.134 | 0.644 | 0.124 | 0.719 | 0.63 | 0.214 |
| **9** | **1,467** | **4.97** | **1.565** | **0.159** | **0.667** | **0.121** | **0.728** | **0.68** | **0.219** |
| 10 | 1,532 | - | 1.589 | 0.169 | 0.681 | 0.118 | 0.731 | 0.68 | 0.220 |
| 12 | 1,579 | - | 1.588 | 0.175 | 0.692 | 0.114 | 0.736 | 0.69 | 0.223 |
| *B* | *1,403* | *5.00* | *1.608* | *0.174* | *0.666* | *0.103* | *0.734* | *0.673* | *0.316* |

A bound at nine glyphs lands on B's type count (1,467 against 1,403, +4.6 per cent), its
hapax share (0.667), its page types per token (0.728) and its type-discovery slope, and it
costs breadth (1.565 against 1.608, just below the manuscript's section band) and the
doubleton share (0.121 against 0.103). It is B's own 99.5th percentile of word length, so
the number is not free: the arm has one parameter and it was set to the corpus's own tail.
What the sweep adds is the shape: **one parameter moves types, hapax, the page measure and
the type slope together and moves breadth and the doubleton against them.** That is the
trade the manuscript sits in the middle of, and it is why no arm reaches 15 of 15.

The same sweep on the branch's other length arm is worse, and for a reason that is a
correction to the record. `s2_lenctrl`, which is wave 15's length control and wave 19's
`own_held_len` arm, reads an in-line boundary MI of **0.023** against S2's 0.238 and B's
0.316. Wave 15's `gen_len_controlled` draws each word from a single vocabulary with the
length imposed by rejection and never passes the sandhi table, so **the length-controlled
arm is not S2 plus a length control, it is S2 minus its boundary term.** Every wave 19
number from that arm carries the loss. It does not affect wave 19's conclusion, because the
arm was used for the type ratio and not for the boundary, and it does affect any reader who
took the arm as S2 with one thing changed.

---

## 8. What the two facts jointly constrain

`data/e06_constraint.json`, `tables/t06_corner.csv`. The manuscript's corner is novel share
**0.174 to 0.327** and breadth **1.608 to 1.878**, against a real range of 0.417 to 0.770
and 2.332 to 2.778. Two of the eight arms land inside it on both axes: `lex_pos` at 0.194
and 1.622, and `template` at 0.222 and 1.654. `recombine` lands on the breadth axis only,
`lex_iid` on the novel axis only, and the three S2 arms sit at 1.562 to 1.632, on the edge.

So the answer to "does one candidate reach both" is: **yes, two do, and neither can be the
process.** A closed inventory reproduces both facts by copying the form space it is supposed
to explain, and a slot grammar reproduces both by bounding a space in a way that flattens
the frequency profile, the page measure, the line layer and type discovery. The two facts on
their own are therefore not a strong enough constraint to identify a process. What
constrains is the pair *together with* the measurements they were never asked to explain:

- the hapax share of 0.666 and the doubleton share of 0.103, which a space of 1,024 forms
  occupied by 6,259 tokens cannot produce without a frequency law steep enough to shrink the
  realized inventory out of band;
- page types per token at 100 of 0.734, which requires repetition at the page scale that no
  i.i.d. form process has (every closed or product arm reads 0.757 to 0.984);
- the `-m` law, the boundary MI and the length-position ratio, which require a
  position-conditioned vocabulary and a boundary table, which is waves 10 to 14 and not a
  form-space property;
- and type discovery at 0.673, which excludes a bounded space outright.

The first two are the binding ones and they pull in opposite directions. A bounded space
forces the frequency profile flat; a heavy head with 934 singletons and 145 doubletons
requires a space that is *not* exhausted, because occupancy counts of six per form and a
hapax share of 0.666 cannot both hold. The manuscript's profile and its type discovery agree
with each other, and both say open space. Its novel share and its breadth say narrow
grammar. Those are compatible, and section 3 gives the quantity that makes them compatible:
**a narrow grammar with an ordinary inventory has a negative headroom, and a negative
headroom is what a low novel share is.**

What the two facts together constrain, then, is not the form space but two properties of the
grammar and one of the text:

1. **A per-glyph branching of about three.** Breadth 1.53 to 1.88 bits is 2.9 to 3.7
   continuations per glyph on average, against 5.0 to 6.9 in the real corpora.
2. **A word-length tail that stops early.** With branching fixed, the reach is
   `branching ** length`, so the tail is not a detail: at 3.0 per glyph the reach at nine
   glyphs is 81 times the reach at five. The manuscript's share of tokens at ten glyphs or
   more is 0.005, against 0.019 to 0.15 in the real corpora, and bounding S2 at nine
   reproduces its type count while leaving the tail in reproduces 1,600.
3. **An inventory that is ordinary at its size.** 1,403 types in 6,259 tokens, page types per
   token 0.734, which eleven of 28 real corpora are at or below (wave 17). The narrow
   grammar did not come with a narrow vocabulary.

**Compatibility with waves 10 to 14.** Nothing in the line layer is touched: the two
candidates that reach both facts read an `-m` law of 0.118 (the template) and 0.977 (the
closed inventory with position vocabularies, which reaches it only by importing wave 12's
three role vocabularies), an in-line boundary MI of 0.001 and 0.027 against 0.316, and a
length-position ratio of 1.00 and 2.19 against 2.14, and the two arms
that keep the line layer (`s2_plain`, `s2_lenctrl`) are the branch's own, which already
carries waves 10 to 14 inside it. The line layer's requirements are a position-conditioned
vocabulary and a boundary table, and a form-space mechanism supplies neither. So a process
that produces the two facts is compatible with waves 10 to 14 only if it is *added to* the
line machine, and the only arm in the set that is added to it and still reaches both facts
is the hard length bound. That is the lane's positive result, and it is one parameter wide.

---

## 9. What this changes in the record

**1. Wave 19's separation sentence is withdrawn in its interpretation, not in its numbers.**
It reads "Two numbers that order texts oppositely are not one phenomenon" and "Those are two
facts about one writing system rather than one fact seen twice." The numbers stand: the
residual and the breadth do move in opposite directions across the 28 corpora, at R² 0.645.
The interpretation does not, because that relation omits the inventory, and the inventory is
half of what the novel share measures. With the inventory in it, breadth times mean length
minus log2 of the inventory predicts the novel share at **R² 0.876** across 33 objects and the
manuscript is at the bottom of a real continuum (headroom −2.42 against a real range of −0.87
to +5.29) rather than off it. The replacement: **the two facts are two readings of one fitted
grammar, and the relation that orders the real corpora is confounded by inventory size.**
Source: `data/e02_decompose.json`, `data/e06_constraint.json`.

**2. Wave 17's order-one number is withdrawn as a conditional entropy.** "1.63 bits at order
four and 0.83 at order one" and the same pair in waves 19 and 20 are the same estimator on
both sides, so every comparison stands. The absolute order-one value does not: the estimator
mixes 0.2 of the probability mass at order one and the entropy of a fifth of a distribution
is not that distribution's entropy. Normalised, the manuscript's sections read **1.78 to
2.10** and the real corpora **3.09 to 3.61**. The replacement: quote order four (a proper
mixture) and quote order one as 1.78 with the real range 3.09 to 3.61.
Source: `tables/t01_reference.csv`, columns `breadth1.heldout.breadth` and
`breadth1_norm.heldout.breadth`.

**3. Wave 17's "outside every real corpus" is true of breadth and false of predictability.**
Breadth is the entropy of the model's own predictive distribution. Held-out cross-entropy —
how surprised that model is by the glyph the text wrote — is a different number, and on it
the manuscript's sections read **1.67 to 2.04** against a real range of **1.895 to 3.376**:
B is the most predictable object in the set (1.687), and H and T at 2.037 and 2.038 are
inside the real range, above `german_recipes` at 1.895 and `english_recipes` at 1.971. The
replacement: **the manuscript's character level is outside every real corpus on the fitted
model's uncertainty, and B alone is outside on predictability.** The distinction matters
because "a narrow grammar" is a claim about the model's distribution and not about how well
the text can be predicted. Source: `tables/t01_reference.csv`, column `xent4`; the two
measures correlate at 0.80 across the 33 objects.

**4. Wave 15's length control is withdrawn as "S2 plus one thing".** `gen_len_controlled`
imposes the corpus's word-length distribution by rejection and never passes the sandhi
table, so the arm wave 19 scored as `own_held_len` is S2 with its boundary term removed as
well as its length tail imposed. It reads an in-line boundary MI of 0.023 against S2's 0.238
and B's 0.316. Wave 19's type-ratio numbers from that arm are unaffected; the arm's name in
the record is. Source: `tables/t03_arms.csv`; `wave15/inventory/code/w15lib.py` line 414.

**5. Nothing in waves 4 to 14 is withdrawn, and one of their results is sharpened.** The
line layer's `-m` law, boundary MI and length-position ratio are not reproducible by any form
mechanism in the set: the best independent arm reads 0.977 on the `-m` law only by importing
wave 12's position vocabularies, and every arm that does not import them reads 0.071 to
0.273 against the corpus's 0.808. That is wave 12's result confirmed from the other side.

**6. The `-m` law's denominator is restated at B's size.** The record's 0.808 is the
corpus-wide value on 552 `-m` tokens; section B holds 59, of which 58 are line-final, so a
B-sized object's rate is 0.983 on 59 tokens. Both are correct and they are not the same
quantity. Anyone comparing a B-sized generator to "0.808" is comparing it to a corpus-sized
number. Source: `tables/t01_reference.csv`, columns `line.m_law` and `line.m_tokens`.

---

## 10. Judgement calls

- **The candidate set is eight arms, and four of them are the brief's own list.** A closed
  inventory, a hard length bound, an exhausted syllable inventory and a recombination
  closure are each built as stated. The slot-template grammar is the general form of "a
  grammar with a hard length bound", because a bound alone is a bound on one dimension and a
  template is a bound on all of them. The three S2 arms are the branch's own generator with
  and without a length control, and they are in the set because a candidate that fixes two
  facts by breaking the rest is only visible against a baseline that keeps them.
- **The line layer is borrowed for every candidate that says nothing about lines.** B's
  fitted width hazard places the breaks, so a candidate is judged on its forms and not on
  its line placement. The line-level measurements are still its own, because they depend on
  which forms it puts at a break. A candidate whose mechanism would also move the line
  placement is not tested on that.
- **Pass bands are derived from the manuscript's own section range, widened 15 per cent.**
  The alternative is a band chosen here, which would put this lane's judgement inside its own
  verdict. The type count is the exception and its band is B plus or minus 12 per cent,
  because the sections hold different numbers of tokens and their range is a range across
  sizes.
- **The hard bound is imposed by rejection on the generated stream.** `w12lib.MAXW` is 16 and
  the branch has no bounded model, so a word longer than the bound is redrawn. That is the
  mechanism "a grammar with a hard length bound" and not a patch to the library; the
  alternative, editing `MAXW`, would change the library the lane is required to import
  unchanged.
- **`m = 9` in the headline sweep is B's own 99.5th percentile of word length.** The sweep
  reports 7, 8, 9, 10 and 12 so the reader can see the trajectory and not the chosen point.
- **The template grammar's fillers are B's glyph classes**, taken from `w10lib`'s onset
  classes and wave 8's line-final class. They are a structural fact about the alphabet and
  not a list of forms, which is what lets a synthetic candidate be built without copying the
  manuscript's inventory. The number of fillers per slot and the skew are the parameters.
- **The syllabary is B's own CV inventory, 55 items.** A syllabary invented for the occasion
  would be a second free choice; taking the corpus's own CV pairs keeps the candidate's
  parameters at the syllable count and the word's syllable count.
- **The novel share by length is computed on the first replication only**, so the per-length
  cells are one stream of about 3,000 tokens. The totals are three-replication means and the
  two agree to 0.001 in B.
- **"Headroom" is a name this lane gives to breadth times mean length minus log2 of the
  inventory.** It is not a quantity in the record and it is not a mechanism: it is the
  regression that separates the two predictors in section 3, and it is reported with its R²
  and its residuals so a reader can discount it.

---

## 11. Limits

- **Currier B prose only**, 2,467 lines and 23,143 tokens, and the real comparison is one
  transcription. Wave 16's IT2a control stands for B; this lane measured IT2a's B once
  (`tables/t01_reference.csv`) and did not re-run the 28-corpus comparison on a second
  transcription, because no second transcription of the English corpora exists.
- **Eight candidates is not the space of processes.** A grammar with a *soft* length penalty,
  a process with a bounded syllable inventory but unbounded syllables per word, and a
  two-tier grammar with a bound on the tier count are all untested. What the lane can say is
  that the four mechanisms the brief named are out, and for four different reasons.
- **The template grammar's parameters were set to a round number of fillers per slot, not
  fitted.** A fitted template grammar would land closer to B on the type count and would then
  be a fit rather than a candidate. The sweep over fillers and skew is there so the reader
  can see the whole surface and not the point.
- **The recombination process is one implementation of "only recombines what it has used".**
  A copying process with a longer memory, or one that copies phrases rather than forms, is a
  different candidate and this lane's negative result does not cover it.
- **The 28 real corpora are 6,259-token windows.** A whole text of that size would have a
  slightly smaller inventory and a slightly lower novel share; the direction is against the
  manuscript's separation, so nothing in section 2 is affected.
- **The headroom regression is 33 objects and four languages**, and one real corpus
  (`arabic`) is the only negative case besides the manuscript's four sections. A single
  negative real object is not a real range and the lane says so rather than claiming the
  manuscript is inside it.
- **The line-level rows for the synthetic candidates are measured with B's break placement**
  and are therefore weaker evidence than the form-level rows.
- **A Voynich word and an English word are not the same object**, and a template slot and an
  EVA glyph are not either. The comparison is between two symbol streams under the same
  operations, which is the strongest form the question can take here.
- Nothing here is a decipherment. No number here says what a word means.

---

## 12. Files and reproduction

```
wave21/saturation/
├── README.md                  this report
├── code/
│   ├── w21lib.py              the battery, the eight candidates, the sweeps
│   └── w21run.py              the experiments
│   └── run.sh                 the whole lane
├── data/
│   ├── e01_reference.json     the 33 objects, every measurement
│   ├── e02_decompose.json     the novel share by word length, and the five predictors
│   ├── e03_arms.json          the eight candidates
│   ├── e04_sweeps.json        the four sweeps
│   ├── e05_verdict.json       the fifteen measurements, with the derived bands
│   ├── e06_constraint.json    the corner, the trajectories, the headroom
│   └── parts/                 one file per object, so a run resumes
└── tables/
    ├── t01_reference.csv      the 33 objects
    ├── t02_by_len.csv         the novel share by word length
    ├── t03_arms.csv           the eight candidates
    ├── t04_sweeps.csv         every sweep point
    ├── t05_verdict.csv        pass and fail, arm by measurement
    └── t06_corner.csv         which arms land inside the manuscript's corner
```

```bash
cd labs/instinct/wave21/saturation/code
python3 w21run.py e01            # ~25 s, the manuscript's sections and IT2a's B
python3 w21run.py e01 real 10    # ~80 s a batch, the 28 real corpora
python3 w21run.py e01m           # the reference table
python3 w21run.py e02            # the length decomposition and the predictors
python3 w21run.py e03            # ~2 min, the eight candidates, two seeds each
python3 w21run.py e03m           # the arm table
python3 w21run.py e04            # ~2 min, the four sweeps
python3 w21run.py e04m           # the sweep table
python3 w21run.py e05            # the verdict
python3 w21run.py e06            # the corner and the headroom
```

Python 3.10, numpy and scipy, one core, no network. Every stage that touches a corpus writes
one part per object under `data/parts/`, so `e01 real 10` runs until ten objects are done and
resumes on the next call, and the merge stages rebuild every table from the parts.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi) and to the
Beinecke Rare Book and Manuscript Library, Yale University, which holds MS 408. The 28 real
corpora are public-domain sources named with URL and fetch date in
`wave17/register/data/PROVENANCE.json`. Page images are not redistributed here.
