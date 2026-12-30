# The arrangement layer, formalised

Lane `structure`, branch `instinct-two`. Experiments EXP-45, EXP-46, EXP-49 and the post-hoc
EXP-50. Pre-registration in `PREREGISTRATION.md`, committed before any model was run.
Results in `results/EXP-45.json`, `EXP-46.json`, `EXP-49.json`, `EXP-50.json`.

Scope: `data/ZL3b-n.txt`, `ParseSpec()` default (38,982 tokens, 8,163 types, `daiin` 849),
prose loci only, Currier B page set (87 pages, 23,510 tokens, 4,911 types) for every
comparison. Controls: pinned `latin_caesar` and `italian_dante`, laid into lines with the
manuscript's own line-length distribution. Cross-check on `data/IT2a-n.txt` where a number
moved.

## What the arrangement signal is, in one paragraph

The boundary MI of the manuscript is real: 0.2468 bits within a line against 0.0168 for the
same words shuffled (Z = 186, 1,000 permutations, seed 11). It is not a sparsity artifact.
But it is a *small, concentrated* rule system, not distributed phonotactics: 90 % of it sits
in 17 `(last glyph, first glyph)` cells, and its effective cell count is 16.8, against 78.3
for Latin and 68.7 for Italian measured the same way. Latin's junction information is spread
over ~78 cells at 0.052 bits; the manuscript's is 0.247 bits over ~17. A rule table looks
like this; syntax does not.

## EXP-45: the mechanism

| question | result | verdict |
| --- | --- | --- |
| Is the boundary MI concentrated? | 16.8 effective cells vs 78.3 (Latin), 68.7 (Italian); ratios 0.22 and 0.25 | CONFIRMED (threshold was one third) |
| Is the cross-line collapse a population effect of line-final endings? | P(next starts `qo-` \| this word ends `-y`) is 31.1 % within a line and 13.7 % across a continuing line break, although 42.1 % of lines end on a `-y` word | CONFIRMED boundary effect, not population |
| Is the wall specific to `qo-`? | after a bare `-y` word: `qo-` lift 1.12, but `d-` 1.96, `s-` 1.79, `r-` 1.59 | NOT specific to `qo-` |
| Class-level rule or pair table? | deleting the 50 commonest target pairs (505 tokens) leaves the gap at 37.1 of 40.1 points, 92.5 % | CONFIRMED class-level |
| Residual word-order information | 0.30 bits/word from knowing the previous word type beyond its last glyph and position; Latin 2.60, Italian 1.47 | ABOVE the 0.10 threshold, so the item is reported as missed |

Two things this changes in the shared picture.

**The "`-y` to `qo-` wall" is really a `-dy` / `-ey` / `-edy` wall.** Conditioning on the
bare last glyph understates it and misnames it. By ending class the `qo-` lift is `-dy` 1.98,
`-ey` 1.68, `-ed` 1.67, `-y` 1.12, `-ol` 0.57, `-in` 0.38, `-l` 0.11. The constraint is
carried by a suffix family, and a model that conditions on the final glyph gets the MI but
misplaces the mechanism. This is worth fixing in the coordinator's summary: the published
78.07 / 37.95 contrast is a real measurement of a real effect, but the effect is
morphological, not glyph-level.

**The sandhi is a line-internal device.** It does not merely weaken at a line break; the
conditional falls *below* the corpus baseline (13.7 % against 18.1 % overall). Whatever
produces it operates on the written line, and stops at the line end. That is a strong
constraint on any mechanism: a phonological rule of a spoken language has no reason to care
about a line break, while a table read line by line does.

**The loop claim is half right.** The `-dy` class tops both lists (repeat rate 1.72 %,
`qo-` lift 1.98), so one class does carry both effects. But the rank correlation between
repeat rate and `qo-` lift across ending classes is only 0.35: `-ol`, `-or`, `-al`, `-in`
repeat above average with low `qo-` lifts. Repeats need their own mechanism; they are not a
by-product of the sandhi class.

**The residual is small but not zero.** 0.30 bits/word against Latin's 2.60 on an identical
protocol: 11 % of Latin's word-to-word information, about 2.4 % of the manuscript's own word
entropy (12.13 bits). The pre-registered threshold was 0.10 bits and the number is 0.30, so
the item is reported as missed rather than quietly reinterpreted. The honest reading: the
arrangement layer is overwhelmingly junction and position, with a thin word-level residue
that a bigger model might or might not explain.

## EXP-46: the type inventory

| claim | number | verdict |
| --- | --- | --- |
| ~37 % more types than a stationary process | 4,911 observed vs 3,588 expected from i.i.d. resampling of the same table (95 % CI 3,533–3,636), ratio 1.369 | CONFIRMED |
| rare types are page-isolated | hapax types with a same-page one-glyph neighbour: 20.1 %, against 73.6 % for types with count ≥ 3; 97.7 % of pages below half | CONFIRMED as stated |
| which channel supplies the excess | 52.1 % of the excess sits at word length ≥ 7, which carries 19.7 % of tokens | long compositional forms |
| is the codebook page-local? | types appear on 86–99 % of the pages a random scatter predicts, and the concentration is strongest for *frequent* types (0.86) not rare ones (0.99) | NO: one shared table with mild drift |

The last row is the one I would act on. The "rare types are page-isolated" claim reproduces
exactly as measured, but the page-spread test shows it is a neighbourhood-frequency artifact:
a hapax has no same-page neighbour largely because its neighbours are rare too. Measured
directly, the inventory is a *shared* table, mildly concentrated, and the concentration runs
with frequency (register and section effects), not against it. A per-page invented code would
show the opposite pattern. The excess types are long forms built out of the same short
inventory, which is what a composed code or a morphologically productive script produces.

## EXP-49: which formal model survives

Tolerances fixed in the pre-registration; verdicts are per model in `results/EXP-49.json`.
Arrangement block = boundary MI, sandhi gap, adjacent repeats, line-final `-m`. Lexicon block
= H2 (boundary-inclusive), mean length, type count, top-10 share.

| model | types | H2 | len | BMI | sandhi | lag1 | lf `-m` | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| manuscript (reference) | 4,911 | 2.008 | 5.08 | 0.247 | 40.1 | 0.84 | 34.2 | — |
| verbose cipher k=1 | 5,687 | 3.297 | 6.00 | 0.053 | – | 0.00 | 1.2 | REFUTED |
| verbose cipher k=2 | 5,687 | 2.374 | 12.01 | 0.025 | – | 0.00 | 4.2 | REFUTED |
| verbose cipher k=3 | 5,687 | 2.304 | 18.01 | 0.026 | – | 0.00 | 0.0 | REFUTED |
| codebook, opaque codes | 5,233 | 3.486 | 5.44 | 0.017 | -0.4 | 0.04 | 0.6 | REFUTED |
| codebook, manuscript words as codes | 4,911 | 2.449 | 6.28 | 0.014 | 1.4 | 0.00 | 0.9 | REFUTED |
| codebook, syllable codes | 4,327 | 2.948 | 5.03 | 0.012 | 0.6 | 0.04 | 0.8 | REFUTED |
| codebook, phrase entries | 4,911 | 2.466 | 6.37 | 0.028 | -0.3 | 0.00 | 1.2 | REFUTED |
| grammar, constraint set only | 13,598 | 2.750 | 5.43 | 0.011 | -2.3 | 0.02 | 34.4 | REFUTED |
| grammar + junction | 12,404 | 2.546 | 5.60 | 0.265 | 39.5 | 0.06 | 36.3 | REFUTED (lag1) |
| grammar + junction + line-edge + repeat | 10,045 | 2.413 | 5.30 | 0.250 | 38.8 | 0.74 | 30.4 | PARTIAL, arrangement only |
| hoax, i.i.d. word table | 3,581 | 2.009 | 5.07 | 0.008 | -0.7 | 0.44 | 0.9 | REFUTED |
| Markov words (in-sample upper bound) | 3,064 | 1.971 | 4.99 | 0.237 | 39.8 | 1.02 | 0.8 | REFUTED |

Reading it:

**Verbose cipher: refuted, and now with a second, independent reason.** Word length is the
deciding statistic: a fixed k-glyph code per Latin letter gives mean word length 12.0 at
k = 2 and 18.0 at k = 3, against 5.08. At k = 1 it *is* a substitution cipher and the
entropy argument already killed that. Note what the table also shows: at k = 1 the boundary
MI (0.053) is the plaintext's own, which is why boundary MI alone could never have excluded
this family. It takes length or H2.

**Codebook with a key: refuted as an explanation of the arrangement, on one number.** Every
variant, including the one that uses the manuscript's own vocabulary as the code groups,
lands at boundary MI 0.012–0.028 against 0.247. A code group per word, however the groups are
drawn, makes the glyph at a word boundary independent of the previous word. So the arrangement
signal cannot come from a codebook whose groups are arbitrary glyph strings. If the text is a
code, the code groups must be phonotactically composed — the code is a syllabary, and the
junction rule lives in the code's own phonology. That is the only codebook form that survives,
and it is a different claim from "the word list behaves like a codebook".

**Constrained grammar: survives the arrangement, fails the lexicon.** With junction, line-edge
and repeat rules the generator matches all four arrangement statistics (0.250 / 38.8 / 0.74 /
30.4) and misses every lexical one (10,045 types, H2 2.413, top-10 0.097). So the arrangement
block is cheap: three small tables reproduce it. The lexicon is not cheap: a first-order glyph
grammar over-produces types by 2×, which is the same finding as the earlier lane's free
slot-concatenation result.

**Hoax: refuted in its simple form, not in general.** An i.i.d. word table reproduces H2
(2.009) and mean length (5.07) exactly — it is a good model of the character statistics, which
is the earlier lane's result — and fails boundary MI, sandhi, repeats and the type count. The
hoax hypothesis that survives is the *grammar* hoax, which is what the constrained generator
is: meaningless text produced by mechanical rules. My data cannot separate that from a
syllabic encoding of language, because both produce identical arrangement statistics.

**Markov words: the in-sample upper bound.** A word-bigram model reproduces boundary MI (0.237)
and H2, and still misses repeats, line-final `-m` and the type count. Note what this means:
word-to-word dependence *at the level of word identity* is not what generates the junction MI
— the glyph-level rule is finer than a word table, and the word table cannot reach it.

## EXP-50: post hoc, two mechanisms together

Added after EXP-49's table was seen, so it is exploratory and the same fixed tolerances are
reused only for comparability.

| model | BMI | sandhi | lag1 | lf `-m` | H2 | len | top-10 | types |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| word table + junction | 0.254 | 40.0 | 0.44 | 1.1 | 1.974 | 5.08 | 0.154 | 3,494 |
| + position-conditioned word tables | 0.247 | 39.3 | 0.54 | 33.8 | 1.967 | 5.10 | 0.158 | 3,447 |
| + repeat rate (calibrated) | 0.253 | 40.0 | 0.90 | 27.0 | 1.963 | 5.09 | 0.154 | 3,403 |
| manuscript | 0.247 | 40.1 | 0.84 | 34.2 | 2.008 | 5.08 | 0.146 | 4,911 |

Three tables — a position-conditioned word frequency table, a 26×26 boundary table, and one
repeat rate — reproduce the boundary MI, the sandhi gap, the adjacent-repeat rate, the
character statistics, mean length and the top-10 share. The one statistic no stationary table
reaches is the type count: 3,403 against 4,911. That is the same channel EXP-46 isolated: 37 %
extra types, made of long compositional forms, spread across the corpus.

## What survives, and what would falsify it

Survives:

1. **The arrangement layer is mechanical.** It is a junction rule plus positional word choice
   plus a repeat tendency, ~17 effective cells and three tables. It is not syntax and it is not
   evidence of syntax; a generator with those three rules reproduces every arrangement
   statistic within tolerance. The coordinator's agreement item 3 ("the signal lives in the
   arrangement") should be restated as "the arrangement is a small mechanical rule system",
   which is compatible with both a syllabic cipher and a generated hoax.
2. **The junction rule is morphological and line-internal.** `-dy`/`-ey`/`-edy` before `qo-`,
   suppressed below baseline across a line break. Any proposed key or generator has to carry
   both facts.
3. **The word list is the informative part.** A closed table reproduces the character
   statistics and the frequency profile; the type inventory (+37 %, long forms, shared across
   pages) is the one channel a stationary table cannot supply.

Refuted:

1. Verbose cipher (length 12–18 against 5.08, plus the entropy budget).
2. Codebook with arbitrary code groups (boundary MI 0.012–0.028 against 0.247).
3. Simple hoax: i.i.d. words (fails boundary MI, sandhi, repeats, line-final).
4. "Rare types are page-isolated, therefore the code is page-local" — the measurement
   reproduces, the inference does not: the inventory is shared (page spread 0.86–0.99).

What would falsify item 1: a junction rule that needs more than a 26×26 table to reproduce the
boundary MI, or a residual word-order gain near Latin's. What would falsify item 3: a
mechanism that produces 4,911 types at 23,510 tokens from a stationary table without adding
long compositional forms.

## Files

```
structure/
├── PREREGISTRATION.md   thresholds, committed before any run
├── lanemetrics.py       concentration, held-out bits, ending/onset tables, loop table
├── models.py            verbose cipher, four codebooks, constrained grammar, positional
│                        table, i.i.d. table, Markov words
├── common.py            corpus loading, the scorecard, permutation nulls, result envelope
├── exp45.py             sandhi mechanism, concentration, residual word order
├── exp46.py             type inventory
├── exp49.py             model comparison, EXP-49 and EXP-50 envelopes
└── results/             EXP-45.json, EXP-46.json, EXP-49.json, EXP-50.json
```

Run order: `python3 exp45.py && python3 exp46.py && python3 exp49.py` from this directory
(~75 s). `corpora/cache/` must hold the pinned controls (`tools/fetch_corpora.py`).

## Limits

- Cross-transcription replication (IT2a, Currier B page set, 23,136 tokens, 4,908 types):
  boundary MI 0.2327, sandhi gap 39.9, adjacent repeats 0.846 %, 16.3 effective cells, H2
  2.012, line-final `-m` ratio 34.37. Every number is inside transcription noise of the ZL3b
  values except the boundary MI, which is 0.014 lower. The arrangement findings do not depend
  on one transcription.
- One transcription for the main run; the Currier B page set is the reference because that is
  the scope both labs published. A-only numbers are lower throughout (boundary MI 0.195 on all
  prose) and would move every ratio slightly toward the null.
- The generator's type over-production may be a limitation of my glyph bigram rather than of
  the grammar idea. I report it as a failure of the implemented constraint set, not of
  constrained generation in general.
- `line_final_m_ratio` is definition-sensitive: 34.2 on the Currier B page set, 17.5 on all
  prose. The tolerance is applied to the B value; a model at 27.0 is outside it by 0.35 and I
  report that as a miss rather than rounding it in.
- The post-hoc models (EXP-50) were chosen after seeing EXP-49. Their numbers are honest but
  their evidential weight is lower than the pre-registered block.

## EXP-51: the label layer, post hoc on the coordinator's request

The visual lane's locus inventory (Lz 299 = 299 zodiac nymphs, Lf 194, Lc 40) makes the label
layer an object-bound register. Two tests, both post hoc.

Prose split by whether its page carries any `L` locus:

| prose | tokens | types | H2 | len | BMI | lag1 | top-10 | cells |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pages with no label | 27,823 | 6,156 | 2.123 | 4.98 | 0.193 | 0.91 | 0.125 | 21.4 |
| pages with labels | 7,239 | 2,148 | 2.034 | 5.03 | 0.225 | 1.03 | 0.162 | 19.2 |
| lines adjacent to a label | 1,378 | 704 | 2.137 | 5.10 | 0.222 | 0.92 | 0.134 | 25.0 |

Prose on label-bearing pages is *more* formulaic, not less: lower H2 (2.034 against 2.123),
higher top-10 share (0.162 against 0.125), higher boundary MI, more adjacent repeats. That is
a register difference inside the prose, in the direction the "object-bound itemised register"
picture predicts (pharma and zodiac prose is more list-like than herbal prose).

The junction across the layer boundary:

| junction | n | P(next starts `qo-` \| previous ends `-dy/-ey/-ed/-y`) |
| --- | --- | --- |
| prose to prose, within line | 9,528 | 31.45 % |
| prose to label | 37 | **0 %** |
| label to prose | 20 | **0 %** |

The sandhi does not cross into or out of the label layer. Caveat, and it matters: a label sits
on its own locus, so both of those junctions are also line breaks, and the sandhi already
collapses across line breaks to 13.7 %. Against that baseline, 0/37 gives p ≈ 0.004, so the
layer boundary is *lower still* than an ordinary line break, but the sample is small and the
line-break confound explains most of the drop. The label vocabulary is itemised rather than
prose-like: 854 types in 1,179 tokens (TTR 0.72), 59.5 % of label tokens also occur in prose,
and the top label words are `o`, `y`, `s`, `otedy`, `otaly`.

I would not build on the 0/37 without more label-adjacent prose; the register difference in
the first table is the solid half of this test.

## EXP-57: does the wall scale with the written line?

Pre-registered in `PREREGISTRATION-2.md`. The sandhi gap (share of `qo-` targets whose
predecessor ends `-y`, minus the same for bare `o-` targets) inside each line-length bin,
within-line pairs only, Currier B page set:

| words per line | lines | pairs | `qo-` targets | gap (points) | SE | class-gap lift |
| --- | --- | --- | --- | --- | --- | --- |
| 2–4 | 155 | 374 | 36 | 42.0 | ±8.7 | 2.33 |
| 5–7 | 412 | 2,077 | 406 | 41.7 | ±3.4 | 1.85 |
| 8–11 | 1,427 | 12,451 | 2,528 | 39.6 | ±1.2 | 1.79 |
| 12+ | 521 | 6,076 | 819 | 39.7 | ±2.1 | 2.06 |

Flat. All four bins sit within 2.4 points of each other, well inside the pre-registered
10-point window, and the ending-class form of the statistic is flat too. All-prose
(30.0 / 37.1 / 36.8 / 38.4) and herbal-only (21.7 / 26.4 / 24.4 / 25.3) give the same answer at
a different level.

Verdict under the registered rule: **CIPHER_per_boundary**. Two honest qualifications.

- The short-line bin rests on 36 `qo-` targets, so its ±8.7-point error bar means the test
  cannot exclude a mild scale effect; what it does exclude is the large one the generator
  reading needs (below 10 points in short lines against above 30 in long ones). The 12+ bin is
  ±2.1 and the 8–11 bin ±1.2, so the long-line end of the prediction is dead.
- Flatness is equally what a *word-boundary* generator predicts, and that is what EXP-49's
  constrained grammar is: a 26×26 boundary table with no line-length term reproduced the gap
  at 38.8 points. So the result counts against the per-line generator reading, not for a cipher
  over a boundary-rule generator. I wrote that into the pre-registration before running, and it
  is the reading I would defend.

What it does establish: the junction rule is applied at every word boundary inside a line,
whatever the line's length, and it is not a device that fills lines.

## EXP-58: codebook consistency across distance

Pre-registered in `PREREGISTRATION-2.md`. 87 Currier B pages in reading order, 3,741 page
pairs. The registered statistic was the ratio of excess shared types at distance 1–5 to
distance 41+.

That ratio is **uninterpretable as registered**, and I am reporting it as such rather than
rounding it into a verdict. The independence expectation (`1 − (1 − p_t)^{n_j}` with corpus
frequencies) over-predicts sharing, so every excess is negative: −3.22 at distance 1–5, −5.24
at 41+. The ratio of two negative numbers, 0.61, does not mean what the pre-registration assumed
it would mean. The registered rule returns INCONCLUSIVE.

The null comparison answers the question, and it was in the same pre-registration:

| distance (pages) | excess vs independence | permuted-order null | excess over null |
| --- | --- | --- | --- |
| 1–5 | −3.22 | −5.62 | **+2.40** |
| 6–15 | −4.76 | −5.65 | +0.89 |
| 16–40 | −7.07 | −5.66 | −1.41 |
| 41+ | −5.24 | −5.60 | +0.36 |

Near pages share 2.4 types per pair more than a permuted order predicts; far pages 0.4. The
null's own near-minus-far difference is −0.03, so the +2.0 is not an artifact of the null.
Mean page distance per type, against a size-weighted scatter:

| type count | types | observed mean distance | null | ratio |
| --- | --- | --- | --- | --- |
| 2–3 | 790 | 22.9 | 26.1 | 0.877 |
| 4–6 | 314 | 24.0 | 26.4 | 0.908 |
| 7–10 | 156 | 25.4 | 26.6 | 0.954 |

Every ratio is below 1 and outside the null interval. Verdict: **DRIFT, mild**. Types are
page-clustered, the clustering is stronger for rare types (0.877) than common ones (0.954), and
it decays with distance. That is a per-page or per-quire process, not a single closed table.

This is consistent with EXP-46 (page spread 0.86–0.99 of the null) and with EXP-51 (prose on
label-bearing pages is a different register). Three independent measurements now agree: the
inventory is shared but locally biased, which is what a codebook with per-scribe or per-section
variation looks like, and not what one fixed key looks like. The distance decay is confounded
with section and quire boundaries by construction, which is exactly the drift being measured,
so I do not separate them.

## EXP-57: the line-unit test (brief E1)

Pre-registered in `PREREGISTRATION-3.md` against the coordinator's thresholds. Supersedes
EXP-52, which asked the same question with a different design.

Currier B page set, ending-class conditional with the bare `o-` control, in the form
`lib.metrics.sandhi()` reports:

| line class | lines | usable pairs | `qo-` targets | gap (points) | 95% half-width |
| --- | --- | --- | --- | --- | --- |
| short (≤4 words) | 172 | 130 | 36 | 42.0 | ±17.0 |
| medium (5–9) | 978 | 2,882 | 1,347 | 43.2 | ±3.2 |
| long (≥10) | 1,382 | 5,752 | 2,406 | 38.1 | ±2.4 |

Ratio short/long **1.10**, against the pre-registered 0.6 threshold. Short-minus-long
difference 3.9 points against a length-stratified onset permutation (null mean −0.3, sd 9.9,
5,000 draws, seed 11), **p = 0.69**. IT2a replicates: 39.2 / 42.3 / 38.2, ratio 1.03, p = 0.91.

Verdict: **WORD_PAIR_stable**. The wall is a property of the word pair wherever the pair
occurs; it does not scale with the written line.

Power, reported before the verdict as the brief requires: the short cell has 130 usable pairs,
above the 100-pair floor, and its half-width (±17.0) still leaves 42.0 − 17.0 = 25 points,
which excludes the generator reading's "below 10 points in short lines". So the test has power
against (B) even though it is thin. What it cannot do is resolve a scale effect smaller than
about 15 points in the short cell.

Two supporting cells:

- Line-initial targets (word 1, i.e. cross-line pairs) show a gap of 18.3 / 5.2 / 6.2 points
  for short / medium / long. The reset is at the boundary and its size does not depend on the
  following line's length either. That is the same finding from the other side.
- `R`/`C` loci: gap 13.1 points on 58 `qo-` targets (±13.2), against 38–43 in prose. This is a
  *level* difference, not a contradiction of the no-scaling result: the circular bands are
  30–55 words long, so a unit-scaling rule predicts a *stronger* wall there, and it is weaker.
  I read it as a register difference in the cosmological diagrams (their `qo-` share is 5.8% of
  usable pairs against ~40% in prose), and I am flagging it rather than folding it in. The
  brief says to call the item INCONCLUSIVE if R/C contradicts the prose result; I do not think
  it does, but the coordinator should see the number and decide.

## EXP-58: codebook consistency (brief E2)

Pre-registered in `PREREGISTRATION-3.md`. Supersedes EXP-53. 87 Currier B pages, 3,741 page
pairs, 2,000 shared-eligible types (corpus count ≥ 2).

Power check first, as required: the closed-codebook and per-page predictions differ by 27–35%
in every bin, well above the 5% floor, so the test discriminates. The closed prediction is the
exact multinomial expectation; it was validated against a 1,000-draw simulation on 12
representative page-size pairs and agrees to within 1.3%.

| bin | pairs | observed shared | closed prediction | per-page prediction | obs/closed | obs/per-page |
| --- | --- | --- | --- | --- | --- | --- |
| same leaf | 35 | 52.6 | 67.9 | 45.7 | 0.78 [0.74, 0.81] | 1.15 |
| same quire, adjacent pages | 392 | 56.8 | 80.6 | 53.2 | 0.71 [0.70, 0.72] | 1.07 |
| same quire, non-adjacent | 123 | 69.7 | 98.7 | 63.8 | 0.71 [0.70, 0.73] | 1.09 |
| adjacent quire | 276 | 24.9 | 42.9 | 31.3 | 0.59 [0.57, 0.61] | 0.80 |
| distant section | 2,629 | 30.9 | 51.7 | 37.3 | 0.58 [0.58, 0.58] | 0.83 |

Verdict: **PER_PAGE_TABLE**, on both criteria in the brief. Observed overlap is below 0.90 of
the closed prediction in every bin (0.58–0.78), and the decay with distance is steeper than the
closed model allows: slope −0.052 per bin, p = 0.000 under a bin-label permutation, and the
near-minus-far contrast is +0.197 [0.164, 0.236], p < 0.001. Rare end: 30.1% of types with
count 2–5 are confined to one quire against 20.1% expected from their frequencies alone, ratio
1.50.

The shape matters more than the verdict. Against the per-page model, near pages share *more*
than independent per-page tables predict (1.07–1.15) and distant pages *less* (0.80–0.83). So
the truth is neither model: there is a shared component that decays with distance, on top of
per-page burstiness. That is a per-section or per-scribe table, not one closed codebook and not
independent pages.

**On EXP-46.** The brief asks me to say so if (B) wins, and it did: EXP-46's "mild drift, leans
shared table" reading was too generous. EXP-46 measured the page spread of individual types,
which is genuinely mild (0.86–0.99 of the null); EXP-58 measures pairwise sharing against the
closed prediction, which is strongly violated (0.58–0.78). Both numbers are right; the
inference drawn from the first one was not. The correct statement from EXP-46 should have been
"individual types are only mildly page-clustered, but that is not enough to establish a closed
table — the joint overlap test is what decides it", and the joint test says no.
