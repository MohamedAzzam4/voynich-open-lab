# Wave 5, lane A: what the repeated phrases actually are

Wave 5 takes the largest residual wave 4 left open: the real text repeats short word
sequences far more than the rule-built generator does (110 repeated trigrams against 27,
top-10 share 14.7 against 13.3, page maximum word count 11.3 against 10.0). Wave 4's own
closing note named this "lexical concentration and phrase reuse" and said nothing about
where it comes from.

Every number below is recomputed from `data/ZL3b-n.txt` and `data/IT2a-n.txt` with this
lane's own code (`code/`), on the branch's corrected parse and the branch's metric
definitions (imported from `labs/instinct/wave4/generator/code/`, not re-implemented).
Currier B prose only: 82 pages, 23,143 tokens, 4,823 types, `daiin` 305, which reproduces
the wave-4 corpus exactly.

The headline is a negative with teeth. **The 110 repeated trigrams are not phrase
copying, not page-level self-citation, and not a frequency-shape effect. They are a stock
of about a hundred short formulae built from the top of the frequency table, and they
recur across pages, not within them.** No general mechanism we tried reproduces them; the
only change that closes the gap is a table of the formulae themselves, and closing the
gap does not make the corpus harder to tell apart from real text.

---

## 1. The split: where the repeated trigrams repeat

Definition. A trigram is three consecutive words inside one line (trigrams never cross a
line break, which is the branch's own convention). "Repeated" means the type occurs at
least twice; the "excess" is the number of occurrences beyond the first of each type,
which is the number of tokens the repetition actually costs. Real: 18,094 distinct
trigram types, 110 repeated, 240 occurrences, **excess 130**.

Each excess occurrence is assigned to the closest earlier occurrence of the same type:
`overlap` (the two occurrences share a word position), `adjacent` (they abut),
`within_line`, `within_page` (same page, different line), `within_quire` (same quire,
different page), `cross_quire`.

| level | excess tokens | share | repeated types (tightest level) |
|---|---:|---:|---:|
| overlap | 1 | 0.8% | 1 |
| adjacent | 0 | 0 | 0 |
| within line | 0 | 0 | 0 |
| within page | 12 | 9.2% | 12 |
| within quire | 72 | 55.4% | 62 |
| cross quire | 45 | 34.6% | 35 |

**No immediate repetition at all.** Not one adjacent repeat, not one within-line repeat,
one overlapping run in the whole corpus. Nine per cent of the excess is on the same page.
Ninety per cent is the same trigram turning up on a different page, and most of that is
inside a single quire.

The same split by n-gram length (`tables/split_by_level.csv`, `data/e01_split.json`):

| k | distinct types | repeated types | excess | within-page | within-quire | cross-quire |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 17,199 | 1,590 | 3,477 | 403 | 1,737 | 1,313 |
| 3 | 18,094 | 110 | 130 | 12 | 72 | 45 |
| 4 | 15,784 | 1 | 1 | 0 | 1 | 0 |
| 5 | 13,377 | 0 | 0 | 0 | 0 | 0 |
| 6 | 11,046 | 0 | 0 | 0 | 0 | 0 |

So "repeated whole phrases of 3, 4 and 5 words" has a short answer: three words, yes, 110
of them; four words, one, `aiin chey qokaiin` twice in one quire; five words, none. A text
with a formulaic phrase stock shows up at k=4 and k=5 as well. This one does not.

The 110 types are in `tables/repeated_trigrams.csv` with the counts of the two bigrams
inside each. They are made from the top of the table: the mean frequency rank of their
component words is **19.4**, against 581 for the average trigram in the corpus. The most
frequent are `ol s aiin` (5), `ol shedy qokedy` (5), `chey qol chedy` (4), `or or aiin`
(4), `s aiin chey` (4).

---

## 2. Self-citation of words, or a shared formula?

The branch has already confirmed that the writer reuses words he has used on the same
page. That is a different claim from the one the residual makes, and the two are easy to
confuse. Three measurements separate them (`data/e03_selfcitation.json`).

**a. Phrase-level self-citation is 9% of the excess.** 12 of the 130 excess tokens are a
trigram repeating on the page where it was already used; 118 are cross-page. The 110 is
not the writer copying himself locally.

**b. Page-level word preference explains none of it.** The null that preserves exactly
what "self-citation" means at the word level (every page keeps its own word multiset and
its own line lengths, only the order is destroyed) produces **19.7 repeated trigram
types** (sd 4.2) against the real 110. That is *below* the plain within-line shuffle null
(28.1): when pages are forced to keep their own vocabularies, cross-page trigram repeats
become rarer. Page-local word preference is not the source of the excess; if anything it
works against it.

**c. The word-level self-citation signature is the null's signature.** For each excess
occurrence, how many of its three words had already been used earlier on the page:

| words already used | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| real | 0.062 | 0.146 | 0.208 | 0.585 |
| within-line shuffle | 0.072 | 0.102 | 0.250 | 0.600 |
| within-page shuffle | 0.121 | 0.109 | 0.244 | 0.585 |

The real text's self-citation profile is the shuffled text's profile. On pages of about
280 tokens with about 150 types, most words have been used before; the real text does not
do this more than the null.

So: **both** of the alternatives in the question are wrong. It is neither self-citation
nor a shared formula in the sense of a fixed long phrase. It is a set of short
collocations shared across pages.

---

## 3. Where the repeated material sits

`data/e04_sections_positions.json`. Occurrence shares against the baseline share of all
trigram occurrences:

| section | tokens | slots | repeated occ. | baseline share | repeated share | lift |
|---|---:|---:|---:|---:|---:|---:|
| B (balneological) | 6,259 | 4,782 | 124 | 0.262 | 0.517 | **1.97** |
| S (stars) | 10,889 | 8,722 | 76 | 0.479 | 0.317 | 0.66 |
| H (herbal) | 3,476 | 2,722 | 15 | 0.149 | 0.062 | 0.42 |
| T | 2,081 | 1,685 | 21 | 0.092 | 0.087 | 0.95 |
| C | 438 | 313 | 4 | 0.017 | 0.017 | 0.97 |

Rate per 1,000 trigram slots: balneological **25.9**, T 12.5, C 12.8, stars 8.7, herbal
**5.5**. Against a within-section shuffle null the ratio is comparable everywhere (B 5.0,
S 6.5, H 4.1, T 15.0), so repetition is present in every section but the balneological
pages carry most of the material in absolute terms.

Hands follow the sections: hand 2 has 63.3% of repeated occurrences against 41.0% of the
baseline (lift 1.55); hands 3, 5, X, Y are all below baseline.

Position inside the line:

| position | baseline share | repeated share | lift |
|---|---:|---:|---:|
| line start (first three words) | 0.134 | 0.075 | 0.56 |
| mid-line | 0.734 | 0.829 | 1.13 |
| line end (last three words) | 0.132 | 0.096 | 0.73 |

The repeated material avoids both ends of the line. That matters for wave 4's
position-conditioned codebook: the line-final enrichment is not what produces these
repeats.

Labels are not involved: 8 of 240 repeated occurrences (3.3%) contain a word that is also
a label on the same page, against 253 of 18,224 (1.4%) for all trigrams. Twice the base
rate, 3% in absolute terms.

Pages: 56 of the 82 pages carry at least one repeated-trigram occurrence; the top ten
pages carry 39.6% of them (f76r 14, f84r 12, f75v 10, f75r 9, f111v 9, f80r 9). It is a
spread-out effect with a balneological concentration, not one page's quirk.

---

## 4. The count is not the phenomenon

This is the most important measurement in the lane, and it kills the obvious reading of
"110 against 27". Four nulls, same token count, same line lengths
(`data/e02_nulls.json`). For each, the number of repeated trigram types, and then the two
identity measures: how many of the real 110 types the null also repeats, and how many
times the null produces each of the real 110 types (the real corpus gives them 2.18 each).

| corpus | repeated types | excess | of the real 110 repeated | occurrences per real type |
|---|---:|---:|---:|---:|
| **real** | **110** | **130** | **110** | **2.18** |
| i.i.d. draw from the word table | 10.2 ± 3.1 | 10.4 | 0.0 | 0.02 |
| within-line shuffle | 28.1 ± 5.4 | 29.3 | 0.6 | 0.11 |
| within-page shuffle | 19.7 ± 4.2 | 20.2 | 0.2 | 0.04 |
| first-order word chain fitted to the same corpus | 114.2 ± 13.4 | 121.2 | **5.2** | **0.30** |

Two readings matter.

The generator's 28 is exactly the within-line shuffle null (28.1). Its arrangement rules
add no phrase structure at all: R1's word table plus R2's boundary phonotactics are, at
the trigram level, a shuffle.

And the first-order word chain, the strongest lexical-dependence model the corpus's own
bigram table supports, lands on the right *number* (114 against 110) while getting the
*material* almost completely wrong: it reproduces 5 of the real 110 types, and it gives
those types 0.30 occurrences each where the real text gives them 2.18. The count matching
is a coincidence of magnitude, not a mechanism. Any future test of this residual that
scores only the count of repeated trigrams is scoring the wrong quantity.

---

## 5. Is it a topic and a lexicon, or a mechanism the generator lacks?

Four candidate changes to the wave-4 generator, all subclassing `wave4.RuleGen` so every
measured rule (R1-R6) stays in place and only the new parameter moves
(`code/w5gen.py`, `data/e07_fits.json`, `data/e08_generator_change.json`). Each fitted
parameter is set by a two-probe linear solve on one statistic of the real corpus, in the
style of wave 4's `sigma_letter` fit.

| change | what it adds | fitted to | value |
|---|---|---|---|
| M1 topic | per-page word-weight jitter, `exp(N(0, sigma_page))` per word per page | real page maximum word count 11.29 | sigma_page 0.478 |
| M3 gamma | global concentration, weight `~ p_w ** gamma` | real top-10 share 14.69 | gamma 1.087 |
| M5 phrase memory | next word drawn from the previous word's successor distribution, at rate p, on non-rare draws only | real repeated trigrams 110 | p 0.553 (see the withdrawal in §8) |
| R7 phrase table | the repeated trigrams as a fixed multiset of occurrences, spent once each, inserted at the corpus's own rate per mid-line slot (0.0116) | nothing: table and rate are both direct measurements | n/a |

Results, three seeds each, against real Currier B:

| metric | real | G1 (wave 4) | M1 topic | M3 gamma | M5 p=0.35 | M5 p=0.553 | **R7** |
|---|---:|---:|---:|---:|---:|---:|---:|
| repeated 3-grams | 110 | 28.0 | 22.3 | 43.7 | 107.7 | 281.3 | **108.3** |
| of the real 110 reproduced | 110 | 8.0 | 8.3 | 10.7 | 21.0 | 31.7 | **106.7** |
| occurrences per real type | 2.18 | 0.08 | 0.08 | 0.11 | 0.24 | 0.36 | **1.92** |
| types | 4,823 | 4,818 | 4,814 | 4,811 | 4,345 | 3,575 | **4,817** |
| TTR | 0.208 | 0.208 | 0.208 | 0.208 | 0.188 | 0.154 | **0.208** |
| top-10 share % | 14.69 | 13.17 | 12.89 | 15.16 | 14.61 | 15.81 | **14.29** |
| page max word count | 11.29 | 10.05 | 10.51 | 11.08 | 8.89 | 9.16 | **10.06** |
| lag-1 repeat % | 0.919 | 1.057 | 0.942 | 0.984 | 0.718 | 0.502 | **1.062** |
| boundary MI (bits) | 0.2609 | 0.241 | 0.239 | 0.246 | 0.254 | 0.259 | **0.250** |
| `-y` before `qo-` % | 78.10 | 77.21 | 75.49 | 77.73 | 78.13 | 78.13 | **77.05** |
| `-y` before `o-` % | 38.04 | 38.30 | 36.65 | 38.84 | 38.86 | 38.86 | **37.34** |
| cross-line `-y` to `qo-` % | 45.10 | 45.38 | 42.24 | 48.53 | 42.83 | 46.45 | **43.09** |
| MPD corpus | 0.8196 | 0.819 | 0.819 | 0.819 | 0.819 | 0.811 | **0.819** |
| line-fill correlation | -0.221 | -0.142 | -0.148 | -0.162 | -0.121 | -0.139 | -0.139 |
| hapax share | 0.682 | 0.763 | 0.758 | 0.771 | 0.741 | 0.714 | **0.763** |

**The topic and lexicon account fails, twice.** Per-page word preference, fitted exactly
to the real page maximum, moves the trigram count the wrong way (28 → 22) and makes the
concentration worse. Global concentration, fitted exactly to the real top-10 share,
recovers 16 of the 82 missing trigram types while overshooting the statistic it was fitted
to (15.16 against 14.69). Neither reproduces any of the real trigrams to speak of.

**A diffuse lexical channel matches the number and not the material.** Phrase memory at
p=0.35 lands on 108 repeated trigrams, the gap closed, while reproducing 21 of the 110
types and giving them 0.24 occurrences each against the real 2.18. It also costs 10% of
the type inventory (4,345 against 4,823) and 0.3 points of lag-1 repeat (0.718 against
1.057); at p=0.553 MPD per page rises to 0.652 against 0.616. The rate is a cliff, not a
dial: p=0.35 gives 108, p=0.553 gives 281, and the type inventory falls away as p rises.

**The phrase table closes both, and it is not an explanation.** R7 reproduces 106.7 of the
110 types at 1.92 occurrences each, keeps the type inventory, and lifts the top-10 share
to 14.29. Its costs are the lag-1 repeat rate (1.062 against the real 0.919, from 1.057)
and, as §6 shows, the discriminative test. But R7 is a copy of the answer: it spends the
real corpus's own repeated trigrams. It belongs with R1, which spends the real corpus's own
word table, as a description of what a generator would need, not as a mechanism.

---

## 6. The change that closes the trigram gap makes the corpus easier to tell apart

The branch's own 15-feature page classifier, five folds grouped by quire, 20 fold
assignments (`data/e09_auc.json`):

| corpus | AUC | sd |
|---|---:|---:|
| G1, wave 4's rule-built generator | 0.668 | 0.025 |
| G1 + R7 phrase table (trigram gap closed) | **0.735** | 0.020 |
| G1 + M5 phrase memory at p=0.35 (count closed) | **0.752** | 0.022 |

Both changes make the corpus *more* distinguishable, not less. The single-feature AUCs say
why: the injected material shifts the page-level word-length profile (`sd_len` 0.540 →
0.616 under R7, `len_entropy` 0.559 → 0.639) and the q-share (0.563 → 0.604), even though
the pooled length statistics barely move (mean 5.086 real, 5.104 G1, 5.124 R7; sd 1.779,
1.820, 1.822). The repeated phrases are built from shorter words (mean length 4.46 against
5.09), so injecting them in bursts of three widens the per-page length spread.

The consequence for the branch is direct: **the trigram residual is not what the
per-page discriminator is seeing, and closing it does not buy anything on that test.**
Wave 4's conclusion, that the residual is a property of the generator family, survives
this lane, and the lane adds the reason: the residual is a specific lexical stock that a
frequency-and-arrangement generator cannot express, and expressing it perturbs other
statistics more than it repairs this one.

---

## 7. Cross-transcription and the Latin control

**IT2a replicates the structure** (`data/e05_crosstranscription.json`). Takahashi, same
82 Currier B pages, 22,822 tokens:

| | ZL3b | IT2a |
|---|---:|---:|
| tokens | 23,143 | 22,822 |
| repeated trigrams | 110 | 93 |
| excess tokens | 130 | 109 |
| within-page / within-quire / cross-quire excess | 12 / 72 / 45 | 10 / 64 / 34 |
| repeated 4-grams | 1 | 2 |
| repeated 5-grams | 0 | 0 |

The absolute counts differ by about 15%, which is the cross-transcription variation this
branch has documented elsewhere; the shape is the same and the k=4, k=5 emptiness
replicates.

**Latin, size-matched, repeats far more** (`data/e06_latin_control.json`). Caesar, *De
Bello Gallico* 1-8, paragraph as page and sentence as line, subsampled three times to
about 23.1k tokens, same code:

| corpus | tokens | repeated 3-grams | repeated 4-grams | repeated 5-grams | within-line null, rep. 3-grams |
|---|---:|---:|---:|---:|---:|
| Voynich ZL3b | 23,143 | 110 | 1 | 0 | 28.1 |
| Latin (3 subsamples) | 23,127 / 23,121 / 23,139 | 236 / 175 / 203 | 29 / 19 / 26 | 2 / 3 / 4 | 4.2 / 3.2 / 3.8 |

Latin's excess is 12.9 per 1,000 tokens against Voynich's 5.6, and Latin repeats 4-grams
at 20 to 30 times the Voynich rate. Relative to its own null Latin is about 50 times over;
Voynich is 4 times over.

This is the calibration the residual needs. The generator misses a channel that a natural
language uses heavily and that this manuscript uses weakly. That is consistent with wave
4's Latin result (245 repeated trigrams real against 3.7 from the same generator family),
and it is the reason this lane does not read the 110 as evidence of a linguistic
mechanism.

---

## 8. What this lane withdraws, and what it does not claim

1. **Withdrawn: the two-probe linear solve for the phrase-memory rate.** Probes at p=0.20
   (33 repeated trigrams) and p=0.40 (76.7) predicted p=0.553 for a target of 110. Run at
   p=0.553 the generator produced **281**, not 110. The response is a cliff, not a line,
   and the linear solve is invalid on it. The point is kept in the data as the record of
   the failure; §5 reports p=0.35 as the operating point instead, and the cliff is itself
   part of the result.
2. **Not claimed: that the phrase table is a mechanism.** R7 closes the gap by spending
   the answer. It is reported because it is the cheapest change that closes the gap, which
   is what was asked, and because its cost profile (lag-1, page-level length spread) is the
   informative part.
3. **Not claimed: that the excess is large.** 130 tokens out of 18,224 trigram slots. The
   lane's finding is about what kind of thing the excess is, not how much of the text it
   is.
4. **Limitation: the level split depends on one definition.** Each excess occurrence is
   assigned to its nearest earlier occurrence. A type that repeats both within a page and
   across quires is counted twice, once at each level. `tables/split_by_level.csv` also
   gives the tightest-level type counts (1 overlap, 12 within-page, 62 within-quire, 35
   cross-quire), which is the stricter reading and does not change the conclusion.
5. **Limitation: 110 types, 240 occurrences.** Every share in §3 is a share of a small
   count. The section lift of 1.97 rests on 124 occurrences in the balneological section;
   the label result rests on 8 occurrences.

---

## 9. Reproducing

```bash
cd labs/instinct/wave5/reuse/code
python3 reuse_experiments.py e01     # the split, k=2..6, and tables/repeated_trigrams.csv
python3 reuse_experiments.py e02     # the four nulls and the identity measures
python3 reuse_experiments.py e03     # self-citation vs shared formula
python3 reuse_experiments.py e04     # sections, hands, positions, labels, pages
python3 reuse_experiments.py e05     # IT2a
python3 reuse_experiments.py e06     # Latin control (gall1-8.shtml are in code/)
python3 reuse_experiments.py e07     # the fitted parameters
python3 reuse_experiments.py e08     # the generator changes and their costs
python3 reuse_experiments.py e09     # the discriminative test
```

Requires Python 3.10 and numpy. The corpus parse and every metric definition are imported
from `labs/instinct/wave4/generator/code/` (`vparse.py`, `vmetrics.py`, `wave4.py`); this
lane adds only the n-gram occurrence machinery (`w5lib.py`), the generator variants
(`w5gen.py`) and the driver (`reuse_experiments.py`).

Files:

- `data/e01_split.json`: the level split for k=2..6, the corpus counts, the 110 types.
- `data/e02_nulls.json`: i.i.d., within-line, within-page and first-order-chain nulls, with
  the identity measures.
- `data/e03_selfcitation.json`: the three self-citation measurements.
- `data/e04_sections_positions.json`: sections, hands, positions, labels, pages.
- `data/e05_crosstranscription.json`: ZL3b against IT2a.
- `data/e06_latin_control.json`: Caesar, size-matched, three subsamples.
- `data/e07_fits.json`: the fitted parameters and their probes.
- `data/e08_generator_change.json`: every metric for every candidate change.
- `data/e09_auc.json`: the discriminative test.
- `tables/repeated_trigrams.csv`: the 110 types with their internal bigram counts.
- `tables/split_by_level.csv`: the k-by-level table.

Nothing here is a decipherment. No rule in this lane says what any word means.
