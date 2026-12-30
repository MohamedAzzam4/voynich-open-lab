# Wave 13 lane A: the page-level process in the vocabulary

One lane, one question. The corpus concentrates rare words within a page at 2.66
times chance; independent-word models give 1.26, a page pool gives 15.2, and
nothing in the branch lands between them. Wave 12 named this as one of the two
remaining generative failures, with the same failure showing in the type count
(+20 per cent), the hapax share (0.735 against 0.682) and a 57-type doubleton
deficit localised within the page. This lane builds the mechanisms that could
land there, scores them together on the page layer, and asks which scale they
work at.

Bottom line in nine sentences.

1. **The 2.66 is not a page-level statistic, and that is why nothing landed
   between 1.26 and 15.2.** Decomposed by scale on the manuscript's own pages,
   the clustering ratio is **1.44 at the section scale** (247 of the 526
   doubletons fall in one section, against a chance level of 0.33, so this is
   measured on 247 events, not 17) and **1.77 for page-within-section** (22
   events, standard error 0.54). Their product is the page ratio, 2.56. A
   section-scale process therefore produces the page ratio for free.
2. **One mechanism lands all three scales, and it is the section one.** A writer
   who returns to a word he used earlier *in the same section* at a rate of 4.0
   per cent gives section 1.44 (corpus 1.44), page-within-section 1.80 (1.77) and
   page 2.59 (2.56); the page figure is a free prediction from the nesting, not a
   fitted target. Every page-scale mechanism fails the section ratio outright:
   page memory gives 1.05, window memory 1.03, the concept-segment process 1.00,
   the per-page tilt 1.05, against the corpus's 1.44. Nothing else in this lane
   reproduces structure at the section scale at all.
3. **The two failures wave 12 named are one failure and one non-failure.** The
   page clustering is a section-scale fact and is closed by one parameter. The
   type count and the hapax share are not touched by any page or section
   mechanism: at the fitted rate the inventory is 5,612 types against the
   corpus's 4,823, and reaching 4,683 needs a rate of 0.25 at which the hapax
   share is 0.591 against 0.682 and the doubleton share 0.164 against 0.109. That
   is the vocabulary model's own inflation, and it belongs to lane B's
   word-to-word term, not here.
4. **Wave 9's paradox survives, much smaller, and only on one transcription.**
   Fitted to the doubleton share instead of the clustering, the same mechanism
   gives a page ratio of about 1.9 against 2.66, and fitted to the page ratio it
   gives a doubleton share of 0.114 against 0.109. Compare wave 9's destructive
   version: 0.058 against 0.109 and 8.8 to 11.6 against 2.66. The paradox shrinks
   because a section-scale process adds *cross-page* doubletons, which is exactly
   the subset the manuscript has in normal quantity.
5. **The arithmetic behind that.** The corpus's 1-to-2 step is 74.8 doubletons
   short of r21 = 0.160. Every one of them would have to be a within-page repeat,
   and 75 within-page repeats on top of the 8 an independent stream already
   produces takes the clustering ratio to **10.3** — wave 9's 8.8 to 11.6,
   reproduced on a generative base. A page-local mechanism cannot supply the
   missing doubletons without destroying the clustering; a section-local one can,
   because they need not be on the same page.
6. **The page ratio cannot tell real sections from a random grouping.** Running
   the same mechanism with the section labels permuted over pages of the same
   sizes gives section 1.10 against 1.44 with the true labels, but a page ratio of
   2.27 against 2.58. The section statistic is label-specific and the page
   statistic is not, which is the null the whole lane needed.
7. **It replicates on IT2a, and there the doubleton share lands too.** Fitting
   the same two rates to IT2a's own section and page-within-section ratios gives
   section 1.45 (corpus 1.42), page-within-section 2.06 (2.07), page 2.98 (2.94),
   doubleton share 0.1163 (0.1168) and within-page share 0.049 (0.048). On IT2a
   the mechanism lands the clustering and the doubleton share at once.
8. **The line layer is untouched by construction.** Every replacement is drawn
   from the position role's own table, so a line-closing word is only ever
   replaced by another line-closing word. At the fitted rate: line-final `-m`
   0.180 against 0.181, `-am` 0.799 against 0.803, line-initial gallows 0.240
   against 0.241, P(final | `-m`) 0.801 against 0.808, token sd 2.73 against
   2.68.
9. **What this changes.** The page clustering of 2.66 is not evidence of a
   page-level composition process. It is the shadow of the section structure the
   branch has already measured (wave 10: 65 per cent of the page association is
   section-level), and a self-citation process at the section scale reproduces it
   along with the page-within-section part. The residual is the inventory.

Nothing here is a decipherment. No number here says what a word means.

---

## 1. The instrument

Imported, not re-implemented: wave 10's parse, the Currier B corpus (2,467 lines,
23,143 tokens, 4,823 types, 82 pages, 5 sections), its class cut and width
statistics; wave 11's `-m` law; wave 12's joint line generator (S2), its
clustering statistic and its count statistics. The corpus reproduces to the digit
(page ratio 2.66 at 82 arithmetic blocks, doubleton 0.1091, hapax 0.6817).

One new instrument, and it is the whole of the method: the clustering ratio
decomposed by scale. Wave 9's statistic counts the doubletons whose two
occurrences fall in the same block, against the chance level set by the block
sizes. Applying the same count at two nested partitions gives

- **ratio_section**, same section against the chance level from section sizes;
- **ratio_page**, same page against the chance level from page sizes;
- **ratio_page_within_section**, their quotient, the part a page-level process
  has to supply once the section is accounted for.

The point of the decomposition is power. With five sections a third of the
doubletons land in one section by chance, so ratio_section is measured on 247
events where ratio_page has 17. The corpus:

| | ZL3b | IT2a | null (30 token shuffles) |
|---|---|---|---|
| doubletons | 526 | 563 | - |
| same section | **247** | 260 | - |
| chance level | 0.3255 | 0.3246 | - |
| **ratio_section** | **1.443** | **1.423** | 0.99 ± 0.06 |
| same page | **22** | 27 | - |
| chance level | 0.0164 | 0.0163 | - |
| **ratio_page** | **2.557** | **2.940** | 1.03 ± 0.34 |
| **ratio_page_within_section** | **1.773** | **2.066** | 1.04 ± 0.34 |
| ratio_page, 82 arithmetic blocks | 2.66 | 3.22 | 0.94 |

Two things follow, and they are the frame for everything below. The section
component is measured to ±0.09 (one standard error from the 247 events) and it is
unambiguous. The page-within-section component is ±0.54: it is real at about two
standard errors and it is small. And the page ratio, the branch's 2.66, is
approximately the product of the two, so it can be produced by a mechanism that
has no page level at all.

The other instrument is the repeat-distance curve: the distribution of the token
distance between the two occurrences of every doubleton, against the distance
expected from random placement. A page-scale process puts its excess at 100 to
300 tokens, a section-scale process at 1,000 to 3,000, a window process below its
window. Both the corpus and every model are scored on the same six thresholds.

**The corpus's distance profile, and the nulls that go with it:**

| distance | 10 | 30 | 100 | 300 | 1,000 | 3,000 |
|---|---|---|---|---|---|---|
| ZL3b | 4.40 | 2.94 | 2.87 | 2.66 | 1.84 | 1.36 |
| ZL3b, shuffled within page (30 reps) | 2.42 | 2.37 | 2.76 | 2.41 | 1.75 | 1.36 |
| ZL3b, every token shuffled | 2.20 | 0.73 | 1.10 | 1.33 | 1.19 | 1.04 |
| IT2a | 4.05 | 4.06 | 2.64 | 2.92 | 1.76 | 1.29 |

The within-page shuffle is the null that matters. It leaves every word on its own
page, so it leaves the page-scale excess intact (100 to 3,000 tokens unchanged),
and it destroys the short-range excess (10 and 30 tokens). So the excess below
about 30 tokens is adjacency and order, and the excess from 100 to 3,000 is page
and section composition. Every claim below is made on the composition range.

---

## 2. The mechanisms

Each is a generator. It walks the base stream (wave 12's S2: three position
vocabularies and a two-parameter width hazard, 23,143 tokens, the real page
budgets) and at each token either keeps the base draw or takes a word from a
page-level source. Because every replacement is drawn from the *position role's*
own table, a line-closing word is only ever replaced by another line-closing word,
and the line layer that wave 12 reproduced is preserved exactly rather than
re-fitted.

| tag | mechanism | parameters | fitted distributions |
|---|---|---|---|
| **M1** | the writer returns to a word he used earlier **on this page**, drawn in proportion to how often he has used it there | 1 (rate) | none |
| **M1d** | the same, drawn uniformly over the distinct earlier words | 1 | none |
| **M2** | the same, but the return only reaches the last W words of the page | 2 (rate, W) | none |
| **M3** | the page is cut into K segments, each with its own vocabulary of C forms drawn from the role table; words come from the segment's vocabulary | 3 (rate, K, C) | sampled per segment |
| **M4** | the page's word distribution is Dirichlet(alpha · p) for the role's p; every token is drawn from it | 1 (alpha) | per page per role |
| **M6** | the writer returns to a word he used earlier **in this section** | 1 (rate) | none |
| **M6d** | the same, uniformly over the distinct earlier words | 1 | none |

M1, M2, M6 and M6d involve no estimated distribution at all: they return to words
the stream has already used, so they cannot manufacture structure out of the noise
in a fitted table. That matters, and it is why the section mechanism is built as a
memory process rather than as a "section vocabulary": a section table estimated
from 23,143 tokens over 5,782 types is mostly sampling noise, and a generator
driven by it would produce section structure out of nothing. The null in section 6
shows how much.

All runs are 2 base streams × 4 replications, with the same seeds across
parameters.

---

## 3. What each mechanism does, at the parameter that matches the page ratio

Each mechanism is fitted to the corpus's page clustering ratio (2.66) on the 82
arithmetic blocks — the branch's own target — and then read on everything else.
The two-level columns and the distance profile are free at that point.

| model | parameter | section | page-within | page | d10 | d30 | d100 | d300 | d1000 | doubleton | r21 | types |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **corpus** | - | **1.44** | **1.77** | **2.56** | 4.40 | 2.94 | 2.87 | 2.66 | 1.84 | **0.109** | **0.160** | **4,823** |
| M1 page memory | 0.0045 | 1.05 | 2.48 | 2.61 | 7.4 | 4.2 | 2.68 | 1.94 | 1.24 | 0.103 | 0.140 | 5,762 |
| M1d page memory, distinct | 0.004 | 1.06 | 2.85 | 3.04 | 7.1 | 5.3 | 3.34 | 2.22 | 1.32 | 0.103 | 0.141 | 5,765 |
| M2 window memory | 0.0025, 30 | 1.03 | 1.98 | 2.06 | 7.6 | 8.1 | 2.92 | 1.68 | 1.15 | 0.102 | 0.139 | 5,771 |
| M3 concept segments | 0.95, 8, 120 | 1.00 | 1.75 | 1.57 | 5.5 | 3.6 | 2.33 | 1.32 | 1.12 | 0.123 | 0.208 | 1,301 |
| M4 page tilt | 5,000 | 1.05 | 2.66 | 2.80 | 2.4 | 3.3 | 2.47 | 2.01 | 1.30 | **0.242** | **0.564** | 4,098 |
| M6 section memory | 0.050 | **1.52** | **1.80** | 2.75 | 4.0 | 3.5 | 2.96 | 2.58 | 1.88 | 0.122 | 0.174 | 5,562 |
| M6d section memory, distinct | 0.025 | 1.57 | 1.52 | 2.39 | 3.9 | 2.8 | 2.34 | 2.14 | 1.73 | 0.125 | 0.179 | 5,682 |

Read by row.

**Every page-scale mechanism fails at the section scale.** M1, M1d and M2 are
fitted to the page ratio and land it (2.61, 3.04, 2.06), and all three give a
section ratio of 1.03 to 1.06 against the corpus's 1.44. That is a five-standard-
error miss on the best-measured statistic in the lane. They compensate by
overshooting page-within-section (2.48, 2.85, 1.98 against 1.77) and by
overshooting the short-range distances (d10 7.1 to 7.6 against 4.40). A page-local
process cannot produce section structure, so it puts everything it has at the
page.

**The window is excluded by its own signature.** M2's excess is below its window:
d10 7.6 and d30 8.1, the largest short-range excess of any mechanism, against
4.40 and 2.94. The corpus has no such spike, and the within-page shuffle null
shows the corpus's short-range excess is adjacency, not repetition.

**The concept-segment process is excluded twice.** It cannot reach the page ratio
at all (1.99 at its strongest grid point, against 2.66), because segment-local
vocabularies put their excess below 100 tokens (d100 2.33, d300 1.32); and it
destroys the inventory, 1,301 types against 4,823, because a page that uses only
its own concept vocabularies loses most of the vocabulary.

**The per-page tilt is excluded by the count distribution.** M4 reaches the page
ratio, but at that alpha the doubleton share is 0.242 and r21 is 0.564 against
0.109 and 0.160. A Dirichlet tilt over 5,782 types removes rare types from most
pages and concentrates the rest: the count distribution never comes back.

**Only the section mechanism is right at both scales.** M6 at rate 0.05 gives
section 1.52 (1.44), page-within-section 1.80 (1.77) and page 2.75 (2.56), with a
distance profile that matches the corpus from 100 tokens out (2.96, 2.58, 1.88
against 2.87, 2.66, 1.84). Its cost is the doubleton share, 0.122 against 0.109.

**The page-size scaling says the same thing.** The clustering ratio computed
separately for pages of each size (7 bins from 49 to 624 tokens) has the corpus's
mass in the two largest bins: 0, 1, 0, 0, 2, 5, 14 same-page doubletons from the
smallest bin to the largest. The fitted model gives 1.6, 1.1, 1.0, 0, 5, 7.1,
12.6. Both concentrate in the large pages, as any process whose return needs
earlier words to return to must; the difference is inside the counting noise. The
scaling test therefore does not separate the mechanisms here — with 22 same-page
events in 82 pages it cannot — and the two-level decomposition is what does.

---

## 4. The fit, and what it predicts

Two rates, fitted by chi-square to the two well-measured statistics
(ratio_section, standard error 0.09; ratio_page_within_section, 0.54), over a grid
of 7 × 5 values with 8 replications each.

| | ZL3b corpus | fitted model | IT2a corpus | fitted model |
|---|---|---|---|---|
| section rate, per token | - | **0.040** | - | **0.035** |
| page rate, per token | - | **0.000** | - | **0.002** |
| **ratio_section** (fitted) | 1.443 | **1.44** | 1.423 | **1.45** |
| **ratio_page_within_section** (fitted) | 1.773 | **1.80** | 2.066 | **2.06** |
| **ratio_page, physical pages** (free) | 2.557 | **2.59** | 2.940 | **2.98** |
| **ratio_page, 82 arithmetic blocks** (free) | 2.66 | **2.96** | 3.22 | **3.20** |
| doubleton share (free) | 0.1091 | 0.1197 | 0.1168 | **0.1163** |
| r21 (free) | 0.160 | 0.169 | 0.174 | 0.164 |
| within-page share (free) | 0.0418 | **0.042** | 0.0480 | **0.049** |
| types | 4,823 | 5,612 | 4,820 | 5,759 |
| hapax share | 0.6817 | 0.707 | 0.6718 | 0.710 |
| d10 / d30 | 4.40 / 2.94 | 5.15 / 4.03 | 4.05 / 4.06 | 4.44 / 3.78 |
| d100 / d300 | 2.87 / 2.66 | 3.09 / 2.41 | 2.64 / 2.92 | 3.88 / 2.72 |
| d1000 / d3000 | 1.84 / 1.36 | 1.77 / 1.45 | 1.76 / 1.29 | 1.86 / 1.41 |
| line-final `-m` | 0.181 | 0.180 | 0.189 | 0.186 |
| P(final \| `-m`) | 0.808 | 0.801 | 0.808 | 0.809 |
| line-initial gallows | 0.241 | 0.240 | 0.243 | 0.245 |
| token sd | 2.68 | 2.73 | 2.60 | 2.64 |

The two fitted numbers on ZL are 0.040 and 0.000: **the fit puts nothing at the
page scale at all.** The page ratio, 2.59 against 2.56, is what a section-scale
return produces when pages nest inside sections of unequal size. On IT2a the fit
wants a small page rate, 0.002, and the two rates together give section 1.45,
page-within-section 2.06, page 2.98 and a doubleton share of 0.1163 against
0.1168.

The replications' own scatter, which is the honest error bar on any of this:
ratio_section ±0.05, ratio_page_within_section ±0.37, ratio_page ±0.58. The page
ratio has a standard error of 0.58 whatever you do, because it rests on 22 events;
that is why the section statistic had to carry the fit.

---

## 5. The doubleton deficit, and why the scale of the mechanism decides it

Wave 9's result was that fitting the doubleton share leaves the clustering at 8.8
to 11.6 and fitting the clustering gives a doubleton share of 0.058. Both of those
were obtained by deforming a real corpus. Here the same arithmetic is done on a
generative base, and then the same question is asked of a section-scale mechanism.

**The conversion arithmetic.** The base stream has 4,230 hapax and 590 doubletons,
r21 = 0.139, 8 same-page doubletons and a page ratio of 0.99. To reach the
corpus's r21 of 0.160 it needs **74.8 more doubletons**, all of them converted from
hapax. Every conversion a page-local mechanism makes is a within-page repeat, so
all 74.8 land on the same page: 8 + 74.8 same-page doubletons against an
expectation of 0.01215 each gives a clustering ratio of **10.3**. That is wave 9's
8.8 to 11.6, reproduced without deforming anything.

**The page-local mechanism confirms it directly.** M1 fitted to the page ratio
gives a doubleton share of 0.103 and r21 of 0.140; fitted to the doubleton share
instead it needs a rate four times higher and gives a page ratio of **7.5**. So on
a page-local process the paradox is exactly as wave 9 found it.

**The section mechanism nearly closes it, and the reason is the localisation.**
Wave 9's decisive split was that 17 of the manuscript's 526 doubletons repeat
within a single page, against a real median of 72, while its *cross-page*
doubleton share, 0.1055, is inside the real range. A section-scale process adds
cross-page doubletons and leaves the within-page count where it was, so it
supplies the right kind of doubleton. At the fitted rate: within-page share 0.042
against 0.042, cross-page share inside the range, doubleton share 0.120 on ZL and
0.116 on IT2a against 0.109 and 0.117.

**So the honest statement of the residual.** On ZL the mechanism overshoots the
doubleton share by 0.011 at the rate that matches the section ratio (0.120 against
0.109), by 0.004 at the rate that matches the page ratio (0.113 against 0.109),
and fitting the doubleton share instead (rate about 0.018) gives a page ratio of
about 1.8 against 2.66. On
IT2a it lands both. The cross-transcription gap in the doubleton share is 0.0077,
about two thirds of the ZL residual, so the residual is at the scale of the
transcription difference and not clearly a defect of the mechanism. What is clear
is the direction: the manuscript's rare end is thinner than any process that
produces its clustering, on ZL, by an amount this lane cannot separate from the
reading.

---

## 6. Nulls

Three nulls, all on the statistics this lane makes claims about.

**Shuffling within page** (30 replications) leaves the page ratio exactly where it
was, 2.659 against 2.66, and leaves the composition distances intact, but takes
d10 from 4.40 to 2.42 and d30 from 2.94 to 2.37. So the page-scale claim is about
composition and the short-range claim is about adjacency; nothing here rests on
the short range.

**Shuffling every token** takes the page ratio to 0.94 and every distance ratio to
1.0 to 1.3. The floor.

**Permuting the section labels over pages, then running the section mechanism.**
This is the null the section mechanism needs, and it is the sharpest result in the
lane after the decomposition itself. Two base streams, four replications each:

| | section | page-within | page | doubleton |
|---|---|---|---|---|
| true labels, rate 0.040 | **1.44** | 1.80 | 2.58 | 0.118 |
| labels permuted over pages of the same sizes, rate 0.040 | **1.10** | 2.07 | **2.27** | 0.118 |
| true labels, rate 0.020 | 1.25 | 1.39 | 1.73 | 0.110 |
| labels permuted, rate 0.020 | 1.04 | 1.62 | 1.69 | 0.110 |

Two readings. The section effect is real and label-specific: 1.44 against 1.10
with the labels scrambled, which is six standard errors on the best-measured
statistic in the lane, and the scrambled version is inside its own noise. And the
page ratio barely notices: a return process over a random partition of the same
sizes gives 2.27 against the true labels' 2.58. **So the page ratio cannot
distinguish real sections from a random grouping of the same sizes**, which is the
null this lane most needed and the reason the whole argument is carried by the
section statistic.

---

## 7. What this does not explain

- **The inventory.** Types 5,612 against 4,823 and hapax 0.707 against 0.682 at
  the fitted rate. The section mechanism does move the inventory when it is
  pushed, and it moves everything else with it:

  | section rate | types | hapax | doubleton | r21 | section ratio |
  |---|---|---|---|---|---|
  | 0.040 (the fit) | 5,612 | 0.707 | 0.120 | 0.169 | 1.44 |
  | 0.100 | 5,350 | 0.670 | 0.137 | 0.204 | 1.81 |
  | 0.150 | 5,121 | 0.641 | 0.148 | 0.231 | 2.01 |
  | 0.250 | 4,683 | 0.591 | 0.164 | 0.277 | 2.26 |

  So the type count is reachable, at 0.25, and at that rate the hapax share is
  0.09 low, the doubleton share 0.055 high and the section ratio 0.8 high.
  Nothing at the page or section scale fixes the inventory without destroying the
  rare end, which is wave 12's conclusion from the model side. The +20 per cent is
  the character model's novelty: part of the vocabulary failure is the model
  class.
- **The short-range excess.** d30 is 4.03 against 2.94 in the fit, and every
  mechanism overshoots it. The within-page shuffle says the corpus's short-range
  excess is adjacency; a mechanism that returns to earlier words on the page
  produces more of it than the corpus has. Part of this is that the corpus's
  phrase repetition (823 repeated trigrams against 26 in the base) is a
  word-to-word term this lane does not build; that is lane B's.
- **Why the writer returned.** This is a description with a rate, not a motive.
  The branch already established that self-citation is real; this lane says it
  operates at the section scale and not at the page scale, and gives the rate.
- **Currier A.** Not run. The lane is Currier B prose, as the whole branch is.
- **The section classification.** The five sections come from the manuscript's
  illustration classification, which is external to the text. Section 6 says what
  that costs.

---

## 8. Parameter accounting

| model | structural choices | numbers fitted to the corpus | what it reproduces | what it misses |
|---|---|---|---|---|
| S2 (wave 12 base) | 3 states | 2 (width) | the whole line layer | section 0.99, page 0.99, doubleton 0.100 |
| M1 page memory | 1 memory, 1 scale | 1 (rate) | page ratio | section 1.05, within-page share |
| M2 window memory | 1 memory, 2 scales | 2 | page ratio | section 1.03, d10/d30 |
| M3 concept segments | K segments, C forms | 3 | nothing at the page scale | page 1.99 at most, types 1,301 |
| M4 page tilt | 1 Dirichlet per page | 1 | page ratio | doubleton 0.242, r21 0.564 |
| **M6 section memory** | **1 memory, 1 scale** | **1 (rate)** | **section, page-within-section, page** | **doubleton 0.122** |
| **M6 + M1** | **2 memories** | **2 (rates)** | **all three scales, within-page share, distance profile** | **doubleton +0.011 on ZL, types +789** |

The one-parameter statement, which is the useful one: **the section ratio costs one
parameter and the page ratio comes free.** M6 at rate 0.040 reproduces section
1.44, page-within-section 1.80 and page 2.59 without a page term, and the page
figure was never fitted. The second rate, when the fit is allowed one, is zero on
ZL and 0.002 on IT2a.

---

## 9. What this changes in the record

1. **The 2.66 is a section statistic.** Wave 12 read it as "a page-level process
   in the vocabulary" and looked for a mechanism between independent words at 1.26
   and a pool at 15.2. The decomposition says the page ratio is 1.44 at the section
   scale times 1.77 within it, and the section part is measured on 247 events. No
   mechanism that works at the page scale can reproduce the section part, and
   every one tried here fails it by five standard errors.
2. **The page pool's 15.2 was the right answer to the wrong question.** L1's pool
   overshot because a page pool is the strongest possible page-local process. The
   corpus's page-level excess, once the section is accounted for, is 1.77 on 22
   events.
3. **Wave 9's paradox is a statement about page-local mechanisms.** Reproduced
   generatively: 75 conversions take the page ratio to 10.3. It does not survive at
   the section scale, where the mechanism lands the within-page share exactly
   (0.042 against 0.042) and the doubleton share to 0.011 on ZL and to 0.0005 on
   IT2a.
4. **The doubleton deficit's localisation now has a mechanism-level explanation.**
   The missing doubletons are cross-page, so the process that supplies them must
   work at a scale larger than the page. Wave 9 said where they would have to be;
   this lane says what kind of process can put them there.
5. **The type count is not a page fact.** It is unchanged by every mechanism that
   lands the clustering, in the direction and by the amount wave 12 reported.

---

## 10. Limits

- **22 events.** The page ratio rests on 22 same-page doubletons. Everything about
  the page scale in this lane has a standard error near 0.5, and the fit's page
  rate is resolved only to about ±0.001. The section statistic is what carries the
  conclusion.
- **The base is wave 12's character model.** Its inventory is 20 per cent too
  large, so the doubleton share comparison is made across inventories that differ.
  The within-page share, r21 and the two-level ratios are the scale-free versions
  and they are what the argument uses.
- **The section labels are an input**, as section 6 says.
- **The mechanisms are memory processes, not fitted topic models.** A section
  vocabulary fitted to the corpus would produce more section structure than the
  corpus has, because the fitted table's own noise is structure; section 6 measures
  how much. The memory form avoids that and is the more conservative choice.
- **Two base streams.** The base's own page ratio varies between streams (0.99 to
  1.26 across seeds), which is part of the scatter in the fits.
- Nothing here is a decipherment.

---

## 11. Files and reproduction

```
wave13/pageprocess/
├── README.md                 this report
├── code/
│   ├── w13lib.py             the two-level instrument, the distance curve, the
│   │                         six mechanisms, the score battery, the nulls
│   └── w13run.py             the experiments
├── data/
│   ├── e01_instrument.json   the corpus on both transcriptions, the base, the nulls
│   ├── e02_mechanisms.json   every mechanism, swept
│   ├── e03_discrim.json      each mechanism fitted to the page ratio
│   ├── e04_joint.json        the two-scale grid, the fit, the landing (ZL3b)
│   ├── e05_arith.json        the conversion arithmetic and the two single fits
│   ├── e06_it2a.json         the same fit on IT2a
│   ├── e07_nulls.json        the shuffles
│   ├── e07b_section_null.json  the section-label permutation, both bases
│   ├── e08_params.json       the parameter accounting
│   ├── e10_strong_section.json  the section rate pushed to 0.10, 0.15, 0.25
│   └── e09_twolevel.json     every mechanism at matched page ratio, two-level
└── tables/
    ├── t1_twolevel.csv       section 3's table
    ├── t2_fit_grid.csv       the whole 7 x 5 grid
    ├── t3_profile.csv        the distance profiles
    ├── t4_counts.csv         the count distribution, real / base / fit
    ├── t5_it2a.csv           the IT2a grid and the landing
    ├── t6_nulls.csv          the nulls
    ├── t7_arith.csv          the conversion arithmetic
    └── t8_sweep.csv          the full mechanism sweeps
```

```bash
cd labs/instinct/wave13/pageprocess/code
python3 w13run.py instrument   # ~7 s
python3 w13run.py mechanisms   # ~50 s
python3 w13run.py discrim      # ~40 s
python3 w13run.py twolevel     # ~17 s
python3 w13run.py joint        # ~56 s
python3 w13run.py arith        # ~12 s
python3 w13run.py it           # ~19 s
python3 w13run.py nulls        # ~12 s
python3 w13run.py params       # ~1 s
```

Python 3.10, numpy and scipy. The parse, the corpus, the class cut and the width
statistics are imported from `wave10/linebreak/code/w10lib.py`; the `-m` law from
`wave11/lookahead/code/w11lib.py`; the joint generator, the clustering statistic
and the count statistics from `wave12/joint/code/w12lib.py`. Nothing is
re-implemented except the two-level decomposition, the distance curve and the
mechanisms.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi) and
to the Beinecke Rare Book and Manuscript Library, Yale University, which holds MS
408. Page images are not redistributed here.
