# Wave 10 lane B: page clustering, section structure and the page boundary

One lane, one question: wave 9 left two results pulling against each other and against the
object. Rare words in the manuscript cluster far less than in any real text, at page and at
section scale, on both transcriptions. Yet its sections do differ from one another in word
distribution. And this is an illustrated manuscript: herbal pages with plants,
pharmaceutical pages with jars, astronomical pages with figures. A text that describes or
accompanies its own drawings should have strongly page-local vocabulary.

Bottom line in eight sentences.

1. **Put on one parse, one page construction and one null, the tension mostly goes away.**
   Page-scale association over the whole vocabulary is **0.223 bits** above its shuffle
   null at 82 blocks, 19th of 25 with the manuscript included (18 of the 24 real corpora lie
   below it) and inside the real range 0.091 to 0.436. The 5-way section association is
   **0.128 bits**, 11th of 25 against a real median of 0.144. Neither is an outlier.
2. **The rare end is the whole of the anomaly.** Wave 9's clustering ratio is 2.66 on its
   arithmetic blocks and **2.56 on the manuscript's own physical pages**, against a real
   minimum of 4.89: rank 1 of 25, unchanged by the partition. The manuscript has ordinary
   page structure in total and almost none of it in its rare vocabulary.
3. **Where the structure sits.** On the physical pages the total is 0.242 bits, of which
   **0.158 (65 per cent) is already section-level** and 0.085 (35 per cent) is
   page-within-section. By frequency band **85 per cent of it comes from the 184 types used
   21 or more times** (0.207 of 0.242 bits) against 58 per cent in the median real corpus,
   and the doubleton band contributes 0.0005 bits, below all 24 real corpora.
4. **The page is a marked unit of composition at both ends.** 41 of 82 pages end on a short
   line against 9.1 per cent of mid-page lines (z 12.8), and 74 of 82 start with a
   gallows-initial word against 21.8 per cent of other line starts (z 15.0). Same direction
   on IT2a (42 and 77 of 82) and on Currier A (86 of 114 and 97 of 114).
5. **The page break is at least as strong a boundary as the line break.** Boundary glyph MI
   across it sits at its shuffle floor, 0.336 against 0.312 (z 0.4), as it does across a
   line break (0.070 against 0.046, z 5.6) and not within a line (0.248, z 329); and
   adjacent 25-token windows lose 0.040 of cosine similarity across a page break against
   0.011 at random points.
6. **The page is not a topical unit.** Repeated two-word phrases cluster by page at 2.82
   times chance, ordinary against 1.63 to 29.35 in real text (rank 15 of 25), and adjacent
   pages are 1.50 times as similar as distant ones, the highest of 25 corpora. The drift is
   slow and carried by the frequent core.
7. **The vocabulary is not a small closed set applied uniformly.** 2,509 types cover 90 per
   cent of tokens, 52 per cent of the inventory against a real median of 48.5 per cent, and
   a page carries a type-token ratio of 0.685 against 0.622.
8. **Read against the drawings, the text does not name what is drawn, in either layer.** A
   page-specific name used three or more times per page would have added 0.013 bits or more
   and would have been visible; one used once or twice per page would not. The label layer,
   which sits beside the drawings, is not page-local either: 1.297 pages per label type
   against 1.352 for frequency-matched prose.

Nothing here is a decipherment. Beinecke MS 408 is officially undeciphered, no translation is
offered or implied, and nothing below says what a word means.

---

## 1. Both statistics on one parse, one null

The two results came from two instruments. Wave 9's clustering ratio counts doubletons whose
two occurrences fall in the same block against the chance level set by the corpus's own block
sizes. The section result came from comparing word distributions across sections. Neither had
been put on the same page construction as the other, and neither had a null that made the two
comparable.

The instrument here is one statistic that contains both. Mutual information between word
identity and block identity, in bits, with its finite-sample bias subtracted by shuffling the
token order (which keeps the frequencies and the block sizes and destroys the association).
Shuffling gives the plug-in estimator's own bias at this size, 2.27 bits on the manuscript's
pages, so the excess is the part that is association and not arithmetic.

Twenty-four real corpora, cut to 23,143 tokens and 82 equal blocks as in wave 6 and wave 7;
the manuscript on its own physical pages and on wave 9's arithmetic blocks.

| corpus | excess MI(word; page) | excess MI(word; 5 blocks) |
|---|---|---|
| latin_agri | 0.091 | 0.130 |
| latin_caesar | 0.094 | 0.089 |
| latin_recipes | 0.100 | 0.220 |
| english_med | 0.128 | 0.089 |
| italian | 0.135 | 0.105 |
| english_index | 0.153 | 0.078 |
| german_recipes | 0.197 | 0.154 |
| english_herbal | 0.203 | 0.195 |
| **manuscript (ZL3b, arithmetic 82)** | **0.223** | **0.128** |
| **manuscript (IT2a, arithmetic 82)** | **0.223** | **0.129** |
| english_tech | 0.269 | 0.181 |
| german_pharm | 0.299 | 0.216 |
| latin_conf | 0.305 | 0.217 |
| english_recipes | 0.407 | 0.248 |
| hebrew | 0.415 | 0.282 |
| latin_law | 0.436 | 0.245 |
| **real range, 24 corpora** | **0.091 - 0.436** | **0.064 - 0.282** |
| **real median** | **0.179** | **0.144** |
| **rank of the manuscript, of 25** | **19** | **11** |

The manuscript's page association is in the upper half of the real range, not at the bottom of
it. Its section association is just below the median. On the manuscript's own physical pages the
figure is 0.242 bits, and on IT2a 0.248, so the real page boundaries do not change the verdict.

The rare-word statistic, recomputed on the same parse:

| | ZL3b | IT2a | 24 real corpora | rank of ZL |
|---|---|---|---|---|
| clustering ratio, wave 9's 82 arithmetic blocks | 2.66 | 3.22 | 4.89 - 24.01 (median 11.30) | **1 / 25** |
| clustering ratio, the manuscript's own 82 pages | **2.56** | - | - | - |

So wave 9's number reproduces, and it is slightly smaller on the real page boundaries because
those pages are unequal in size and the chance level rises. The anomaly is robust to the
partition and it is confined to the rare types. That is the reconciliation: the manuscript
does have page-local structure, at an ordinary level, and its rare vocabulary carries almost
none of it.

## 2. How much is section, how much is page

On the physical pages the association decomposes exactly, because every page sits inside one
section: MI(word; page) = MI(word; section) + MI(word; page | section).

| | ZL3b | IT2a | Currier A |
|---|---|---|---|
| pages | 82 | 82 | 114 |
| sections | 5 (H 32, S 23, B 19, T 5, C 3) | 5 | 4 (H 95, P 16, S 2, T 1) |
| total page-level association | **0.242 bits** | 0.248 | 0.153 |
| of which section-level | **0.158 (65 %)** | 0.160 (64 %) | 0.165 |
| of which page-within-section | **0.085 (35 %)** | 0.088 (36 %) | **-0.012** |

Two things follow. The section-level part is the larger half but not the whole, so the page
carries about a third of the association on its own, over and above what the section already
explains. And in Currier A there is no page-within-section structure at all: the association
is entirely between sections. Whatever the page adds in B, A does not have.

One caveat on the arithmetic: each of the three quantities is an excess over its own shuffle
null, and the correction is larger for 114 pages than for 4 sections, so the decomposition is
not exactly nested. That is why Currier A's page-within-section comes out at -0.012, which
should be read as "nothing measurable beyond the section", not as a real negative.

By frequency band, the association is not spread evenly over the vocabulary:

| band | types | tokens | ZL3b page | IT2a page | ZL3b section | 24 real corpora, page |
|---|---|---|---|---|---|---|
| 1 (hapax) | 3,288 | 3,288 | -0.0001 | 0.0036 | -0.0062 | -0.000 |
| 2 | 526 | 1,052 | **0.0005** | **0.0008** | 0.0040 | 0.0066 (0.0033 - 0.0182) |
| 3-5 | 490 | 1,801 | 0.0086 | 0.0088 | 0.0195 | 0.0193 (0.0073 - 0.0464) |
| 6-20 | 335 | 3,363 | 0.0265 | 0.0261 | 0.0334 | 0.0460 (0.0186 - 0.1196) |
| 21+ | 184 | 13,639 | **0.2068** | 0.2091 | 0.1069 | 0.1036 (0.0251 - 0.3144) |
| total | 4,823 | 23,143 | 0.2423 | 0.2484 | 0.1577 | 0.1799 |

The doubleton band's page association is 0.0005 bits on ZL3b and 0.0008 on IT2a, below every
one of the 24 real corpora. The 3-5 band is just inside the real minimum and the 6-20 band is
low but inside. The 21+ band carries 85 per cent of the total against 58 per cent in the
median real corpus, and its own value is above the real median though inside the range.

This is the same fact wave 9 measured from the other end, in a different currency: 17 of 526
doubletons repeating within a page against a real median of 72 is a statement that the
doubleton band has no page-local structure, and here it is as a contribution to MI. The
manuscript's page structure is a property of its frequent core.

## 3. The page as a unit: how much text, and what marks the ends

If pages were a fixed quantum of text, the token count per page would be tight. It is not.

| | ZL3b | IT2a |
|---|---|---|
| tokens per page | mean 282, sd 167, **cv 0.59**, range 49 - 624 | mean 278, sd 164, cv 0.59, 48 - 615 |
| lines per page | mean 30.1, sd 16.5 | mean 30.1 |
| tokens per page, herbal (H) | 109 | 108 |
| tokens per page, stars (S) | 473 | 464 |
| tokens per page, balneological (B) | 329 | 328 |
| tokens per page, recipes (T) | 416 | 407 |
| tokens per page, cosmological (C) | 146 | 145 |

The amount of text per page varies by a factor of 13 across the manuscript and by a factor of
four between sections. A page is not a fixed amount of text. It is the space left over after
the drawing, which is what an illustrated manuscript's pages are.

What the ends carry is another matter. Three independent markers, all measured against the
matching line position:

| | ZL3b | IT2a | Currier A |
|---|---|---|---|
| pages whose **last** line is short (<= 5 words) | 41 / 82 | 42 / 82 | 86 / 114 |
| rate of short lines at mid-page | 0.091 | 0.095 | 0.261 |
| z | **12.8** | **12.9** | **12.0** |
| last line length / the page's own median line | 0.61 | 0.60 | 0.59 |
| the same for a random interior line | 0.95 | 0.95 | - |
| pages whose **first** word is gallows-initial | 74 / 82 | 77 / 82 | 97 / 114 |
| rate at other line starts | 0.218 | 0.219 | 0.138 |
| z | **15.0** | **15.8** | **22.1** |

Two controls say the short line is a paragraph end and the gallows is a paragraph start, not a
layout accident. Within a page, a short line is followed by a gallows-initial line **51.8 per
cent** of the time against 18.8 per cent after a long line (IT2a 54.0 against 18.5), so the
two markers co-occur where they should. And a line containing a drawing intrusion (`<->`, 177
of 2,467 B lines) is *not* more likely to be followed by a gallows-initial line, 0.200 against
0.220, so the gallows does not mark the resumption of text after a drawing.

The page's first word is a specific kind of word:

| position | n | gallows | `qo` | `ch` | ends `-y` | ends `-m` | mean length |
|---|---|---|---|---|---|---|---|
| page first (ZL3b) | 82 | **0.902** | 0.012 | 0.012 | 0.439 | 0.012 | 6.65 |
| line first, not page first | 2,385 | 0.218 | 0.128 | 0.026 | 0.374 | 0.001 | 5.50 |
| interior | 20,676 | 0.058 | 0.182 | 0.161 | 0.460 | 0.027 | 5.03 |
| page last | 82 | 0.037 | 0.024 | **0.244** | **0.622** | 0.110 | 5.15 |
| line last | 2,467 | 0.045 | 0.105 | 0.125 | 0.424 | 0.181 | 4.76 |
| page first, first glyph stripped | 82 | 0.000 | 0.012 | 0.378 | 0.439 | 0.012 | 5.74 |

The page opens on a long, gallows-initial, `ch`-free word and closes on a short, `ch`-rich,
`-y`-final one. Both differ from the corresponding line position, and both replicate on IT2a
(gallows 0.939, `-y` 0.622).

The page's first word is also a rare form: **58.5 per cent of them are hapaxes** (IT2a 56.1),
against a token-weighted hapax rate of 14.2 per cent, and their median count in the corpus is
1. The page's last word is the opposite, 30.5 per cent hapaxes and a median count of 9.

Two things this lane cannot settle. Whether the gallows on the page's first word is a
decorative initial added to a word the writer would have written anyway, or a gallows-initial
word he chose, is not decidable from the transcription: stripping the gallows gives an
existing type 54.9 per cent of the time, against 73.4 per cent for a random gallows-initial
word, so the page-opening form is *less* transparent than a random one. Either way the page
opening is marked, and marked by a device that a line opening does not get.

And the `-y` excess at the page's last word is 0.622 against a length-matched control of
0.501 (sd 0.053, about 2.3 sd). It is smaller than the other two markers and it does not
replicate in Currier A, where the page-last `-y` rate is 0.360 against 0.355 matched. The
page-closing `-y` is a Currier B property; the short last line and the gallows opening are
the manuscript's.

## 4. The page boundary, measured the way wave 4 measured the line break

Wave 4's line-break instrument: boundary mutual information between the last glyph of one
word and the first glyph of the next, against a shuffle null that keeps both marginals.

| pair class | n | boundary MI | shuffle null | z |
|---|---|---|---|---|
| within a line | 20,676 | **0.2484** | 0.0084 | 329 |
| across a line break, same page | 2,385 | 0.0697 | 0.0463 | 5.6 |
| **across a page break** | 81 | 0.3357 | 0.3115 | **0.4** |

IT2a: within 0.2345 against 0.0081 (z 331), line break 0.0669 against 0.0408 (z 6.0), page
break 0.1740 against 0.2447 (**z -1.3**).

The association collapses at the line break to a residue of 0.023 bits and at the page break
to nothing measurable. So the page break is not a weaker boundary than the line break; if
anything it is a cleaner one, though 81 pairs cannot separate "zero" from "the same small
residue as a line break".

The sandhi measurement cannot be used here, and that is worth recording because it looks as
if it can. Within a line P(next starts `qo-` | previous ends `-y`) is 0.314, across a line
break 0.139, and across a page break **0.000** of 50 pairs. But the page's first word carries
a gallows onset 90 per cent of the time and no gallows word begins `qo-`, so the decoration
masks the onset the test needs. The 0.000 is a floor set by the decoration, not evidence of a
stronger break.

The lexical version of the same question, with distance held fixed: for every page break,
compare the last 25 tokens of the page with the first 25 of the next, and compare each of
those windows with the window of the same size immediately beside it on the same page.

| | ZL3b | IT2a |
|---|---|---|
| similarity across the page break | 0.110 | 0.102 |
| similarity of the matched within-page pairs | 0.150 | 0.149 |
| difference | **-0.040 (z -3.7)** | **-0.048 (z -4.5)** |
| the same difference at 81 random points | -0.011 | +0.009 |

So crossing a page boundary costs about four times what an arbitrary point in the stream
costs. The page break is a real boundary in the text, not only in the layout.

## 5. Does the text flow across it?

Three measurements, all pointing the same way.

**Repeated phrases cluster by page, ordinarily.** For every repeated two-word phrase, the
chance that its two occurrences share a page, against the chance set by the page sizes:

| | pairs | same page | expected | ratio |
|---|---|---|---|---|
| ZL3b | 11,629 | 536 | 190.2 | **2.82** |
| IT2a | 10,335 | 488 | 168.6 | 2.89 |
| 24 real corpora | - | - | - | 1.63 - 29.35, median 2.51 |

Rank 15 of 25 with the manuscript included. Formulaic repetition in this text is placed the
way real text places it.

**Adjacent pages resemble each other more than in any real corpus.** Cosine similarity of
page vocabularies against page distance: 0.480 at one page, 0.399 at five, 0.393 at ten,
against 0.321 between distant pages. As a ratio to the distant baseline that is **1.50**,
against 1.01 to 1.44 (median 1.08) across the 24 real corpora: the highest of 25.

**Nothing repeats across a boundary.** 194 lag-1 word repeats, none of them across a page
break (chance 0.004).

Read together: the text does not restart at the page. Its vocabulary drifts slowly, adjacent
pages are more alike than real text's adjacent blocks, and its phrases recur without regard
to the page. What happens at the page boundary is a closure and an opening, not a change of
subject.

## 6. Is the vocabulary a small closed set applied uniformly?

No, on four measurements, each against the 24 real corpora at the same size and the same page
construction. Every one of them puts the manuscript inside the real range and three of the
four put it on the rich side of the real median.

| | ZL3b | IT2a | 24 real corpora |
|---|---|---|---|
| types needed to cover 90 % of tokens, as a share of the inventory | 0.52 (2,509) | 0.53 | 0.485 (0.32 - 0.76) |
| mean type-token ratio of a page | 0.685 | 0.692 | 0.622 (0.48 - 0.81) |
| mean number of pages a type appears on | 3.02 | 3.01 | 3.28 (1.94 - 6.33) |
| share of types appearing on exactly one page | 0.686 | 0.677 | 0.615 (0.39 - 0.76) |

The inventory is not small: it needs slightly *more* of its own types than the median real
text to cover nine tokens in ten, a page is richer in types than a real page, and a type lives
on slightly fewer pages than in real text, not more. Whatever produces the flat rare end, it
is not a small word list recycled.

It is also not a handful of names carrying the page signal. Of the 4,823 types with a positive
contribution to page MI, the top 10 carry 3.6 per cent and the top 100 carry 17.5 per cent.
Against the real corpora, where the top 10 carry a median 2.5 per cent, the manuscript's page
structure is spread *more* thinly over its vocabulary, not less.

## 7. What the drawings would require, and what is there

An illustrated manuscript in which the prose describes the drawing would put the words for one
plant, one jar, one figure on that page and not on the others. That is a page-local
vocabulary, and it is measurable.

The instrument has power and the power is limited in a specific way. Adding one page-specific
name to each of the 82 pages, used k times on its page, moves the page association by:

| uses of the name per page | 1 | 2 | 3 | 5 | 10 |
|---|---|---|---|---|---|
| added excess MI (bits) | -0.003 | +0.004 | **+0.013** | +0.037 | +0.109 |
| detectable against the shuffle null (sd 0.0035) | no | no | yes | yes | yes |

A page-specific name used once per page is invisible to this instrument by construction: a
type with one occurrence has no block to be associated with. Two per page is at the noise
level. Three or more is visible, and the manuscript has no such layer.

The label layer is the place where page-specific naming should live if anywhere, because a
label sits next to the thing it might name. It does not:

| | value |
|---|---|
| label loci in the corpus | 1,029 (1,199 tokens, 863 types, 3.1 % of tokens) |
| pages per label type | **1.297** |
| pages per type for frequency-matched prose | **1.352** (sd 0.006) |
| label types confined to one page | 0.852 |
| label tokens that also occur in the running prose | 0.541 |
| jar inscriptions (the 40 `Lc` loci), share in prose | **0.075** |

Labels recur across pages at the same rate as prose words of the same frequency, and half of
them are ordinary prose words. The one class that is not prose vocabulary at all is the 40 jar
inscriptions. Wave 1's finding stands and is sharpened here: the drawing-adjacent text is not
page-local naming, and the drawings themselves repeat (root masses, sprigs, seed heads) while
their labels do not.

## 8. The four explanations, each as a measurement

The brief named four accounts. Each is a prediction, and each is settled by a number rather
than by an argument.

| explanation | what it predicts | what is measured | verdict |
|---|---|---|---|
| the text is not about the drawings | no page-local vocabulary, in the prose or beside it | 0.0005 bits from the doubleton band (real minimum 0.0033); labels 1.297 pages per type against 1.352 matched | **supported** |
| the vocabulary is a small closed set applied uniformly | few types cover most tokens; types live on many pages; a handful of names carry the page signal | 52 % of the inventory for 90 % coverage (real median 48.5); 3.02 pages per type (real median 3.28); the top 10 types carry 3.6 % of the page MI (real median 2.5 %) | **refuted** |
| the pages are writing units, not content units: a fixed amount of text per page | token counts per page tightly clustered | mean 282, sd 167, cv 0.59, range 49 - 624; 109 tokens per herbal page against 473 per stars page | **refuted as stated** |
| the text is a continuous stream broken by the physical page | the page boundary is no stronger than a line break; nothing marks it | boundary MI at the shuffle floor (z 0.4) but 41 of 82 pages end on a short line (z 12.8) and 74 of 82 open on a gallows-initial word (z 15.0); windows lose 0.040 of similarity across the break against 0.011 at random points | **half: the text flows, the page is marked** |

The fourth is the one the evidence splits. Lexically the text does cross the page: no change
of vocabulary, phrases clustering normally, adjacent pages the most alike in the whole
comparison set. Structurally the page is a unit: it is opened and closed with devices a line
does not get. The two are compatible, and together they say the writer composed in
page-sized units that are not topics.

## 9. Cross-transcription and Currier A

| statistic | ZL3b | IT2a | Currier A |
|---|---|---|---|
| pages / tokens | 82 / 23,143 | 82 / 22,822 | 114 / 11,330 |
| page association, real pages | 0.242 | 0.248 | 0.153 |
| section association | 0.158 | 0.160 | 0.165 |
| page-within-section | 0.085 | 0.088 | -0.012 |
| rank of page association | 19 of 25 | 19 of 25 | 136 of 230 windows |
| rank of section association | 11 of 25 | 11 of 25 | 153 of 230 windows |
| page-first word gallows-initial | 0.902 | 0.939 | 0.851 |
| page-last word ends `-y` | 0.622 | 0.622 | 0.360 |
| last line / the page's own median line | 0.61 | 0.60 | 0.59 |
| boundary MI across the page break, excess | 0.024 | -0.071 | 0.038 |
| pages ending on a short line | 41 / 82 | 42 / 82 | 86 / 114 |

The ZL3b and IT2a ranks are against the 24 real corpora at 23,143 tokens. Currier A is half
the size, so its ranks are against 230 contiguous windows of 11,330 tokens drawn from the full
real sources, the construction wave 9 used for A: page association 0.153 against a window
median of 0.135 and a range of 0.030 to 0.547, section association 0.165 against 0.132 and
0.034 to 0.422. A is inside the real range on both, at the 59th and 66th percentile.

Everything replicates in direction on the second transcription, and the two markers of the
page as a composition unit (short last line, gallows first word) hold on the manuscript's
other half. Currier A is inside the real range on both association statistics, has no
page-within-section structure at all, and does not show the page-closing `-y`.

## 10. What this changes in the record

1. **Wave 9's rare-word anomaly is confirmed and its scope is bounded.** The clustering ratio
   survives the move to the manuscript's physical pages (2.66 to 2.56), and it is the only
   page-scale statistic on which the manuscript is an outlier. Everything else about its page
   and section structure is inside the real range.
2. **"Sections differ, but rare words do not cluster" is not a contradiction.** Sections
   account for 65 per cent of the page-level association and the frequent core accounts for 85
   per cent of it; the rare end is flat in a text whose page structure is ordinary in total.
   The two wave 9 results are one fact seen from two frequency bands.
3. **The page is a composition unit, not a topical one.** It is closed and opened by
   form markers that a line does not get, and the lexical association across it is at the
   line-break floor, yet its vocabulary does not change from page to page and adjacent pages
   are more alike than in any real corpus.
4. **"A fixed amount of text per page" is refuted, and so is "a small closed vocabulary".**
   Text per page varies by a factor of 13, and the effective vocabulary is larger than the
   real median at the same size.
5. **The reading that the prose names what is drawn is not supported.** A page-local name
   used three or more times per page would have been detected; there is none, in the prose or
   in the labels. What remains possible is a name used once or twice per page, which is the
   size of the label layer itself and invisible at this scale.
6. **Two new instruments enter the set**: excess MI(word; block) with a shuffle null, which
   decomposes into section and page-within-section and into frequency bands, and the
   page-boundary form profile (gallows at the first word, short last line, `-y` at the last
   word) which is a fact about the writing procedure rather than about the language.

## 11. Limits

- **The real corpora are 82 arithmetic blocks, not 82 physical pages.** No real corpus here
  has page boundaries, so every comparison of page-scale association is against an equal-block
  partition of the same token count. The manuscript is scored both ways and the two agree to
  0.02 bits, but a real manuscript with real pages could sit elsewhere on the scale.
- **Five sections is one grouping.** The manuscript's sections are five contiguous groups of
  pages; the real corpora are five contiguous equal blocks. Section sizes differ (H is 32
  pages of 109 tokens, S is 23 pages of 473), so the comparison is between a semantic
  grouping and an arithmetic one.
- **The gallows opening is a transcription-visible fact, not an explained one.** Both
  transcriptions record it, and a raw re-parse of the IVTFF file gives 75 of 83 pages, so it
  is in the manuscript. Whether it is a decorated initial, a chosen word form, or a scribal
  habit of the page opening is not decidable from the text.
- **The page-closing `-y` is small and B-specific.** 0.622 against a matched 0.501 is about
  2.3 sd, and Currier A shows nothing. The short last line is the stronger closing marker.
- **The power calculation bounds the negative result.** Page-specific names used once or twice
  per page are invisible here. The claim is that no page-local vocabulary recurs, not that no
  page-local word exists.
- **The label analysis uses the transcription's own locus types.** 30 per cent of label
  loci have a different reading between the two transcriptions (wave 1), so the label result inherits that
  instability.
- **Nothing here says what a word means,** and no number here distinguishes a cipher from a
  style from a genre.

## 12. Files and reproduction

```
wave10/pageclustering/
├── README.md                    this report
├── code/
│   ├── w10lib.py                the parse, the partitions, MI, the boundary instruments
│   └── w10run.py                the eight experiments
├── data/
│   ├── e01_structure.json       section 1, both statistics on 26 corpora
│   ├── e02_decompose.json       section 2, section vs page-within-section, by band
│   ├── e03_pagesize.json        section 3, page size and the two end markers
│   ├── e04_boundary.json        sections 3 and 4, the boundary profiles and the MI
│   ├── e05_continuity.json      section 5, windows, phrases, page-to-page similarity
│   ├── e06_lexical.json         section 6, effective vocabulary and the power curve
│   ├── e07_labels.json          section 7, the label layer
│   └── e08_cross.json           section 9, IT2a and Currier A
└── tables/
    ├── e01_structure.csv        26 corpora, page and section association
    ├── e02_bands.csv            the band decomposition
    ├── e03_sections.csv         page size by section
    └── e04_profiles.csv         the five position profiles on three corpora
```

```bash
cd labs/instinct/wave10/pageclustering/code
python3 w10run.py e01      # both statistics, 26 corpora, ~6 s
python3 w10run.py e02      # the decomposition and the bands, ~4 s
python3 w10run.py e03      # page size and the end markers, <1 s
python3 w10run.py e04      # the boundary, three corpora, ~6 s
python3 w10run.py e05      # continuity, ~7 s
python3 w10run.py e06      # effective vocabulary and the power curve, ~5 s
python3 w10run.py e07      # the label layer, <1 s
python3 w10run.py e08      # IT2a and Currier A, ~5 s
```

Requires Python 3.10 and numpy. The parse is wave 4's `vparse`, the Currier B corpus and the
twenty-four real corpora are wave 8's and wave 9's, and the block construction is wave 9 lane
B's; the only new code is the mutual-information instrument, the boundary profiles and the
power curve. Every number in this report comes from one of the eight JSON files.
