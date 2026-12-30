# Wave 15 lane B: the serial correlation of line lengths

One lane, one question. Wave 11 measured corr(length[i], length[i+1]) = 0.344
against a within-page shuffle null of 0.221, z 7.8, and found that no generator in
the branch produces it. That number has been carried as the branch's only
surviving planning signature: "the writer's line lengths come in runs". This lane
decomposes it before explaining it, and the decomposition changes what it is.

Bottom line in seven sentences.

1. **The 0.344 is mostly not a within-page correlation at all.** The pooled
   correlation mixes pairs from pages with different mean widths, so its null is
   not zero but 0.220. The within-page part is **0.111** on ZL3b (null -0.033,
   z 6.4) and 0.113 on IT2a, and 24.5 per cent of the variance of line length is
   between pages.
2. **The within-page part is not one process.** It is **+0.579 in section B**,
   +0.311 in C, +0.169 in H, +0.113 in T and **-0.151 in section S**, and the
   same five values replicate on IT2a (+0.595, +0.361, +0.198, +0.113, -0.168).
   The stars section runs the other way from the biological section.
3. **The lag profile is neither a run nor a drift.** Pooled it reads 0.111,
   0.041, 0.131, 0.068, 0.039, 0.035 for lags 1 to 6, a shape no single process
   makes. Section B decays monotonically (0.579, 0.467, 0.413, 0.346, 0.256,
   0.187) and section S alternates (-0.151, -0.105, +0.103). The pooled shape is
   the mixture of the two, not a property of either.
4. **The paragraph arithmetic explains section S and nothing else.** Paragraphs
   average 3.80 lines in section S and the last line of a paragraph is short
   (6.58 words against 10.05, over 475 paragraphs). A model with a page mean, a
   paragraph mean and a short final line in it, and nothing else, gives -0.166 in
   section S against -0.151 observed. The same model gives -0.057 in section B
   against +0.553, so the paragraph sets a negative floor everywhere and section
   B is 0.6 above it.
5. **What closes that gap is a page-position drift, and it is confined to
   section B.** In B the non-final lines shorten across the page, 9.27 words at
   the top to 7.22 at the bottom, and within a paragraph they shorten by 0.28
   words a line. Section S is flat across the page (11.36 to 10.81) and drops
   only at the paragraph's last line (-0.95 a line, all of it the final line). So
   S is the paragraph and B is the paragraph plus a drift.
6. **Nothing crosses the page boundary.** Last line of a page against first line
   of the next, on within-page-centred lengths, is **-0.013** (null 0.001, z
   -0.1) in words and -0.249 in characters, which is the paragraph's last line
   being short and the next page starting a paragraph, not a continuing process.
   A source with its own line breaks would carry its correlation across the
   boundary; nothing here does.
7. **So the honest answer to the brief's fourth question is narrower than the
   brief allows.** There is no general run structure of line lengths, and no
   evidence of a source with its own breaks. What there is, is one section whose
   lines shorten down the page and reset at it, which is a layout property of that
   section, plus a paragraph-final short line everywhere that is arithmetic.

Nothing here is a decipherment. No number here says what a word means.

---

## 1. The instrument, and the check that it is the same one

The parse, the corpus, the class cut, the widths, the MI with its permutation null
and the hazard are **imported from wave 10's library**, and the corpus is the
branch's own: Currier B prose, 82 pages, 2,467 lines, 23,143 tokens, 4,823 types,
475 paragraphs, mean 9.38 words per line, sd 2.68. IT2a gives 82 pages, 2,466
lines, 22,822 tokens. Every number that also exists in wave 10 or wave 11
reproduces: pooled r1 0.344 and its null 0.220 are wave 11's 0.344 and 0.221, and
the mean and sd of line length are wave 10's 9.38 and 2.68.

Three things are added to the instrument, all in `code/w15lib.py`.

**Page-centred and group-centred series.** Every correlation in this lane is
computed twice: pooled over all within-page pairs, which is wave 11's statistic,
and on lengths with the page mean removed. The two differ because the pooled
version mixes the between-page variance into the numerator, and the shuffle null
reproduces exactly that: shuffling within a page leaves each page's mean where it
was, so the null of the pooled statistic is the between-page share of the
variance, not zero.

**The successive-difference estimator.** For the within-group autocorrelation
itself the lane uses rho = 1 - E[(x[i+lag]-x[i])^2] / (2 var_w), which is unbiased
at zero for a stationary process and carries no centring bias. It is quoted
alongside the centred correlation wherever the two could be confused.

**Paragraph bookkeeping.** IVTFF's `<%>` and `<$>` tags give 475 paragraphs. A new
paragraph starts at a `<%>` tag, and also at a page start, which is where the
transcription drops one. Paragraph length, position in paragraph and
paragraph-final status are carried on every line.

## 2. What the 0.344 is made of

| | ZL3b words | ZL3b chars | IT2a words | IT2a chars |
|---|---|---|---|---|
| pooled r1 | **0.344** | 0.380 | 0.340 | 0.382 |
| pooled shuffle null | 0.220 | 0.280 | 0.209 | 0.281 |
| pooled z | 7.2 | 5.9 | 7.8 | 6.2 |
| within-page r1 | **0.111** | 0.055 | 0.113 | 0.058 |
| within-page null | -0.033 | -0.032 | -0.033 | -0.032 |
| within-page z | 6.4 | 3.7 | 6.9 | 4.0 |
| rho, successive difference | 0.175 | 0.162 | 0.182 | 0.164 |

and the variance of line length splits three ways:

| | words | chars |
|---|---|---|
| between pages | **24.5%** | 30.3% |
| between paragraphs, within page | 17.4% | 17.4% |
| within paragraphs | 58.1% | 52.3% |

Read the null column: 0.220 is not a null of zero, it is the between-page share
of the variance appearing in the pooled statistic. The within-page correlation the
branch has been quoting as 0.344 is 0.111. Both are real (z 6.4 and z 7.2 against
their own nulls), but they are different facts, and the larger one is about pages,
not about runs of lines.

The paragraph means are real too: their variance is 2.462 against 1.212 expected
from sampling noise alone, so paragraphs differ in mean length by about 1.1 words
beyond what their own line-to-line scatter would produce.

## 3. The lag profile: not a run, not an alternation, not a drift

Page-centred correlation at lags 1 to 6, words:

| scope | n lines | lag1 | lag2 | lag3 | lag4 | lag5 | lag6 |
|---|---|---|---|---|---|---|---|
| ZL pooled | 2,467 | 0.111 | 0.041 | **0.131** | 0.068 | 0.039 | 0.035 |
| ZL section B | 745 | **0.579** | 0.467 | 0.413 | 0.346 | 0.256 | 0.187 |
| ZL section S | 1,084 | **-0.151** | -0.105 | 0.103 | 0.009 | 0.001 | 0.045 |
| ZL section H | 377 | 0.169 | -0.015 | -0.046 | 0.075 | -0.079 | -0.208 |
| IT2a pooled | 2,466 | 0.113 | 0.043 | 0.131 | 0.072 | 0.046 | 0.030 |
| IT2a section B | 745 | 0.595 | 0.478 | 0.412 | 0.349 | 0.272 | 0.201 |
| IT2a section S | 1,083 | -0.168 | -0.108 | 0.113 | 0.015 | 0.023 | 0.033 |

The pooled profile rises from lag 2 to lag 3, which no memory process does. The
per-section profiles are monotone and ordinary: B decays smoothly from 0.579, S
alternates from -0.151. The pooled shape is what the mixture gives, and the
mixture is weighted by line count, so section S (1,084 lines) nearly cancels
section B (745 lines) at lag 1 and lets B's decay through at lag 3.

Section-level z, against a within-section, within-page shuffle:

| section | pages | lines | mean words | acf1 | z | paragraphs/page | lines/paragraph |
|---|---|---|---|---|---|---|---|
| B | 19 | 745 | 8.40 | **+0.579** | +14.1 | 4.5 | **8.66** |
| C | 3 | 63 | 6.95 | +0.311 | +3.1 | 3.7 | 5.73 |
| H | 32 | 377 | 9.22 | +0.169 | +4.8 | 2.1 | 5.71 |
| T | 5 | 198 | 10.51 | +0.113 | +1.9 | 5.4 | 7.33 |
| S | 23 | 1,084 | 10.05 | **-0.151** | -4.3 | 12.4 | **3.80** |

The sign of the correlation tracks the paragraph length, not the section's name:
B has the longest paragraphs and the strongest positive correlation, S has the
shortest and a negative one. Section C is three pages and its z of 3.1 should not
be leaned on; B and S are large enough to carry the claim and both replicate on
the second transcription.

## 4. The paragraph, and what it does to the sign

**The last line of a paragraph is short.** 6.58 words over 475 paragraph-final
lines against 10.05 over 1,992 others, and the same gap inside every section
(B 6.23 against 8.68, S 6.89 against 11.17, H 5.95 against 9.91). This is not a
planning decision that needs explaining: a break forced at a paragraph end leaves
whatever the last line happened to get, and a remainder is short on average.

**That single fact sets a negative floor.** Take a page whose paragraphs are 3.8
lines: the short final line is a large negative deviation, its neighbours are
positive deviations, and the lag-1 pairs that involve it outvote the rest. Simulate
nothing but a page mean, a paragraph mean, a short final line and iid noise, on the
real page and paragraph structure, and section S comes out at **-0.166** against
-0.151 observed. The same model on section B comes out at **-0.057** against
+0.553 observed on the same centring. So the paragraph is the whole of section S
and a fifth of the way to nothing in section B, and the pooled model gives -0.124
against +0.111 observed. Whatever makes section B positive is not the paragraph.

**The paragraph mean is not the whole of it.** Removing each paragraph's mean and
correlating what is left gives, at lag 1: section B **+0.307** (permutation null
-0.125, z 9.2), H +0.190 (z 7.9), S -0.291 (null -0.364, z 3.2), C -0.002, T
+0.010, and pooled -0.019 (null -0.262, z 12.9). The null is strongly negative
here because a permutation inside a paragraph of length k cannot avoid the
centring constraint, so the comparison to make is to the null, not to zero. Read
that way section B keeps a genuine line-to-line memory after its paragraph mean is
gone, and section S's negative value is the final line again, not memory.

## 5. The drift, and where it lives

| section | non-final lines, mean words by decile of the page | within-paragraph slope |
|---|---|---|
| B | 9.27 9.60 9.59 9.42 8.54 8.85 8.58 7.92 7.38 7.22 | -0.28 |
| S | 11.36 11.18 11.11 11.55 11.24 11.24 11.01 11.05 11.06 10.81 | -0.95 |
| H | 9.87 10.36 10.44 9.85 9.52 10.14 9.89 9.89 9.20 - | -0.69 |

Section B's lines shorten across the page by two words from top to bottom, and the
shortening is in non-final lines, so it is not the paragraph ends. Section S is
flat across the page to within half a word and its whole within-paragraph slope is
the final line. So the page-position drift the brief asks about exists, and it
exists in one section. In B the page is behaving like a container the writer was
running out of; in S the page is not a container at all, the entry is.

## 6. The ladder: what each ingredient contributes

Four models of the length sequence, simulated 200 times each on the real page and
paragraph structure, scored on the same statistics as the corpus. M0 has the page
mean and iid noise. M1 adds a paragraph mean drawn from the observed spread. M2
adds the observed position-in-paragraph profile. M3 adds an AR(1) within the
paragraph, with phi fitted to the observed page-centred lag 1.

| | acf1 | acf2 | acf3 | pooled r1 | cross-page | para-centred acf1 | sd |
|---|---|---|---|---|---|---|---|
| **observed** | **0.111** | **0.041** | **0.131** | **0.344** | **-0.013** | -0.019 | 2.682 |
| M0 page + iid | -0.032 | -0.032 | -0.032 | 0.332 | -0.011 | -0.211 | 2.312 |
| M1 + paragraph mean | -0.033 | -0.029 | -0.030 | 0.254 | -0.005 | -0.215 | 2.615 |
| M2 + position profile | 0.000 | -0.046 | -0.033 | 0.300 | -0.000 | -0.151 | 2.767 |
| M3 + AR(1), phi 0.25 | **0.120** | -0.031 | -0.039 | 0.394 | 0.005 | **-0.035** | 2.755 |

Three readings.

**The pooled r1 is not evidence of anything line-level.** M0, which has no serial
structure at all inside a page, reproduces 0.332 of the observed 0.344. The pooled
statistic is the between-page variance and it is there in a model with no memory.

**No model gets lag 3.** Every model sits at -0.03 to -0.05 where the corpus has
+0.131, and that is the point of section 3: lag 3 is not a memory parameter, it is
where the section mixture peaks. A single-process model cannot have it, whatever
its parameters, and the ladder is the demonstration.

**The within-page number is reachable and the paragraph is not what reaches it.**
M3 with phi 0.25 matches acf1 (0.120 against 0.111) and the paragraph-centred
residual (-0.035 against -0.019), which says a within-paragraph AR(1) of about
0.25 is a sufficient description of the pooled within-page correlation. Section 3
says what that parameter is made of in the two large sections: about 0.6 of drift
in B and about 0 in S.

## 7. The mechanisms, as generators

Seven procedures over the real token stream, each breaking at paragraph ends and
placing its breaks inside the paragraph. Each is given one free parameter, tuned so
that its mean characters per line matches the corpus's 47.7, and is run twice. The
scoreboard is the branch's plus the serial statistics.

| procedure | acf1 | acf2 | acf3 | cross-page | char cv | token sd | `-m` at line end | class | coverage |
|---|---|---|---|---|---|---|---|---|---|
| **REAL** | **0.111** | **0.041** | **0.131** | **-0.013** | **0.277** | **2.68** | **0.181** | **803** | **0.518** |
| exchangeable breaks | 0.111 | 0.041 | 0.131 | -0.013 | 0.277 | 2.68 | 0.181 | 803 | 0.518 |
| fill to a page capacity | -0.085 | -0.119 | -0.039 | -0.114 | 0.265 | 2.61 | 0.063 | 553 | 0.247 |
| re-estimate from the last line | 0.083 | 0.089 | 0.137 | 0.081 | 0.395 | 3.45 | 0.039 | 502 | 0.216 |
| AR(1) page budget, phi 0.5 | -0.137 | -0.104 | 0.003 | 0.048 | 0.328 | 2.81 | 0.043 | 495 | 0.218 |
| squeeze, linear down the page | -0.136 | -0.144 | 0.008 | -0.029 | 0.415 | 3.55 | 0.030 | 468 | 0.207 |
| paragraph target | **0.173** | 0.126 | 0.113 | 0.059 | 0.291 | 2.45 | 0.047 | 543 | 0.237 |
| source: Latin confessions | -0.158 | 0.034 | -0.044 | -0.162 | 0.727 | 6.77 | 0.033 | 483 | 0.208 |
| source: English prose | -0.182 | -0.024 | -0.038 | -0.160 | 0.653 | 6.07 | 0.034 | 536 | 0.235 |

Read the table by column.

**The exchangeable row is a control, not a procedure.** It keeps each page's own
line lengths in place and shuffles which words get them inside each paragraph, so
it reproduces the length sequence, and therefore the acf, exactly. That is worth
having: it says the serial correlation is a property of the length sequence and
not of which words land at which line end. Everything word-level collapses under
the same shuffle, the `-m` share from 0.181 to 0.022 and the class from 803 at
0.518 coverage to 461 at 0.199, which reproduces wave 11's exchangeable row
(0.028 and 474 at 0.204). The two facts are separate.

**No procedure reproduces the profile, and the two that come closest fail in
opposite ways.** The paragraph-target procedure gets a positive profile (0.173,
0.126, 0.113) with the right width spread (cv 0.291, sd 2.45) but overshoots lag 1
and undershoots lag 3. Re-estimating from the last line gets 0.083, 0.089, 0.137
and pays for it with a width distribution twice too wide (cv 0.395, sd 3.45).

**Three of them are refuted on lag 1 alone.** Fill, the AR budget and the squeeze
all come out negative (-0.085, -0.137, -0.136), because in a generator that
breaks at a capacity the paragraph's last line is a remainder and the remainder
produces the negative floor of section 4. A filling or squeezing writer is
therefore excluded as the account of the pooled number, not by its width
distribution but by the sign of its serial correlation.

**The source mechanism is excluded by two columns.** Transplanting line lengths
from a real text gives the wrong width distribution by a factor of two and a half
(cv 0.653 to 0.727 against 0.277) and a cross-page correlation of -0.16, because a
real text's breaks do not stop at this corpus's paragraphs. Section 8 gives the
independent test.

**None of them carries the `-m` law.** They are length procedures and the law is a
form rule; the best is 0.063 and the paragraph target gets 0.047 against 0.181.
Adding a three-word backoff to the nearest `-m` word at the cut made it worse
(0.018), which is a negative result about the crude rule and not about the law:
wave 10's form-conditioned hazard carries the law at 0.180 while sitting at an
acf of 0.00. The two facts are independent, which is the useful part: a procedure
that gets the law does not get the correlation, and no procedure that gets the
correlation gets the law.

## 8. The sharp test: does anything cross the page boundary?

| | ZL words | ZL chars | IT2a words | IT2a chars |
|---|---|---|---|---|
| last line of page i against first of page i+1 | **-0.013** | -0.249 | 0.049 | -0.239 |
| null, pages paired at random | 0.001 | -0.002 | 0.001 | -0.002 |
| z | -0.1 | -2.2 | 0.4 | -2.1 |
| page mean against next page mean | 0.112 | **0.260** | 0.094 | 0.259 |
| z | 1.1 | **2.5** | 1.0 | 2.5 |

**The line-to-line process does not cross the boundary.** On words, where the
measure is not noisy, the cross-page correlation is -0.013 with a null of 0.001,
and 81 page boundaries put the standard error at about 0.11, so anything larger
than 0.2 would have shown. On characters it is -0.249, and that is the paragraph
again: the last line of a page is usually a paragraph's last line and short, and
the first line of the next page starts a paragraph and is long. A negative
crossing is the signature of a reset, not of a continuation.

**The one signal that does cross is the page's mean width.** Adjacent pages have
correlated mean characters per line (0.260, z 2.5 on both transcriptions), while
their mean word counts are only weakly correlated (0.112, z 1.1). So there is a
slower process at the page scale, in width rather than in words, and it is a hint
and not a result: n = 81, it does not replicate on the word measure, and this lane
did not find what carries it. It is on the open list below.

**So the two readings the brief proposed separate cleanly.** A process that
restarts at the page (filling, squeezing, re-estimating a budget) predicts zero or
negative crossing, and that is what is observed. A source with its own line breaks
predicts the source's own serial correlation to continue across the boundary, and
it does not: the two source generators give -0.16 across the boundary, against
-0.013 observed.

## 9. What it implies

**For the branch's claim.** "The writer's line lengths come in runs" is
withdrawn in that form. What stands is narrower and is measured on two
transcriptions: in section B, lines shorten down the page (9.27 to 7.22 words),
reset at the page, and carry a within-paragraph memory of about 0.3 after the
paragraph mean is removed; in section S, lengths are set by the entry and the page
is not a container at all. The pooled number the branch has been quoting, 0.344
against 0.221, is a between-page variance and a section mixture, and a model with
no serial structure inside a page reproduces 0.332 of it.

**For the page as a composition unit.** Wave 10 found the page to be a marked
composition unit and this lane does not contradict it, but the line lengths do not
carry it: nothing crosses the boundary in words, and the only page-scale signal is
a weak correlation of mean width between adjacent pages. If the page is a unit,
the evidence for it is elsewhere, in the break rules, not in the widths.

**For the source question.** A writer copying a source with its own line breaks
would carry that source's serial correlation across his own page boundaries. The
crossing is -0.013 in words, and a transplant of real line lengths from two real
corpora gives -0.16. That is evidence against the source's breaks surviving into
this manuscript, and it is consistent with wave 10's finding that the break
placement carries the writer's own form preferences (`-m` ×6.9, gallows ahead
×3.4).

**For the space-management question.** In section B the answer is yes: the lines
shorten toward the bottom of the page and start long again on the next one, which
is a writer managing a finite space. In section S the answer is no, and the two
sections are 19 and 23 pages, so neither reading generalises to the manuscript.

**What remains open, with its number.** The page-mean width correlation of 0.260
(z 2.5, n 81) does cross page boundaries and nothing in this lane explains it; it
is the one surviving page-scale serial signal and it does not appear in the word
counts. And section B's within-paragraph memory of 0.307 is described, not
explained: no generator in section 7 produces it in a section with B's paragraph
lengths.

## 10. Currier A, and the second transcription

Currier A was never fitted by any generator in the branch, and its sections are
not B's. Measured the same way:

| | pages | lines | pooled r1 | within-page r1 | null | z | cross-page |
|---|---|---|---|---|---|---|---|
| ZL3b A | 114 | 1,557 | 0.709 | **0.152** | -0.077 | 9.0 | -0.064 |
| IT2a A | 114 | 1,557 | 0.715 | **0.168** | -0.078 | 8.9 | 0.066 |

The within-page correlation is a little larger on A than on B (0.152 against
0.111) and it is again section-dependent: H +0.32 (1,225 lines), S +0.08 (80), P
-0.04 (224) on ZL3b. A's sections are H, P and S with 234 paragraphs over 1,557
lines, and the pooled r1 of 0.709 says A's pages differ far more from each other
than B's do, which is why its within-page number has to be read, not its pooled
one. The lane did not
take the A sections apart further because three sections over 114 pages is not
enough to carry the same table. What can be said is that the phenomenon is not a
Currier B artefact and that it has the same section-dependence on A.

The B numbers replicate on IT2a throughout: 0.340 against 0.344 pooled, 0.113
against 0.111 within page, the five section values to within 0.05, the cross-page
value to within 0.07, and the lag profile at lags 1 to 6 to within 0.007.

## 11. Limits

- **The paragraph tags are the transcription's.** 475 `<%>` and 475 `<$>` in
  Currier B. If a paragraph start is missed, the paragraph bookkeeping is wrong for
  that stretch and section 4's floor moves. The section results do not depend on
  the tags and the section S reproduction does, so this is the number to re-check
  against a second tagging if one exists.
- **Sections are the illustration labels** (`$I=`), which is what the branch uses
  everywhere. They are a proxy for the manuscript's own section structure and this
  lane did not test whether a finer cut would move the five values.
- **The generators are seven named procedures, not a search.** Each was given one
  free parameter and tuned on the mean width only. A different parameterisation of
  any of them would move its row, and the two that come closest to the profile are
  the two that were designed to.
- **The source mechanism uses two real corpora.** Latin confessions and English
  prose are enough to show the width distribution is wrong by a factor of two and
  a half, and not enough to say anything about a source of the manuscript's own
  kind, which nobody has.
- **The page-mean width correlation is n = 81.** It is reported as a hint, with
  its z, and it is the one place in this lane where a real effect could be sitting
  under a measure that is too noisy to call.
- Nothing here is a decipherment.

## 12. Files and reproduction

```
wave15/linelength/
├── README.md                    this report
├── code/
│   ├── w15lib.py                corpus with paragraphs, serial statistics, ladder, generators
│   └── w15run.py                the experiments, e01 to e07 and e05b
├── data/
│   ├── e01_descriptives.json    §2: pooled and within-page, variance decomposition
│   ├── e02_lagprofile.json      §3: lag profiles, pooled and per section
│   ├── e03_paragraph.json       §4: paragraph profile, final line, per section
│   ├── e04_crosspage.json       §8: cross-page and page-mean serial correlation
│   ├── e05_ladder.json          §6: the four models
│   ├── e05b_pulse.json          §4: the paragraph-arithmetic model, per section
│   ├── e06_mechanisms.json      §7: the seven procedures
│   └── e07_currierA.json        §10: Currier A, both transcriptions
└── tables/
    ├── lag_profile.csv          §3
    └── mechanisms.csv           §7
```

Run with `python3 code/w15run.py` (all experiments) or `python3 code/w15run.py e02`
(one). Offline, python3 plus numpy and scipy; the parse, corpus, class cut, widths,
MI and hazard are imported from wave 10's library, and the real corpora used by the
source mechanism from the branch's own files.
