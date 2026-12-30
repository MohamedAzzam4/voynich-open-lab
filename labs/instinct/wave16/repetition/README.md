# Wave 16 lane A: what makes section B repeat itself

Wave 15 left one item open on the text side. With the corpus's word-length
distribution imposed by rejection, sections S, H, T and C land within 6 per cent
of their real type counts and section B stays at 1.50 and 1.55. B's types per
token is 0.224 against the model's 0.341 and its hapax share 0.666 against
0.724. The question this lane was given is what makes B repeat itself more than
the character machine predicts, when the other four sections do not.

The answer is not a repetition mechanism in B's words. B's repetition is real,
it is page-local, and it is a property of B's frequency profile, but the 1.50 is
the distance between B's *character* statistics and the five-section mixture the
character model is fitted to. A model fitted on B's own pages and held out inside
B reproduces B's type count to 1.11; the same model fitted on the rest of the
corpus gives 1.52. Every other section shows the same 1.06 to 1.20 once it is
fitted on itself, so B is not the section the character machine cannot follow.
It is the section the pooled model is furthest from.

Everything is offline, Python 3, numpy and scipy, importing wave 10's parse and
corpus, wave 12's character model and generator and wave 15's instrument and
length control. Nothing is re-implemented except the measurements below.

Nothing here is a decipherment. No number here says what a word means.

---

## Bottom line in ten sentences

1. **B's repetition is page-local and it is on every B page.** At a fixed 100
   tokens per page, B's 19 pages give 0.727 types per token (range 0.663 to
   0.779) and a top-10 share of 0.328, against 0.840 and 0.243 in S, 0.807 and
   0.272 in H, 0.817 and 0.258 in T and 0.820 and 0.267 in C. No B page reaches
   any other section's median, and IT2a gives the same separation on the same pages.
2. **It is concentration in the head, not a thin vocabulary.** Against an i.i.d.
   resample of the corpus's own unigram at B's 6,259 tokens, B has 1,403 types
   where the resample gives 1,787 (z -16.8), but its hapax share is *higher*
   than the resample's, 0.666 against 0.608 (z +7.4), and its doubletons are
   145 against 301 (z -10.0). B has a heavy head, a thin middle and a full tail.
3. **The concentration is in the body of the line, not at its edges.** B's body
   tokens come from the corpus's 100 most frequent types 64.8 per cent of the
   time, against 49.4 in S; its line-initial and line-final tokens come from them
   41.6 and 39.9 per cent of the time, against 27.9 and 27.4 in S. A line-layer
   mechanism would show at the edges. This shows in the body.
4. **It is not phrase copying.** B's repeated word bigrams have a median
   distance of 906 tokens between occurrences and 0.16 per cent of them are in
   the same line; the bigram distinctness is 0.824 against S's 0.904, which is
   what a heavy head produces by chance co-occurrence, not a copied phrase.
   Wave 5's 110 repeated trigrams stand as the phrase stock and are 130 excess
   tokens in the whole corpus.
5. **B is the only section whose whole frequency profile is tilted.** Observed
   over expected token mass by corpus-frequency rank: B runs 1.42 in ranks 1-10,
   1.17 in 11-25, 1.13 in 51-100, 0.89 in 201-400 and 0.68 beyond 400. S, H, T
   and C sit between 0.81 and 1.24 in every band.
6. **The 1.50 is the pooled model's bias, not a property of B's words.** Fitted
   on B's even pages and generating the odd pages' budgets, the character model
   gives 944 types against the odd pages' 848, a ratio of 1.11. Fitted on every
   page except those, it gives 1,287, a ratio of 1.52.
7. **The same is true of every section.** Fitted on itself, held out, B 1.11,
   S 1.14, H 1.06, T 1.20. Fitted on the rest of the corpus, held out, B 1.52,
   S 1.07, H 1.06, T 1.21. The residual measures how far a section's character
   statistics sit from the mixture, and B's sit furthest.
8. **It is not a data-volume effect.** A model fitted on 3,323 tokens of other
   sections, B's own training size, generates 1,263 types for B's odd pages
   (1.49); a model fitted on 3,327 tokens of S generates 1,256 (1.48); B's own
   3,323 tokens generate 944 (1.11). B's model applied to S's odd pages gives
   0.78 of S's types, so the two grammars differ in both directions.
9. **The text fact behind it is grammar breadth.** The mean entropy of the
   next-glyph distribution of a section's own model, over the glyph positions
   that section uses, is 1.61 bits in B, 1.81 in T, 1.84 in S and 1.87 in H. B's
   own character grammar leaves the least open per glyph, so at a fixed token
   budget it can emit the fewest distinct forms, and its word frequencies
   concentrate for the same reason.
10. **The length distribution is a tenth of it.** Imposing B's own word-length
    distribution takes the corpus model from 1.518 to 1.397 and B's own model
    from 1.113 to 1.087, so the length tail wave 15 found is present in B too
    and is not what separates it.

Two sentences in waves 13 and 15 are withdrawn below. The measurement wave 15
made stands: B's types per token is 0.224 and its hapax share 0.666, and both
are far from the pooled model's 0.341 and 0.724. What changes is what that gap
is evidence about.

---

## 1. The instrument, the corpus, and what is being compared

Imported, not re-implemented: wave 10's parse and Currier B corpus (2,467 lines,
23,143 tokens, 4,823 types, 82 pages, 5 sections), wave 12's three
position-conditioned character models with the held-out Jelinek-Mercer weights
(0, 0.2, 0.2, 0.4, 0.2) and its two-parameter logistic width hazard, and wave
15's `fit_instrument`, page budgets, length control and corpus loader. The
corpus reproduces wave 15 to the digit: 4,823 types, hapax 0.6817.

The section sizes, from `data/e02_profile.json`:

| section | pages | tokens | types | types per token | hapax |
|---|---|---|---|---|---|
| B | 19 | 6,259 | 1,403 | 0.224 | 0.666 |
| S | 23 | 10,889 | 3,087 | 0.283 | 0.692 |
| H | 32 | 3,476 | 1,327 | 0.382 | 0.712 |
| T | 5 | 2,081 | 854 | 0.410 | 0.697 |
| C | 3 | 438 | 281 | 0.642 | 0.783 |

Three comparisons run through the lane, and they answer different questions.

- **Page against page at a fixed token count.** At a fixed n the type count
  depends only on the frequency profile, so this compares sections without the
  size confound. n = 100 is the largest count every section's pages reach; H
  pages run 60 to 163 tokens.
- **A section against an i.i.d. resample of the corpus's own unigram at the same
  n.** This is the corpus's own frequency profile with no section structure, so
  a section that differs from it differs in its word frequencies and nothing
  else. 40 replications, seed 7.
- **The character model fitted in three places.** On the section itself (in
  sample), on the section's even pages generating its odd pages (held out inside
  the section), and on every page except the test pages (held out, pooled). The
  first two are diagnostics of the section's own statistics; the third is wave
  15's instrument.

Nothing is fitted to the quantity it is scored on: the model's weights are wave
12's held-out ones, the width hazard is fitted on the training lines only, and
the page budgets are the real ones.

---

## 2. Where the repetition sits

### 2.1 Page by page, at a fixed token count

`data/e01_pages.json`, `tables/e01_pages.csv`. Every one of the 82 pages, 200
bootstrap subsamples of 100 tokens each:

| section | pages reaching 100 tokens | types per token at 100 | range | top-10 share at 100 | range |
|---|---|---|---|---|---|
| **B** | **19** | **0.727** | **0.663 - 0.779** | **0.328** | **0.284 - 0.391** |
| S | 23 | 0.840 | 0.768 - 0.925 | 0.243 | 0.175 - 0.295 |
| H | 20 | 0.807 | 0.675 - 0.900 | 0.272 | 0.197 - 0.394 |
| T | 5 | 0.817 | 0.745 - 0.867 | 0.258 | 0.226 - 0.304 |
| C | 2 | 0.820 | 0.796 - 0.844 | 0.267 | 0.239 - 0.295 |

Every B page is at or below 0.779; every S page is at or above 0.768. The
page counts here are the pages that reach 100 tokens: H has 32 pages in all and
20 of them reach it, C has 3 and 2. It is one
page population against another, not a section average carried by a few pages.
At n = 200, where 19 B pages and 23 S pages reach the count, B gives 0.621
against S's 0.753, and the same separation holds. IT2a, same pages, same
procedure: B 0.725, S 0.844, H 0.814, T 0.827, C 0.829 (`data/e01_pages_it.json`).

### 2.2 Against the corpus's own frequency profile

`data/e02_profile.json`, `tables/e02_profile.csv`. i.i.d. resamples of the
corpus unigram at each section's own token count, 40 replications:

| section | types | resample | z | hapax | resample | z | doubletons | resample | z | top-10 | resample | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **B** | **1,403** | **1,788** | **-16.8** | **0.666** | **0.608** | **+7.4** | **145** | **301** | **-10.0** | **0.234** | **0.148** | **+23.7** |
| S | 3,087 | 2,459 | +24.7 | 0.692 | 0.540 | +16.9 | 353 | 484 | -6.4 | 0.135 | 0.148 | -3.9 |
| H | 1,327 | 1,232 | +4.3 | 0.712 | 0.652 | +6.6 | 149 | 180 | -3.0 | 0.162 | 0.151 | +1.9 |
| T | 854 | 874 | -1.0 | 0.697 | 0.686 | +0.9 | 89 | 116 | -2.8 | 0.163 | 0.154 | +1.8 |
| C | 281 | 282 | -0.1 | 0.783 | 0.757 | +1.0 | 37 | 34 | +0.6 | 0.201 | 0.166 | +1.9 |

B is the only section that departs from the corpus's own profile by more than
4 standard deviations on the type count, and the departure has a shape: fewer
types, more hapaxes, fewer doubletons, a heavier head. A text that simply used a
smaller vocabulary would have fewer hapaxes, not more. B's tail is as rich as
the corpus's; what B is missing is the middle of its frequency table.

That shape is the whole deviation, band by band (`data/e02_profile.json`). The
ratio of observed to expected token mass by corpus-frequency rank:

| corpus rank | 1-10 | 11-25 | 26-50 | 51-100 | 101-200 | 201-400 | 401-800 | 801-1600 | 1601+ |
|---|---|---|---|---|---|---|---|---|---|
| **B** | **1.42** | **1.17** | **1.07** | **1.13** | **0.98** | **0.89** | **0.68** | **0.75** | **0.68** |
| S | 0.85 | 0.92 | 0.98 | 0.96 | 0.95 | 1.06 | 1.09 | 1.09 | 1.17 |
| H | 0.81 | 0.92 | 1.00 | 0.93 | 1.07 | 1.05 | 1.24 | 1.14 | 1.02 |
| T | 0.87 | 1.08 | 0.97 | 0.98 | 1.17 | 0.92 | 1.08 | 1.01 | 0.98 |
| C | 0.93 | 0.84 | 0.66 | 0.90 | 1.34 | 0.97 | 1.14 | 1.03 | 1.20 |

B takes 40 per cent more of its tokens from the corpus's ten commonest types and
a third fewer from everything past rank 400. No other section is off by more
than a quarter in any band except C's smallest cells, which hold 438 tokens.

### 2.3 In the line, and in the stream

`data/e03_stream.json`, `tables/e03_stream.csv`. Share of each position's tokens
drawn from the corpus's 100 most frequent types:

| section | line-initial | line-final | body |
|---|---|---|---|
| **B** | **0.416** | **0.399** | **0.648** |
| S | 0.279 | 0.274 | 0.494 |
| H | 0.212 | 0.321 | 0.491 |
| T | 0.278 | 0.348 | 0.510 |
| C | 0.175 | 0.349 | 0.470 |

B is high at every position, and the gap is largest in the body, where 89 per
cent of B's tokens sit. B's lines are shorter than S's, 8.4 tokens against 10.1
(`data/e03_stream.json`, `tokens_per_line`), so the line layer carries a slightly
larger share of B's tokens, 23.8 per cent at the edges against 20.0 in S, but the concentration is not an edge effect: if
it were, the edges would be the head-heavy positions, and they are the *least*
head-heavy in every section, B included.

Where repeats sit in the stream (`data/e03_stream.json`):

| section | tokens | share that repeat | same line | previous line | median distance | bigram distinctness |
|---|---|---|---|---|---|---|
| **B** | 6,259 | 0.776 | 0.052 | 0.087 | 81 | **0.824** |
| S | 10,889 | 0.717 | 0.032 | 0.049 | 171 | 0.904 |
| H | 3,476 | 0.618 | 0.032 | 0.049 | 119 | 0.948 |
| T | 2,081 | 0.590 | 0.041 | 0.060 | 82 | 0.960 |
| C | 438 | 0.358 | 0.039 | 0.046 | 40 | 0.976 |

B repeats within three lines more than the others, 0.241 of its tokens against
0.153 in S and 0.144 to 0.184 elsewhere (`data/e03_stream.json`,
`within_three_lines`), and its bigram stock is the least diverse. But the repeated bigrams
are not copied phrases: their median distance is 906 tokens, 0.16 per cent of
them sit inside one line and 0.24 per cent on adjacent lines. They are the
commonest words landing next to each other, which is what a heavy head produces.
Wave 5's count stands unchanged: 110 repeated trigrams, 130 excess tokens in
23,143, concentrated in B. That stock is too small to move a type count by 400.

---

## 3. The mechanism test: the instrument fitted where, applied where

`data/e04_pooling.json`, `tables/e04_pooling.csv`. Each section is cut into even
and odd pages, the character model is fitted three ways, and each fit generates
the odd pages' own token and page budgets. Two replications per arm, seeds 15 and
116; the type count's replication sd is 5.5 to 10, so the ratios below are read
against about 0.01.

| section | fitted on itself, in sample | fitted on its own even pages, held out | fitted on every other page, held out |
|---|---|---|---|
| **B** | 1,666 / 1,403 = **1.19** | 944 / 848 = **1.11** | 1,287 / 848 = **1.52** |
| S | 3,479 / 3,087 = 1.13 | 1,999 / 1,750 = 1.14 | 1,871 / 1,750 = 1.07 |
| H | 1,451 / 1,327 = 1.09 | 837 / 788 = 1.06 | 835 / 788 = 1.06 |
| T | 933 / 854 = 1.09 | 563 / 468 = 1.20 | 567 / 468 = 1.21 |

Read the third column against the second. Fitted on itself, B lands inside the
same 1.06 to 1.20 band as every other section. Fitted on the pooled corpus, B is
the only section the model misses by half, and it misses S by 7 per cent in the
other direction. The 1.50 wave 15 measured is the distance between B's character
statistics and the five-section mixture, not a word-level repetition the model
cannot express.

The controls, all on B's odd pages, 848 real types (`data/e04_controls.json`,
`tables/e04_controls.csv`):

| arm | training tokens | generated types | ratio |
|---|---|---|---|
| B's own even pages | 3,323 | 944 | 1.113 |
| B's own even pages, B's length distribution imposed | 3,323 | 922 | 1.087 |
| the whole corpus except the test pages | 20,207 | 1,287 | 1.518 |
| the same, B's length distribution imposed | 20,207 | 1,185 | 1.397 |
| a random 3,323-token sample of the other four sections | 3,323 | 1,263 | 1.489 |
| a random 3,327-token sample of S | 3,327 | 1,257 | 1.482 |

The matched-size arms are the ones that matter. A model of B's own training size
drawn from other sections generates 1,489 times B's real count; the same volume
of B generates 1.11. It is not how much data the model sees, it is whose
statistics it sees. The reverse transfer closes the argument: B's even pages,
generating S's odd-page budgets, give 1,364 types against S's real 1,750, a ratio
of 0.78. B's grammar under-produces for S by 22 per cent and the corpus's
over-produces for B by 52; the two sections do not share one character grammar.

The length distribution is real and small. Wave 15's length control is present in
B: imposing B's own lengths on the corpus model takes 1.518 to 1.397, a tenth of
the gap. It does not touch the rest.

---

## 4. What B's character statistics are

The measurement that tracks the third column above is the breadth of the
section's own character grammar. For each section, fit the character model on its
even pages and average the entropy of its next-glyph distribution over the glyph
positions of its odd pages, in bits (`data/e04_pooling.json`, `breadth.own`):

| section | mean predictive entropy, bits per glyph | pooled-model ratio |
|---|---|---|
| **B** | **1.61** | **1.52** |
| T | 1.81 | 1.21 |
| S | 1.84 | 1.07 |
| H | 1.87 | 1.06 |

B's own grammar leaves the least open per glyph. That is what a narrow character
grammar is: fewer legal continuations at each position, so fewer distinct forms
reachable at a fixed token budget, and a word-frequency profile that concentrates
for the same reason. The ordering is not perfect (T is second on breadth and
second on the pooled ratio, H is fourth on breadth and third on the ratio), so
breadth is the leading description rather than a fitted law.

The generated streams show the same thing from the other side
(`data/e04_controls.json`, `novel`). Of B's odd-page tokens, a model fitted on B's
even pages reproduces 79.7 per cent as words from B's training half and 75.4 per
cent as words B's odd pages actually use, leaving 17.6 per cent novel. The pooled
model reproduces 61.7 and 61.3 per cent and leaves 33.9 per cent novel. The
pooled model is inventing twice as many forms for B, which is exactly what wave
15 found at corpus level, localised to the section whose statistics the mixture
least resembles.

One form observation, offered as description and not as a mechanism: B's head is
largely one morphological family. 20.0 per cent of B's tokens contain the string
`ol`, against 9.7 in S, 8.9 in H, 12.8 in T and 11.2 in C (`data/e03_stream.json`),
and the types most over-used in B relative to the rest of the corpus are `sol`,
`qol`, `olkain`, `olkedy`, `olshedy`, `dol`, `olor`, `olchey`, `olchedy`. The `ol`
types are 798 of the corpus's 4,823, so raising their share moves tokens between
types that already exist; it is a description of which words B's head is made of,
and this lane did not find a form-family mechanism that reproduces B's profile on
its own.

---

## 5. IT2a

`data/e05_it2a.json`, `tables/e05_it2a.csv`. The second transcription at its own
22,822 tokens and 4,820 types, same protocol, same pages:

| section | types per token | types per token at 100 per page | top-10 | z against the corpus profile | `ol` share |
|---|---|---|---|---|---|
| **B** | **0.225** | **0.621** | **0.236** | **types -13.9, top-10 +20.9** | **0.206** |
| S | 0.290 | 0.760 | 0.134 | types +18.7, top-10 -4.3 | 0.103 |
| H | 0.392 | - | 0.162 | types +5.8, top-10 +2.7 | 0.092 |
| T | 0.425 | 0.734 | 0.153 | types -0.8, top-10 +0.3 | 0.130 |
| C | 0.654 | 0.754 | 0.189 | types 0.0, top-10 +1.3 | 0.111 |

The pooling result replicates: on IT2a's B odd pages the section-fitted model
gives 1.13 of the real type count and the pooled model 1.55. Every qualitative
statement in sections 2 and 3 holds on the second transcription. It is the same
text, so this is a transcription control, not an independent sample.

---

## 6. What this changes in the record

1. **Wave 15's attribution of the section-B residual to B's vocabulary is
   withdrawn, and its measurement stands.** The sentence in wave 15 section 7
   that reads "That is a fact about the text: the section's types per token is
   0.224 against the model's 0.341, and its hapax share 0.666 against 0.724"
   keeps both pairs of numbers and loses the attribution. 0.341 and 0.724 are
   what the model fitted on all five sections predicts for B, not what the
   character machine predicts for B's statistics: fitted on B's own pages the
   same model gives 0.266 types per token in sample (1,666 of 6,259) and 0.321 on
   the held-out odd pages (944 of 2,936). The residual is real and it is 1.50;
   it is evidence about the corpus's character-level heterogeneity, not about a
   repetition mechanism in B's words.
2. **The second half of wave 15's sentence "it is the one place where the
   character machine cannot follow" is withdrawn.** The first half, that B is
   where the manuscript reuses words most, is confirmed and sharpened: at a fixed
   100 tokens per page every B page is more repetitive than the median page of
   every other section.
3. **Wave 13's remaining attribution of the type count to a word-to-word term is
   withdrawn.** Wave 15 withdrew the length-tail half. This lane finds nothing
   for a word-level term to explain: the type count is reproduced to 1.11 by a
   character model fitted on the section, and the word-level facts (head
   concentration, the `ol` family, the bigram stock) are consequences of the
   character statistics rather than a mechanism on top of them. What wave 13
   established about the doubletons and the page clustering is untouched; this
   is only about the type count.
4. **A method rule, and the one that cost the most to learn here: fit the
   instrument where the question is.** A model fitted on a five-section corpus
   and applied section by section measures the sections' distance from the
   mixture, and that distance is a property of the mixture as much as of the
   section. Wave 15's section table reads as a fact about B; it is a fact about
   the gap between B and the pooled corpus.
5. **Wave 5's phrase stock is confirmed as the only word-level repetition
   object.** 110 repeated trigrams, 130 excess tokens, concentrated in B. B's
   bigram repetition is chance co-occurrence of a heavy head, not copied
   phrases, and the two should not be counted as one phenomenon.

### Judgement calls

- **The section-fitted model is a diagnostic, not a replacement instrument.**
  The branch's instrument is S2 fitted on the corpus. Nothing here changes it.
  The section-fitted fits are used to say where the pooled model's error comes
  from, and the pooled numbers are reported beside them for that reason.
- **The page measure is at 100 tokens, not 200.** H's pages run 60 to 163
  tokens, so 100 is the largest count every section's pages reach. At 200 the
  same separation appears on the four sections that have pages that long, and
  both are in the data file.
- **Even and odd pages, not even and odd lines.** Splitting pages keeps each
  page's own vocabulary intact, so the held-out test is a test of the grammar,
  not of page-local word lists.
- **Sections are the branch's `illus` field.** B is the balneological pages, 19
  of them. The lane makes no claim that the section boundary is the only
  boundary that matters; it is the boundary wave 15 measured on.
- **The 1.06 to 1.20 residual is not explained here.** It is the character
  model's own over-production, the same in every section once the section is
  fitted on itself, and wave 15's length-tail account of it stands.

---

## 7. Limits

- **Currier B prose only**, 2,467 lines and 23,143 tokens. IT2a replicates but it
  is the same text and the same pages.
- **The breadth measure is estimated on half a section.** B's model sees 3,323
  tokens. The matched-size arms (3,323 tokens from other sections giving 1.49)
  are the control for training volume; they do not make the estimator precise,
  and the ordering of breadth across sections is a description, not a fitted law.
- **The three fits differ in training volume as well as in whose statistics they
  see.** The main table is read against the matched-size arms in section 3 for
  exactly that reason.
- **`ol` is a form string, not a morpheme.** The family share is reported because
  it is where B's over-used types sit. Nothing here says what `ol` is.
- **The i.i.d. resample is biased low by construction**, as in wave 15: it loses
  rare types, so 1,788 is not what a fixed lexicon of 4,823 words would give. It
  is used only as a null at a fixed token count, the same way in every section.
- **One transcription control, no second corpus.** The lane does not test whether
  a real text can show B's profile; that would be the next measurement.
- Nothing here is a decipherment. No number here says what a word means.

---

## 8. Files and reproduction

```
wave16/repetition/
├── README.md                 this report
├── code/
│   ├── w16lib.py             the measurements, the three fits, the controls
│   └── w16run.py             the experiments
├── data/
│   ├── e01_pages.json        every page, both transcriptions, at 100 and 200 tokens
│   ├── e01_pages_it.json
│   ├── e02_profile.json      section profiles against the corpus's own unigram
│   ├── e03_stream.json       positions, repeat distances, page spread, ol share
│   ├── e04_pooling.json      the three fits, section by section, and breadth
│   ├── e04_controls.json     matched-size, length and reverse-transfer controls
│   ├── e05_it2a.json         the replication
│   └── e06_forms.json        the types each section uses more than the rest
└── tables/
    ├── e01_pages.csv
    ├── e01_pages_it.csv
    ├── e02_profile.csv
    ├── e03_stream.csv
    ├── e04_pooling.csv
    ├── e04_controls.csv
    ├── e05_it2a.csv
    └── e06_forms.csv
```

```bash
cd labs/instinct/wave16/repetition/code
python3 w16run.py e01     # ~5 s, every page, both transcriptions
python3 w16run.py e02     # ~5 s, the profile against the corpus's own
python3 w16run.py e03     # ~1 s, positions and repeat distances
python3 w16run.py e04     # ~13 s, the three fits per section
python3 w16run.py e04b    # ~15 s, the controls, all on B
python3 w16run.py e05     # ~3 s, IT2a
python3 w16run.py e06     # ~1 s, the over-used types
```

Python 3.10, numpy and scipy. The parse and the corpus are imported from
`wave10/linebreak/code/w10lib.py`, the character model and the joint generator
from `wave12/joint/code/w12lib.py`, and the instrument, the page budgets and the
length control from `wave15/inventory/code/w15lib.py`. Nothing is
re-implemented except the measurements above.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi)
and to the Beinecke Rare Book and Manuscript Library, Yale University, which
holds MS 408. Page images are not redistributed here.
