# Wave 4: a generator built only from the laws that survived, and its honest gap

Wave 4 takes the branch's own open item number one and answers it. A generator was
built from the rules that survived verification, with **every parameter measured from
the training corpus and no tuning loop at all**. It was then scored on the branch's own
metrics and on the branch's own 15-feature discriminative test, against the real text and
against a Latin control run through the identical code.

Bottom line, in three sentences:

1. In sample, the rule-built generator reproduces 23 of the 30 tracked statistics within
   about 10 per cent, and scores **AUC 0.668 +/- 0.025** on the branch's test, against
   **0.608 +/- 0.030** for the tuned round-11 corpus scored by the same code. So thirteen
   rounds of tuning still buy about 0.06 of AUC over a generator with no tuning.
2. Held out by quire, the same generator scores **0.543 +/- 0.041**, near the test's
   floor (0.493 +/- 0.033), but its global type inventory falls **18 per cent short**.
   The per-page discriminator cannot see that deficit. The largest honest gap is
   therefore invisible to the test the branch has been using.
3. The Latin control, built by the same code from Caesar, scores **0.631 +/- 0.040**.
   A word-table generator of this family is about as distinguishable on a language we
   know as it is on Voynich, so the residual is a property of the generator family, not
   evidence about the manuscript.

The metric that gives the generator away is **frequency concentration**, not the
arrangement laws: top-10 share 13.3 against 14.7, page maximum word count 10.0 against
11.3, count dispersion 0.590 AUC. Boundary mutual information, the `-y` then `qo-` sandhi
and the lag-1 repeat rate are reproduced, because they are what the rules encode.

---

## 1. Method

### 1.1 Corpus and parse

Currier B prose only (the 83 B pages, paragraph loci), from `data/ZL3b-n.txt`, with the
corrected IVTFF parse: `<->` and `<~>` are word separators, applied **before** inline
tags are dropped. Section, quire, hand and Currier language come from each page's own
header and `#` comment lines. IT2a is used as the second transcription, with page
metadata carried across by page id because IT2a has no Currier comment lines.

The parse reproduces the branch's published figures, which is the check that it is the
same corpus:

| quantity | this parse | branch |
|---|---|---|
| tokens, all loci | 38,982 | 38,982 |
| types, all loci | 8,163 | 8,163 |
| `daiin`, all loci | 849 | 849 |
| tokens, Currier B prose | 23,143 | 23,120 |
| types, Currier B prose | 4,823 | 4,810 |
| `daiin`, Currier B prose | 305 | 305 |
| MPD corpus, B prose | 0.8196 | 0.820 |
| MPD per page, B prose | 0.6156 | 0.616 |

One correction to the branch's own record: `generator/metrics/REAL_PINNED.json` still
carries `MPD_corpus` 0.7815 and `MPD_page` 0.5411. Those are the pre-correction numbers.
The corrected values in `labs/instinct/README.md` (0.820 and 0.616) are the right ones,
and an independent implementation reproduces them to three decimals.

### 1.2 The six rules

One algorithm, no knobs. Each parameter is a direct measurement on the training pages;
none was chosen to move a metric.

| rule | what it is | how the parameter is measured |
|---|---|---|
| R1 whole-word table | words are units drawn from the training corpus's own inventory | token frequencies |
| R2 boundary phonotactics | P(first two letters \| final letter of the previous word), smoothed toward the unconditional distribution; a line start uses P(first two letters \| line start) | counts over within-line adjacent pairs |
| R2b self-transition | P(next = w \| previous = w), the sandhi self-compatibility loop | adjacent (w, w) counts, prior at the corpus lag-1 rate |
| R3 line filling | a line has a width budget; a page has its own margin; a stopping hazard decides when the line closes; the last word's length is drawn from P(length \| last, remaining width) | line-width means and spreads, hazard table by remaining width |
| R4 position-conditioned codebook | line-final words come from P(w \| line-final), mid-line words from P(w \| mid-line), both with a 2 per cent prior toward the global table | the two conditional counts |
| R5 section and register | section-conditioned frequencies; a per-page draw of the register ending's share (`-edy`, identified by the code, not hard-coded); a per-page letter mix | per-section counts, the page distribution of the ending's share, the spread of page letter profiles |
| R6 rare-type inventory | types at or below the hapax band are spent as a fixed multiset, each occurrence used once, instead of being resampled | the rare band's token share of the mid-line positions |

Two variants are reported throughout:

- **G0** uses R1 to R5.
- **G1** adds R6. This is the full rule set.

R5's register ending is *chosen by the code*: for every candidate ending it computes the
spread of the ending's share across pages and takes the maximum. On Voynich it selects
`-edy` (page share sd 0.0857, mean 0.165), which is the branch's own register marker. On
Latin it selects `-um`. That the procedure rediscovers `-edy` without being told is a
check on the procedure, not a result.

The per-page letter-mix spread is the only parameter fitted rather than measured: it is
set so that the generator's mean page-vs-corpus letter TVD equals the corpus's own
(0.1202). Two probe runs and a linear solve. It is a one-parameter moment fit on the
layer's own defining statistic, not a fit to the test.

### 1.3 Scoring

Every number is recomputed by this implementation of the branch's definitions
(`code/vmetrics.py`). The discriminative test is the branch's: 15 page-level features,
logistic regression, five-fold cross-validation grouped by quire, real page against
generated page of the same length. It is repeated over 20 random fold assignments and
reported as mean +/- sd, because a single assignment has a standard deviation near 0.03.
The floor is measured by splitting each real page into two random halves and running the
same test: **0.493 +/- 0.033** on Voynich, **0.509 +/- 0.031** on Latin.

`labs/instinct/generator/corpus/SYNTH11_B_ZL3b-n.txt` was also parsed and scored by this
same code, so the wave-1 to wave-3 numbers and the wave-4 numbers are finally on one
scale.

---

## 2. Result: the in-sample gap

Word table from the whole corpus. Five seeds. Real column is this parse of ZL3b.

| metric | real | G0 (R1-R5) | G1 (R1-R6) |
|---|---|---|---|
| tokens | 23,143 | 23,143 | 23,143 |
| types | 4,823 | 3,426 +/- 14 | 4,817 +/- 2 |
| hapax share | 0.682 | 0.358 +/- 0.011 | 0.762 +/- 0.004 |
| TTR | 0.208 | 0.148 | 0.208 |
| mean word length | 5.086 | 5.198 | 5.124 |
| length sd | 1.779 | 1.884 | 1.821 |
| q-initial share % | 18.01 | 17.93 | 17.43 |
| top-10 share % | 14.69 | 13.92 | 13.26 |
| H1 | 3.860 | 3.860 | 3.867 |
| H2 | 1.931 | 1.940 | 1.953 |
| H2 boundary-inclusive | 2.001 | 2.002 | 2.024 |
| IoC | 0.0767 | 0.0765 | 0.0764 |
| MPD corpus | 0.8196 | 0.8053 | 0.8193 |
| MPD per page | 0.6156 | 0.5915 | 0.6118 |
| boundary MI (bits) | 0.2609 | 0.2538 | 0.2448 |
| `-y` before `qo-` % | 78.10 | 75.92 | 77.16 |
| `-y` before bare `o-` % | 38.04 | 36.55 | 37.60 |
| cross-line `-y` to `qo-` % | 45.10 | 45.30 | 44.73 |
| cross-line `-y` to `o-` % | 39.70 | 44.82 | 46.60 |
| lag-1 repeat % | 0.919 | 0.985 | 1.053 |
| line-fill correlation | -0.221 | -0.152 | -0.150 |
| `daiin` | 305 | 326 | 293 |
| repeated 3-grams | 110 | 29 | 27 |
| glyph variety | 0.9175 | 0.9110 | 0.9160 |
| page H2 mean | 1.744 | 1.759 | 1.763 |
| page H2 sd | 0.125 | 0.149 | 0.174 |
| page max word count | 11.29 | 10.14 | 10.02 |
| page top-3 share | 0.106 | 0.094 | 0.094 |
| page letter TVD | 0.1202 | 0.1209 | 0.1127 |
| pooled-vs-page H1 gap | 0.0675 | 0.0711 | 0.0635 |

Line-final ending rates, P(line-final | token ends with), baseline 0.1066:

| ending | real | G0 | G1 |
|---|---|---|---|
| -am | 0.803 | 0.624 | 0.515 |
| -ry | 0.678 | 0.469 | 0.362 |
| -om | 0.872 | 0.492 | 0.328 |
| -ly | 0.537 | 0.466 | 0.409 |
| -an | 0.286 | 0.188 | 0.209 |
| -ls | 0.471 | 0.402 | 0.273 |

**What reproduces.** The static profile (H1, H2 at both conventions, IoC, MPD corpus and
per page, mean length, TTR, q-share), the sandhi conditional and its cross-line collapse,
the lag-1 repeat rate, the page letter dialects and the pooled-versus-page entropy gap.

**What does not.** Repetition (27 repeated trigrams against 110), line filling (-0.150
against -0.221), frequency concentration (top-10 share 13.3 against 14.7, page maximum
count 10.0 against 11.3), the hapax share under G1 (0.762 against 0.682), the cross-line
`-y` before bare `o-` value, and the six line-final ending rates, which the rules move in
the right direction but only halfway.

**The ending rates are the most informative failure.** Rule R4, a full position-conditioned
codebook, does not reproduce them. The reason is that the measured line-final distribution
and the measured mid-line distribution, each taken separately, still do not compose into
the observed conditional once the last word's length is also constrained by the space left
on the line. Ending choice and space fitting fight each other. A writer who picks a
line-final word by ending alone is a simpler model than the data supports.

---

## 3. Result: the discriminative test

| corpus scored against real Currier B | AUC | sd |
|---|---|---|
| G1, full rule set, in sample | 0.668 | 0.025 |
| G0, no inventory rule, in sample | 0.764 | 0.035 |
| SYNTH11 (round 11, the branch's packaged corpus) | 0.608 | 0.030 |
| G1, quire-held-out generation | 0.543 | 0.041 |
| G0, quire-held-out generation | 0.566 | 0.044 |
| half of a real page against the other half (floor) | 0.493 | 0.033 |

Three things follow.

**Tuning still beats rules.** Round 11, with roughly thirty tuned parameters, scores 0.608
here; the rule-built G1 scores 0.668. The gap is about 0.06 AUC. That is the price of
refusing to tune, and it is smaller than the arc's own round-to-round spread.

**The inventory rule is the single most valuable rule.** Without it the generator misses
1,400 types and the classifier sees it (0.764 against 0.668). With it, the type count,
TTR, MPD and IoC land on the real values.

**Held out, the test nearly fails, and that is the finding.** Generated page by page from
a generator that never saw the page's quire, the corpus scores 0.543, about one standard
deviation above the floor. But that same corpus has **3,951 types against 4,823, 18 per
cent short**: a rare type that appears in a held-out quire cannot be generated, because it
is not in the training table. The per-page classifier is structurally blind to this,
because each page carries only about 190 of those types and the per-page type richness is
preserved. The largest error the codebook hypothesis makes is a corpus-level one, and the
branch's discriminator cannot see corpus-level errors.

This is a measurement about the test, not about the manuscript, and it applies to the
earlier waves too: round 11's AUC 0.726 was reported while its corpus carried 4,473 types
against 4,810.

---

## 4. Result: which metric gives it away

Single-feature AUC on the held-out comparison, ranked. Above 0.5 means the feature
separates real from generated.

| feature | AUC | held-out real vs gen |
|---|---|---|
| H2 boundary-inclusive | 0.686 | 2.001 vs 2.053 |
| top-10 share | 0.651 | 14.69 vs 13.27 |
| length entropy | 0.628 | - |
| MPD per page | 0.608 | 0.616 vs 0.580 |
| H1 over letters | 0.607 | 3.860 vs 3.872 |
| length sd | 0.604 | 1.779 vs 1.838 |
| word-count dispersion | 0.590 | - |
| q-share | 0.575 | 18.01 vs 16.75 |
| TTR | 0.572 | 0.208 vs 0.171 |
| bigrams per character | 0.556 | - |
| mean y per word | 0.547 | - |
| hapax share | 0.510 | 0.682 vs 0.477 |
| lag-1 repeat | 0.507 | 0.919 vs 0.967 |
| mean word length | 0.504 | 5.086 vs 5.062 |
| glyph variety | 0.503 | 0.9175 vs 0.9153 |

The arrangement laws sit at the bottom of that list. Boundary MI, the sandhi conditionals
and the lag-1 repeat rate are the statistics the rules were built to encode, and they come
out right. What is left is **how unevenly the words are used**: the real text spends more
of its tokens on a smaller set of words than a table drawn from it does. Two mechanisms
that would produce that concentration are absent from the surviving rule set:

- repeated multi-word sequences (110 repeated trigrams against 27), which the branch
  measured but never explained;
- a page-level preference for a few words, which is the `page max word count` gap
  (11.3 against 10.0) and which the branch's own closing note already flagged as the
  thing every extra per-page draw made worse.

So the residual that matters is not a missing cipher mechanism. It is **lexical
concentration and phrase reuse**: the writer returns to the same words and the same short
sequences more often than the frequency table predicts.

---

## 5. Result: the Latin control

Caesar, *De Gallicum* books 1 to 8 from the Latin Library, chapter as page and sentence as
line, subsampled to 23,612 tokens so the comparison is size-matched. Same code, same
procedure, including the automatic choice of register ending (it picks `-um`).

| metric | Latin real | Latin G1 |
|---|---|---|
| types | 6,830 | 6,824 |
| TTR | 0.289 | 0.289 |
| H1 | 3.995 | 3.994 |
| H2 | 3.150 | 3.136 |
| IoC | 0.0726 | 0.0725 |
| MPD corpus | 0.3694 | 0.3686 |
| boundary MI | 0.0457 | 0.0493 |
| line-fill correlation | +0.142 | -0.051 |
| repeated 3-grams | 245 | 3.7 |
| page max word count | 4.42 | 3.85 |
| top-10 share | 12.31 | 10.71 |

AUC, Latin G1 0.631 +/- 0.040, Latin G0 0.653, floor 0.509 +/- 0.031.

Three readings.

**The static profile transfers.** The same rules hit a known language's type count, TTR,
entropy, IoC and MPD as well as they hit Voynich's. Nothing here is Voynich-specific
fitting.

**The discriminative test has a floor for this generator family.** A rule-built generator
on Latin is separated at 0.63. Voynich's G1 is separated at 0.668 in sample and 0.543
held out. The Voynich generator is therefore *not more* distinguishable than a Latin one
built the same way, which is what a reader would need in order to treat the residual as
evidence about the manuscript.

**Line filling changes sign.** Latin's real line-fill correlation is **+0.142** (sentence
ends carry longer words), Voynich's is **-0.221**. The rule as implemented, fitting the
last word into the remaining space, produces a negative correlation by construction. It
matches Voynich and fails Latin. So "the writer fills the line" is not a general property
of writing that happens to fit Voynich; it is a Voynich-specific fit, and its sign is
another thing the rules do not explain.

The trigram deficit is general (245 against 3.7 on Latin), which confirms it is a
limitation of the generator family rather than a Voynich anomaly.

---

## 6. Nulls and controls

| null | value |
|---|---|
| i.i.d. draw from the same word table, same line structure: boundary MI | 0.0115 (real 0.2609) |
| same: `-y` before `qo-` / before `o-` | 45.09 / 44.70 (gap 0.4 points; real gap 40.1) |
| same: lag-1 repeat | 0.426 (real 0.919) |
| same: line-fill correlation | -0.021 (real -0.221) |
| within-line shuffle null for the sandhi gap | `qo-` 50.30 +/- 0.73, `o-` 43.01 +/- 0.52, gap 7.3 points |
| MPD against vocabulary size, random subsets of the real types | 0.522 at 1,000 types, 0.764 at 3,000, 0.820 at 4,823 |
| half-page against half-page, the test's floor | 0.493 +/- 0.033 |

The MPD row matters for reading the table: MPD is largely a function of how many types a
corpus has (0.522 at 1,000 types, 0.820 at the full inventory). Any generator that
under-produces types will miss MPD, and any comparison of MPD across corpora of different
type counts is not a comparison of anything else.

---

## 7. A sharper statement of the cross-line collapse

The branch reports the sandhi licence collapsing across a line break from a 40.3 point gap
to 6.0 points. This wave can say why, and it is simpler than a weakened licence.

The share of line-final words that end in `-y` is **0.424**. The observed cross-line value
P(previous line-final word ends `-y` | line-initial word starts `qo-`) is **0.451**. The
two agree to 2.7 points. So at a line break there is no sandhi licence at all: `qo-` is
merely as likely to follow a `-y` as the ordinary line-final vocabulary makes it. The
"collapse" is the base rate of `-y` at line ends, not a diluted rule. That is why a
generator whose line starts use the unconditional first-two-letters distribution
reproduces the collapse (44.7 against 45.1) without any parameter for it.

---

## 8. What this wave withdraws from its own earlier drafts

Recorded here in the branch's own style, because these were wrong on the way:

1. A six-ending multiplicative boost applied only to the closing word does **not**
   reproduce P(line-final | ending). It lands at 0.32 to 0.37 against 0.80 for `-am`,
   because the mid-line table still spends those words at their global rate. The fix was a
   position-conditioned codebook, not a bigger boost.
2. Drawing the line width independently per line does **not** reproduce the line-fill
   correlation (-0.10). The width has a page-level component (page-mean sd 8.2, within-page
   sd 12.2) and has to be drawn as a margin plus per-line noise.
3. A letter-mix spread fitted to the page letter TVD **overshoots** page H2 sd (0.174
   against 0.125). The letter layer alone cannot produce both; the real page dialects must
   be word-level, not letter-level noise. This is the same trade-off the branch's round 16
   hit from the other side.
4. A first pass reported the held-out AUC as 0.48. That number came from letting the
   letter-mix parameter vary by fold, which makes the pooled classifier's direction
   inconsistent across folds. With the parameter fixed once, the held-out figure is
   0.543 +/- 0.041. The 0.48 is withdrawn.
5. The rare-type inventory must persist across the whole corpus. Built per page, the same
   popular rare types are redrawn on every page and the type count falls instead of rising.

---

## 9. What is still open

1. **Lexical concentration.** Real pages concentrate harder on a few words, and real text
   reuses short phrases more, than any rule in the surviving set produces. Nothing here
   explains how the writer chose which words to lean on. This is now the largest residual
   and it is the one the classifier sees.
2. **The line-final ending mechanism.** Ending choice and space fitting interact. The
   position-conditioned codebook moves the rates halfway; the rest is unexplained.
3. **A corpus-level discriminator.** The branch's test is per page and cannot see the
   global type inventory. A held-out generator that is right on every page statistic and
   18 per cent short on the corpus inventory passes it. Any future claim of the form "this
   generator cannot be told apart" needs a corpus-level test as well.
4. **Currier A.** Never fitted. Its sandhi strength is about 49.7 against B's 78.1, and
   this generator only produces B.

Nothing here is a decipherment. No rule in this wave says what any word means. The result
is about which mechanisms a rule-built generator needs, and about what the branch's own
test can and cannot see.

---

## 10. Reproducing

```bash
cd labs/instinct/wave4/code
python3 run_experiments.py all      # every experiment, ~4 minutes, writes ../data/*.json
python3 run_experiments.py insample # one experiment
```

Requirements: Python 3.10, numpy. Transcription files are read from `../../../../data/`.
The Latin control needs Caesar books 1 to 8 from thelatinlibrary.com. The fetched files
(`gall1.html` ... `gall8.html`, public domain) sit in `code/` so the control runs offline.

Files:

- `code/vparse.py` the corrected IVTFF parse.
- `code/vmetrics.py` every metric, with the branch's definitions.
- `code/wave4.py` the generator, the page features, the discriminative test.
- `code/run_experiments.py` the driver.
- `data/e01_real_metrics.json` real ZL3b and IT2a, every metric, side by side.
- `data/e02_nulls.json` i.i.d., shuffle and MPD-scaling nulls.
- `data/e03_insample.json` G0 and G1, five seeds, AUC, floor.
- `data/e04_heldout.json` quire-held-out generation, per fold and pooled.
- `data/e05_latin.json` the Latin control.
- `data/e06_diagnostics.json` per-feature AUC and the pooled gap table.
- `data/e07_r11_reference.json` SYNTH11 scored by this code.
