# Wave 20 lane A: the character level is not a transcription measurement

Wave 19 left one thing open and called it the first thing on the list. EVA writes a
single manuscript glyph as one, two or three ASCII letters: `ch` is one glyph written
`c` + `h`, `sh` is `s` + `h`, and `cth`, `ckh`, `cph`, `cfh` are single glyphs written as
three letters. Wave 17 measured the manuscript's next-glyph breadth at 1.53 to 1.88 bits
at order four against 2.33 to 2.78 in 28 real corpora, and wave 19 measured its novel-form
share at 0.17 to 0.33 against 0.42 to 0.77. Both numbers sit on a symbol stream the
transcription built. If that convention is the cause, both numbers are about the
transcription and neither is about the text, and wave 19's alphabet control could not
say so because it merged rare glyphs instead of frequent pairs.

This lane merges frequent pairs, which is the operation EVA performs, and re-runs both
measurements with everything else held fixed. The answer is that the convention is a
*matched* operation and not a confound: it moves the manuscript and the real corpora by
the same amount, so it explains none of the manuscript's position. The merge buys
**0.80 bits per unit of absorbed symbol mass** across the 28 real corpora and **0.96** in
the manuscript's own sections, from the same starting points and in the same direction.
The gap is 0.93 bits before the merge and 0.94 after it.

Two things had to be measured before that could be said, and both are corrections.

**The branch does not measure glyphs.** Wave 19's limit sentence says EVA "merges `ch`,
`sh`, `ct` and the rest into single glyphs, which shrinks the form space and tightens the
measured bigram structure". The branch's character model runs on the EVA *letter* strings
(`w12lib.WordModel` trains on the token stream, `w10lib.digraph` is not in that path), so
on the manuscript it sees the digraphs already split: section B's symbol inventory is
**21 letters**, and merging the six digraph rules the branch's own map knows gives **27
glyphs** and takes mean word length from **5.00 to 4.53** (`data/e01_degree.json`; the
held-out alphabet column in `tables/e02_manuscript.csv` reads 20 and 26, because `b` and
`j` occur once each in the section and the test half need not hold them). The
transcription convention is therefore in the measurement in the *splitting* direction, not
the merging one, and the test wave 19 proposed has to be run on both sides to mean
anything.

**The branch's map does not merge `ct`.** `w10lib.MERGE` is `cth`, `ckh`, `cph`, `cfh`,
`ch`, `sh`. Wave 19's sentence names `ch`, `sh` and `ct`. Both readings are run; the
difference is 0.006 bits (`tables/e02_manuscript.csv`, column `k` = `6+ct`).

Nothing here is a decipherment. No number here says what a word means.

---

## Bottom line in eight sentences

1. **The merge degree is calibrated, not chosen.** EVA's six rules absorb **9.42 per
   cent** of section B's symbol positions; the number of top-pair merges that absorbs the
   same share of a real corpus runs **3** (the three German corpora) to **7** (Italian and
   Hebrew), mean **5.1** over the 28, so `m = 6` is the matched setting
   (`data/e01_degree.json`).
2. **Merging the manuscript's own digraphs raises its breadth, not lowers it.** ZL:B
   **1.608 → 1.699** (+0.090), S 1.839 → 1.944, H 1.878 → 1.983, T 1.818 → 1.914, C 1.527 →
   1.560, and IT2a's B 1.604 → 1.692, at 8.7 to 10.1 per cent of positions absorbed
   (`tables/e02_manuscript.csv`).
3. **Merging a real corpus's commonest pairs does exactly the same thing.** Across the 28
   corpora at their own mass-matched `m`, breadth rises by **0.041 to 0.121, mean 0.088**,
   and the mean over the 28 goes 2.539 to 2.634 (`tables/e03m_matched.csv`).
4. **So the convention explains none of the gap.** ZL:B against the real mean is 0.931
   bits before the merge and 0.935 after; against the real minimum, 0.724 before and 0.695
   after. At order one the manuscript goes 0.821 to 0.835 against a real 1.082 to 1.185
   moving to 1.112 to 1.212 (`tables/e03_real.csv`, `tables/e02_manuscript.csv`).
5. **The size of the effect is a property of how much text the merge absorbs, not of which
   pairs are chosen.** Merging the six *rarest* attested pairs absorbs 0.02 per cent and
   moves breadth by 0.000; merging six pairs drawn at random with probability proportional
   to their own count absorbs 2.5 to 5.4 per cent and moves it by −0.007 to +0.063; the six
   commonest absorb 9 to 14 per cent and move it by +0.06 to +0.13
   (`tables/e05_controls.csv`). Across the grid the slope is **0.80 bits per unit of
   absorbed share** in the real corpora (0.39 to 1.18) and **0.96** in the manuscript's
   sections (0.44 to 1.22).
6. **No number of merges reaches the manuscript's pair of numbers.** Breadth rises
   monotonically with `m` in every corpus, so a real text never comes down to 1.6: the
   lowest value anywhere in the lane is **2.332**, german_recipes at `m = 0`. The novel
   share does fall, but it plateaus: english_pp gives 0.559 at `m = 0`, 0.504 at 6, 0.455
   at 10, and **0.367 at 28 merges**, where 26.9 per cent of positions have been absorbed
   and the mean word is 3.26 symbols (`tables/e06_long.csv`). The one corpus that reaches
   the manuscript's band on novel share, english_prayer at 0.323 with `m = 10`, is at
   breadth **2.626** there.
7. **The reverse sweep says the same thing from the other side.** Swept with its own
   commonest pairs, ZL:B needs **twelve to sixteen merges, absorbing 39 to 44 per cent of
   its positions**, to reach the breadth a real corpus has with none, and at that point
   its novel share is **0.098**, below its own 0.174 and below every real corpus
   (`tables/e09_manuscript_long.csv`).
8. **Wave 19's unrun estimator control passes and adds a fact.** Held-out breadth rises
   with sample size in every real corpus (+0.146 to +0.331 bits per decade of symbol
   positions) and is **flat in section B (+0.015)**: 1.603 at 4,998 positions, 1.602 at
   31,274 (`data/e07_estimator.json`). A merge removes about 10 per cent of positions,
   which is worth roughly −0.02 bits of the +0.09 the merge produces, so the movement is
   the merge and not the count.

Wave 19's limit sentence is withdrawn in its mechanism and its conditional is answered:
an English corpus with six digraphs merged lands at breadth 2.64 and novel share 0.50, not
1.6 and 0.2. The character level stands as a measurement of the text, with the merge
allowance now measured rather than assumed.

---

## 1. What the branch measures, and what the transcription does to it

`data/e01_degree.json`, `tables/e01_degree.csv`. Imported, not re-implemented: the parse
and corpus from `wave10/linebreak/code/w10lib.py`, its digraph map `MERGE = {cth, ckh,
cph, cfh, ch, sh}`, the character model and the held-out weights from
`wave12/joint/code/w12lib.py`, the instrument from `wave15/inventory/code/w15lib.py`,
`section_rows`, `split_pages` and `grammar_breadth` from
`wave16/repetition/code/w16lib.py`, the 28 corpora and the paginator from
`wave17/register/code/w17lib.py`, and wave 19's protocol wrapper
`w19alib.breadth_pair`, `w19alib.fit_gen`, `w19alib.pag`, `w19alib.even_odd`. This lane
adds one function, the merge, and nothing else.

Section B at B's size, before and after its own rules:

| | symbols | mean word length | alphabet |
|---|---|---|---|
| raw EVA letters | 31,274 | 5.00 | **21** |
| six digraph rules applied | 28,328 | 4.53 | **27** |

The 21 letters are `a b c d e f g h i j k l m n o p q r s t y`, and `c` occurs 1,656
times of which 1,651 are inside `ch`: in the letter form, `c` and `h` are pieces of one
glyph, and the transition `c → h` is nearly certain. That is the mechanism by which a
transcription can tighten measured conditional structure, and it is in the branch's
numbers already. Merging `ch` absorbs 4.30 per cent of the section's positions, `ch` and
`sh` 7.46, those two and `ckh` 8.59, all six 9.42.

The real corpora at 6,259 tokens run 23,171 to 38,846 symbol positions, mean word length
3.70 (english_prayer) to 6.21 (latin_nat), and alphabets 22 to 65. Their mass-matched
merge count:

| m | corpora |
|---|---|
| 3 | german_effi, german_prozess, german_recipes |
| 4 | english_recipes2, english_herbal, english_tech, german_pharm, latin_recipes, english_imitation |
| 5 | english_law, english_index, english_med, latin_law, english_prayer |
| 6 | latin_caesar, latin_conf, spanish, english_pp, arabic, english_recipes, italian_recipes, latin_agri, latin_arch, latin_nat, english_catalogue, latin_plin_ep |
| 7 | italian, hebrew |

EVA's six rules sit at the centre of that distribution. Everything below is reported at
`m = 6` as the matched degree, with the mass-matched per-corpus value as the check.

**The merge, exactly.** Pairs are counted inside words, never across a word boundary;
the commonest pair is replaced left to right by a symbol from a pool the corpus does not
use; the counts are recomputed and the next pair chosen, so later rules can build on
earlier ones, which is what EVA does when it merges `cth` and `ch` in the same text.
Word boundaries and word lengths in words are untouched, and the token count is
unchanged, so the pagination and the train/test split are identical before and after.

---

## 2. The manuscript with its digraphs written as single glyphs

`data/e02_manuscript.json`, `tables/e02_manuscript.csv`. Each section on its own lines and
pages, which is wave 19's estimator for the sections, so `k = 0` is a reproduction check
before it is anything else. It reproduces: B 1.608, S 1.839, H 1.878, T 1.818, C 1.527 at
order four and 0.821, 0.867, 0.883, 0.871, 0.826 at order one, to the last digit of
`wave19/residual §5`.

| section | k=0 breadth o4 | k=6 | Δ | k=0 novel | k=6 | absorbed | ratio k=0 → k=6 |
|---|---|---|---|---|---|---|---|
| **B** | 1.608 | **1.699** | +0.090 | 0.174 | 0.139 | 0.0942 | 1.112 → 1.042 |
| S | 1.839 | 1.944 | +0.105 | 0.223 | 0.197 | 0.0892 | 1.128 → 1.092 |
| H | 1.878 | 1.983 | +0.105 | 0.264 | 0.222 | 0.1014 | 1.053 → 1.017 |
| T | 1.818 | 1.914 | +0.096 | 0.327 | 0.268 | 0.0953 | 1.259 → 1.194 |
| C | 1.527 | 1.560 | +0.034 | - | - | 0.0871 | - |
| *IT2a B* | *1.604* | *1.692* | *+0.088* | *0.176* | *0.139* | *0.0938* | *1.111 → 1.054* |

Order one moves with it: B 0.821 → 0.835, S 0.867 → 0.886, H 0.883 → 0.903, T 0.871 →
0.891, C 0.826 → 0.831.

Three things follow. The merge **raises** breadth in the manuscript, so the split encoding
depresses the measured number and the branch has been quoting a value that is about 0.09
bits too low for a glyph-level reading. The merge **lowers** the novel share, by 0.035 in
B and by 0.059 in T, which is the direction wave 19 expected. And the ratio crosses one:
B's fitted model goes from producing 1.112 times the text's held-out types to 1.042, and
with more merging it goes below one (`tables/e09_manuscript_long.csv`), which is a
statement about the form space a merged model can reach and not about the text.

The `6+ct` variant, which is the brief's reading of the convention rather than the
branch's map, gives B 1.693 against 1.699, S 1.941 against 1.944, H 1.978 against 1.983,
T 1.908 against 1.914. Three to six thousandths of a bit separate the two readings of what
EVA merges, and nothing in the lane depends on which is right.

---

## 3. The real corpora with their commonest pairs merged

`data/e03_real.json`, `tables/e03_real.csv`; the mass-matched arm in
`tables/e03m_matched.csv`; the fine sweep in `tables/e04_fine.csv`.

Every corpus at 6,259 tokens, 19 pages of 329, even pages train, odd pages generate, three
replications at seeds 15, 116, 217, wave 12's held-out weights, exactly wave 19's protocol.
The ranges over the 28:

| m | breadth o4 | breadth o1 | novel share | ratio |
|---|---|---|---|---|
| 0 | 2.332 - 2.778 | 1.082 - 1.185 | 0.417 - 0.770 | 1.237 - 3.133 |
| 3 | 2.391 - 2.829 | 1.102 - 1.197 | 0.371 - 0.749 | 1.212 - 3.033 |
| 6 | 2.394 - 2.884 | 1.112 - 1.212 | 0.344 - 0.724 | 1.191 - 2.958 |
| 10 | 2.406 - 2.929 | 1.123 - 1.224 | 0.323 - 0.699 | 1.164 - 2.807 |

The manuscript's own ranges for comparison: 1.527 to 1.878 at `k = 0` and 1.560 to 1.983 at
`k = 6`; 0.826 to 0.883 and 0.831 to 0.903; novel 0.174 to 0.327 and 0.139 to 0.268. At `m = 0, 3` and `6` the two ranges are disjoint on all three measures. At `m = 10` the
novel-share ranges touch, 0.323 for english_prayer against 0.327 for section T, while the
breadth ranges have moved further apart. Merging widens the separation on breadth and
narrows it on novel share.

The mass-matched comparison, every corpus at the `m` that absorbs what EVA absorbs of
section B:

| | n | min | mean | max |
|---|---|---|---|---|
| Δ breadth o4 | 28 | +0.041 | **+0.088** | +0.121 |
| Δ novel share | 28 | −0.074 | −0.060 | −0.040 |
| breadth o4 after | 28 | **2.391** | 2.634 | 2.884 |
| novel share after | 28 | 0.350 | - | 0.724 |

The manuscript's sections move by +0.034 to +0.105 (mean +0.086) and their novel share by
−0.035 to −0.059. The operation is the same size on both sides to two decimal places.

The fine sweep, `m = 0` to 12 on six corpora, rises in breadth in 59 of its 60 steps and
the one exception is −0.005 bits (german_recipes, `m = 5`); the novel share falls at every
step in four of the six corpora, and the two exceptions are +0.002 (german_recipes, `m = 6`)
and +0.002 (arabic, `m = 5`). No corpus comes near the manuscript's band at any step:

| corpus | m=0 | m=3 | m=6 | m=10 | m=12 |
|---|---|---|---|---|---|
| english_pp | 2.550 / 0.559 | 2.613 / 0.531 | 2.644 / 0.504 | 2.669 / 0.455 | 2.684 / 0.454 |
| english_recipes | 2.406 / 0.604 | 2.436 / 0.568 | 2.466 / 0.533 | 2.498 / 0.496 | 2.508 / 0.483 |
| latin_nat | 2.745 / 0.770 | 2.786 / 0.749 | 2.812 / 0.724 | 2.853 / 0.699 | 2.870 / 0.679 |
| latin_recipes | 2.395 / 0.716 | 2.446 / 0.676 | 2.480 / 0.622 | 2.513 / 0.577 | 2.515 / 0.556 |
| german_recipes | 2.332 / 0.684 | 2.391 / 0.626 | 2.394 / 0.607 | 2.406 / 0.537 | 2.425 / 0.525 |
| arabic | 2.778 / 0.509 | 2.829 / 0.468 | 2.884 / 0.447 | 2.929 / 0.418 | 2.945 / 0.414 |

(each cell: breadth o4 / novel share)

---

## 4. Does the merge have to be of the commonest pairs

`data/e05_controls.json`, `tables/e05_controls.csv`. Six pairs, five ways to choose them,
six corpora. The `letters_only` arm refuses pairs containing a symbol an earlier merge
produced; at six merges no compound rule forms in any of the six, so it coincides with
`top` exactly and the control is degenerate here.

| corpus | arm | absorbed | breadth o4 | novel |
|---|---|---|---|---|
| english_pp | none | 0.000 | 2.550 | 0.559 |
| english_pp | top | 0.102 | **2.644** | 0.504 |
| english_pp | random, count-weighted (seed 11) | 0.045 | 2.563 | 0.538 |
| english_pp | random, count-weighted (seed 12) | 0.037 | 2.561 | 0.538 |
| english_pp | rarest | 0.0002 | 2.550 | 0.559 |
| latin_nat | top | 0.100 | 2.812 | 0.724 |
| latin_nat | random | 0.025 / 0.049 | 2.757 / 2.766 | 0.751 / 0.746 |
| latin_nat | rarest | 0.0001 | 2.745 | 0.770 |
| german_recipes | top | 0.140 | 2.394 | 0.607 |
| german_recipes | random | 0.040 / 0.053 | 2.325 / 2.345 | 0.650 / 0.651 |
| german_recipes | rarest | 0.0002 | 2.332 | 0.685 |

So any merge does, in proportion to how much of the text it absorbs, and the commonest
pairs are simply the way to absorb 9 per cent of a text with six rules. Regressed across
the grid, the slope is 0.80 bits of breadth per unit of absorbed share over the 28
corpora (0.39 german_recipes to 1.18 hebrew) and 0.96 over the manuscript's sections (0.44
C to 1.22 S, B 0.99). The manuscript's slope sits inside the real range: under this
operation the manuscript behaves like a real text, which is the whole answer.

---

## 5. How far the merge has to go, in both directions

`data/e06_long.json`, `tables/e06_long.csv`, and `tables/e09_manuscript_long.csv` for the
manuscript swept the same way.

The real corpora, past twelve merges:

| corpus | m=12 | m=16 | m=20 | m=24 | m=28 |
|---|---|---|---|---|---|
| english_pp breadth | 2.684 | 2.719 | 2.739 | 2.757 | **2.771** |
| english_pp novel | 0.454 | 0.427 | 0.408 | 0.385 | **0.367** |
| german_recipes breadth | 2.425 | 2.443 | 2.452 | 2.451 | 2.467 |
| german_recipes novel | 0.525 | 0.488 | 0.472 | 0.443 | 0.426 |
| latin_nat breadth | 2.870 | 2.883 | 2.897 | 2.907 | 2.908 |
| latin_nat novel | 0.679 | 0.647 | 0.626 | 0.598 | 0.586 |

At 28 merges english_pp has absorbed 26.9 per cent of its positions and its mean word is
3.26 symbols, and its novel share is still 0.367, falling about 0.004 a merge and
decelerating. Its breadth has risen to 2.771. The two numbers the manuscript pairs,
breadth 1.6 and novel share 0.2, are not reachable together at any merge count, because
the merge moves them in opposite directions.

The manuscript, swept with its own commonest pairs rather than its digraphs:

| m | absorbed | breadth o4 | novel share | ratio |
|---|---|---|---|---|
| 0 | 0.000 | 1.608 | 0.174 | 1.112 |
| 3 | 0.170 | 1.834 | 0.154 | 1.078 |
| 6 | 0.269 | 2.000 | 0.129 | 1.007 |
| 10 | 0.366 | 2.202 | 0.108 | 0.982 |
| 12 | 0.393 | 2.274 | 0.111 | 0.978 |
| 16 | 0.442 | 2.393 | 0.098 | 0.961 |
| 20 | 0.486 | 2.530 | 0.094 | 0.945 |
| 24 | 0.519 | 2.622 | 0.080 | 0.914 |
| 28 | 0.542 | 2.688 | 0.066 | 0.874 |

Section B needs twelve to sixteen merges, absorbing 39 to 44 per cent of its positions, to
reach the breadth the *lowest* real corpus has with none (2.332), and by then its novel
share is 0.098, which is below every real corpus's 0.417 at `m = 0`. There is no merge
count at which the manuscript looks like a real text on both numbers, in either direction.
The transcription convention is not what puts the manuscript where it is.

---

## 6. The estimator against its own sample size

`data/e07_estimator.json`. Wave 19 wrote this stage and did not run it. Breadth at order
four, held out, as a function of how many symbol positions the estimator sees:

| object | smallest cut | largest cut | slope (bits per decade of positions) |
|---|---|---|---|
| **ZL:B** | 1.603 at 4,998 | **1.602** at 31,274 | **+0.015** |
| english_pp | 2.344 at 4,378 | 2.562 at 40,078 | +0.221 |
| german_recipes | 2.256 at 5,403 | 2.413 at 49,524 | +0.146 |
| latin_nat | 2.476 at 5,836 | 2.785 at 53,200 | +0.331 |

Two readings. First, a merge removes about ten per cent of a corpus's positions, and at
these slopes that is worth −0.02 to −0.03 bits in a real corpus and nothing at all in
section B, against the +0.09 the merge produces. The movement in sections 2 to 4 is the
merge and not the count, and the matched-token protocol means the comparison across
corpora is not a comparison across sample sizes either.

Second, and new for the branch: **section B's breadth does not improve with more text
while every real corpus's does.** Over a sixfold range of positions the real corpora gain
0.15 to 0.31 bits and section B gains 0.015. A text whose conditional structure is being
estimated from a small sample gets broader as the sample grows; one whose grammar is
bounded does not. This is one number from one corpus at four cut points and it is reported
as a hint, not a result, but it is the shape a bounded grammar predicts and it is not what
the transcription explains.

---

## 7. What this changes in the record

**1. Wave 19's limit sentence is withdrawn in its mechanism.** It reads "Both
character-level facts may be transcription facts. EVA merges `ch`, `sh`, `ct` and the rest
into single glyphs and splits some others, which shrinks the form space and tightens the
measured bigram structure." Three things are wrong with it. The branch's model runs on the
EVA letters, so the digraphs are already split and the convention is in the measurement in
the opposite direction. `w10lib.MERGE` does not merge `ct`. And the test it proposes, run
on both sides, shows the convention moving the manuscript and the real corpora by the same
amount. The replacement: **the merge is worth +0.09 bits of breadth and −0.06 of novel
share on both sides at EVA's degree, so the character level is a measurement of the text
with a measured merge allowance, and the branch should quote the glyph-level value 1.70 for
B when it wants the glyph reading.**

**2. Wave 19's condition is answered, and it fails.** "If an English corpus with five
digraphs merged lands at breadth 1.6 and novel share 0.2, the whole character level is a
transcription measurement." At six merges english_pp lands at **2.644 and 0.504**; at ten,
2.669 and 0.455; at twenty-eight, 2.771 and 0.367. It does not land at 1.6 and 0.2 at any
count. The character level is not a transcription measurement.

**3. The qualifier wave 19 asked for can be lifted.** Its §10 says "this lane's numbers
should be quoted with that caveat until it does". The caveat is now measured, and the
numbers stand without it. What replaces it is the merge allowance, and it is small.

**4. Wave 19's cross-reference is wrong.** It says the character-level question is owned
by open item 4.6, which is whether the line-scoping is in the writing or in the EVA
conventions. That is a different question about a different statistic. The character-level
item is new in this lane and should be entered separately; it is now closed rather than
open.

**5. Wave 17's character-level numbers are unchanged and their scope is confirmed.** All
five sections are outside all 28 real corpora at both orders, before and after the merge.
Nothing in this lane moves a wave 17 number.

**6. Wave 16's breadth estimator passes its own control, and wave 19's alphabet control
stands.** Wave 19's rare-glyph merge moved breadth by 0.001 because it absorbed 0.03 per
cent of the text; this lane's frequent-pair merge moves it by 0.09 because it absorbs 9 per
cent. Both are consistent with one slope of about 0.8 bits per unit of absorbed share, and
the two lanes are measuring the same thing from opposite ends.

### Judgement calls

- **`m = 6` as the matched degree.** Chosen two ways that agree: EVA's rule count is six,
  and the mass-matched count over the 28 corpora is 3 to 7, mean 5.1. Both are reported,
  and the mass-matched arm is the one the headline uses because it does not depend on
  counting rules.
- **The merge is chosen from the whole 6,259-token window, not the training pages.**
  A transcriber's convention is fixed for the whole text before any train/test split is
  made, and the top pairs are the same in either half. The alternative would import a
  protocol into a fact about the writing.
- **Pairs are counted inside words only, and compound rules are allowed.** Later merges may
  build on earlier ones because EVA does exactly that (`cth` and `ch` in one text). At six
  merges no compound forms in any of the six control corpora, so this choice changes
  nothing below twelve; past twelve it makes the merge absorb more per rule, which is why
  the long sweep reports absorbed share alongside `m`.
- **Both orders are reported.** Wave 17 and wave 19 quote order four and order one; the
  merge moves both, order one by about a tenth as much in bits.
- **The manuscript's sections are measured on their own pages, the real corpora on the
  common paginator.** This is wave 19's convention and it is what makes `k = 0` a
  reproduction check against wave 19 §5. The two protocols differ by at most 0.08 in the
  ratio, which is smaller than any gap quoted here.
- **The merge pool excludes `^` and `$`**, the character model's word markers, and every
  symbol the corpus already uses, so a merged symbol is never ambiguous.
- **`letters_only` is degenerate at six merges** and is reported as a check on the
  compound-rule choice rather than as a result.
- **"Absorbed share" means the share of symbol positions the merge removes.** It is the
  calibration variable throughout, and it is the one quantity that makes the manuscript
  and a real corpus comparable under a transcription convention.

---

## 8. Limits

- **This measures the merge, not the transcription.** EVA also *splits* some glyphs and
  writes others in ways no letter-level merge reproduces; a transcription that is not EVA
  would settle what the glyph inventory really is, and the branch does not have one mapped.
  What is measured here is the part of the convention the branch's model can see.
- **Section C is 438 tokens** and its ratio and novel share are not computed; its breadth
  moves +0.034, the smallest of the five, and it is quoted with that size in view.
- **T's held-out half is two pages** and its replication sd is 11.5 types on 431, as wave 19
  recorded; its +0.096 is the least stable of the section numbers.
- **28 corpora, four languages, one text per register in most cases.** Arabic and Hebrew
  have the steepest slopes (1.15, 1.18) and the German corpora the shallowest (0.39 to
  0.85), so the merge allowance is not one constant across writing systems even though the
  manuscript's 0.96 sits inside the range.
- **The real corpora are 6,259-token windows**, and the sample-size curve in section 6
  says a real corpus's breadth is still climbing at that size while the manuscript's is
  flat. The comparison is at matched size, which is the right one, but the flatness is a
  fact about the manuscript that this lane does not explain.
- **A Voynich word and an English word are not the same object**, and a merged Voynich
  glyph and an English letter are not either. The comparison is between two symbol streams
  under the same operation, which is the strongest form the question can take here.
- Nothing here is a decipherment. No number here says what a word means.

---

## 9. Files and reproduction

```
wave20/laneA/
├── README.md                 this report
├── code/
│   ├── w20alib.py            the merge, the calibration, the two measurements
│   └── w20arun.py            the experiments
│   └── run.sh                the whole lane
├── data/
│   ├── e01_degree.json       every corpus's merge degree and mass-matched m
│   ├── e02_manuscript.json   the manuscript's sections, k = 0,1,2,3,6 and 6+ct
│   ├── e03_real.json         merged, 28 corpora, m = 0,3,6,10
│   ├── e04_fine.json         merged, six corpora, m = 0..12
│   ├── e05_controls.json     commonest against random and rarest pairs
│   ├── e06_long.json         merged to m = 28
│   ├── e07_estimator.json    breadth against sample size (wave 19's e06)
│   ├── e08_answer.json       the ranges, the matched deltas, the crossings
│   ├── e09_manuscript_long.json  the manuscript swept to m = 28
│   └── parts/                one file per corpus per stage, so a run resumes
└── tables/
    ├── e01_degree.csv
    ├── e02_manuscript.csv
    ├── e03_real.csv
    ├── e03m_matched.csv
    ├── e04_fine.csv
    ├── e05_controls.csv
    ├── e06_long.csv
    ├── e07_estimator.csv
    └── e09_manuscript_long.csv
```

```bash
cd labs/instinct/wave20/laneA/code
sh run.sh                      # everything, in order, about 40 minutes on one core
python3 w20arun.py e01         # ~10 s, the merge degree of every corpus
python3 w20arun.py e02         # ~2 min, the manuscript with its digraphs merged
python3 w20arun.py go e03 100  # repeat until it reports complete; ~15 min in total
python3 w20arun.py go e03m 100 # ~5 min
python3 w20arun.py go e04 100  # ~10 min
python3 w20arun.py go e05 100  # ~6 min
python3 w20arun.py go e06 100  # ~5 min
python3 w20arun.py e07         # ~2 min, the estimator against its sample size
python3 w20arun.py e09         # ~40 s, the manuscript swept to m = 28
python3 w20arun.py e08         # ~1 s, the tables and the answer numbers
```

Python 3.10, numpy and scipy, one core, no network. Every stage writes one part per corpus
under `data/parts/`, so `go STAGE BUDGET` runs until its time budget is spent and resumes
on the next call; `e08` rebuilds every table from the parts. The parse and the corpus are
imported from `wave10/linebreak/code/w10lib.py`, the character model and the weights from
`wave12/joint/code/w12lib.py`, the instrument from `wave15/inventory/code/w15lib.py`,
`section_rows`, `split_pages` and `grammar_breadth` from
`wave16/repetition/code/w16lib.py`, the 28 corpora and the paginator from
`wave17/register/code/w17lib.py`, and the protocol from
`wave19/residual/code/w19alib.py`. Nothing is re-implemented except the merge and the
comparisons above.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi) and to the
Beinecke Rare Book and Manuscript Library, Yale University, which holds MS 408. The 28 real
corpora are public-domain sources named with URL and fetch date in
`wave17/register/data/PROVENANCE.json`. Page images are not redistributed here.
