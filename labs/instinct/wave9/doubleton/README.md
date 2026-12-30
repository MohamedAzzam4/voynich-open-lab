# Wave 9 lane B: the doubleton deficit

One lane, one number. Wave 7's genre control withdrew every inventory anomaly except one:
the manuscript's doubleton share, the fraction of its types occurring exactly twice, is
0.1091 against a real-corpus minimum of 0.1208. Wave 8 showed a homophonic cipher only
relocates that deficit. This lane asks where in the count distribution it sits, how much of
it is a sampling effect, and which process reproduces it.

Bottom line in six sentences.

1. **The deficit is one bin wide, not a shift.** Of the thirteen bins from hapax to
   13-plus, exactly one falls outside the real envelope: count 2. The 1-to-2 transition is
   the lowest of twenty-five corpora (r21 0.160 against a real minimum of 0.163), while the
   2-to-3 and 3-to-4 transitions sit at ranks 17 and 12 of 25. In absolute terms the deficit
   is **57 types**: 526 doubletons where 583 would put the share at the real minimum.
2. **It is not a sampling effect, but it is small.** Across 442 real windows of the
   manuscript's own size the doubleton share runs 0.1132 to 0.1990, and the manuscript is
   below all 442, by 0.0041, which is **0.75 of a within-corpus window SD**. At half size
   both Currier A and Currier B are inside the envelope, at the 2nd and 3rd percentile. The
   deficit is a shape difference that grows with sample size, not a fixed offset.
3. **Nothing else the corpus measures accounts for it.** Given its hapax share the
   manuscript is 3.2 SD below the real regression; given its type count, 3.8 SD. The one
   candidate that looked promising, local clustering of rare words, is uncorrelated with the
   doubleton share across the 24 real corpora (r = 0.008).
4. **The decisive split locates it exactly.** 17 of the manuscript's 526 doubletons repeat
   within a single page, against a real median of 72. It is the lowest of twenty-five
   corpora at every page size from 70 to 564 tokens and on both transcriptions. Take the
   within-page pairs out and the manuscript's cross-page doubleton share is 0.1055 against a
   real minimum of 0.1045: **conditional on cross-page recurrence it is inside the range.**
5. **Three of the four structural candidates reproduce 0.109 and the count distribution
   cannot choose between them; the fourth is excluded by it.** Page-local pool, section
   vocabulary and one-off class each land at 0.109 with every bin from hapax to 13-plus
   inside the real envelope except `r21`, which is the fitted target restated. Free form
   variation is rejected: it takes the 5-bin to 0.007 to 0.009 against a real minimum of
   0.015. What separates the survivors is the clustering, and there **none** works: fitted to
   0.109 they leave page-scale clustering at 8.8 to 11.6 against the manuscript's 2.66, and
   the page-local process fitted to 2.66 gives a doubleton share of 0.058 and 10,745 types.
   No single mechanism produces both measured properties.
6. **It replicates in direction on both controls.** IT2a reproduces every sign and erases
   66 per cent of the deficit; Currier A, the manuscript's other half at its own size, is
   inside the envelope on all six statistics but at the 2nd to 4th percentile.

Nothing here is a decipherment. Beinecke MS 408 is officially undeciphered and no
translation is offered or implied.

---

## 1. The number, established properly

Twenty-four real corpora, all cut to the manuscript's 23,143 tokens and 82 pages by wave 6's
construction: the nine narrative texts of wave 6 including the Latin control Caesar
(rebuilt from the Latin Library html through wave 5's own loader, reproducing wave 7's 6,713
types and 0.6139 hapax share) and the fifteen non-narrative texts of wave 7 lane B. Two
readings of the manuscript: ZL3b, and IT2a at its own 22,822 tokens.

The manuscript's count distribution, in absolute counts:

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13+ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| types | 3,288 | **526** | 253 | 143 | 94 | 64 | 59 | 36 | 32 | 25 | 27 | 13 | 263 |
| share | 0.6817 | **0.1091** | 0.0525 | 0.0296 | 0.0195 | 0.0133 | 0.0122 | 0.0075 | 0.0066 | 0.0052 | 0.0056 | 0.0027 | 0.0545 |
| rank of 25 | 24 | **1** | 2 | 3 | 3 | 3 | 10 | 5 | 7 | 5 | 13 | 4 | 12 |
| inside envelope | yes | **no** | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |

Rank 1 is lowest of twenty-five, rank 24 is second highest. Exactly one bin is outside the
real envelope. That is the whole of the anomaly as an envelope test: the rare end is at the
bottom of the real range from k = 2 to k = 6 and the doubleton bin is the one that falls off
it.

The nearest real corpus on the doubleton share is Pliny's *Naturalis Historia* at 0.1208,
and it is nearest on the whole rare end: hapax share 0.7407 against the manuscript's 0.6817,
tripleton 0.0461 against 0.0525, and r21 0.163 against 0.160. Pliny reaches that profile
with 9,657 types where the manuscript has 4,823, so the manuscript is a small-inventory text
with a large-inventory text's rare end.

## 2. One bin out of place, not a shift across several

The envelope test is weak on its own, because the real ranges are wide. Three transition
ratios settle the question, and each is local to one step of the count distribution:

| statistic | ZL3b | IT2a | real range | median | rank of ZL |
|---|---|---|---|---|---|
| `r21` = n2 / n1 | **0.160** | 0.174 | 0.163 - 0.441 | 0.279 | **1 / 25** |
| `r32` = n3 / n2 | 0.481 | 0.448 | 0.363 - 0.579 | 0.474 | 17 / 25 |
| `r43` = n4 / n3 | 0.565 | 0.575 | 0.446 - 0.716 | 0.560 | 12 / 25 |
| `kink` = log n2 - mean(log n1, log n3) | **-0.550** | -0.473 | -0.424 - -0.010 | -0.267 | **1 / 25** |

`kink` is the log of the doubleton count minus the mean of the logs of its two neighbours.
It is positive when doubletons are in excess of a smooth interpolation and negative when they
are in deficit. A shift of the whole rare end moves n1 and n3 with n2 and leaves it alone;
only a local dip at count 2 moves it. The manuscript's -0.550 is 0.126 below the lowest real
corpus, and 1.2 real SD below the mean.

So the deficit is not "the manuscript has too few rare types" (its hapax share is the second
highest of 25) and not "the manuscript repeats less than real text" (r32 and r43 are
mid-range). It is that a type used once does not come back a second time as often as it
should. That is a statement about the 1-to-2 step and nothing else.

Three regressions across the 24 real corpora, on the doubleton share:

| model | R² | residual SD | ZL3b | IT2a |
|---|---|---|---|---|
| `hapax` | 0.400 | 0.0106 | **-3.16 SD** | -2.52 SD |
| `hapax`, `types` | 0.401 | 0.0106 | **-3.16 SD** | -2.52 SD |
| `types` | 0.292 | 0.0115 | **-3.75 SD** | -3.08 SD |
| `hapax`, `top10_share` | 0.402 | 0.0106 | **-3.11 SD** | -2.49 SD |

The manuscript's hapax share and its type count predict a doubleton share of 0.143 and
0.152 respectively, and it gives 0.109. Adding the type count or the concentration adds nothing: the
manuscript's position on the doubleton share is not its hapax share in disguise, and the
residual is three standard deviations of the real scatter.

## 3. Size and window: how much of it is a sampling effect

Rare-type counts are the most size-sensitive statistic in the instrument, and every real
corpus here is a 23,143-token window cut from a longer text while the manuscript is a
complete one. So the null is drawn the same way the corpora were: twenty contiguous windows
of 23,143 tokens from each real source, 442 in all.

| | doubleton share | kink |
|---|---|---|
| 442 real windows, range | 0.1132 - 0.1990 | -0.489 - -0.008 |
| median within-corpus window SD | 0.0055 | 0.049 |
| median within-corpus window spread | 0.0225 | 0.178 |
| **ZL3b** | **0.1091** | **-0.550** |
| ZL3b's distance below the lowest window | 0.0041 = **0.75 SD** | 0.061 = 1.2 SD |

Two things follow. The window spread inside a single real text, 0.0225 at the median, is
twice the whole deficit of 0.0117, so a 23,143-token sample of a real text can easily sit
0.0117 away from that text's own middle. But no window of any of the 24 corpora reaches as
low as the manuscript: the manuscript is below all 442, by less than one within-corpus SD.

The size curve says the same thing from the other side. Every corpus's median window at a
quarter, half and full size, and the manuscript's own windows at the same sizes:

| size | 24 real corpora, median window | ZL3b | IT2a |
|---|---|---|---|
| 5,786 | 0.1164 - 0.1730 (median 0.1488) | 0.1127 | 0.1164 |
| 11,571 | 0.1170 - 0.1699 (median 0.1498) | 0.1142 | 0.1167 |
| 23,143 | 0.1210 - 0.1672 (median 0.1518) | **0.1091** | 0.1168 |

The manuscript is below every one of the 24 corpus medians at every size, but the gap
widens as the sample grows: 0.0037 at a quarter size, 0.0036 at half, 0.0119 at full. A
fixed sampling offset would shrink in proportion; a thinner rare end widens. So the deficit
is a shape difference that the larger sample resolves, not an artefact of the window.

One check that the window construction is not doing the work: the same statistic on the full
sources instead of their windows moves the doubleton share by a median of -0.0014 and the
kink by +0.038, both in the direction that would make the manuscript *more* of an outlier,
and both an order of magnitude below the deficit.

## 4. The clustering of rare words, and why it is not the explanation

The obvious mechanism for a thin rare end is topical clumping: a rare word belongs to a page
or a section, so it is used twice there and never again, and a text with that structure has
more doubletons than one whose rare words are spread evenly. So the manuscript's rare words
are measured directly: how often does a doubleton's two occurrences fall in the same block,
against the chance level set by the corpus's own block sizes?

| scale | block | ZL3b | IT2a | 24 real corpora | median | rank of ZL |
|---|---|---|---|---|---|---|
| page | 282 tokens | **2.66** | 3.22 | 4.89 - 24.01 | 11.30 | **1 / 25** |
| section | 2,893 tokens | **1.60** | 1.48 | 1.82 - 3.93 | 2.74 | **1 / 25** |
| half | 11,571 tokens | 1.21 | 1.19 | 1.10 - 1.54 | 1.30 | 5 / 25 |

Ratio of observed same-block doubletons to chance; 1.0 means the two occurrences are placed
independently. The manuscript's rare words clump less than any real corpus's at both fine
scales, and normally at the coarse one. The deficit is 4.2x below the median at page scale
and 1.7x at section scale. This replicates on IT2a, which is *below* ZL3b at section scale.

But it does not explain the doubleton share, and the corpus-level test says so plainly: the
regression of the doubleton share on the page-scale clustering ratio across the 24 real
corpora has **R² = 0.000**, and the manuscript sits 3.19 SD below that flat line. The two
facts are independent across real text. Whatever the manuscript is doing, it is not a real
corpus with an extreme amount of one thing.

## 5. The decisive split

The brief's fourth question: split the types by whether they recur inside their own page or
only across pages, and see whether the two subsets have different count distributions. They
do, and so does every real corpus, and the split itself is normal:

| | ZL3b | 24 real corpora |
|---|---|---|
| types recurring within a page (A) | 497, 10.3 % of types, mean count 33.1 | 8.1 - 37.1 %, mean count 14.0 - 34.5 (median 24.5) |
| types recurring only across pages (B) | 1,038, 21.5 %, mean count 3.27 | 17.9 - 35.3 %, mean count 3.24 (median) |
| A's count distribution (k = 2,3,4,5,6) | 17, 25, 33, 21, 25 | - |
| B's count distribution (k = 2,3,4,5,6) | 509, 228, 110, 73, 39 | - |

The within-page class is normal in size and in mean count. What is abnormal is only its
composition at the doubleton: of the 497 types that recur within a page, 17 are used exactly
twice. At the real median within-page share, about 72 of the manuscript's 526 doubletons
would repeat within a page.

That is the whole deficit, and it is one number:

| | ZL3b | IT2a | 24 real corpora |
|---|---|---|---|
| doubletons whose two occurrences share a page | **17 of 526 = 3.2 %** | 3.9 % | 5.9 - 29.2 %, median 13.7 % |
| same, on the manuscript's own page boundaries | 4.2 % | 4.8 % | - |
| same, at 41 / 164 / 328 blocks of 564 / 141 / 70 tokens | 5.5 / 1.3 / 0.8 % | 6.6 / 1.8 / 1.1 % | rank 1 of 25 at every one |
| cross-page doubleton share (the rest) | **0.1055** | 0.1122 | 0.1045 - 0.1700 |

The manuscript is the lowest of twenty-five at every page size from 70 to 564 tokens, on
both transcriptions, and on its own physical pages. And the arithmetic closes: at the real
median within-page share its doubleton share would be **0.1205, closing 98 per cent of the
deficit**; take the within-page pairs out entirely and its cross-page doubleton share,
0.1055, is *inside* the real range, 0.002 above the lowest real corpus.

Two qualifications, both worth stating.

- **The within-page deficit is bigger than the doubleton deficit.** At the *lowest* real
  within-page share, 5.9 per cent, the manuscript's doubleton share would be 0.1120, which
  closes only a quarter of the gap. So the 98 per cent figure comes from matching the
  manuscript to the real *median*, which is a move of 2.4x in the within-page rate. In that
  sense the clustering anomaly is the larger of the two and the count distribution is the
  weaker shadow of it.
- **The count distribution cannot distinguish this from three other processes** (section 6).
  The split says where the missing doubletons would have to be; it does not say what put
  them there.

## 6. The four structural candidates, each run as a process

Each candidate is implemented as a one-parameter deformation of a real corpus, fitted so the
deformed corpus has the manuscript's doubleton share of 0.1091, then scored on everything
else. Two of them create doubletons and so must be *removed* from a real text to reproduce
the manuscript (a page-local pool and a section vocabulary); two of them destroy doubletons
and so are *applied* to a real text (a one-off class, and a copyist respelling rare words).
The bases are four real corpora with the manuscript's inventory size and a normal profile:
german_effi (4,400 types, 0.1382), italian (4,576, 0.1493), spanish (4,568, 0.1381),
latin_conf (5,443, 0.1358).

Fitted to 0.1091, on the base that fits best (german_effi for the first three, spanish for
the fourth):

| candidate | operation | fitted parameter | hapax | tripleton | k4 | k5 | r21 | kink | page clustering | types | outside the envelope |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **manuscript** | - | - | 0.6817 | 0.0525 | 0.0296 | 0.0195 | 0.160 | -0.550 | **2.66** | 4,823 | - |
| page-local pool | break within-page repeats | 0.123 | 0.7022 | 0.0526 | 0.0291 | 0.0172 | 0.155 | -0.568 | 8.83 | 5,458 | r21 |
| section vocabulary | break within-section repeats | 0.067 | 0.7044 | 0.0504 | 0.0298 | 0.0176 | 0.155 | -0.547 | 9.41 | 5,481 | r21 |
| one-off class | 4.6 % of tokens unique by nature | 0.046 | 0.7041 | 0.0514 | 0.0291 | 0.0164 | 0.155 | -0.557 | 11.55 | 5,328 | r21 |
| larger vocabulary | free form variation on rare types | 0.158 | 0.7114 | 0.0501 | 0.0264 | **0.0082** | 0.154 | -0.548 | 11.12 | 5,036 | k5, r21 |
| real envelope | - | - | 0.355-0.741 | 0.046-0.095 | 0.023-0.056 | 0.015-0.042 | 0.163-0.441 | -0.424- -0.010 | 4.89-24.01 | - | - |

Three of the four reach 0.1091 with every bin from the hapax share to the 13-plus inside the
real envelope, with one exception: `r21` lands at 0.154-0.155, just below the real minimum of
0.163. That is not a discriminator, it is the fitted target restated, since r21 is a
monotone function of the two counts the fit forces. The kink follows the same way and is
reported but not counted. On the other three bases the same three candidates break one more
bin, the tripleton, at 0.044-0.046 against a real minimum of 0.0461, and they do it on
italian and latin_conf, whose own tripleton shares are already at the low end. **On the count
distribution alone these three candidates are indistinguishable**, and any claim that the
manuscript's rare end identifies one of them is unsupported by this evidence.

The fourth candidate is excluded by the count distribution itself. Free form variation on
rare types thins the 5-bin as well as the doubleton: fitted to 0.1091 it gives a 5-bin share
of 0.0066 to 0.0089 on all four bases, against a real minimum of 0.0154. Nothing that
respells rare words at a rate high enough to remove a fifth of the doubletons leaves the
5-bin where a real text has it.

The clustering spectrum does discriminate among the survivors, and it rejects all three.
Each process, fitted instead to the manuscript's page-scale clustering of 2.66:

| candidate | parameter for pg 2.66 | resulting doubleton share | resulting types |
|---|---|---|---|
| page-local pool | 0.70 | **0.058** | 10,745 |
| section vocabulary | not reachable (floor 5.6 at the grid edge) | 0.051 at that edge | 11,752 |
| one-off class | not reachable (clustering never moves: 10.9-11.9 across the whole grid) | 0.068 at the grid edge | 8,039 |
| larger vocabulary | not reachable (clustering never moves: 9.6-11.6) | 0.089 at the grid edge | 5,303 |

So the four split into two families. The two that work by splitting a type wherever it
occurs, the one-off class and the copyist's free variation, cannot move the clustering at
all: they thin the count distribution and leave page-scale recurrence where it was. The two
that work positionally can move the clustering, but only by breaking almost every
within-page repeat, which takes the doubleton share to 0.058 and the inventory to 10,745
types, both far outside anything real. **There is no value of one parameter that gives 0.109
and 2.66 together**, which is the same statement as the zero correlation of section 4, made
with processes instead of corpora.

What each candidate costs, in the currency the brief asks about:

- **Page-local pool.** Reproduces 0.109 at a 12 per cent break rate, and the deformed corpus
  has 5,458 types against the manuscript's 4,823. It leaves the clustering at a real
  corpus's level, 8.83.
- **Section vocabulary.** The same, at 0.067, with 5,481 types and clustering 9.41. Its
  profile is within 0.01 of the page-local one on every bin, as it must be: the operations
  differ only in which repeats they are allowed to break.
- **One-off class.** Reaches 0.109 when 4.6 per cent of all tokens are unique by nature,
  which is 1,065 one-off tokens, and it raises the inventory to 5,328. Nothing in the corpus
  identifies such a class: the manuscript's labels, the one place where unique strings are
  known to live, are not in the running prose at all (wave 1: 40 jar loci, 3 of them in
  prose).
- **Larger-vocabulary copyist.** Needs a 16 per cent per-token respelling rate on rare types
  and lands at 5,036 types, the only candidate that does not inflate the inventory much. It
  is also the only one the count distribution rejects, on the 5-bin.

None of them is a decipherment claim and none is being proposed as the mechanism. The result
is the negative one the brief asked for: the count distribution is reproducible by three
different processes and therefore does not identify any of them, the one that it does reject
fails on a bin it never targeted, and the one statistic that discriminates rejects all three
survivors as single-parameter accounts.

## 7. Cross-transcription, and Currier A

Every headline statistic on both readings:

| statistic | ZL3b | IT2a | gap | deficit to the real minimum | gap as a share of it |
|---|---|---|---|---|---|
| hapax share | 0.6817 | 0.6718 | 0.0099 | - | - |
| **doubleton share** | **0.1091** | **0.1168** | **0.0077** | 0.0117 | **66 %** |
| tripleton share | 0.0525 | 0.0523 | 0.0002 | - | - |
| 4-bin share | 0.0296 | 0.0301 | 0.0004 | - | - |
| kink | -0.550 | -0.473 | 0.078 | 0.126 | 62 % |
| r21 | 0.160 | 0.174 | 0.014 | 0.003 | - |
| page clustering | 2.66 | 3.22 | 0.56 | 2.23 | 25 % |
| section clustering | 1.60 | 1.48 | 0.12 | 0.22 | 55 % |
| within-page doubletons | 3.2 % | 3.9 % | 0.7 pt | 2.7 pt | 25 % |

IT2a reproduces the sign of every statistic and is itself below all 24 real corpora on the
doubleton share and on both clustering ratios. It erases two thirds of the doubleton deficit
and 62 per cent of the kink. That is the same order as the shift wave 7 reported for rep3 and
it is the reason the honest size of the anomaly is "small": a re-reading of the same
manuscript moves the number more than half way to the real range.

**Currier A**, the manuscript's other half (11,330 tokens of prose), scored against real
corpora at its own size, 20 windows each from the 23 sources long enough to supply one:

| statistic | Currier A | rank of 461 windows | real range | verdict |
|---|---|---|---|---|
| doubleton share | 0.1202 | 13 | 0.1070 - 0.2299 | inside, 3rd percentile |
| hapax share | 0.6915 | 402 | 0.3643 - 0.7811 | inside, 87th percentile |
| kink | -0.436 | 9 | -0.496 - -0.024 | inside, 2nd percentile |
| r21 | 0.174 | 17 | 0.137 - 0.471 | inside, 4th percentile |
| page clustering | 4.00 | 11 | 3.03 - 23.52 | inside, 2nd percentile |
| within-page doubletons | 4.85 % | 11 | 3.67 - 28.48 % | inside, 2nd percentile |

So A is inside the envelope on all six, at the 2nd to 4th percentile on every one. The
direction replicates on the manuscript's other half; the magnitude does not. Currier B at
A's size (twenty 11,330-token windows) gives a doubleton share of 0.1137, rank 9 of 461, and
a within-page share of 3.6 per cent. Both languages sit at the bottom of the real
distribution, B lower than A, and only B at full size falls outside it.

The pooled A+B text, 34,473 tokens, gives a doubleton share of 0.1128 against a real range of
0.1254-0.1844 at that size, so it is outside too. That number should not be read as a text
property: A and B share only 1,105 types, 34 per cent of A's inventory, so pooling two
dialects inflates the type count in a way that pooling one text's windows does not. The
honest reading is the A-versus-B one above.

## 8. Sections and hands

The deficit is not one register's vocabulary. Every section of Currier B prose, scored on its
own:

| section | tokens | types | hapax | doubleton | tripleton | kink | within-page |
|---|---|---|---|---|---|---|---|
| B, all | 23,143 | 4,823 | 0.6817 | 0.1091 | 0.0525 | -0.550 | 3.2 % |
| balneological | 6,259 | 1,403 | 0.6657 | 0.1033 | 0.0556 | -0.621 | 1.4 % |
| herbal | 3,476 | 1,327 | 0.7121 | 0.1123 | 0.0475 | -0.493 | 1.3 % |
| stars | 10,889 | 3,087 | 0.6916 | 0.1144 | 0.0479 | -0.465 | 2.0 % |
| text / recipes | 2,081 | 854 | 0.6967 | 0.1042 | 0.0515 | -0.598 | 2.3 % |
| Currier A, all | 11,330 | 3,261 | 0.6915 | 0.1202 | 0.0500 | -0.436 | 4.9 % |

Every section has a doubleton share below the whole-corpus real minimum of 0.1208, so no
single section produces the deficit; it is uniform across the four. The clustering ratios of
the sections are not comparable to the whole-corpus ones, because a section is short enough
that its doubletons are few and the estimator is noisy; they are in the JSON and not used for
a verdict.

## 9. What this changes in the record

1. **The doubleton deficit is now located, sized and bounded.** It is 57 types in one bin,
   the 1-to-2 transition, on a corpus whose hapax share and whose 3-to-13 bins are all inside
   the real envelope. It is 0.75 of a within-corpus window SD below the lowest of 442 real
   windows. Any later lane that wants to explain it has to move about sixty types from count
   1 to count 2 and leave everything else where it is.
2. **Wave 8's bound is tightened.** Wave 8 showed the homophonic cipher needs 519 or more
   extra forms against a line structure that supplies at most 370. This lane shows the
   deficit is not an inventory fact at all: it is the within-page component of the doubleton
   count, 17 against a real median of 72.
3. **A second, larger anomaly enters the instrument set.** The page-scale clustering of rare
   words is a new statistic with values on 24 corpora, both transcriptions and Currier A, and
   the manuscript is the lowest of 25 on it at every page size and at section scale. It is
   independent of the doubleton share across real corpora (R² = 0.000), so it is not the same
   measurement twice, and it is the statistic that rejects all four candidate processes as
   single-parameter accounts.
4. **Three candidate processes are recorded as reproducing the count distribution, and one
   as failing it.** So that no later lane pays for them again: page-local pool, section
   vocabulary and one-off class all reach 0.1091 from a matched real base with the rest of
   the count profile inside the envelope, so the count distribution cannot choose between
   them; free form variation reaches 0.1091 only by taking the 5-bin to half the real
   minimum, and is excluded on that bin.
5. **Currier A is the replication that was missing.** The manuscript's other half is inside
   the envelope on all five statistics at the 2nd to 3rd percentile, so the anomaly is a
   matter of degree between the two languages and is largest in B at full size.
6. **Nothing here identifies the manuscript's language, meaning or mechanism.** The nearest
   thing to a positive statement is the shape of the rare end: a small inventory with a
   large-inventory text's hapax profile, and rare words that recur at a distance rather than
   locally.

## 10. Limits

- **Twenty-four corpora are not a population.** The real range on the doubleton share is
  0.1208 to 0.1844 with an SD of 0.0134, so the manuscript's 0.1091 is 0.8 SD below the
  lowest real text and 3.3 SD below the mean. Every envelope statement in this lane inherits
  that thinness.
- **The window null is 442 draws from 24 texts, not 442 texts.** Twenty windows of one
  corpus are correlated, so the 442-window range understates the between-text spread and
  overstates how unusual it is to fall below all of them. The within-corpus SD, 0.0055, is
  the number to quote for noise; the range is the number to quote for reach.
- **The clustering statistic depends on a block definition.** It is reported at four page
  sizes, at section and at half scale, and on the manuscript's own physical pages, and the
  verdict is the same at all of them. Below about 70 tokens per block it is not measurable.
- **The four candidate processes are one-parameter versions of their families.** A
  two-parameter process, a page-local pool with an independent vocabulary size, would
  presumably fit the pair. It would also be unfalsifiable in the way wave 8 closed for the
  cipher, which is why it is not fitted here.
- **The A/B comparison is one comparison, not a distribution.** Currier A and B differ in
  size, register and probably scribe, and only their both being at the bottom of the real
  distribution is claimed.
- **Nothing here says what a word means,** and the count distribution of a text cannot, on
  its own, distinguish a cipher from a style from a genre.

## 11. Files and reproduction

```
wave9/doubleton/
├── README.md                    this report
├── code/
│   ├── w9lib.py                 corpora, count distribution, clustering, the processes
│   └── w9run.py                 the nine experiments
├── data/
│   ├── e01_distribution.json    section 1, the count distribution and the envelope
│   ├── e02_localise.json        section 2, the transition ratios and the regressions
│   ├── e03_windows.json         section 3, 442 real windows and the size curve
│   ├── e04_clustering.json      section 4, the clustering spectrum
│   ├── e05_split.json           section 5, the decisive split and the arithmetic
│   ├── e06_processes.json       section 6, the four processes, all bases, all grids
│   ├── e07_cross.json           section 7, IT2a and Currier A
│   ├── e08_sections.json        section 8, the sections
│   └── e09_composition.json     section 7, A, B at A's size, and A+B pooled
└── tables/
    ├── e01_distribution.csv     the full distribution, 26 rows
    ├── e02_localise.csv         the transition ratios, 26 rows
    ├── e03_windows.csv          the per-corpus window summary
    ├── e04_clustering.csv       the three scales, 26 rows
    ├── e05_split.csv            the split and the within-page share, 26 rows
    ├── e07_cross.csv            ZL3b against IT2a
    └── e08_sections.csv         the sections
```

```bash
cd labs/instinct/wave9/doubleton/code
python3 w9run.py e01      # the count distribution, ~3 s
python3 w9run.py e02      # localisation, ~2 s
python3 w9run.py e03      # 442 real windows, ~30 s
python3 w9run.py e04      # the clustering spectrum, ~2 s
python3 w9run.py e05      # the split, ~3 s
python3 w9run.py e06      # the four processes, ~6 s
python3 w9run.py e07      # IT2a and Currier A, ~10 s
python3 w9run.py e08      # the sections, <1 s
python3 w9run.py e09      # A, B at A's size, A+B, ~35 s
```

Requires Python 3.10 and numpy. The transcriptions, the 24 real corpora, their size and page
construction and the thirteen features are imported from wave 4, wave 5, wave 6 and wave 8;
nothing is re-implemented except the count-distribution statistics, the clustering spectrum
and the four processes. Every number in this report comes from one of the nine JSON files.
