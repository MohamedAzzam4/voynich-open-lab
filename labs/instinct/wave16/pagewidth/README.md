# Wave 16 lane B: the page-mean character width correlation

One lane, one question. Wave 15 found that adjacent pages' mean characters per
line correlate at **0.260** (z 2.5, 81 page boundaries, both transcriptions) and
left it open as "a slower process at the page scale, in width rather than in
words". The question here is whether that number is a page-scale property of the
text, an artefact of the section mixture, or a measurement artefact. The first
thing to settle is what the null is, because wave 15's null assumed the 82 pages
are exchangeable and they are not.

Bottom line in eight sentences.

1. **The 0.260 is the section mixture.** Against the null that keeps the
   manuscript's layout — permute the page means inside their own section — the
   expected value is **0.225 ± 0.071**, and the corpus's 0.260 sits 0.5 sd above
   it (p 0.31). Wave 15's z of 2.5 was measured against a null of −0.011, which
   is the value you get only if the pages can be shuffled across the whole
   manuscript. Seventy of the 81 adjacent pairs are inside one section and 41
   per cent of the variance of page-mean width is between sections.
2. **The section means alone predict it.** Replace every page by its section's
   mean and the sequence correlates at **0.626**; add the observed
   within-section scatter and it comes to 0.225. The corpus's 0.260 is what the
   mixture gives, not a residual on top of it.
3. **Nothing in the width survives within section.** On section-centred values
   the correlation is **−0.021** (ZL) and −0.024 (IT2a); the same-section pairs
   give an excess of **+0.035 ± 0.070** over the mixture, so any within-section
   page-scale width correlation larger than **0.17** is excluded at 95 per cent.
4. **It is not a measurement artefact, and the check that settles it is the
   second transcription.** ZL's and IT2a's page means agree at r **0.9999**
   (mean absolute difference 0.068 characters), so the page mean is a property
   of the manuscript and not of one transcription's word segmentation. Dropping
   the paragraph-final lines, using the page median, keeping only pages of 20
   lines or more, and regressing out the page's line count each leave the same
   answer: nothing above the mixture.
5. **What wave 15 read as "in width rather than in words" is the mixture's own
   signature.** The between-section share is **0.408** in characters and
   **0.291** in words, so the same mixture predicts 0.225 for one measure and
   0.098 for the other, and the corpus gives 0.260 and 0.112. The word measure
   is not a failed replication; it is the same mixture on a smaller between-block
   share.
6. **The one page-scale serial signal that does survive within section is not a
   width.** The page's mean word length — characters per word — correlates at
   **0.369** against a mixture null of 0.134 (z 2.5, p 0.006) on ZL and 0.374
   against 0.205 (z 2.0, p 0.018) on IT2a, and the glyph-merged version at z 2.5
   and 2.3. It does not survive the quire null (z 1.2 and 1.4), so it is a hint
   about register and not a result.
7. **Currier A is the control that stops this being a story about B.** There the
   width correlation is real against every block null (**0.554** against a
   section null of 0.336, z 2.4, on both transcriptions), and it is not the
   section mixture, because A's labels are too coarse to make one — 95 of 114
   pages are labelled H. It is the page's line count: within section, characters
   per line and lines per page correlate at **−0.63** (H) and −0.58 (P), and
   removing each section's own regression on line count leaves **0.064**
   (z 0.7). So on A the width is a layout property of the page; on B there is
   nothing but the sections.
8. **Wave 14's line character width cv is a line-fill covariance, not a
   word-length distribution.** The corpus's words per line and mean word length
   correlate at **−0.313**; break that pairing and the character cv rises from
   **0.277** to **0.324**, which is where every generator arm in the branch sits
   (0.313 to 0.335), and cutting the corpus into lines with wave 12's fitted
   width hazard and filling them with independently drawn words gives **0.320**.

Nothing here is a decipherment. No number here says what a word means.

---

## 1. The instrument

Imported, not re-implemented: wave 15's corpus (which is wave 10's parse) with
its paragraph bookkeeping and its page-centred serial statistics, and wave 12's
fitted width hazard for the last experiment. The corpus reproduces: 82 pages,
2,467 lines, 23,143 tokens on ZL3b, 2,466 lines and 22,822 tokens on IT2a. Wave
15's own function, called with its own seed, gives **r 0.260, null −0.012, sd
0.108, z 2.51** on ZL and 0.259, z 2.50 on IT2a (`data/e01_instrument.json`),
which is its 0.260 and 2.5.

Three things are added.

**The page table.** Every page-level quantity this lane tests is computed once
per page in `code/w16blib.py`, and `tables/t02_pages.csv` is that table: page,
section, quire, hand, lines, total words, characters per line, words per line,
characters per word, glyphs per line, glyphs per word, paragraph-final share,
characters per non-final line, median characters, type-token ratio, hapax share,
`-m` line-final share, paragraphs.

**The block labels.** Section is the illustration label (`$I=`), which is what
the branch uses everywhere; quire is the gathering (`$Q=`); hand is the
transcription's own hand annotation, which wave 15 did not carry and which 16 of
the 82 pages lack. Page order is transcription order, which is folio order.

**The second null.** `perm` computes the lag-1 correlation of a page series
against a permutation that shuffles the page values only inside their own block,
so the null keeps which pages are next to which and destroys only the order
within a block. `perm(vals, None)` is wave 15's null, run for comparison. Both
are reported everywhere, with the p-value as the share of null draws at or above
the observed value.

## 2. What the null is

The page layout, from `data/e01_instrument.json`:

| | pages | blocks | adjacent pairs | same block | frac |
|---|---|---|---|---|---|
| section | 82 | 5 | 81 | **70** | 0.864 |
| quire | 82 | 9 | 81 | 73 | 0.901 |
| hand | 82 | 7 | 81 | 72 | 0.889 |

and the variance of the page-mean character width, split by block
(`data/e01_instrument.json`, `var_share`):

| block | between-block share, chars | between-block sd | within-block sd |
|---|---|---|---|
| section | **0.408** | 4.46 | 5.38 |
| quire | 0.341 | 4.08 | 5.67 |
| hand | 0.258 | 3.55 | 6.02 |

The page means themselves run 24.5 to 60.7 characters, mean 46.7, sd 6.98 — the
6.98 is wave 10's between-page sd, reproduced. The five section means are
H 45.43, B 42.37, C 36.10, T 51.65, S 52.46, over 32, 19, 3, 5 and 23 pages.

A manuscript laid out in contiguous section blocks, with section means spread
over 16 characters, will produce a positive lag-1 correlation of page means under
any model in which pages differ by section. That is the whole of the correction:
the null for a page-level statistic in this manuscript is not zero and not
−0.011, it is **0.225**.

## 3. The mixture, stated as a number

Two nulls, the same series, both transcriptions (`data/e02_nulls.json`,
`tables/t01_page_nulls.csv`):

| series | r | global null | z | section null | z | p |
|---|---|---|---|---|---|---|
| chars/line | 0.260 | −0.011 | 2.5 | **0.225** | **0.5** | 0.31 |
| glyphs/line | 0.293 | −0.010 | 2.8 | 0.256 | 0.5 | 0.29 |
| words/line | 0.112 | −0.013 | 1.2 | 0.098 | 0.2 | 0.43 |
| chars/word | 0.369 | −0.011 | 3.4 | 0.134 | **2.5** | 0.006 |
| glyphs/word | 0.422 | −0.011 | 4.0 | 0.195 | **2.5** | 0.004 |
| lines/page | 0.773 | −0.014 | 7.1 | **0.778** | **−0.2** | 0.58 |
| para-final share | 0.568 | −0.013 | 5.4 | 0.468 | 1.7 | 0.046 |
| type-token ratio | 0.671 | −0.013 | 6.2 | 0.613 | 1.1 | 0.14 |
| hapax share | 0.594 | −0.012 | 5.5 | 0.522 | 1.2 | 0.12 |
| `-m` line-final share | 0.365 | −0.014 | 3.5 | 0.202 | 1.6 | 0.06 |

IT2a reproduces the width rows to the second decimal (0.259 and 0.293, section
nulls 0.225 and 0.257) and the word-length rows closely (characters per word
0.374 against 0.369, glyphs per word 0.460 against 0.422). Two rows move: the
paragraph-final share, 0.388 against 0.568, and the `-m` line-final share, 0.323
against 0.365, both transcription-level counts that no claim here rests on; and
the characters-per-word section null is 0.205 rather than 0.134, because that
ratio's section means differ between the two transcriptions (its between-section
share is 0.258 on IT2a against 0.183 on ZL, `data/e01_instrument.json`) and a
null built on five blocks is sensitive to that. It is flagged again in §4.

Read the last column: eight of the ten series are at or below z 1.7 against
their mixture null, and the two that are not are the two word-length measures.
The series with the largest global z are the ones the mixture explains best. **Lines per page** is the clearest case: its 0.773 is not a
page-scale process at all, the mixture predicts 0.778 and the corpus is 0.2 sd
below it. A statistic with a z of 7.1 against the wrong null has a z of −0.2
against the right one.

The mixture is also a number on the statistic itself. Replace every page by its
section's mean and the sequence correlates at 0.626 (chars), 0.472 (words) and
0.946 (chars per word); the within-section scatter is what pulls 0.626 down to
0.225. The corpus's 0.260 is between those two, which is what it must be.

## 4. What is left within section

Section-centred, on the same-section pairs (`data/e03_within.json`):

| series | centred r | mixture null | excess | 95% CI on the excess | p |
|---|---|---|---|---|---|
| chars/line | −0.021 | 0.225 ± 0.071 | +0.035 | −0.105 to +0.174 | 0.31 |
| glyphs/line | −0.022 | 0.256 ± 0.068 | +0.037 | −0.096 to +0.170 | 0.29 |
| words/line | −0.099 | 0.098 ± 0.088 | +0.014 | −0.160 to +0.187 | 0.43 |
| chars/word | +0.213 | 0.134 ± 0.096 | +0.235 | +0.048 to +0.422 | 0.006 |
| glyphs/word | +0.233 | 0.195 ± 0.091 | +0.228 | +0.050 to +0.405 | 0.004 |
| lines/page | +0.125 | 0.777 ± 0.024 | −0.005 | −0.053 to +0.043 | 0.58 |

The width has nothing left: the excess is +0.035 with a standard error of 0.070,
so the within-section page-scale width correlation is bounded at about ±0.17.
The n is 70 pairs inside five blocks, and the bound is what this lane can say
about any page-scale width process, not a demonstration that none exists.

**The one thing that does survive is mean word length.** Characters per word has
a within-section excess of +0.235 (z 2.5, p 0.006) on ZL and +0.169 (z 2.0,
p 0.018) on IT2a, and the glyph-merged measure, which does not depend on the EVA
digraph convention, gives z 2.5 and 2.3. Two things stop it being a result. It
does not survive the quire null — 0.369 against 0.270 on ZL (z 1.2) and 0.374
against 0.265 on IT2a (z 1.4), so most of it is quires differing in register
rather than a page-scale process. And it is not a width: it is a lexical
statistic that happens to be a factor of the width (section 6). It is worth one
line in the branch's open list and no more.

## 5. Measurement artefacts, and the test that rules them out

Four ways the 0.260 could be an artefact of how the page mean is built, each
tested on ZL and IT2a (`data/e04_decompose.json`):

| version | r | mixture null | z | p |
|---|---|---|---|---|
| characters per line, all lines | 0.260 | 0.225 | 0.5 | 0.31 |
| non-final lines only | 0.353 | 0.348 | 0.1 | 0.47 |
| page median characters per line | 0.229 | 0.239 | −0.1 | 0.55 |
| pages of 20 lines or more (n 49) | 0.218 | 0.234 | −0.2 | 0.58 |
| residual after the page's line count | 0.039 | −0.052 | 0.8 | 0.20 |
| residual after the page's para-final share | 0.014 | −0.051 | 0.6 | 0.27 |

Removing the paragraph-final lines *raises* the correlation to 0.353 and raises
its null to 0.348 by the same amount, which is the paragraph-final short line
being a page-composition effect and not a serial one. The median, which a handful
of extreme lines could move, gives 0.229 against 0.239. Restricting to the 49
pages of 20 lines or more, where a page mean is measured on enough lines to be
precise, gives 0.218 against 0.234. Regressing out the page's line count, which
correlates with width at +0.257 across pages, leaves 0.039 with a null of −0.052.

**The transcription test is the decisive one.** ZL3b and IT2a are different
transcriptions of the same pages, and their page means agree at r **0.9999** with
a mean absolute difference of 0.068 characters; words per line at 0.990,
characters per word at 0.952, lines per page at 0.99998
(`data/e05_it2a.json`). A page mean that survives two independent transcriptions
to a fifteenth of a character is not an artefact of segmentation, and every
number in this lane replicates on both.

## 6. The width, split into its two factors

Per page, characters per line is exactly words per line times characters per word
— the identity holds to 7×10⁻¹⁵ across all 82 pages on both transcriptions
(`data/e01_instrument.json`, `identity_max_error`), because the second factor is
the page's total characters over its total words rather than a mean of line
means.

In logs the page-level variance splits as 0.0273 = 0.0239 (words per line) +
0.0046 (characters per word) − 0.0012 (twice their covariance): 85 per cent
words, 15 per cent word length. Between sections the two factors are quite
differently distributed — the section means run H 9.30, B 8.48, C 7.50, T 10.38,
S 10.03 words per line and H 4.897, B 4.995, C 4.878, T 4.987, S 5.237 characters
per word — with between-section shares of 0.291 and 0.183 respectively.

So the width's section structure is mostly a words-per-line structure, which is
wave 15's line-length section mixture, and the only part of the width that
carries anything else is the word-length factor at 15 per cent of the variance.

## 7. Currier A

Currier A is where the lane gets its control. Its section labels are too coarse
to make a mixture — 95 of 114 pages are labelled H, 16 P, 2 S, 1 T — so the
section null there is close to a global shuffle, and the width correlation is
real (`data/e06_currierA.json`):

| | ZL3b A | IT2a A |
|---|---|---|
| r, chars/line | **0.554** | 0.554 |
| section null | 0.336 (z 2.4, p 0.02) | 0.342 (z 2.4, p 0.02) |
| quire null | 0.322 (z 2.5) | 0.328 (z 2.5) |
| hand null | 0.249 (z 3.0) | 0.255 (z 3.0) |
| r, words/line | 0.473 (z 2.1) | 0.488 (z 2.1) |
| r, lines/page | 0.283 (z 1.4) | 0.283 (z 1.4) |

A's pages are illustrated herbal and pharmaceutical pages, and the page's line
count is where the width lives: within section, characters per line and lines per
page correlate at **−0.63** over the 95 H pages and −0.58 over the 16 P pages,
and removing each section's own regression on line count leaves **0.064** (null
−0.046, z 0.7) on ZL and 0.071 (z 0.7) on IT2a. Dropping the pages of fewer than
10 lines leaves 0.608 against a null of 0.370, so it is not the short pages
either.

The two readings of that number — a page with a large drawing has few lines and a
narrow text block, or a page with more text was written narrower — are not
separable from these numbers, and this lane did not look at the images. What can
be said is that on A the width correlation is a property of the page's layout and
not of its writing, and that on B it is not even that.

## 8. The line character width cv, which wave 14 left open

Wave 14's open list carries "the word-length distribution as line character width
(cv 0.277 against 0.330)". The corpus's line character width has mean 47.71, sd
13.22, cv **0.2770** (`data/e07_cv.json`), and its words per line have cv 0.2859
— so the character width is *less* variable than the word count, which is the
whole of the puzzle.

Per line, characters = words × mean word length, and the two correlate at
**−0.313** across the 2,467 lines (IT2a: −0.283). Break that pairing two ways —
shuffle the line mean word lengths across lines, or shuffle the word counts — and
the character cv rises to **0.3237** (sd 0.0023) on either. That is where every
generator in the branch sits: wave 12's ten arms run 0.3131 to 0.3354 and wave
14's six run 0.3280 to 0.3325, all read from their own data files
(`data/e07_cv.json`, `arms`). A model built here on wave 12's fitted width hazard
— line lengths in words drawn from the hazard, the lines filled with the corpus's
own words drawn independently of position — gives **0.3197** (sd 0.0054) and a
words-length correlation of +0.002.

So the gap is not the word-length distribution. It is that the corpus's line word
count and its line mean word length are anti-correlated and no generator has that
coupling. Wave 10 §2 measured the same −0.31 and read it, correctly, as saying the
corpus sits between a character budget and a word budget; this lane does not
claim a budget, only that the covariance is the arithmetic that closes wave 14's
gap. A greedy character fill gives cv 0.103 (wave 10 §2), so the corpus is not
that either.

## 9. Judgement calls

- **The primary block is the section.** Section is the branch's own cut and the
  one the hypothesis is about. Quire and hand are reported as stricter and
  looser alternatives everywhere, and the headline does not depend on which of
  the three is used: chars/line is z 0.5, 0.2 and 0.7 against them.
- **The permutation assumes pages are exchangeable inside a block.** That is the
  hypothesis under test, not something verified. If pages inside a section had
  their own order, the permutation null would be too generous and the lane would
  understate a real effect; the 95 per cent bound of 0.17 is the honest hedge.
- **The hand label is missing on 16 pages** and those pages form one long run,
  so the hand null is coarser than the other two and is not used for any
  headline. It is in `tables/t01_page_nulls.csv` for the record.
- **Characters per word is a ratio of totals**, not a mean of line means, so that
  the identity in §6 is exact. The two versions differ in the third decimal and
  give the same z.
- **The per-section slope control in §7 is fitted on the pages it is applied
  to**, one parameter per section over 95 and 16 pages, and was not
  cross-validated. It is a control for a confound, not a model.
- **The cv experiment uses wave 12's width hazard and the corpus's own word
  inventory**, not wave 12's full character model: the question is what the
  line-length side does to the cv, and the character model's own arms are quoted
  from wave 12's and wave 14's recorded runs rather than re-run here.
- **Nothing here uses the images.** The physical cause of Currier A's line-count
  structure is outside what these numbers can say.

## 10. What this withdraws

- **Wave 15, `linelength` §8**, "The one signal that does cross is the page's
  mean width ... So there is a slower process at the page scale, in width rather
  than in words, and it is a hint and not a result: n = 81, it does not replicate
  on the word measure, and this lane did not find what carries it." Withdrawn in
  full: there is no page-scale process in the width of Currier B, the 0.260 is
  the section mixture, and the failure to replicate on words is the same mixture
  on a smaller between-section share (0.291 against 0.408).
- **Wave 15, `linelength` §9**, "The page-mean width correlation of 0.260
  (z 2.5, n 81) does cross page boundaries and nothing in this lane explains it;
  it is the one surviving page-scale serial signal." Withdrawn; the z was
  measured against a null of −0.011 for a manuscript whose pages come in section
  blocks.
- **Wave 15, `linelength` §9**, "the only page-scale signal is a weak correlation
  of mean width between adjacent pages". Withdrawn. The page-scale signal that
  survives within section is in mean word length, not in width, and it does not
  survive the quire null.
- **Wave 15's `README.md` open item 2**, "the page-mean character width
  correlation, 0.260 at z 2.5 on 81 pages, unexplained". Closed as explained.
- **Wave 14's `README.md` open list**, "the word-length distribution as line
  character width (cv 0.277 against 0.330)". Restated: the corpus's word-length
  distribution is not what the models get wrong; the line word count and the line
  mean word length are coupled in the corpus at −0.31 and not coupled in any
  model, and that coupling alone moves the cv from 0.324 to 0.277.
- **Not withdrawn, but narrowed.** Wave 15 §9's "If the page is a unit, the
  evidence for it is elsewhere, in the break rules, not in the widths" stands,
  and this lane adds that on Currier A the width *is* a page property — the
  page's line count — which is a layout fact about illustrated pages and not a
  composition unit.

## 11. Limits

- **n is 70 same-section pairs in five blocks.** The width bound of 0.17 is a
  bound at this n; a within-section process of 0.15 would not have shown.
- **The section labels are the transcription's** (`$I=`), as everywhere in the
  branch. A finer cut of the sections would move the between-section share of
  0.408 and therefore the null of 0.225, in the direction of a higher null.
- **The null is a permutation inside a block, which is the right null only if
  page means are exchangeable inside a section.** A drift inside a section would
  be invisible to it and would be counted as within-block noise.
- **Currier A's sections are one label over 95 pages**, so A's section null is
  nearly a global shuffle and A cannot test the mixture at all. The A result is
  a control for the direction of the effect, not a replication of the B test.
- **The line-count control on A removes one linear term per section.** A
  non-linear relation between the page's line count and its width would leave a
  residual that this control attributes to noise.
- **The cv experiment breaks the covariance by permutation**, which is an
  arithmetic demonstration that the covariance is the whole of the gap. It does
  not say what makes the writer couple the two.
- Nothing here is a decipherment.

## 12. Files and reproduction

```
wave16/pagewidth/
├── README.md                    this report
├── code/
│   ├── w16blib.py               page table, block labels, both nulls, the cv machinery
│   └── w16brun.py               the experiments, e01 to e07 and the tables
├── data/
│   ├── e01_instrument.json      §1, §2: corpus, wave 15 reproduction, layout, variance shares
│   ├── e02_nulls.json           §3: every series against both nulls, both transcriptions
│   ├── e03_within.json          §4: section-centred values, excess and its interval
│   ├── e04_decompose.json       §5, §6: the artefacts and the two-factor split
│   ├── e05_it2a.json            §5: ZL against IT2a page by page
│   ├── e06_currierA.json        §7: Currier A, its nulls and the line-count control
│   └── e07_cv.json              §8: the cv, the covariance, the hazard model, the arms
└── tables/
    ├── t01_page_nulls.csv       §3: the ten series × three blocks × two transcriptions
    ├── t02_pages.csv            §2-§5: the per-page table, 82 rows
    └── t03_blocks.csv           §2: block means and sds for section, quire and hand
```

Run with `python3 code/w16brun.py` (all experiments, about 55 seconds) or
`python3 code/w16brun.py e03` (one). Offline, python3 plus numpy and scipy; the
corpus, the parse and the serial statistics are wave 15's, the width hazard is
wave 12's, and the generator arms are read from wave 12's and wave 14's data
files.
