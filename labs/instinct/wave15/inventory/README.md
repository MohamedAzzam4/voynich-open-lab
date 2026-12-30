# Wave 15 lane A: the type inventory gap

Every arm of the character machine generates about 19 per cent too many types:
5,746 against 4,823 in wave 12's accounting, with a hapax share of 0.735 against
0.682. Wave 13 found that reaching 4,683 types needs a self-citation rate of 0.25,
at which the hapax share falls to 0.591 and the doubleton share rises to 0.164, so
the two are coupled and the coupling is wrong. This lane asks where the excess
sits, whether real texts of the same size also come out over, and whether any of
the three candidates for a genuinely small inventory lands it.

Bottom line in ten sentences.

1. **The excess is not spread across the character model.** It is one place in
   frequency space and two places in form and text space: every extra type is a
   word used once, all of it is in words of seven glyphs or more, and once the
   corpus's own word-length distribution is imposed the whole remainder sits in
   one section.
2. **In frequency it is the singleton tail and nothing else.** The generated
   corpus has 4,279 hapaxes against the corpus's 3,288, and every count above 1
   together runs 5 types short of the corpus (600 doubletons against 526, 234
   tripletons against 253, 246 head types against 263). The whole 986-type excess
   is words used once.
3. **In form it is the length tail.** Words of six glyphs or fewer come out at
   0.98 of the corpus's type count (3,388 against 3,458), words of seven at 1.21,
   words of eight or more at 2.57 (1,538 against 598). The 986 excess types are all
   in the tail: words of seven or more are over by 1,056 and words of six or fewer
   under by 70.
4. **The excess is made of forms the corpus never uses.** 3,756 of the 5,809
   generated types (64.7 per cent) are novel, 3,464 of those are singletons, and
   the model reaches only 2,053 of the corpus's 4,823 types (42.6 per cent). It is
   inventing words rather than repeating the ones it knows.
5. **The instrument over-produces on every text it is fitted to.** On the 24 real
   corpora at the manuscript's own 23,143 tokens the generated-to-real type ratio
   runs 1.58 to 5.82 with a median of 2.48, against the manuscript's 1.22, which is
   the smallest in the set.
6. **The ratio is the corpus's hapax share, not its alphabet.** Across the 23
   matched corpora and the manuscript, r = -0.92 against the real hapax share,
   r = -0.78 against the real type count, and r = -0.03 against the number of
   characters. The model's own hapax
   share is nearly fixed at 0.74 to 0.90 whatever the language.
7. **The manuscript's inventory is not low.** 4,823 types at 23,143 tokens is the
   61st percentile of those 23 corpora (median 4,400), and on the fixed-lexicon
   endpoint it behaves like a real text: an i.i.d. resample of its own frequencies
   gives 0.739 of its type count, against 0.707 to 0.835 for the real corpora.
8. **So the decisive question answers on the instrument's side.** The 19 per cent
   is a bias of a fourth-order character model with no length constraint, and the
   branch's type-inventory item is not a missing mechanism in the generative
   account. What is left is a section, not a vocabulary.
9. **Two mechanisms close most of it and neither is a vocabulary model.** Imposing
   the corpus's own word-length distribution takes types 5,809 to 5,360, the hapax
   share 0.737 to 0.703 and the doubleton share 0.103 to 0.109, which is the
   corpus's 0.109 to the digit; a section-scale self-citation at 0.10 takes types
   to 5,398, the hapax share to 0.679 against 0.682, and the 13-feature rejection
   from 9 to 5.
10. **What remains is one section, and it replicates.** With the length
    distribution imposed, sections S, H, T and C come out at 1.01, 1.05, 1.06 and
    1.01 of their real type counts on ZL3b, and 1.03, 1.04, 1.12 and 0.99 on IT2a;
    section B stays at 1.50 and 1.55. That is a fact about the text: the section's
    types per token is 0.224 against the model's 0.341, and its hapax share 0.666
    against 0.724.

The three candidates for a genuinely small inventory all fail, and each fails in
the same direction: they buy the type count by crushing the hapax share or by
overshooting the doubleton share. Section 4 gives the numbers.

Nothing here is a decipherment. No number here says what a word means.

---

## 1. The instrument

Imported, not re-implemented: wave 10's parse and Currier B corpus (2,467 lines,
23,143 tokens, 4,823 types, 82 pages, 5 sections), its class cut and width
statistics, wave 11's `-m` law, wave 12's character model, width hazard and joint
generator, and wave 5's 13 corpus-level features and split-half band. The corpus
reproduces to the digit: 4,823 types, hapax 0.6817, doubleton 0.1091, class 803,
coverage 0.518.

The model under test is **S2**, wave 12's three position-conditioned character
models plus a two-parameter logistic width hazard on the position in words, with
the held-out Jelinek-Mercer weights (0, 0.2, 0.2, 0.4, 0.2) and nothing else
fitted. Every arm of the character machine is over on types; S2 is the arm wave 12
and 13 measured, so it is the one localised here. Three replications, seeds
15/116/217; the type count's replication sd is 70, which is the scale every
difference below should be read against.

Four reference points at the same 23,143 tokens:

| arm | types | hapax | doubleton | tripleton | r21 | top-100 |
|---|---|---|---|---|---|---|
| **corpus** | **4,823** | **0.6817** | **0.1091** | **0.0525** | **0.160** | **0.4887** |
| S2, three position vocabularies | 5,809 | 0.7367 | 0.1033 | 0.0403 | 0.140 | 0.4868 |
| one position-free vocabulary | 5,828 | 0.7410 | 0.0992 | 0.0396 | 0.134 | 0.4839 |
| i.i.d. from the corpus's own unigram | 3,536 | 0.3953 | 0.2386 | 0.1162 | 0.604 | 0.4891 |

The third row is the ablation that matters for the localisation: collapsing the
three position vocabularies into one changes the type count by 19 (5,828 against
5,809), so the excess is the character model and not the position split. The
fourth row is the model-free endpoint, a fresh i.i.d. sample from the corpus's own
frequencies, and it shows how far the corpus's own profile sits from a
fixed-lexicon draw: 3,536 types with a hapax share of 0.395. Its bias is stated in
section 8; across corpora it is used only as a ratio, and there the manuscript
agrees with the real texts.

---

## 2. Where the excess sits

### 2.1 Frequency: all of it at count 1

| count | 1 | 2 | 3 | 4 | 13+ | all |
|---|---|---|---|---|---|---|
| corpus | 3,288 | 526 | 253 | 143 | 263 | 4,823 |
| S2 | 4,279 | 600 | 234 | 130 | 246 | 5,809 |
| one vocabulary | 4,319 | 578 | 231 | 136 | 244 | 5,828 |
| i.i.d. resample | 1,398 | 844 | 411 | 200 | 275 | 3,536 |

Read the S2 row against the corpus: +991 at count 1, +74 at count 2, and then
below the corpus from count 3 up. Everything above count 1 together is 5 types
short of the corpus. The excess is not a shifted distribution, it is a surplus of
words used exactly once, and the corpus's own count-2 and count-3 cells are
already reproduced to within a few tens.

That is why a single self-citation rate cannot fix it: a mechanism that turns
singletons into repeats turns them into doubletons, and the doubleton cell is
already full.

### 2.2 Form: the length tail

Types by glyph length (merged digraphs), corpus against S2:

| glyphs | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12+ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| corpus | 15 | 86 | 312 | 753 | 1,156 | 1,136 | 767 | 376 | 161 | 38 | 16 | 7 |
| S2 | 16 | 95 | 312 | 732 | 1,099 | 1,130 | 927 | 673 | 389 | 245 | 112 | 138 |
| ratio | 1.07 | 1.10 | 1.00 | 0.97 | 0.95 | 0.99 | 1.21 | 1.79 | 2.42 | 6.45 | 7.00 | 19.7 |

Words of six glyphs or fewer: 3,388 generated against 3,458 real, 0.98. Words of
seven: 1.21. Words of eight or more: 1,538 against 598, 2.57. The mean word length
is right (4.65 against 4.61 glyphs) and the length sd is not (2.04 against 1.64
glyphs), so the model has the mean of the length marginal and too much of its
variance. Section 4's length control restores the sd to 1.62 and 1.65.

The novel forms sit where the length tail is. Of the 3,756 generated types the
corpus never uses, 2,833 are six glyphs or more and 499 are ten or more.

By onset and by final glyph the excess is concentrated too. The `qo-` surplus is
the length tail seen from another side: `qo-` types average 6.55 glyphs against
5.64 for all types, and 23.5 per cent of them are eight or more against 12.4. The
`-y` surplus is not the length tail: `-y` types average 5.83 glyphs and their
share at eight or more is 12.4, the same as the corpus overall, so the `-y` excess
is a separate form fact that the length control will not touch.

| bin | corpus | S2 | ratio |
|---|---|---|---|
| onset `qo-` | 527 | 934 | 1.77 |
| onset `o-` | 962 | 1,193 | 1.24 |
| onset `sh-` | 362 | 475 | 1.31 |
| onset gallows | 723 | 720 | 1.00 |
| final `-y` | 1,942 | 2,437 | 1.26 |
| final `-n` | 615 | 886 | 1.44 |
| final `-l` | 547 | 655 | 1.20 |
| final `-r` | 720 | 807 | 1.12 |
| final `-s` | 242 | 224 | 0.93 |

The gallows onsets, which are the line-initial ones, come out exactly. Nothing
about the line layer is involved.

Rare glyph combinations are over-represented but are not where the count is. Types
whose rarest bigram occurs once in the corpus: 67 real, 205 generated, 3.06 times.
Types whose rarest bigram occurs 20 times or more: 4,019 real, 4,659 generated,
1.16 times. The rare bin is over by a factor of three and carries 138 of the 986;
the common bin is over by 16 per cent and carries 640. So the model over-produces
rare combinations out of proportion and over-produces common ones in bulk, which
is what a model with a length tail and no lexicon does.

### 2.3 The text: one section

Types per section, with the generated lines assigned to the section of the page
they were generated on. Sections overlap, so the rows do not sum to the corpus.

| section | tokens | corpus types | S2 types | ratio | S2 with the length distribution imposed | ratio |
|---|---|---|---|---|---|---|
| B | 6,259 | 1,403 | 2,193 | 1.56 | 2,104 | 1.50 |
| S | 10,889 | 3,087 | 3,351 | 1.09 | 3,106 | 1.01 |
| H | 3,476 | 1,327 | 1,475 | 1.11 | 1,399 | 1.05 |
| T | 2,081 | 854 | 947 | 1.11 | 909 | 1.06 |
| C | 438 | 281 | 297 | 1.06 | 285 | 1.01 |

The length control removes the excess in four of the five sections and leaves B
where it was. That separates two causes cleanly: the broad 6 to 11 per cent in
S, H, T and C is the character model's length tail, and the 50 per cent in B is
something about that section's vocabulary.

What it is about B is repetition. The section holds 6,259 tokens and 1,403 types,
a types-per-token of 0.224, the lowest of the five by a wide margin (S 0.283, H
0.382, T 0.410, C 0.642), and its hapax share is 0.666 against 0.692 to 0.712 in
the three large sections. The model produces 0.341 and 0.724 there, and 0.291 and
0.706 in S. So B is where the manuscript reuses words most, and it is the one place
where the character machine cannot follow.

This is a new measurement and it is the one the branch should carry forward: the
residual is not a corpus-wide vocabulary deficit, it is a section-specific
repetition rate. It also explains why a corpus-wide self-citation rate was the
wrong instrument in wave 13: a rate that lands the whole-corpus type count has to
be far too strong for four sections and is still too weak for the fifth.

### 2.4 The localisation is not noise

The replication sd on the type count is 70 and on the hapax count 63, so the
+986 and the +991 are 14 and 16 standard deviations. The length-bin differences
are larger than their own sd in every bin from seven glyphs up (bin 8: +274 with
sd 17; bin 9: +225 with sd 3), and smaller than it in bins 3 to 6. The section-B
difference survives the length control at +701 to +730 (2,104, 2,125 and 2,133 on
three runs of the length control), against a corpus figure of 1,403.

The held-out control is in section 5: the character model trained on the even
pages and generating the odd pages' budgets gives 3,547 types against the odd
pages' 3,096, a ratio of 1.146, which is smaller than the in-sample 1.204. The
excess is not the model being fitted to the text it is scored on.

---

## 3. The same instrument on the real corpora

The decisive question: is the manuscript's type count what a real text of this
size produces, or is it low? Twenty-five real corpora are available on the branch,
twenty-four of which reach the manuscript's token count. Every corpus below is cut
to 23,143 tokens (the manuscript's Currier B count), given 82 pages, and put
through the identical path:
fit S2 on the corpus, generate at the corpus's own token and page budgets, count
types. `iid` is the fixed-lexicon endpoint, a fresh i.i.d. sample from the corpus's
own frequencies, as a ratio to the corpus's own types.

| corpus | language | register | types | generated | ratio | hapax | gen hapax | iid |
|---|---|---|---|---|---|---|---|---|
| **voynich** | **—** | **Currier B prose** | **4,823** | **5,902** | **1.22** | **0.682** | **0.738** | **0.739** |
| latin_nat | Latin | natural history | 9,657 | 15,270 | 1.58 | 0.741 | 0.898 | 0.707 |
| latin_agri | Latin | agricultural | 8,330 | 14,398 | 1.73 | 0.676 | 0.889 | 0.727 |
| hebrew | Hebrew | scripture | 5,934 | 9,698 | 1.63 | 0.619 | 0.790 | 0.747 |
| arabic | Arabic | scripture | 6,778 | 11,508 | 1.70 | 0.650 | 0.838 | 0.734 |
| latin_arch | Latin | technical | 6,960 | 13,847 | 1.99 | 0.652 | 0.899 | 0.738 |
| english_index | English | dictionary | 5,297 | 11,283 | 2.13 | 0.614 | 0.877 | 0.752 |
| latin_caesar | Latin | commentary | 6,713 | 14,363 | 2.14 | 0.614 | 0.886 | 0.750 |
| spanish | Spanish | novel | 4,568 | 9,770 | 2.14 | 0.638 | 0.858 | 0.744 |
| german_pharm | German | pharmacognosy | 6,277 | 13,574 | 2.16 | 0.624 | 0.891 | 0.749 |
| italian | Italian | novel | 4,576 | 10,196 | 2.23 | 0.601 | 0.857 | 0.766 |
| latin_conf | Latin | patristic | 5,443 | 12,209 | 2.24 | 0.648 | 0.871 | 0.741 |
| german_effi | German | novel | 4,400 | 10,877 | 2.47 | 0.628 | 0.857 | 0.748 |
| latin_recipes* | Latin | recipes | 1,493 | 3,715 | 2.49 | 0.591 | 0.874 | 0.751 |
| german_prozess | German | novel | 4,053 | 10,960 | 2.70 | 0.593 | 0.857 | 0.757 |
| english_law | English | legal | 3,631 | 10,134 | 2.79 | 0.530 | 0.857 | 0.773 |
| latin_law | Latin | legal | 4,318 | 12,481 | 2.89 | 0.510 | 0.871 | 0.794 |
| italian_recipes | Italian | recipes | 3,602 | 10,531 | 2.92 | 0.534 | 0.855 | 0.771 |
| english_recipes2 | English | household | 3,453 | 10,264 | 2.97 | 0.533 | 0.846 | 0.770 |
| english_pp | English | novel | 3,059 | 9,950 | 3.25 | 0.478 | 0.847 | 0.792 |
| english_herbal | English | herbal | 2,779 | 9,477 | 3.41 | 0.447 | 0.829 | 0.812 |
| english_med | English | medical | 2,785 | 10,406 | 3.74 | 0.441 | 0.851 | 0.806 |
| english_tech | English | technical | 2,413 | 9,243 | 3.83 | 0.433 | 0.840 | 0.810 |
| german_recipes | German | recipes | 3,056 | 11,909 | 3.90 | 0.518 | 0.865 | 0.779 |
| english_recipes | English | recipes | 1,804 | 10,501 | 5.82 | 0.355 | 0.833 | 0.835 |

*`latin_recipes` is the one corpus in the branch's set that is shorter than the
manuscript: Apicius gives 5,864 tokens and cannot be cut to 23,143. It is kept for
completeness and excluded from every median and correlation below.

Three readings.

**Every real corpus comes out over, and the manuscript is the least over of the
25.** The ratio runs 1.58 to 5.82, median 2.48, against the manuscript's 1.22. The
excess is therefore the model's, not the manuscript's. If anything the manuscript's
inventory is the one the character machine fits best: its generated corpus is 22
per cent over where the median text is 148 per cent over.

**The ratio is the corpus's own hapax share, not its alphabet.** Across the 23
matched corpora plus the manuscript, r = -0.92 between the ratio and the real hapax
share, r = -0.78 against the real type count, r = -0.21 against the mean word
length, and r = -0.03 against the number of characters. The model's own hapax share
sits between 0.738 and 0.899 on every text in the set, essentially independent of
the language; a text whose real hapax share is 0.36 is therefore 5.8 times over and
one at 0.68 is 1.2 times over, whatever its alphabet.

**The manuscript's inventory is normal for its size, and the fixed-lexicon endpoint
agrees.** 4,823 types at 23,143 tokens is the 61st percentile of the 23 matched
corpora, whose median is 4,400 and whose range is 1,804 to 9,657. On the i.i.d.
endpoint the manuscript's 0.739 sits in the middle of the real range of 0.707 to
0.835. The corpus that is genuinely low on types is English Austen at 3,059, and
its ratio is 3.25, near the top of the set.

The length split says the same thing more sharply. Generated against real type
counts for words of six glyphs or fewer and of seven or more:

| corpus | ratio, six or fewer | ratio, seven or more |
|---|---|---|
| **voynich** | **0.98** | **1.84** |
| latin_nat | 2.22 | 1.27 |
| latin_caesar | 3.49 | 1.70 |
| english_pp | 4.41 | 2.43 |
| german_prozess | 3.99 | 2.01 |
| hebrew | 1.43 | 4.39 |

On 22 of the 24 real corpora both halves are over by more than 1.3. The manuscript
is the only corpus in the set whose short-word inventory comes out exact (0.98) and
whose whole excess is in the long tail (1.84). That is the shape of the model's
bias meeting a text whose short-word inventory is already fully used.

---

## 4. The three candidates for a genuinely small inventory

Each is a generator on top of S2, scored on the corpus's own measurements. The
13-feature column is wave 5's split-half band at three band widths, the same
verdict wave 12 used. `len7` is the number of types of seven glyphs or more
(corpus 1,365, of which 7 are at twelve or more).

| model | types | vs corpus | hapax | doubleton | top-100 | len7 | len sd | 13-feature |
|---|---|---|---|---|---|---|---|---|
| **corpus** | **4,823** | **1.00** | **0.682** | **0.109** | **0.489** | **1,365** | **1.637** | **—** |
| S2 base* | 5,902 | 1.22 | 0.738 | 0.100 | 0.482 | 2,514 | 2.041 | 9 of 13 |
| A restricted vocabulary, K=2000, mix=0.5 | 4,795 | 0.99 | 0.539 | 0.060 | 0.286 | 1,697 | 1.853 | 11 of 13 |
| A, K=2500, mix=0.6 | 4,740 | 0.98 | 0.451 | 0.056 | 0.240 | 1,637 | 1.838 | 11 of 13 |
| B narrow morphology, q=0.10 | 4,674 | 0.97 | 0.556 | 0.181 | 0.454 | 1,368 | 1.730 | 8 of 13 |
| B, q=0.20 | 5,243 | 1.09 | 0.594 | 0.168 | 0.429 | 1,536 | 1.768 | 10 of 13 |
| C section citation, r=0.10 | 5,398 | 1.12 | 0.679 | 0.139 | 0.486 | 2,248 | 2.035 | 5 of 13 |
| C, r=0.20 | 5,049 | 1.05 | 0.624 | 0.155 | 0.489 | 2,047 | 2.055 | 6 of 13 |
| C, r=0.30 | 4,628 | 0.96 | 0.600 | 0.149 | 0.483 | 1,875 | 2.065 | 6 of 13 |
| D length control | 5,329 | 1.10 | 0.703 | **0.109** | 0.486 | 1,600 | **1.620** | 7 of 13 |
| D, second replication | 5,391 | 1.12 | 0.703 | 0.115 | 0.482 | 1,693 | 1.646 | 8 of 13 |

*S2's base row here is one replication at seed 15; sections 1 and 2 quote the
three-replication mean, 5,809 with sd 70. The difference between the two is the
replication noise, not a different model.

**A, the restricted working vocabulary.** A core of the K most frequent corpus
types supplies a share `mix` of the non-closing tokens, and the rest come from the
character model; the closing word is always generated, so the line layer is
untouched (`lf_m` 0.169 to 0.185 against the corpus's 0.181). It buys the type
count and loses everything else. At K=2000, mix=0.5 the type count is 4,795 and the
hapax share is 0.539 against 0.682, the doubleton 0.060 against 0.109 and top-100
0.286 against 0.489. A working vocabulary is a more concentrated text than the
manuscript, not a smaller one: it removes mid-frequency types as well as singletons
and pushes the tokens into the head.

**B, narrower productive morphology.** A word is a stem plus a final glyph; with
probability `q` the stem is fresh from the character model, otherwise the stem and
the ending are drawn from the corpus's own stem inventory and that stem's own
endings, so only attested stem-ending combinations are produced. This is the most
interesting of the three, because it is the only one that keeps the head right
(top-100 0.454 to 0.470) and the length distribution right (sd 1.69 to 1.77). It
overshoots doubletons, and the reason is structural: restricting the productive
space to attested combinations turns the corpus's own singletons into repeats, so
the count-2 cell fills up (0.181 against 0.109). At q=0.10 it lands 4,674 types
with the hapax share at 0.556.

**C, rare types concentrated in a few sections.** A section-scale self-citation on
top of S2: with probability `r` a non-closing word is replaced by one already used
in the same section. It is the only candidate that lands the hapax share, and it
does it at 0.10 (0.679 against 0.682) while keeping top-100 at 0.486 and dropping
the 13-feature rejection from 9 to 5. It does not touch the type count (5,398) or
the doubletons (0.139), because the repeats it adds are mostly second uses. This is
wave 13's mechanism seen from the other side and it confirms wave 13's finding: the
rate that lands the hapax share is not the rate that lands the type count, and no
single rate lands both.

**D, the length control, which is not a candidate.** The character model with the
corpus's own token-weighted word-length distribution imposed by rejection. It is
here because the localisation predicted it: if the excess is the length tail, then
fixing the length distribution should take the type count most of the way, and it
does. Types 5,809 to 5,329 and 5,391 (1.10 and 1.12 of the corpus), hapax 0.737 to
0.703, doubleton 0.103 to 0.109 and 0.115, length sd 2.041 to 1.620 and 1.646
against the corpus's 1.637, and the mean length unchanged at 4.65. It removes about
half the excess and it does so without any vocabulary mechanism at all.

None of the three candidates passes the 13-feature test, and neither does S2, nor
the corpus's own best reconstruction. That test's band is a same-text band (wave 5's
split halves at three widths), so it rejects any model whose inventory differs from
the corpus's by more than the corpus differs from itself. It is the right test for
"is this the same text" and the wrong test for "is this a mechanism the text
could have used". The method lesson is in section 7.

---

## 5. The controls

**Held out.** Fit the character model on the even pages (41 of 82) and generate the
odd pages' token budgets: 3,547 types against the odd pages' own 3,096, a ratio of
1.146. In sample the same corpus gives 1.204. The excess is not the character model
being fitted to the text it is scored on; if anything, less training data means
less over-production.

**The instrument's own hapax share is nearly constant.** Generated hapax share by
corpus: 0.738 (manuscript) to 0.899 (latin_arch), with 22 of the 25 between 0.83 and
0.90. The model has a fixed amount of tail whatever the language, which is what a
fourth-order Markov model with no lexicon should have. The manuscript's 0.682 is the
second highest real hapax share in the set after Pliny's 0.741, which is the whole
reason its ratio is the smallest.

**What the correlations rule out.** The alphabet, r = -0.03, so the over-production
is not a large-alphabet estimation problem. The mean word length, r = -0.21. The
type count, r = -0.78, which is the same statement as the hapax correlation seen
through the type-token relation.

---

## 6. IT2a

The second transcription at its own 22,822 tokens and 4,820 types, same protocol:

| | ZL3b real | ZL3b S2 | IT2a real | IT2a S2 |
|---|---|---|---|---|
| types | 4,823 | 5,809 | 4,820 | 5,855 |
| ratio | 1.00 | 1.204 | 1.00 | 1.215 |
| hapax share | 0.6817 | 0.7367 | 0.6718 | 0.7329 |
| doubleton share | 0.1091 | 0.1033 | 0.1168 | 0.1047 |
| count-1 types | 3,288 | 4,279 | 3,238 | 4,291 |
| novel types | — | 3,756 | — | 3,783 |
| corpus types reached | — | 2,053 | — | 2,072 |
| section B types | 1,403 | 2,193 | 1,400 | 2,249 |
| section B, length-controlled | — | 2,104 | — | 2,169 |
| section S, length-controlled | 3,087 | 3,106 | 3,095 | 3,180 |

Every qualitative statement replicates: the excess is the singleton tail, it is the
long-word tail, it is made of novel forms, and after the length control it is
section B. IT2a's real doubleton share is higher (0.1168 against 0.1091) and its
hapax share lower (0.6718 against 0.6817), so the second transcription is slightly
more repetitive, and its excess is slightly larger. Neither difference changes an
answer.

---

## 7. What this changes in the record

1. **The type inventory comes off the open list as a missing mechanism.** The
   19 per cent is a bias of the fourth-order character model, reproduced on all 24
   real corpora at the same size and larger there than here. The branch should stop
   reading "types 5,746 against 4,823" as a failure of the generative account.
2. **Wave 13's reading of the type count is withdrawn in part.** That lane
   concluded the type count and the hapax share are "the vocabulary model's own
   inflation" and belong to a word-to-word term. Half of it is the character model's
   word-length tail, which is an instrument artefact and not a property of the text;
   the other half is section B.
3. **A new measured fact: the residual is section-specific.** Section B's types per
   token is 0.224 against the model's 0.341, and its hapax share 0.666 against
   0.724, while the other four sections come out within 6 per cent once the length
   distribution is imposed. Any account of the vocabulary now has to be an account
   of that section, and a corpus-wide rate is the wrong instrument for it.
4. **The 13-feature verdict cannot rank mechanisms.** Every candidate here is
   rejected, including the one that lands the corpus's doubleton share to the digit
   (D: 0.109) and the one that lands its hapax share (C at 0.10: 0.679). "Rejected"
   means "distinguishable from the corpus at this resolution", and at 23,143 tokens
   every character machine is distinguishable.
5. **A method rule for the branch: localise before fitting.** The excess looked
   like one number and was two causes in two places. Splitting it by frequency,
   by glyph length and by section took four measurements, and each one changed what
   the next experiment had to be.

---

## 8. Limits

- **Currier B prose only**, 2,467 lines and 23,143 tokens, as the whole branch is.
  IT2a replicates but it is the same text.
- **The length control is rejection sampling**, so it is exact on the token-weighted
  length distribution and nothing else. It is a control, not a model of how a writer
  chooses a word length, and its 0.703 hapax share is not a fitted result.
- **The candidates' parameters were swept, not fitted.** The grids are in the code
  (K 1000 to 2500, mix 0.5 to 0.7, q 0.02 to 0.20, r 0.05 to 0.30) and the report
  quotes the points nearest the corpus's type count, so the reported hapax and
  doubleton at those points are not selected on those statistics.
- **Section B's excess is measured on 1,403 types and 6,259 tokens.** The
  replication sd is 30 on a difference of 701, so the fact is solid; the mechanism
  behind it is not identified here.
- **The 24 real corpora are the branch's own set**, nine narrative and fifteen
  non-narrative, all public domain, cut from the middle of each source. They are not
  a random sample of the world's texts and the medians above are medians of that set.
- **The i.i.d. endpoint is biased low by construction.** Resampling from an
  empirical distribution loses rare types, so 3,536 is not the type count a fixed
  lexicon of 4,823 words would give; it is what that lexicon gives under i.i.d.
  sampling. It is used only as a ratio across corpora measured the same way.
- Nothing here is a decipherment. No number here says what a word means, and
  nothing here identifies the manuscript's language.

---

## 9. Files and reproduction

```
wave15/inventory/
├── README.md                 this report
├── code/
│   ├── w15lib.py             the instrument, the localisations, the candidates
│   └── w15run.py             the experiments
├── data/
│   ├── e01_localise.json     the localisation on ZL3b
│   ├── e02_real.json         the 24 real corpora, the manuscript, every arm
│   ├── e03_candidates.json   the three candidates and the length control
│   ├── e04_it2a.json         the replication on IT2a
│   ├── e05_controls.json     held-out character model, correlations
│   └── e06_sections.json     the section localisation, both transcriptions
└── tables/
    ├── e01_excess_by_bin.csv
    ├── e02_real.csv
    └── e03_candidates.csv
```

```bash
cd labs/instinct/wave15/inventory/code
python3 w15run.py e01     # ~15 s, the localisation
python3 w15run.py e02     # ~80 s, resumable, appends to its JSON
python3 w15run.py e03     # ~80 s, the candidates
python3 w15run.py e04     # ~16 s, IT2a
python3 w15run.py e05     # ~5 s, the controls
python3 w15run.py e06     # ~45 s, the sections, both transcriptions
```

Python 3.10, numpy and scipy. The parse, the corpus, the class cut and the width
statistics are imported from `wave10/linebreak/code/w10lib.py`, the `-m` law from
`wave11/lookahead/code/w11lib.py`, the character model, the width hazard, the joint
generator and the measurement battery from `wave12/joint/code/w12lib.py`, and the
13 features and the split-half band from `wave5/discriminator/corpus_disc.py`.
Nothing is re-implemented except the localisations, the length control and the
three candidates.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi)
and to the Beinecke Rare Book and Manuscript Library, Yale University, which holds
MS 408. Page images are not redistributed here.
