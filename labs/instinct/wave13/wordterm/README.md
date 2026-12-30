# Wave 13 lane B: the word-to-word term inside the line

One lane, one question. Wave 12 showed that in-line boundary MI 0.011 against
0.261, the `-y` to `qo-` sandhi gap −0.002 against 0.401 and repeated trigrams
26 against 110 are the same failure with three faces, and that an 8×8 onset
table conditioned on the previous word's final glyph closes 70 per cent of the
MI and 88 per cent of the sandhi but leaves the trigrams at 44. Wave 5 showed
the repeated material is a stock of short formulae built from the top of the
frequency table and recurring across pages, and that injecting them as a fixed
multiset reproduces them but is a copy of the answer rather than a mechanism.
This lane builds the mechanism that would produce the stock, the measurements
that separate the candidates, and then says exactly what can and cannot be
closed.

Bottom line in nine sentences.

1. **The three faces are two terms, and they are independent.** The phrase stock
   is 240 trigram occurrences against 35.5 expected from the corpus's own
   first-order word chain, a median of 9.7 times expectation. But injecting all
   240 of them into a generator leaves the in-line MI at 0.011 and the sandhi gap
   at 0.017. So the stock does not carry the MI. The boundary form term and the
   lexical stock are different terms and a model can have one without the other.
2. **The stock is not a list of memorised idioms.** It is 110 types built from
   70 words, 54.8 per cent of whose component tokens are among the ten most
   frequent words in the corpus, and the median component rank is 9. The third
   word is the *modal* continuation of its pair in 90 of the 110 types, and the
   third word's mean share of its pair's continuations is 0.38, median 0.29. The
   stock is what a frequent pair's own continuation distribution puts at the top,
   not a phrase with a fixed continuation.
3. **It is not a form-class slot effect.** A slot grammar over form classes
   (final two glyphs, the top 13 classes) predicts 3.7 of the 240 occurrences.
   A first-order word chain predicts 35.5. The stock lives in the word identities
   and their second-order association, not in the form classes.
4. **The stock is regional, not global.** 65.4 per cent of successive
   occurrences of the same type are in the same quire against 35.5 per cent for
   the exchangeable null (z = +7.1), and 10.0 per cent are on the same page
   against 2.1 per cent (z = +7.1). The median gap is 2,679 tokens, about one
   quire.
5. **The stock is not accumulated as the text is written.** The growth curve of
   the repeat rate through the text is inside the null that shuffles trigram
   tokens *within each section*: z = +0.65, −0.38, +1.06, +0.19, −1.37 over the
   five fifths. The apparent front-loading of the raw curve is section
   composition, nothing else.
6. **It is not shared across the text.** Of the trigram types repeated in one
   half of the corpus, 17.5 per cent occur at all in the other half, against a
   baseline of 0.4 per cent for any type. Only 3 of the 110 types are repeated
   in both halves. The same 70 words are used on both sides; the combinations
   are re-coined.
7. **No frequency-only process produces the material.** Three mechanisms, each
   fitted on one parameter to the corpus's 110 types: a context-primed memory
   over the previous word, a context-primed memory over the previous pair, and a
   growing collocation table. All three land on the count and reproduce 0 or 1
   of the 110 types. The material is in the specific second-order associations,
   and a process that starts from frequencies cannot invent them.
8. **Carrying the stock reproduces it, and only the placement is a free
   choice.** Spending the 240 occurrences at the corpus's own rate reproduces 98
   of the 110 types at 2.10 occurrences each and the split-half share at 0.147
   against 0.175; placing each occurrence inside a quire reproduces 91 types at
   2.02 and the split-half share at 0.162. Neither touches MI or sandhi.
9. **On wave 12's own machine the trigram residual closes.** Adding the same
   phrase memory to S4 takes repeated trigrams from 46 to 150 (corpus 110) while
   in-line MI stays at 0.186 (S4 0.195, corpus 0.261) and the sandhi gap at 0.339
   (S4 0.354, corpus 0.401), with the type count and the line layer unchanged. So
   the trigram gap is closable by a two-parameter process; the MI gap is a
   separate, finer form term that this lane does not close.

Nothing here is a decipherment. No number here says what a word means.

---

## 1. A correction to wave 12's report, in the open

Wave 12's README says, twice, "repeated trigrams 26 against 823" and "823 in the
corpus against 20 to 44 in the models". **The corpus's number is 110, and 823 is
withdrawn.** Wave 12's own data file `wave12/joint/data/e06_features.json` has
`rep3: 110`, and its own feature table (`tables/e06_features.csv`) has 110 in
the `real` column; the models' 26 and 44 are right. 823 is not reproducible under
any definition this lane tried: within-line trigram types repeated at least once
are 110, trigrams over the flat token stream are 117, the whole manuscript
(35,062 tokens, all languages) gives 155, and the digraph-merged vocabulary gives
155.

823 is the **median of the real-corpus band**, not a corpus value. Wave 5's
13-feature band (`data/e06_params.json` recomputes it) has a rep3 median of 823,
with a 10th-to-90th percentile of 273 to 1,475 over the 23 real corpora at
23,143 tokens. So the number was real, and it was the band's, read into the
corpus's column. The comparison throughout this lane is 110, and the corpus's own
rep3 sits at z = −1.19 against that band: natural-language corpora repeat
trigrams seven times as often as this manuscript does.

## 2. The instrument

Imported, not re-implemented: wave 10's parse and Currier B corpus (2,467 lines,
23,143 tokens, 4,823 types, 82 pages), its class cut, width statistics and MI;
wave 11's `-m` law and fast MI; wave 12's character word model, width hazard,
joint generator and whole measurement battery; wave 5's 13 corpus-level features
and split-half band. The corpus reproduces to the digit (110 repeated trigram
types, 240 occurrences, 130 excess, `daiin` 305, class 803, coverage 0.5184),
which is the check that it is the same instrument.

Two things this lane adds.

**The trigram stock's own machinery.** Trigram slots in reading order, within
lines (the branch's convention); repeated types; the second-order expectation
from the corpus's own bigram table; the growth curve and its two nulls; the
locality statistic and its null; the split-half prediction test; the modal
successor test.

**A base generator that carries word identities.** Wave 12's machine generates
words from a character model, which cannot be asked whether it produces the
corpus's actual phrases. This lane adds a position-table machine (`P0`: the
corpus's own line-final, interior and line-initial word tables plus wave 12's
two-parameter width hazard) so that the material can be scored, and the same
mechanisms on wave 12's character machine so that the closing step is like for
like with S2 and S4.

## 3. What the stock is

`data/e01_anatomy.json`, `tables/e01_stock.csv`.

| | value |
|---|---:|
| trigram slots (within lines) | 18,224 |
| distinct trigram types | 18,094 |
| repeated types (count ≥ 2) | 110 |
| occurrences of repeated types | 240 |
| excess over the first occurrence | 130 |
| distinct words in the stock | 70 |
| mean / median frequency rank of the components | 20.4 / 9 |
| component tokens in the top ten words | 54.8% |
| component tokens in the top seventy words | 95.8% |

The second-order test. Each repeated type's expected count under the corpus's
own first-order word chain, which keeps every bigram the corpus has:

| | value |
|---|---:|
| observed occurrences of the 110 types | 240 |
| expected under the corpus's own chain | 35.5 |
| median observed / expected | 9.7 |
| expected number of the 110 types reaching count ≥ 2 under the chain | 6.3 |

So the phrase term is genuinely second-order: the corpus's own bigram table
supplies a sixth of the stock, and no more.

The form-class control. A slot grammar whose classes are the digraph-merged
final two glyphs among those carrying at least one per cent of the tokens (13
classes plus a backed-off final glyph), with class transitions and word-given-
class estimated from the corpus itself, predicts **3.7** of the 240 occurrences.
The stock is not a form-class slot effect; it is word identities.

The modal-continuation test (`data/e07_extras.json`):

| | value |
|---|---:|
| types whose third word is the modal successor of its pair | 90 of 110 |
| mean / median third-word share of its pair's continuations | 0.38 / 0.29 |
| types with the third-word share ≥ 0.5 | 39 of 110 |
| types whose pair occurs ≥ 5 times | 76 of 110 |

The stock is the top of the continuation distribution of the most frequent
pairs. It is not a phrase with a fixed continuation: if it were, the third word's
share would sit near 1.

## 4. The growth curve: not accumulated, regional, not shared

`data/e02_growth.json`.

**Growth.** The repeat rate per fifth of the text, and the number of the 110
types appearing for the first time in that fifth:

| fifth | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| repeat rate, real | .0019 | .0118 | .0096 | .0060 | .0063 |
| repeat rate, exchangeable null | .0016 | .0047 | .0073 | .0098 | .0122 |
| repeat rate, section-preserving null | .0016 | .0122 | .0083 | .0058 | .0078 |
| z against the section-preserving null | +0.65 | −0.38 | +1.06 | +0.19 | −1.37 |
| new types, real | 40 | 45 | 13 | 8 | 4 |
| new types, section-preserving null | 32.8 | 49.7 | 13.6 | 10.5 | 3.3 |

The exchangeable null rises through the text, as it must: you cannot repeat a
type you have not yet used. The real curve falls after the second fifth. That
whole difference is section composition: with the shuffle done inside each
section, the null reproduces the real curve at every fifth, and the largest
deviation is 1.37 sd. **The stock does not grow with position.**

**Locality.** Successive occurrences of the same repeated type, and how often
the two fall in the same block:

| block | real | exchangeable null | z |
|---|---:|---:|---:|
| page | 0.100 | 0.021 ± 0.011 | +7.1 |
| quire | 0.654 | 0.355 ± 0.042 | +7.1 |

Mean gap 3,464 tokens, median 2,679, about one quire.

**Split half.** Of the trigram types repeated inside one half of the corpus, how
many occur at all in the other half:

| split | repeated in B | also present in A | baseline for any B type |
|---|---:|---:|---:|
| pages 1–41 / 42–82 | 40 | 7 (17.5%) | 0.42% |
| alternating pages | 37 | 6 (16.2%) | 0.57% |
| section B, first / second half | 14 | 2 (14.3%) | 0.85% |
| section S, first / second half | 7 | 1 (14.3%) | 0.14% |

A repeated type is 20 to 40 times more likely than chance to appear in the other
half, and still only 17 per cent of them do. Only 3 of the 110 types are repeated
in both halves. The vocabulary is shared (44 of the ~57 component words appear on
both sides); the combinations are not.

**The locality ladder.** The same statistic for words, bigrams and trigrams:

| unit | page | page null | ratio | quire | quire null | ratio |
|---|---:|---:|---:|---:|---:|---:|
| word | .468 | .398 | 1.18 | .854 | .830 | 1.03 |
| bigram | .123 | .050 | 2.46 | .622 | .502 | 1.24 |
| trigram | .100 | .021 | 4.77 | .654 | .360 | 1.82 |

The clustering ratio grows with the length of the unit, so the phrase stock is
more local than the vocabulary it is built from. It is not simply inherited from
the page-level vocabulary process.

## 5. The mechanisms

Three candidate mechanisms, each implemented on the `P0` base (position tables
plus the width hazard, which alone gives 19 repeated trigrams, in-line MI 0.010
and sandhi 0.008), each fitted on one parameter to the corpus's 110 repeated
types, then scored on everything that was not fitted.

| tag | what it is | fitted |
|---|---|---|
| M1a | a memory over the previous word: return to the successor used last time in this context, recency-weighted, lifetime 3,000 tokens | p_return |
| M1b | the same over the previous pair, so a return reproduces a trigram | p_return |
| M2 | a collocation table that grows as the text is written: a Pólya urn over the stored successors, no decay | p_return |
| M4 | M2 with the memory cleared at each quire boundary | p_return |
| M3 | the closed stock: the 240 occurrences as a multiset, spent uniformly at the corpus's own rate | spending rate |
| M4s | the same stock, each occurrence assigned to a quire before the text is written | spending rate |

`data/e03_mechanisms.json`, `tables/e03_mechanisms.csv`. Real corpus in the
first row.

| model | rep3 | of the real 110 | occ. per real type | MI in | sandhi | quire share | split share | types | hapax |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **REAL** | **110** | **110** | **2.18** | **.261** | **.401** | **.654** | **.175** | **4823** | **.682** |
| P0 | 19 | 0 | 0.02 | .010 | .008 | .214 | .000 | 3499 | .395 |
| M1a | 67 | 0 | 0.04 | .013 | .012 | .545 | .009 | 3474 | .392 |
| M1b | 118 | 0 | 0.04 | .012 | .003 | .354 | .019 | 3506 | .396 |
| M2 | 107 | 0 | 0.04 | .011 | .001 | .327 | .025 | 3497 | .392 |
| M4 | 108 | 0 | 0.05 | .011 | .008 | .886 | .014 | 3532 | .399 |
| M3 | 128 | 98 | 2.10 | .011 | .017 | .349 | .147 | 3466 | .403 |
| M4s | 114 | 91 | 2.02 | .012 | .026 | .367 | .162 | 3491 | .402 |

Read by column.

**The count is not the test.** All four generative mechanisms land within a few
per cent of 110 with one fitted number, and M1a's grid steps from 67 to 204, so
even the count is a cliff rather than a dial. Wave 5 found the same cliff.

**The material separates them, and it separates absolutely.** The memory
mechanisms reproduce **0 or 1** of the 110 types, at 0.04 occurrences each. They
cannot: their successors come from a frequency-only base, so a recurring pair
gets its stored successors back, and the stored successors are the base's, not
the corpus's second-order association. The stock arms reproduce 98 and 91 of the
110 types at 2.1 and 2.0 occurrences each. That is the answer to the brief's
question 1 in the negative: no mechanism that starts from frequencies produces
the stock; the second-order association is the information, and a process either
carries it or does not.

**The growth curve does not separate them, and that is a result.** Every
mechanism's growth curve sits inside its own exchangeable null, at every fifth,
within ±3 sd (`data/e03_mechanisms.json`, `growth_z`). An accumulating writer and
a fixed stock are indistinguishable on this statistic at this corpus size. What
the statistic does establish is the negative: the corpus does not accumulate
either, and its curve is the section-preserving null's.

**The locality and the split separate them in the same direction.** The memory
mechanisms' repeats are re-coined, so their stock is not shared across halves
(split share 0.009 to 0.025 against the real 0.175) and their quire share is
either at the null (0.33) or far over it (0.89, with the memory cleared per
quire). The stock arms land on the split share (0.147 and 0.162 against 0.175)
and bracket the quire share from below (0.35 and 0.37 against 0.654).

**Neither term touches the other.** Every row's in-line MI is 0.010 to 0.013 and
its sandhi gap 0.001 to 0.026, including the rows that reproduce the entire
phrase stock. The MI and the sandhi are not what the phrase stock is for.

## 6. Closing the residual, and precisely what is left

The closing step runs on wave 12's character machine, so the comparison with S2
and S4 is like for like: same three position vocabularies, same width hazard,
same onset table, same battery. Two replications each.

| model | rep3 | MI in | sandhi | types | hapax | doubleton | `-m` at end | coverage | quire share |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **REAL** | **110** | **.261** | **.401** | **4823** | **.682** | **.109** | **.181** | **.518** | **.654** |
| S2 (wave 12) | 14 | .012 | −.007 | 5776 | .737 | .099 | .177 | .512 | .107 |
| S4 (wave 12) | 46 | .195 | .354 | 5646 | .739 | .101 | .171 | .488 | .409 |
| S4 + phrase memory, recency | 150 | .186 | .339 | 5570 | .730 | .105 | .172 | .489 | .360 |
| S4 + phrase memory, Pólya | 154 | .191 | .342 | 5606 | .736 | .101 | .175 | .493 | .356 |

The sweep on the memory's one parameter, one replication: p_return 0.05 gives
159, 0.10 gives 281, 0.20 gives 452, 0.35 gives 791. Interpolating, p_return
≈ 0.03 lands on 110. Nothing in the table moves with it: MI 0.183 to 0.190,
sandhi 0.333 to 0.344 across the whole sweep.

One replication difference to record: my S2 gives 14 repeated trigrams where wave
12's table says 26. Five seeds give 11, 14, 14, 14 and 16, so the count is noisy
at this size and wave 12's number is inside the range of a different draw; the
comparison that matters is S4's 46 against the phrase arm's 150, and both are far
outside that noise.

So, in the order the brief asks:

1. **The trigram residual is closable, and cheaply.** One parameter, no new
   estimated distribution, and the repeated-trigram count goes from 46 to 150
   against a corpus of 110, while every line-layer measurement, the type count
   and the doubleton share stay where S4 had them.
2. **The MI and sandhi residual is not closable by this term, and the two are
   independent.** S4's onset table already has MI 0.195 against 0.261; the phrase
   term neither helps nor hurts. The remaining 0.066 bits is a *finer* form term:
   the same MI computed on two-glyph contexts is 0.546 and on three-glyph
   contexts 1.49, so the coarse 8×8 onset table is leaving form information on
   the table, not missing word identities. This lane does not build that table.
3. **The stock's content cannot be generated from frequencies.** That is the
   lane's negative result, and it is the same statement as wave 5's from the
   other side: the stock is the corpus's second-order association, and a
   mechanism that carries it is a lexicon, not a process.

## 7. The second transcription

`data/e05_it2a.json`, `data/e07_extras.json`. IT2a, 22,838 tokens, 4,820 types.

| | ZL3b | IT2a |
|---|---:|---:|
| repeated trigram types | 110 | 93 |
| occurrences / excess | 240 / 130 | 202 / 109 |
| distinct words in the stock | 70 | 64 |
| mean / median component rank | 20.4 / 9 | 18.5 / 8 |
| component tokens in the top ten words | 54.8% | 57.3% |
| observed against the corpus's own chain | 240 / 35.5 | 202 / 28.1 |
| median ratio | 9.7 | 9.2 |
| third word is the modal successor | 90 of 110 | 79 of 93 |
| mean third-word share | 0.38 | 0.40 |
| form-class slot prediction | 3.7 | 3.3 |
| quire locality, real / null | 0.654 / 0.355 | 0.688 / 0.352 |
| page locality, real / null | 0.100 / 0.021 | — |
| median gap | 2,679 | 2,579 |
| split-half share, baseline | 17.5%, 0.42% | 17.2%, 0.38% |
| growth z, section-preserving null | +0.65, −0.38, +1.06, +0.19, −1.37 | +0.45, −1.43, +1.86, +0.47, −1.72 |
| P0 / M1b / stock-arm rep3 | 19 / 118 / 128 | 15 / 112 / 73 |
| stock reproduced by the stock arm | 98 of 110 | 53 of 93 |
| stock reproduced by the regional stock arm | 91 of 110 | — |

Every qualitative statement replicates: the stock is 64 to 70 words from the top
of the table, it is the modal continuation of frequent pairs, it is not a form
class, it is quire-local, it does not grow with position, and it is not shared
across halves. The material count falls on IT2a (53 of 93) because the two
transcriptions disagree on word boundaries and a third of the phrases are spelled
differently; the shape does not.

## 8. The parameter accounting the brief asks for

| model | structural choices | numbers fitted to the corpus | estimated distributions | reproduces | misses |
|---|---|---|---|---|---|
| P0 | 1 (three position tables) | 2 (width) | 3 word tables | width, the line layer | everything word-to-word |
| M1a | + 1 memory | 2 + 1 (p_return) | 3 word tables | rep3 within 40% | material, MI, sandhi, split |
| M1b / M2 / M4 | + 1 memory, order 2 | 2 + 1 | 3 word tables | rep3, the count | material, MI, sandhi, split |
| M3 / M4s | + the stock | 2 + 1 (rate) | 3 word tables + the 110 types | rep3, the material, the split | the quire share (from below), MI, sandhi |
| S4 + memory | 3 states + 1 table + 1 memory | 2 + 1 (p_return) | 3 character models + 64 cells | the line layer, 75% of MI, 85% of sandhi, rep3 | the remaining MI |

The honest reading. The stock arms' "material" is a copy of the answer, exactly
as wave 5's R7 was, and they are carried here as the reference that shows what
the generative arms cannot do. What is *not* a copy in this lane is the shape:
the growth curve, the locality, the split-half share and the MI/sandhi
independence are all measurements of the corpus that no arm was fitted to, and
they say what kind of thing the stock is.

The 13-feature verdict, wave 5's band (`data/e06_params.json`): every arm is
rejected on 5 of 13 features, and all four on the same five — hapax share,
count dispersion, single-page type share, rep3 and rep3 token share. Those are
the page-level vocabulary deficits wave 12 lane A owns and wave 9 named from the
measurement side; the phrase term does not move them. And the corpus's own rep3
sits at z = −1.19 against the same band, because natural-language corpora repeat
trigrams far more than this manuscript does (wave 5: Latin 175 to 236 against
110), so the models' rep3 line in that verdict is measuring the manuscript's own
oddity, not the models'.

## 9. What this lane withdraws, and what it does not claim

1. **Withdrawn: wave 12's 823.** The corpus's repeated-trigram count is 110.
2. **Withdrawn: wave 12's "one failure with three faces".** MI, sandhi and the
   trigram count are two failures. Injecting the whole stock leaves MI and sandhi
   where they were; the onset table lifts MI and sandhi and leaves the trigrams.
3. **Not claimed: that any mechanism here produces the stock.** The three
   generative candidates reproduce 0 or 1 of the 110 types.
4. **Not claimed: that the stock is a linguistic idiom list.** The modal-share
   measurement says the opposite: the third word holds 0.38 of its pair's
   continuations, not 1.0.
5. **Not claimed: that the growth curve discriminates.** It does not, at this
   size: every mechanism sits inside its own null. It establishes the negative
   for the corpus.
6. **Not claimed: that P0's type inventory is right.** It is 3,470 to 3,530
   against 4,823, because drawing 23,143 tokens from the corpus's own tables
   cannot reproduce a text whose pages have their own vocabularies. That is wave
   13 lane A's residual, and every model in §5 inherits it.

## 10. Limits

- **Currier B prose only**, 2,467 lines and 23,143 tokens, as the whole branch
  is.
- **110 types and 130 excess occurrences.** Every share in §4 is a share of a
  small count. The split-half test rests on 40 and 37 repeated types; the
  section splits on 14 and 7.
- **The section-preserving null is the right comparator for the growth curve
  only if sections are the right regions.** The locality measurements say the
  region is closer to a quire, but the quires are too short to give a growth
  curve with any power (about 2,570 slots each, 12 to 19 repeat tokens).
- **The material arms spend the corpus's own stock.** M3 and M4s are copies of
  the answer by construction, and their scores are a ceiling, not a fit.
- **The base generator is not wave 12's machine.** P0 uses the corpus's own word
  tables, so its type inventory and its hapax share are not comparable to wave
  12's S2 and S4 rows. The like-for-like comparison is §6.
- **The char machine's 150 against 110 is a p_return sweep, not a fit to the
  corpus.** No parameter was fitted to any of the measurements in §6's table.
- Nothing here is a decipherment.

## 11. Files and reproduction

```
wave13/wordterm/
├── README.md                 this report
├── code/
│   ├── w13lib.py             the trigram machinery, the nulls, the mechanisms,
│   │                         the stock structure, the locality ladder
│   └── w13run.py             the experiments
├── data/
│   ├── e01_anatomy.json      the stock and its second-order expectation
│   ├── e02_growth.json       the growth curve, both nulls, locality, splits
│   ├── e03_mechanisms.json   the six mechanism arms, fitted and scored
│   ├── e04_close.json        S2, S4 and S4 + the phrase term on the char machine
│   ├── e05_it2a.json         the second transcription
│   ├── e06_params.json       the 13-feature verdict
│   └── e07_extras.json       modal successors, the form-class control, the
│                             pair agreement, the locality ladder, both corpora
└── tables/
    ├── e01_stock.csv         the 110 types with their counts and chain expectation
    └── e03_mechanisms.csv    the mechanism score table
```

```bash
cd labs/instinct/wave13/wordterm/code
python3 w13run.py anatomy     # ~1 s
python3 w13run.py growth      # ~6 s
python3 w13run.py mechanisms  # ~60 s
python3 w13run.py close       # ~30 s
python3 w13run.py it2a        # ~4 s
python3 w13run.py extras      # ~10 s
python3 w13run.py params      # ~10 s
```

Python 3.10, numpy and scipy. The parse, the corpus, the class cut, the MI and
the width statistics are imported from `wave10/linebreak/code/w10lib.py`; the
`-m` law and the fast MI from `wave11/lookahead/code/w11lib.py`; the character
word model, the width hazard, the joint generator and the measurement battery
from `wave12/joint/code/w12lib.py`; the 13 features and the split-half band from
`wave5/discriminator/corpus_disc.py`. Nothing is re-implemented except the
trigram machinery, the nulls, the mechanisms and the stock measurements this lane
adds.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi)
and to the Beinecke Rare Book and Manuscript Library, Yale University, which
holds MS 408. Page images are not redistributed here.
