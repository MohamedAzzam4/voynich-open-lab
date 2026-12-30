# State of knowledge: Beinecke MS 408, branch `Instinct`, after wave 18

Compiled 30 December 2026. This is the document to read before touching anything in
`labs/instinct/`. It says what the branch has established, what it has falsified, which
results come with a mechanism and which are only descriptions, what is still open with the
number that shows it is open, and every claim the branch had to withdraw.

It was rewritten in full after wave 17 and updated after wave 18, which closed the rule
generator arm. The earlier version was compiled after wave 13 and stated things that waves 14
to 18 have since withdrawn, corrected, narrowed or reattributed.
Where that happened the correction is kept visible in §5 and §6 rather than tidied away, and
the number that stands is the one in §1, §3 and §4.

**This is not a decipherment.** Beinecke MS 408 is officially undeciphered. Nothing here
reads, decodes or translates the text. Where a number measures how separable a synthetic
corpus is from the real one, it is a classifier result and not progress toward meaning.

**How to check anything in it.** A citation of the form `wave9/doubleton §5` means section 5
of `labs/instinct/wave9/doubleton/README.md`. A citation of the form `wave9/doubleton
data/e04_clustering.json` means that file inside the lane's folder. Wave-level summaries are
`labs/instinct/waveN/README.md`. Where a number is quoted in both a wave summary and a lane
report, the lane report is the source and the wave summary is the digest. Where the prose of a
lane and its data file disagree, the data file is the evidence.

---

## 0. How to read the numbers in this repository

Four things trip up a new reader, and all four have produced errors in this branch already.

**0.1 The canonical parse.** ZL3b parsed with IVTFF 2.0 separators (`.` `,` `<->` `<~>` all
word breaks, applied before inline tags are dropped) gives **38,982 tokens, 8,163 types,
`daiin` 849** (848 if apostrophes are treated as breaks). Every parser from wave 4 onward
reproduces these three numbers exactly, and that reproduction is the standard check that two
lanes are talking about the same corpus. Source: `labs/instinct/README.md`, "What holds up";
`wave4/mechanism §1`.

Earlier waves used other parses and their token counts differ: 38,841 / 8,142 in
`reports/01-text-statistics.md`, 38,220 in `reports/04-romance-substitution.md`, 38,165 in
`reports/05-verbose-codebook-homophonic.md`, 39,018 in `reports/06-labels-and-star-names.md`,
35,373 in `reports/03-abjad-semitic.md`, and the four-file sweep's 36,950 / 35,919 / 36,451 /
36,779 in `DESCRIPTIVE_REFERENCE.md` §1. These are parse conventions, not disagreements about
the manuscript. **Never compare a number across two lanes without its parse and its scope.**

**0.2 Three corpus scopes, three different baselines.** All loci (38,982 / 8,163). Currier B
prose, the workhorse of waves 4 to 17 (82 pages, 2,467 lines, **23,143 tokens, 4,823 types,
`daiin` 305**, line-final baseline 0.1066). A+B prose (34,963 / 7,070, TTR 0.2022, H2 2.0694),
which is the correct baseline for any mixed-register corpus and is not `REAL_PINNED.json`.
Mixing the B-prose baseline with an A+B corpus produced one of the retractions in §5.

**0.3 `H1` and `H2` are not used consistently.** In `reports/01-text-statistics.md`, H0/H1/H2
are the information-theory ladder: unigram 3.869, given the previous character 2.363, given
the previous two 2.119 (all loci). In waves 4 to 17, `H1` is the unigram character entropy
(3.860 for Currier B prose) and `H2` the word-internal conditional entropy (1.931 on
that convention, 2.001 boundary-inclusive). The corpus-wide figures quoted as "H1 3.880, H2 2.277" in
`labs/instinct/README.md` are the verifier's, on the all-loci corpus. The substantive claim is
the same in every convention: **unigram entropy is language-like, second-order entropy is
about one bit below natural language**, and that gap is the branch's central anomaly.

**0.4 A statistic is only as good as its null, and the nulls differ.** The branch now uses
five kinds: the within-line shuffle (order destroyed, frequencies and line lengths kept),
split halves of the real corpus, the second transcription IT2a as a real-corpus pair, 24 (now
28) size-matched real corpora in two registers, and, since wave 15, **nested composition
nulls** that permute inside the grouping the statistic mixes over: section, then page, then
line, then the line's two ends (`wave17/distributional §3`). A tolerance calibrated on one of
these is not transferable to another.

Two lessons were paid for. The per-page test's floor was wrong because its null assumed the
manuscript's pages were exchangeable when 70 of 81 adjacent pairs sit inside one section
(§5, wave 16). And a plug-in divergence restricted to attested pairs reads positive on a
sample from its own null, so the expectation has to be computed exactly rather than estimated
from five shuffles, and the null subtracted, before any corpus is compared with any other
(wave 17). A statistic that is not compared as an **excess over its own null** is not a
comparison.

---

## 1. What is established

Each row names the number, how many transcriptions it holds on, and where it lives. "Two
transcriptions" means ZL3b and IT2a. "Three witnesses" means ZL3b, RF1b-e, and the
IT2a/VT0e witness, which are two IVTFF encodings of one transcription and therefore count
once.

### 1.1 Corpus, scale and the entropy anomaly

| claim | number | witnesses | source |
|---|---|---|---|
| tokens / types / `daiin` | 38,982 / 8,163 / 849 | 1 (parse standard) | `labs/instinct/README.md`; `wave4/mechanism §1` |
| unigram character entropy | 3.880 bits (all loci); 3.860 (B prose) | 1 | `labs/instinct/README.md`; `wave4/generator §2` |
| order-2 conditional entropy | 2.277 bits all loci; 1.931 B prose word-internal, 2.001 boundary-inclusive | 1 | same; Latin at matched size 3.305, Italian 3.126 |
| index of coincidence | 0.0813 digraph-merged / 0.0766 raw | 1 | `labs/instinct/README.md` |
| Zipf slope, ranks 1 to 1,000 | −1.02 | 1 | same; `reports/01-text-statistics.md` §3 gives −1.019, R² 0.979 |
| lag-1 self-repeat | 0.88% to 0.95% | 4 files | `DESCRIPTIVE_REFERENCE.md` §3 |
| word length | mean 4.99, sd 1.82, near-symmetric about 5 | 1 | `reports/01-text-statistics.md` §5 |
| pages are letter-level sub-dialects | page-vs-corpus letter TVD 0.1202; between-page sd of `e` share 0.041 against a binomial 0.0096 | 4 files for the `e` share | `wave4/generator §1.3`; `DESCRIPTIVE_REFERENCE.md` §3 |

The entropy result is what rules out the simple ciphers. A simulated-annealing substitution
solver recovers a known Latin plaintext completely and stalls on this text at **3.943 bits per
symbol against 2.777** for the Latin control, a gap of **1.17 bits** (1.05 before the parse
correction). Source: `labs/instinct/README.md`; `reports/02-crack-attempt.md`.

### 1.2 Eight structural laws that survive three witnesses

Wave 3 measured thirteen quantities across four files and recorded **8 of 8 categories holding
across three independent witnesses**, not literal exactness. The table with all four files is
in `DESCRIPTIVE_REFERENCE.md` §3; the lane report is
`wave3/reports/02-key-tests-and-transcription-robustness.md`. The eight categories: boundary
MI (0.180 to 0.211 bits by file, shuffled nulls 0.018 to 0.022), sandhi KL (0.791 to 0.945),
P(next word starts `qo-` | previous ends `-y`) within a line (25.7% to 26.3%), lag-1
self-repeat, repeated 4-gram types in running text (0 to 2 once the f57v band line is
excluded), the six line-final ending rates, the productive stem-and-ending system (23.8% to
26.7% of stems carry two or more of nine endings), and the page-level letter dialect (the `e`
share is 4.2 times its binomial spread between pages).

### 1.3 The boundary between words is real, and it is scoped to the physical line

This is the branch's most consequential result, and wave 14 closed the open end of it.

| measurement | value | source |
|---|---|---|
| boundary MI, Currier B prose | **0.2484 bits** against **0.0096** for independent draws from the same word table | `labs/instinct/README.md`; `DESCRIPTIVE_REFERENCE.md` §3 |
| boundary MI within a line / across a line break | 0.2464 / 0.074 bits | `wave4/mechanism §1` |
| `-y` → `qo-` lift, within a line / across a break | **1.66 / 1.09** | same |
| `-n`/`-r`/`-l` suppression, within / across | 0.36 / 0.29 / 0.52, then 0.81 / 1.08 / 1.32 | same |
| across a comma / across a `<->` drawing gap | 3.60 / 1.17 | same |
| state surviving a line break | about 13% | same |
| conditioning class | the two descenders: `-y` 1.73×, `-d` 1.34×, every other final glyph below 0.5× | same |
| the effect is on the onset, not the word | final glyph carries 0.58 bits beyond the onset against 1.01 for a random interior glyph | same |
| how much of boundary MI is the sandhi | deleting the `q-` layer leaves 0.188 of the 0.246 bits; the sandhi is about 0.06 bits | same |
| IT2a replication | 1.71 within a line, 1.08 across a break, 1.06 across a drawing gap | same |
| the finer form table | generated in-line MI **0.211** against the corpus's 0.261; five-fold cross-validated, the table carries **0.228** bits about lines it was not estimated on, against a bias-corrected corpus value of **0.250** (91%) | `wave14/boundary §2-§3`; `data/e03_generate.json`, `data/e04_oracle.json` |
| where the ceiling is | 0.250 bias-corrected for any table conditioned on the previous word's end; 0.229 for any 8-class onset alphabet; 0.283 for the whole previous word, which is a lexicon and not a form table | `wave14/boundary §2-§4`; `data/e02_tables.json`, `data/e04_oracle.json` |
| the sandhi's line-scope | independent line starts give a cross-line gap of **−0.000 ± 0.042** against the corpus's 0.054: the term is absent across the break, not avoided there | `wave14/boundary §6`; `data/e05_collocation.json` |

A rule of a spoken language cannot know where the scribe's line ended, and a comma is a
stronger linguistic break than a line end. That pattern excludes a phonological rule, a clitic
particle and a syntactic class selection. The dependency is a property of how the line was
produced. Wave 14 removed the last competing explanation: the collocation rule that wave 10
put in charge moves the cross-line gap from 0.337 only to 0.304, and a rule that reads the
pair count cannot reach 0.054.

### 1.4 The line layer

| claim | number | witnesses | source |
|---|---|---|---|
| `-m` law | P(line-final \| token ends `-m`) = **0.808**; 446 of 552 `-m` tokens line-final, 106 interior | ZL3b and IT2a (0.808 both) | `wave8/line-endings §1`; `wave11/mword §1` |
| single-`-m` lines | **418 of 481, 86.9%**, end at the `-m` word; 28 of 34 two-`-m` lines also end at one | 1, replicated in `wave11/mword` | `wave11/mword §1` |
| `-m` is a position gradient | P(final \| `-m` at position k): 0.00 at k=1-2, 0.31 at 3, 0.68 at 8, 0.89 at 10, 1.00 at 14 | 1 | `wave11/lookahead §2` |
| the `-m` class is a form class, not a lexical list | 217 types, 72% hapaxes, line-final rate flat across frequency (0.801 for hapaxes to 0.818 at 50+) | 1 | `wave11/mword §1-§2` |
| the six endings | `-am` 0.803, `-om` 0.872, `-ry` 0.678, `-ly` 0.537, `-ls` 0.471, `-an` 0.286; IT2a within 0.01 on all six | 2 | `wave8/line-endings §1` |
| the six are a chosen illustration, not the top six | `-im` 0.692, `-sy` 0.471, `-lo` 0.429 are omitted | 2 | same |
| line-initial gallows | 24.1% of line-initial words against 5.8% of interior | 2 | `wave7/stateful §2` |
| line-final class size | 803 types, 16.6% of the vocabulary, filling 51.8% of line-final slots; IT2a 771 / 16.0% / 51.7% | 2 | `wave8/line-endings`; `wave9/sublexicon §1` |
| the class is a shape, not a closed class | short (4.97 glyphs against 6.08), gallows-free, `ch`-free, `o-`/`a-`/`d-`-initial, `-m` or `-y` final; a model on the last three glyphs explains 72% of the excess | 2 | `wave9/sublexicon §2-§4` |
| the lines were not filled to a width | last-word compensation slope **−0.029**, character cv **0.277** (a typesetter fill gives −0.42 and 0.103) | 2 | `wave10/linebreak §1`; `wave9/sublexicon §6` |
| real lines end on long words; these end on short ones | length effect **1.66** ZL3b, 1.52 IT2a, against 0.04 to 1.07 in 24 real corpora | 2 | `wave9/sublexicon §6` |
| the break is a hazard on position in words | break log-loss 0.333 constant, 0.243 position, **0.188** position plus the two boundary forms | 1 | `wave10/linebreak §3` |
| the break avoids collocations | break rate 0.124, 0.052, 0.037, 0.015, 0.000 across pair-count bands; gradient holds with both words' frequencies fixed | 2 | `wave10/linebreak §5`; `wave14/boundary §7` |
| the page is a marked unit | 41 of 82 pages end on a short line against 9.1% of mid-page lines (z 12.8); 74 of 82 start with a gallows word against 21.8% (z 15.0) | 2, and Currier A (86/114, 97/114) | `wave10/pageclustering §3` |
| the character cv is line-fill covariance, not a word-length error | words per line and line mean word length correlate at **−0.313**; breaking that pairing moves the character cv from 0.277 to 0.3237, and every generator arm sits at 0.313 to 0.335 | 1 | `wave16/pagewidth §8-§9`; `data/e07_cv.json` |

### 1.5 Sections and pages

| claim | number | source |
|---|---|---|
| total page association | 0.223 bits excess MI(word; page), 19th of 25, inside the real range 0.091 to 0.436 | `wave10/pageclustering §1` |
| where it sits | on physical pages, 0.242 bits total: **0.158 (65%) section-level, 0.085 (35%) page-within-section** | `wave10/pageclustering §2` |
| which vocabulary carries it | 85% from the 184 types used 21+ times; the doubleton band contributes 0.0005 bits, below all 24 real corpora | same |
| the page break is as strong a boundary as the line break | boundary MI across it at its shuffle floor, 0.336 against 0.312 (z 0.4) | `wave10/pageclustering §4` |
| the page is not a topical unit | repeated bigrams cluster by page at 2.82× chance, rank 15 of 25; adjacent pages 1.50× as similar as distant ones, highest of 25 | `wave10/pageclustering §5` |
| rare words cluster far less than in any real text | page ratio **2.66** (2.56 on physical pages) against a real minimum of **4.89**, rank 1 of 25; section ratio 1.60 against 1.82 | `wave9/doubleton §4`; `wave10/pageclustering §2` |
| the section scale is the label-bearing one | true section labels 1.44 against 1.10 with labels permuted (six standard errors); page ratio 2.58 against 2.27 permuted, so the page ratio cannot tell real sections from a random grouping | `wave13/pageprocess §6` |

### 1.6 Registers A and B

The A/B split is a statistical dialect, not a division of hands. Occupancy 51/8/41 low/mid/high
of pages (verifier 51/7/42). Section-level register-to-sandhi correlation **+0.881** (verifier
+0.900), which survives a page-length control at partial rho **+0.311, p = 0.010, n = 67** and
weakens on the largest-page subset. A and B share **1,100 types, 15.8% of their union**, against
**22.7%** and **24.1%** for random half-splits within A and within B: the registers select
different vocabulary from one system, and do not draw on separate lexicons. The `-ol` to `-edy`
shift holds (rank 1 in three of four variants). Source: `DESCRIPTIVE_REFERENCE.md` §6;
`wave2/README.md`; `wave3/reports/01-timm-copying-register-sandhi.md`.

### 1.7 Labels

The 40 jar labels (`Lc`) are **3 of 40 types present in running prose (7.5%)**, against 52.8%
of ordinary labels, Fisher p = 4.1e-8; widened to all 1,029 label loci, `Lc` is the only class
whose words are not prose words (every other class runs 0.50 to 0.79). All 40 jar strings are
distinct; 465 of the 473 label-only strings occur exactly once; labels carry their section's
register at 32.8% against a 22.3% permutation null, which is the same strength as prose (35.8%).
Source: `labs/instinct/README.md`; `wave4/labels §2-§4`.

### 1.8 The distributional signal, after the arithmetic was fixed

Built from the text's own co-occurrence, the manuscript's distributional neighbourhoods are
tighter than a frequency-matched shuffle (0.1416 against 0.1260) and than a form-law generator
(0.1294), by +0.0122 bits, on both transcriptions. That is a wave-12 measurement on its own
null and wave 17 did not re-measure it.

The other number in this area, the collocation of pairs that share no glyph bigram and no first
or last glyph, has moved twice and this document gives the current ladder, not the headline it
was published under.

| rung | what the null keeps | excess, ZL3b | excess, IT2a |
|---|---|---|---|
| iid | global frequencies, line lengths | **1.13** | 1.09 |
| section | + the section's own frequencies | 1.04 | 1.02 |
| page | + the page's own frequencies | 1.00 | 0.97 |
| line | + each line's own word bag | **0.63** | 0.64 |
| edge | + each line's first and last token | **0.49** | 0.50 |

Source: `wave17/distributional §2-§3`; `data/e01_null.json`, `data/e02_chain.json`,
`data/e08_edge.json`.

The published 1.68 was 2.05 raw against a 0.37 null, both computed from an expectation
averaged over five shuffles, which is exactly zero for any pair expected under about 0.2 and so
sends `log(O/E)` to 42 bits. With the expectation in closed form the same estimator reads
1.659 raw against a null of 0.529. Four of the 330 attested pairs on ZL3b were in the
zero-expectation state and carried **16.5%** of the published number; the same artefact carried
**48.5% to 80.3%** of every real corpus's number, which is why the comparison looked so wide
(`tables/t01_published_vs_exact.csv`).

What survives is 0.49 bits, and it is still the lowest of 26 corpora at every rung, but the
margin is not what the branch was quoting. At the edge rung the manuscript's 0.493 sits against
a real range of 0.496 to 1.468, a ratio of 0.99 at z −1.42, and the gap to the next lowest is
0.003 bits; at the line rung 0.628 against 0.642 to 1.683, ratio 0.98 at z −1.39, gap 0.014
bits. Both gaps are inside the null's own standard error of 0.03. On lines relined to the
manuscript's own 9.4-token profile the range becomes 0.705 to 1.337 at the line rung and 0.595
to 1.124 at the edge rung, and the manuscript is 0.89 and 0.83 of the next lowest (z −2.51 and
−2.75), so the line geometry is the one control that keeps a gap open and it is the honest one
to report. The published ratio of 0.62 becomes 1.35 at the iid rung, 1.02 at the line rung and
1.13 on matched lines (`data/e02_chain_relined.json`, `data/e04_rank.json`).

The surviving signal has a shape. Its 330 pairs lift 1.95× at the median, 3.34× at the
ninetieth percentile and 5.47× at most, with 77% of the sum from pairs above 2× and none from a
pair above 8×; `latin_caesar` has a median lift of 4.66 and a maximum of 14.28, with 35% of its
sum from pairs above 8×. The manuscript's profile is `german_pharm`'s (median 2.00, maximum
4.66), a list-like register and not an orator's. It exists only at distance one (distance two
gives 0.089, distance four −0.040), it is not the line-final pair (removing that pair raises it
to 0.785), and **82% of it sits on pairs of the 70 words wave 13 already carries as its phrase
stock**, at 88% of the attested mass. The stock is where the signal is located, not what it
means (`data/e05_robust.json`, `data/e07_lift.json`, `data/e03_pairs.json`).

The generator comparison that used to sit beside these numbers has now been measured. Wave 18
re-ran wave 12's rule-built generator arm with the exact expectation, the same statistic, the same
five rungs and the same corpus. The generator reads **0.970** raw against a null of **0.575**, an
excess of **0.395**, so it is **8.0 standard errors above its own floor** and was never at that
floor: the 0.59 wave 12 published was itself an excess, 0.594 above a null of 0.445, and it was
compared against the manuscript's excess as though the smaller of the two were a floor. The
manuscript reads 1.13, so the ratio survives at **2.86** while the gap falls from 1.085 to **0.735
bits**, and it holds at every rung, 2.43 to 2.93. Every corpus's own generator was then scored the
same way: a real text carries **2.00 to 8.49 times** its own generator's excess (median 5.85), the
manuscript is **rank 2 of 25** inside that range at z −1.70, and its generator keeps **35.0%** of
its excess against a real median of **17.1%**, a larger share than 23 of the 24 real generators
keep of theirs. The generator's own seed width is **0.330 to 0.519** at the iid rung, so the ratio
is 2.18 to 3.42 from seed choice alone. The one difference that survives is in kind, not size: the
generator's excess sits more on form-related pairs than on unrelated ones (0.484 against 0.395)
and the manuscript's the other way round (0.890 against 1.130). The arm therefore cannot separate
the manuscript from a real text, and the limit is the fit: the generator scored on the manuscript
is built from the manuscript's own measured laws, which makes it the best-fitting generator in the
set and the comparison one between a model fitted to its target and models fitted to other texts.
Source: `wave18/rulegen §2-§6`; `data/e01_reproduce.json`, `data/e02_chain.json`,
`data/e03_cross.json`, `data/e04_seeds.json`, `data/e05_controls.json`.

### 1.9 What the cipher lanes established, negatively

A monoalphabetic or near-monoalphabetic substitution of Latin, medieval Italian or Occitan is
out on the 1.17-bit gap and on statistics that are invariant under relabelling (top-20 bigram
mass 0.677 against 0.30 to 0.32). A verbose cipher is out on the entropy budget: the text
implies 1.0 to 1.4 glyphs per plaintext letter, so no expansion at all. A homophonic cipher is
out on four measures, and its one content-bearing form (a line-local choice rule) is out on the
complementarity test. A 24-glyph key cannot work: the f57v band lacks 46.3% of the glyph mass
including `e`, and only 9.44% of body word tokens can be spelled from its 17 signs. The
slot-grammar generator family is dead at AUC 0.9999 and 0.9276. Sources:
`reports/03-abjad-semitic.md`, `reports/04-romance-substitution.md`,
`reports/05-verbose-codebook-homophonic.md`, `wave8/homophonic §3-§4`,
`DESCRIPTIVE_REFERENCE.md` §8, `labs/instinct/README.md`.

### 1.10 No meaning has been found, and the tests that looked for it were null

Three plant-name strings exist in the whole manuscript (`ytoail`, `keeredal`, `otaim dam alam`);
129 herbal pages carry 6 label loci between them. The Macer Floridus test gave 0 exact mappings
among 140 names, 16 of 40 pattern-compatible against a null of 12.42 ± 2.65 (p = 0.13), and a
largest consistent mapping of 2 of 40 against 2.4 ± 0.5. The verifier's independent list gave 4
consistent mappings among 158 labels against a null of 3.6 ± 0.5. The f75v/f84r twin phrase is a
short formula, not a parallel text. No vessel-specific meaning or within-page object link was
established for the jar labels. Sources: `reports/06-labels-and-star-names.md`;
`wave2/verification/MEANING_VERIFY.md`; `wave2/verification/MORPH_LABELS_VERIFY.md`.

Wave 17 removed the last candidate for a semantic layer. The distributional signal that
survived is 0.49 bits of adjacency among the text's frequent words, broad and weak, with a
list-like lift profile and no strong collocation anywhere (§1.8).

### 1.11 The type inventory: an instrument artefact in half, one section in the other

The branch carried "types 5,746 against 4,823" as a missing vocabulary mechanism through waves
13 and 14. It is not one, and the decomposition is measured on two transcriptions.

In frequency, every extra type is a word used once: **4,279 hapaxes against 3,288**, while
every count above one together runs five types *short* of the corpus. In form, every extra type
is in the length tail: words of six glyphs or fewer come out at 0.98 of the corpus's type count,
words of seven at 1.21, words of eight or more at 2.57, and 3,756 of 5,809 generated types are
novel forms (`wave15/inventory §2`; `data/e01_localise.json`).

The surplus is the model's, not the text's. On 24 real corpora at 23,143 tokens the
generated-to-real type ratio runs **1.58 to 5.82, median 2.48**; the manuscript is **1.22, the
smallest of the 25**. The ratio tracks the corpus's own hapax share (r = −0.92) and type count
(r = −0.78), not its alphabet (r = −0.03), and held out it is 1.146, lower than in sample. The
manuscript's 4,823 types are the **61st percentile** of the 23 matched corpora
(`wave15/inventory §3`; `data/e02_real.json`).

Imposing the corpus's own word-length distribution by rejection removes half of it with no
vocabulary mechanism at all: types 5,809 to **5,329**, hapax 0.737 to **0.703**, doubleton 0.103
to **0.109** against the corpus's own 0.109, length sd 2.041 to 1.620 against 1.637
(`wave15/inventory §4`; `data/e01_localise.json`).

What is left is one section, and a model fitted where the question is reproduces it. Fitted on
B's own even pages and generating B's odd pages, the character machine gives **944 types against
the real 848, a ratio of 1.11**; fitted on every other page of the manuscript it gives 1,287, a
ratio of 1.52. Fitted on itself every section lands in one band: **B 1.11, S 1.14, H 1.06, T
1.20**. A model trained on 3,323 tokens of other sections, B's own training size, still gives
1.49, so it is not data volume; B's model applied to S's odd pages gives 0.78 of S's types, so
the two grammars differ in both directions; imposing B's own length distribution moves the
pooled 1.518 to 1.397, so wave 15's length tail is present and is a tenth of the effect
(`wave16/repetition §2-§3`; `data/e04_pooling.json`).

### 1.12 Section B repeats itself more than any other section, and is ordinary at its own size

At a fixed 100 tokens per page all 19 of B's pages give **0.727 types per token**, range 0.663
to 0.779, against S 0.840, H 0.807, T 0.817 and C 0.820, with no overlap except two S pages, and
IT2a repeats it. On wave 17's pagination the same cut gives **0.734** (range 0.672 to 0.798)
(`wave16/repetition §4`; `wave17/register §1`; `data/e01_pages.json`).

Set against 28 real corpora at B's size, that number is ordinary: **eleven of the 28 are at or
below B**, from a liturgy at 0.547 to a devotional treatise at 0.729, and the nearest
neighbours are a technical manual (0.660), a recipe book (0.676), a herbal (0.701), a Spanish
novel (0.710), a legal treatise (0.717), a dictionary (0.717), German recipes (0.719), a
household manual (0.720) and a medical manual (0.721). Ten registers produce it. The catalogue
at 0.748 and the correspondence at 0.903 do not. Across the 28 corpora the page measure is predicted by the expected types in an i.i.d.
sample of the text's own unigram at **R² 0.912**, and B sits **0.014 above that prediction**: the
number is a restatement of the unigram (`wave17/register §2`; `data/e01_pages.json`,
`data/e04_separability.json`).

The shape is outside the real range, narrowly. B's head is **1.42** times the corpus token mass
in ranks 1 to 10 against a real maximum of **1.31** (Augustine), and its tail is **0.68** beyond
rank 400 against a real minimum of **0.61**; no real corpus pairs a head above 1.31 with a tail
below 0.69. Against an i.i.d. resample of the corpus unigram at B's 6,259 tokens, B has 1,403
types (z −16.8) but a *higher* hapax share, 0.666 against 0.608 (z +7.4), and 145 doubletons
against 301 (z −10.0): heavy head, thin middle, full tail. Top-100 coverage is 0.648 against S's
0.494, and B's repeated bigrams have a median distance of 906 tokens with 0.16% inside one line,
so the repetition is in the body of the line and is not phrase copying
(`wave16/repetition §5`; `wave17/register §3`; `data/e03_bands.json`).

The character level points the other way, and the branch does not hide the disagreement. B's
next-glyph breadth is **1.63 bits at order four and 0.83 at order one**, against 2.33 to 2.88 and
1.09 to 1.19 in every real corpus, outside at both orders and still outside after normalising by
each corpus's own glyph entropy (0.43 against 0.56 to 0.69). The word measure says ordinary; the
character measure says outside every real text; neither alone identifies a cause
(`wave17/register §4`; `data/e05_sensitivity.json`).

One profile number has nothing below it: B's doubleton share, **0.103**, against a real minimum
of **0.106** (`wave17/register §5`; `data/e04_separability.json`).

### 1.13 The page's width and the line's lengths are mixtures, not processes

The 0.260 correlation of mean characters per line between adjacent pages is the section mixture
entirely. The null it was first measured against (−0.011) assumes the 82 pages are exchangeable;
they are not, since 70 of the 81 adjacent pairs sit inside one section and 41% of the variance
of page-mean character width is between sections, whose means run 36.1 in C to 52.5 in S.
Permuting page means inside their own section gives a null of **0.225 ± 0.071**, and the
corpus's 0.260 is half a standard deviation above it, p 0.31. Section-centred the correlation is
**−0.021** on ZL3b and **−0.024** on IT2a, so any within-section page-scale width process above
**0.17** is excluded at 95%. The characters-versus-words asymmetry is the same mixture: the
between-section share is 0.408 in characters and 0.291 in words, and one mixture predicts 0.225
and 0.098 for the two measures where the corpus gives 0.260 and 0.112. Lines per page is the
clearest case, 0.773 against a global null of −0.014 and a section null of 0.778
(`wave16/pagewidth §2-§6`; `data/e02_nulls.json`, `data/e03_within.json`,
`data/e04_decompose.json`).

Currier A is the control that stops this being a story about B, and it goes the other way.
There the width correlation is **0.554 against a section null of 0.336**, and A's labels are too
coarse to make a mixture. It is the page's line count: characters per line and lines per page
correlate at −0.63 within H and −0.58 within P, and removing each section's own regression on
line count leaves 0.064. On A the width is a layout property of the page, which is a fact about
illustrated pages and not a composition unit (`wave16/pagewidth §7`; `data/e06_currierA.json`).

The line lengths decompose the same way. The pooled correlation of 0.344 has a null of 0.220,
not zero; the within-page part is **0.111** on ZL3b (null −0.033, z 6.4) and 0.113 on IT2a, and
24.5% of the variance of line length is between pages. Within a page it is not one process: it
is **+0.579 in B**, +0.311 in C, +0.169 in H, +0.113 in T and **−0.151 in S**, and the same five
values replicate on IT2a (+0.595, +0.361, +0.198, +0.113, −0.168). Paragraph arithmetic explains
S and nothing else: paragraphs average 3.80 lines there and the last line is short (6.58 words
against 10.05, over 475 paragraphs), and a model with a page mean, a paragraph mean and a short
final line gives −0.166 in S against −0.151 observed. What closes B is a page-position drift
confined to B, lines shortening from 9.27 words at the top to 7.22 at the bottom. Nothing
crosses the page boundary: last line against first line on within-page-centred lengths is
**−0.013** (null 0.001, z −0.1) in words, against −0.16 for a transplant of real line lengths,
so a source document with its own line breaks is excluded (`wave15/linelength §2-§6`;
`data/e02_lagprofile.json`, `data/e03_paragraph.json`, `data/e04_crosspage.json`).

The one page-scale signal that survives is the page's mean word length: **0.369 against a
mixture null of 0.134** (z 2.5, p 0.006) on ZL3b and 0.374 on IT2a. It does not survive the
quire null (0.369 against 0.270, z 1.2; 0.374 against 0.265, z 1.4), so it is a hint about
quire-level register and not a result (`wave16/pagewidth §7`; `data/e02_nulls.json`).

---

## 2. What is falsified, and by what measurement

Every row is a hypothesis the branch tested and killed. The measurement column is the one that
does the work, not the weakest one available.

| hypothesis | the measurement that kills it | source |
|---|---|---|
| Monoalphabetic or near-monoalphabetic substitution of a European language | 1.17-bit entropy gap; the solver cracks its own control completely and stalls here; top-20 bigram mass 0.677 against 0.30 to 0.32 | `labs/instinct/README.md`; `reports/04-romance-substitution.md` §1-§2 |
| A Semitic abjad behind a 1:1 substitution | the entropy result is close to a proof: no relabelling changes it | `reports/03-abjad-semitic.md` |
| A verbose cipher with a fixed bigram or trigraph per letter | the text's own entropy budget implies 1.0 to 1.4 glyphs per letter, and 3.74% of tokens are single glyphs, which a fixed bigram code cannot produce | `reports/05-verbose-codebook-homophonic.md` §1 |
| A homophonic cipher with a line-local choice rule | among the top 20 types, **0 of 190** pairs is line-disjoint; the top type can hide at most **4.7%** of its 493 tokens; 634 near-neighbour pairs among the top 100 give 63 line-disjoint against 67.2 expected, ratio **0.94** (a simulated line cipher gives 2.37) | `wave8/homophonic §3-§4` |
| A homophonic cipher with free per-token variation | not falsified and not falsifiable: it is observationally identical to ordinary spelling variation, and its one prediction (exchangeable contexts) does not fire | `wave8/homophonic §7`; `wave7/stateful §7` |
| A slot-grammar generator (prefix-stem-suffix, then conditioned slots) | AUC 0.9999 and 0.9276 on quire-held-out folds | `labs/instinct/README.md`; `reports/10`-`12` |
| A per-line or per-block state cipher | types 4,823 to 5,956 at two states and 8,773 at eight; hapax share to 0.72-1.00; repeated trigrams 2 to 15 against 110; onset relabelling collapses the gallows contrast 4.2:1 to 1.07:1; interior relabelling raises H2 to 3.44-3.48 bits | `wave7/stateful §3` |
| A deterministic table lookup with a line-local cursor | fails 9 of 13 corpus features | `wave6/generator-failure §5` |
| A writer with a topic, producing per-page overdispersion | the corpus shows **no** between-page overdispersion (dispersion index at or below 1.0 on Voynich and Latin), and forcing page reuse makes the text more distinguishable (per-page AUC 0.849 and 0.968) | `wave6/generator-failure §5` |
| The f57v ring as a substitution key | 46.3% of glyph tokens outside its set; only 9.44% of body tokens spellable; best possible ordering −1.520 log10 per quadgram against −0.640 for real Latin; Spearman between band position and corpus rank 0.331, p = 0.27, n = 13 | `DESCRIPTIVE_REFERENCE.md` §8; `wave4/REPORT_KEY_SEQUENCES_AND_INK.md` §1 |
| The f1r 24-row margin as a key | a 24-glyph one-to-one mapping cannot produce the entropy, word-length and positional statistics; Davis's 2024 transcription also shows its order disagrees with f49v, f57v and f66r | `DESCRIPTIVE_REFERENCE.md` §9 |
| The sandhi as a rule of the language (phonological, clitic, syntactic) | the rule is absent across a line break (1.09) and fully alive across a comma (3.60) | `wave4/mechanism §2` |
| The sandhi as a full reset at the line start | the observed cross-line lift is 1.09, not 0; the first within-line pair of a new line is back at 2.02 | `wave4/mechanism §2` |
| The collocation rule is why the sandhi looks line-scoped | on the real token stream, breaks from position and form carry the cross-line gap at 0.337; adding the pair count takes it to 0.304 against the corpus's 0.054, and independent line starts reproduce 0.054 on their own | `wave14/boundary §6-§7`; `data/e05_collocation.json` |
| Line-final enrichment as the sandhi seen from the other side | the two ending sets are disjoint: `-am` promotes a following `qo-` at 0.076 against `-dy`'s 0.326, and the sandhi carriers are depleted at line ends (`-edy` 0.057) | `DESCRIPTIVE_REFERENCE.md` §5 |
| "The writer filled the line to a width" | slope of last-word length on space used −0.029; character cv 0.277; the length effect is inverted against all 24 real corpora | `wave10/linebreak §1`; `wave9/sublexicon §6` |
| "The line was planned to a word or character count" | characters-so-far and words-so-far are 0.95 correlated and characters add 0.002 to the log-loss, so the corpus cannot separate them; the tilt is to words | `wave10/linebreak §3` |
| "The break sits at a comma" | no line in either transcription ends at a comma, and the transcription censors a separator at a line end | `wave10/linebreak §9` |
| A/B as two lexicons | 15.8% overlap against 22.7% / 24.1% within-register half-splits | `DESCRIPTIVE_REFERENCE.md` §6.2 |
| The manuscript's phrase repetition is an anomaly | against 15 size-matched non-narrative corpora the envelope is 107 to 1,790 and the manuscript sits inside it (Pliny 107, Columella 129); at 9-token lines 72 against a minimum of 77 | `wave7/genre §4`; `wave7/README.md` |
| The hapax-share departure | withdrawn on the same genre evidence: Pliny 0.741 against the manuscript's 0.682 | `wave7/genre §4` |
| "Passing the 13-feature corpus test means the text looks like a language" | every real language sits 11.0 to 30.1 bands away and every real pair separates on 5 to 12 of 13; a word-for-word substitution cipher of Latin scores identically to Latin (rms 11.00 for both) | `wave6/fingerprint §3-§5` |
| "The per-page discriminator measures forgery" | a second transcription of the same manuscript scores **0.737**, above every generator in the arc (R11 0.597, G1 0.675) | `wave5/discriminator §1` |
| "The manuscript has no line filling" | refuted as stated: the effect is weak, not absent (−0.221, and the last pair carries real association) | `labs/instinct/README.md`; `wave8/line-endings §6` |
| A lexical or class trigger for the sandhi without line scope | predicts the within-line profile and then 1.78 across a break | `wave4/mechanism §2` |
| A ligature artefact (`y` + `q` as one stroke) | 12 tokens containing `yq` in 38,982, and both transcribers put a space there; stated limit: both are EVA | `wave4/mechanism §2` |
| The type surplus is a missing vocabulary mechanism | the generated-to-real type ratio is 1.22 on the manuscript, the smallest of 25 and below every real corpus's own ratio of 1.58 to 5.82; the length control removes half; a section-fitted model reproduces the count at 1.11 | `wave15/inventory §2-§4`; `wave16/repetition §3`; `data/e02_real.json` |
| Section B is the section the character machine cannot follow | fitted on B's own even pages and generating its odd pages, the same model gives 944 types against 848, a ratio of 1.11, and every other section lands in the same band | `wave16/repetition §2`; `data/e04_pooling.json` |
| A page-scale width process in Currier B | the section null is 0.225 ± 0.071 against the corpus's 0.260 (p 0.31), section-centred it is −0.021, and any within-section process above 0.17 is excluded at 95% | `wave16/pagewidth §2-§4`; `data/e02_nulls.json` |
| The distributional signal beyond form is 1.68 bits and the manuscript is far behind every real text | with the expectation computed exactly it is 1.13 at the iid rung and 0.49 after composition and edge nulls, against a real range of 0.496 to 1.468 at the edge rung, a ratio of 0.99 | `wave17/distributional §2-§3`; `data/e02_chain.json` |

---

## 3. What is explained by a mechanism, and what is only described

The distinction this branch cares about: a **mechanism** is a process that generates the
measurement, with a parameter count, and predicts something it was not fitted to. A
**description** is a measurement that nothing generates yet.

### 3.1 Explained by a mechanism

| result | the mechanism | fit | free predictions | source |
|---|---|---|---|---|
| The whole line layer | three position-conditioned word distributions plus a two-parameter logistic width hazard (S2) | 4 structural choices, 2 numbers | line-final `-m` 0.178 (corpus 0.181), `-am` 0.791 (0.803), line-initial gallows 0.243 (0.241), class 801 (803), coverage 0.523 (0.518), length-position 1.668 (1.664), P(final\|`-m`) 0.801 (0.808), single-`-m` 0.828 (0.869), token sd 2.71 (2.68), cross-break MI 0.057 (0.071), page-held-out vocabulary 0.074 | `wave12/joint §3` |
| The `-m` law without a break rule | a line-final vocabulary carrying the form weights; the law is a rate, not a category | 1 to 2 weights | P(final\|`-m`) 0.765 with a single position-free vocabulary; 0.801 with S2; fixed nine-word lines leave it at 0.801 | `wave12/joint §3` |
| The sandhi's line-scope | the boundary form term is a property of the in-line joint and stops at the break; no collocation filter is needed | 0 | independent line starts reproduce the cross-line gap (−0.000 ± 0.042 against 0.054) and the cross MI (0.052 ± 0.005 against 0.071); applying the table across the break collapses the line-initial gallows rate from 0.241 to 0.056 | `wave14/boundary §6, §8`; `data/e05_collocation.json` |
| The boundary form term | a table of P(first glyph \| the previous word's last glyph), with the exact first glyph as output rather than an 8-class onset | 24 cells, one smoothing parameter | generated in-line MI 0.211 against 0.261; sandhi gap 0.363 against 0.401; cross-validated 0.228 against a bias-corrected 0.250 (91%); two and three glyphs of context add information (0.240, 0.244) but generate less MI | `wave14/boundary §2-§4`; `data/e03_generate.json`, `data/e04_oracle.json` |
| The rare-word clustering at 2.66 | a self-citation memory at the section scale | 1 rate (0.040), 2 at most when the page rate is also fitted | section 1.44 (1.44), page-within-section 1.80 (1.77), page 2.59 (2.56), distance profile to 1,000 tokens, IT2a 1.45 / 2.06 / 2.98 | `wave13/pageprocess §4` |
| The line-final class | a form rule on the last three glyphs; the class is what the definition produces plus a shape | 0 | frequency-matched expectation 475.8 types against 803 observed; backed-off last-3-glyph model explains 72% of the excess; routing rare types by measured line-final share closes `-am` to 0.885 and the contrast to 34.3 (34.6) | `wave9/sublexicon §2`; `wave8/line-endings §5` |
| The phrase stock's placement | a phrase memory on top of the line machine | 1 | repeated trigrams 46 to 150 (corpus 110) with the line layer, types and doubleton share unmoved | `wave13/wordterm §6` |
| The page as a unit of composition | the page is marked at both ends and the break across it is at its shuffle floor | 0 | 41/82 short last lines, 74/82 gallows first words, both replicated on IT2a and Currier A | `wave10/pageclustering §3-§4` |
| The registers as one system with a tilt | section and hand per-unit lexicon plus a continuous register parameter | several | occupancy 53/9/38 (51/8/41), section rho 0.815 (0.881), types 6,449 (7,070) | `DESCRIPTIVE_REFERENCE.md` §6.3 |
| The type inventory, section by section | the character machine's own word-length tail, plus a lexicon fitted where the question is | the model's own parameters, nothing new | B 1.11, S 1.14, H 1.06, T 1.20 of the real type count on held-out pages; the pooled model gives B 1.52 | `wave16/repetition §2-§3`; `data/e04_pooling.json` |
| The page's mean width correlation | the section mixture: 41% of the variance of page-mean character width is between sections | 0 beyond the section labels | one mixture predicts 0.225 for characters and 0.098 for words where the corpus gives 0.260 and 0.112; lines per page 0.773 against a section null of 0.778 | `wave16/pagewidth §5-§6`; `data/e04_decompose.json` |
| The character cv | line-fill covariance: words per line and line mean word length are coupled at −0.313 in the corpus and in no model | 0 | breaking the pairing moves the cv from 0.277 to 0.3237, and every generator arm sits at 0.313 to 0.335 | `wave16/pagewidth §8`; `data/e07_cv.json` |
| The within-page line-length correlation | paragraph bookkeeping plus a page-position drift confined to B | 2 (a paragraph-final short line, and a drift slope) | S −0.166 modelled against −0.151 observed; in B the paragraph model gives −0.057 against +0.553 observed, and the drift, lines shortening from 9.27 to 7.22 words down the page, closes the rest; crossing −0.013 | `wave15/linelength §4-§6`; `data/e03_paragraph.json` |

Three of these deserve a warning, because the branch spent waves on them before getting them
right. The line layer was reproduced only once the generator produced **words and breaks in the
same step**; every break-only generator in waves 10 and 11 was structurally unable to, and
their apparent tension between the `-m` law and the width distribution was an artefact of that
(`wave12/joint §1`). The clustering was reproduced only once the mechanism was placed at the
**section** scale; every page-scale process failed the section statistic while overshooting the
page one (`wave13/pageprocess §3`). And the type count was reproduced only once the model was
fitted on the section it was being scored on; a model fitted on a five-section corpus and
applied section by section measures each section's distance from the mixture
(`wave16/repetition §6`).

### 3.2 Described but not explained

| result | the description | what is missing | source |
|---|---|---|---|
| The `-m` word's identity | any `-m` word can end any line: swapping two of the 446 line-final `-m` tokens between their lines changes the line's association with its neighbours by 0.004 bits (z 0.54), against 0.42 bits for interior words | what selects a particular one. Not its context, not its line, not its frequency | `wave11/mword §4`; `wave12/semantics §5` |
| Which words are frequent | the top 50 words are the most rigidly placed in the text (swap cost 3.177 against 0.512 for mid-frequency words) | a frequency-generating process. The inventory is a parameter in every model here, not an output | `wave12/semantics §5` |
| The 65/35 section-to-page split | 0.158 of 0.242 bits is section, 0.085 page-within-section | what makes a section a section, beyond its label and its sizes | `wave10/pageclustering §2`; `wave13/pageprocess §6` |
| The doubleton deficit | one bin, 57 types, r21 0.160 against a real minimum of 0.163, kink −0.550 (rank 1 of 25), 17 within-page repeats against a real median of 72; confirmed at B's size, where 0.103 is below every real corpus's minimum of 0.106 | a process that thins the rare end without destroying the clustering. The model side of this item closed in wave 15, where the length control moves the generated doubleton share from 0.103 to 0.109, exactly the corpus's; what is left is the manuscript's own deficit against real texts | `wave9/doubleton §1-§5`; `wave15/inventory §4`; `wave17/register §5` |
| The phrase stock's content | 110 types from 70 words, median component rank 9, third word the modal continuation in 90 of 110, median gap 2,679 tokens, 3 of 110 in both halves | any process starting from frequencies. The stock is second-order information and must be carried | `wave13/wordterm §3-§5` |
| The distributional residue | 0.49 bits of adjacency inside the line among the text's frequent words, last of 26, broad and weak, 82% of it on the phrase stock's 70 words | whether it is meaning, formulaic repetition, or a weak lexical habit. The branch cannot separate these, and the margin to the weakest real corpus is inside the null's standard error | `wave17/distributional §3-§6`; `data/e05_robust.json` |
| The section structure's origin | five sections, 65% of page association | curatorial, codicological, or compositional. Nothing measured | `wave10/pageclustering §8` |
| B's head concentration | 1.42× the corpus token mass in ranks 1 to 10, 0.68× beyond rank 400, top-100 coverage 0.648, repeated bigrams at a median distance of 906 tokens and 0.16% inside one line | what makes a section concentrate its head. It is not phrase copying, not a thin vocabulary, and not data volume | `wave16/repetition §5`; `wave17/register §3` |
| B's character breadth | next-glyph breadth 1.63 bits at order four and 0.83 at order one, outside every real corpus, 0.43 normalised against 0.56 to 0.69 | how a text with an ordinary word-level profile has an unordinary character-level one | `wave17/register §4`; `data/e05_sensitivity.json` |

### 3.3 Mechanisms that are not unique

Four places where the data cannot choose, and the branch says so rather than picking:

1. **Cipher state or copyist state** for the line-scoped sandhi. Both fit every measurement. The
   drawing-gap survival leans copyist (0.25 and 0.09 at a gap against 0.13 at a line break) but
   rests on 224 and 217 pairs and the two transcriptions disagree (`wave4/mechanism §2`).
2. **Section memory or section vocabulary** for the clustering. The lane built the memory
   version deliberately, because a section table estimated from 23,143 tokens over 5,782 types
   is mostly sampling noise and would manufacture section structure out of nothing; the
   label-permutation null is what keeps it honest (`wave13/pageprocess §2`, §6).
3. **A copyist with a source or a writer with a fixed lexicon** at the corpus level. The
   instrument cannot separate a copy from its source, and a real second transcription of the
   same text passes it 0 of 13 (`wave6/generator-failure §5`).
4. **B's register or B's grammar** at the page scale. The word measure cannot separate them: ten
   real registers produce B's number, and it is the unigram restated. The character measure says
   B is outside every real text and does not say why. Neither measurement alone identifies a
   cause (`wave17/register §1-§5`).

---

## 4. What remains open, each with the number that shows it is open

Ordered by how close they are to closing. The number after each is the gap, not the value.

Wave 17's own list was five items. Four of them are here. The fifth, the rule generator
re-measured with the exact expectation, wave 18 ran and closed; its numbers are in §1.8.
Everything from 4.5 down was already open before wave 14 and no later wave has closed it; it is
carried here because it is still open, not because wave 17 restated it.

**4.1 The 1.06 to 1.20 residual of the section-fitted character model.**
Fitted on its own held-out pages, the character machine lands B 1.11, S 1.14, H 1.06 and T 1.20
of the real type count, and the IT2a replication is the same text. The residual is small and it
is not explained: nothing in the branch says why a section-fitted model is 6 to 20 per cent over
on types, and the pooled 1.52 is a statement about the mixture, not about the section.
Source: `wave16/repetition §3`, §6; `data/e04_pooling.json`.

**4.2 The page's mean word length, a quire-level hint.**
0.369 against a mixture null of 0.134 at z 2.5 on ZL3b (0.374 on IT2a), which dies under the
quire null at z 1.2 and 1.4. It is a hint that quires differ in register, not a result, and it
needs a quire-level test with more quires than nine to become one.
Source: `wave16/pagewidth §7`; `data/e02_nulls.json`.

**4.3 The phrase stock's content.**
240 occurrences against **35.5** expected from the corpus's own first-order chain; three
frequency-based mechanisms fitted to the count reproduce **0 or 1 of the 110** types at 0.04
occurrences each; the growth curve is the null at every fifth (z +0.65, −0.38, +1.06, +0.19,
−1.37); only **3 of 110** types recur in both halves of the text. Carrying the stock reproduces
98 of 110 at 2.10 occurrences. So the stock is information a process must hold, not something a
process can derive. Source: `wave13/wordterm §3-§5`; `wave5/reuse §4`; `wave14/boundary
data/e07_open.json`.

**4.4 The length-position ratio under a form table.**
The corpus's ratio of mean line-final to line-initial word length is **1.664**; under the form
table implemented by prefixing the character model it is **1.234** (F2) and **1.20** under S4.
The table buys in-line MI and pays for it in the line-final short-word profile, and no arm in
the branch has both. Source: `wave14/boundary §8`; `data/e07_open.json`.

**4.5 Cipher state or copyist state.** The drawing gap separates them weakly: survival 0.25
(ZL3b) and 0.09 (IT2a) at a gap against 0.13 at a line break, on **224 and 217 pairs**, and the
two transcriptions disagree on the size. Source: `wave4/mechanism §2`, §4.

**4.6 Whether the line-scoping is in the writing or in the EVA conventions.** Both witnesses
are EVA. A non-EVA witness (CD2a, FG2a, GC2a) would settle it and needs an alphabet mapping
first. Source: `wave4/mechanism §4`; `DESCRIPTIVE_REFERENCE.md` §14.

**4.7 A residual lexical component in the `-y` class.** chi² **805 on 588 df** after page
stratification: the segmental account is dominant and not the whole story. Source:
`wave4/mechanism §4`.

**4.8 The two line-final rate sets.** `-am` reads 0.72 to 0.73 in the four-file sweep and 0.796
to 0.803 in the mechanism lane. Both are reproducible in their own scope; the difference is the
denominator. Anyone quoting these must state it. Source: `DESCRIPTIVE_REFERENCE.md` §5.

**4.9 The jar labels.** 40 loci on four pages. A real effect on a small sample. It needs a
second reader and a wider net over illustration labels. Source: `wave4/labels §2`, §8.

**4.10 Currier A.** Never fitted. The `-m` law is **0.517** on A against 0.808 on B (171 of 331
tokens, lift 3.76), and the sandhi strength is 49.7 against 78.1. Every generator in waves 4 to
17 is a Currier B generator, and the one Currier A measurement since, on page width, found a
layout property rather than a composition unit. Source: `wave11/mword §7`; `wave4/generator
§9`; `wave16/pagewidth §7`.

**4.11 Two physical questions.** The four non-EVA glyphs on f57v are unresolved because f57v is
not in the 2014 multispectral set; and the retracing question needs the raw single bands for
070v1 and 071r, which the composites cannot replace. Source: `DESCRIPTIVE_REFERENCE.md` §8,
§10.

**4.12 What the sections are.** The section statistic is the one that carries label-specific
information (1.44 against 1.10 permuted), and nothing in the branch says what a section is
beyond its label and its size. Source: `wave13/pageprocess §6`.

---

## 5. Claims this branch withdrew, with what replaced them

Kept in the open, in the branch's own style. The replacement is the number or statement to use
instead. The first table is the record up to wave 13 and every row in it still stands as
written. The second is what waves 14 to 17 forced.

### 5.1 The record to wave 13

| claim as first stated | what killed it | replacement | where |
|---|---|---|---|
| `daiin` = 798; minimal-pair density 0.768 corpus / 0.527 per page | the parse deleted `<->`, which IVTFF 2.0 defines as a separator; 758 pairs were glued | `daiin` **849** (848 with apostrophes as breaks); MPD **0.820 corpus / 0.616 per page**; every downstream figure recomputed | `labs/instinct/README.md`; `wave4/generator §1.1` |
| "Neither 848 nor 739 is a token count" | 848/849 is right; 739 needs a parse that treats neither commas nor `<->` as separators | 849 is the count; 739 is the artefact | `labs/instinct/README.md` |
| 7 of 8 structural laws holding; repeated 4-grams wobbly | the larger counts treated the f57v single-glyph band as a text line | **8 of 8 categories** across three witnesses; running-text repeated 4-grams **0 to 2** per file; full-scope 19/16/18/16 | `wave3/README.md`; `DESCRIPTIVE_REFERENCE.md` §3 |
| Cross-line `-y` → `qo-` = 13.1%, unqualified | mixed scopes; the number is valid only under Scope A | **13.04-13.09%** under Scope A; Scope B gives 3.88-4.00% of transitions; about a **2×** drop at the break, not 2.6× | `wave3/README.md` |
| The sandhi span is 30-fold | two suffix definitions mixed in one table | **8.4-fold** under one ends-with definition (0.047 to 0.394) | `DESCRIPTIVE_REFERENCE.md` §4 |
| Line-final enrichment is the sandhi seen from a line break | the two ending sets are disjoint | two separate positional systems | `DESCRIPTIVE_REFERENCE.md` §5 |
| Register to boundary-MI correlation (+0.447 / −0.387) | length-confounded; sign depends on the MI definition | withdrawn entirely; the surviving register result is register to **sandhi** strength, partial rho +0.311, p = 0.010, n = 67 | `DESCRIPTIVE_REFERENCE.md` §6.4; `wave3/README.md` |
| "The shared lexicon fixed the inventory problem" | the comparison used the B-prose baseline against a mixed A+B corpus | backwards: the per-unit lexicon gives **6,449** types against 7,070; the shared lexicon gives 4,489 and breaks inventory | `DESCRIPTIVE_REFERENCE.md` §6.4 |
| A and B are two lexicons | no control for within-register overlap | registers select different vocabulary from **one system**: 15.8% against 22.7% / 24.1% within-register | `DESCRIPTIVE_REFERENCE.md` §6.2 |
| Per-unit line widths help | H2 2.211 per-unit against 2.105 pooled; types 5,768 against 6,449 | withdrawn; the width distribution is a manuscript-level property | `DESCRIPTIVE_REFERENCE.md` §6.4 |
| The f57v band is "repeated four times" (4×17) | Stolfi's title counts the repeats, not the occurrences | **17 signs, five inked passes, 85 cells** | `DESCRIPTIVE_REFERENCE.md` §8 |
| The f57v band is a candidate key | 46.3% of glyph tokens outside its set; only 9.44% of body tokens spellable | not a key and cannot be one; an abecedary, a decorative ring or a counting scale remain | same |
| The f1r 24-row key is untestable for lack of a mapping | Davis transcribed the three columns in 2024 | superseded: the mapping exists and still does not make it a key | `DESCRIPTIVE_REFERENCE.md` §9 |
| The manuscript's phrase repetition is anomalous | every comparison corpus was narrative prose | inside the non-narrative envelope **107 to 1,790** (Pliny 107); the surviving claim is a technical or natural-history register with a large vocabulary | `wave7/genre §4`, §8 |
| The hapax-share departure | same control | inside the envelope (Pliny 0.741 against 0.682) | `wave7/genre §4` |
| The per-page discriminator measures forgery, floor 0.493 | a second transcription of the same text scores **0.737**, above every generator | the floor for this question is the transcription floor; the per-page verdict is about arrangement, and a corpus-level test is needed for inventory | `wave5/discriminator §1` |
| `growth` is a language feature | reads 1.216 in transcription order and 1.001 under 20 random page orders | it measures page order; every rejection resting on it is an artefact | `wave6/generator-failure §3` |
| `dol` → `dal` between A and B, and rank-1 self-matches of core words | not reproducible under four measurement variants | the `-ol` → `-edy` half of the shift reproduces (rank 1 in three of four variants) | `labs/instinct/README.md` |
| "446 of 481 lines, 93 per cent, end at their `-m` word" | numerator and denominator are counts of different things: 446 is line-final `-m` tokens, including 28 in lines with two or more | **418 of 481, 86.9%**; P(line-final \| `-m`) = 0.808 | `wave10/linebreak §4`; `wave11/mword §1` |
| The manuscript repeats 823 trigrams | 823 is the **median of the 23-corpus real band**, read into the corpus's column | the corpus's value is **110**; z = −1.19 against that band | `wave13/wordterm §1`; `wave12/README.md` |
| The rare-word clustering is a page-level process, with a missing middle between 1.26 and 15.2 | decomposed by scale it is 1.44 (section) × 1.77 (page-within-section) | a **section-scale** self-citation process; the page ratio is a free consequence of the nesting | `wave13/pageprocess §1`, §4 |
| No memoryless procedure works, and the `-m` law and the width distribution are in tension | both conclusions came from generators that generated breaks only, on a fixed token stream | a joint model decouples them: S2 gets both, and fixed nine-word lines leave the law at 0.801 | `wave11/lookahead §4`; `wave12/joint §1` |
| The last word is not conditioned on the previous word, so freeing that draw is safe | the last pair carries **0.259 bits** of excess association against 0.252 for interior pairs (IT2a 0.259 against 0.235) | the premise is false; freeing the draw removed real association and cost boundary MI | `wave8/line-endings §6` |
| No single mechanism produces both the doubleton share and the clustering (8.8 to 11.6 against 2.66) | obtained by deforming a real corpus, and the mechanism was placed at the page scale | much smaller at the section scale: doubleton 0.120 against 0.109 on ZL3b, both landing on IT2a; the residual is at the scale of the transcription difference | `wave9/doubleton §6`; `wave13/pageprocess §5` |
| The word-to-word residual is one failure with three faces | the phrase stock and the boundary form term are independent: injecting all 240 occurrences leaves MI at 0.011 and the sandhi at 0.017 | **two failures**: a boundary form term (reached by the onset table, finishable by a finer one) and a lexical stock term (not reachable by any form table) | `wave13/wordterm §1`, §6 |
| The held-out rule generator scores 0.48 | the letter-mix parameter varied by fold, making the pooled classifier's direction inconsistent | **0.543 ± 0.041** | `wave4/generator §8` |
| The phrase-memory rate can be solved by two probes (p = 0.553 for 110) | at p = 0.553 it produced **281**: the response is a cliff, not a line | the operating point is p = 0.35, and the cliff is part of the result | `wave5/reuse §8` |
| Minimal-pair density is 2.7× Latin at matched type count | the matched-type comparison is biased by vocabulary size | the honest number is matched tokens: **2.0×** corpus-wide | `reports/24-verifier-metric-note.md` |
| The six line-final endings are a natural class | `-im`, `-sy` and `-lo` have higher rates than `-an`, which is included | the crisp law is one glyph: **`-m`, 0.808**, with the six as a chosen illustration | `wave8/line-endings §1` |
| The `-m` law is a Currier B law | Currier A gives 0.517 against a 0.137 baseline, lift 3.76 | graded and corpus-wide: full strength in B, half in A | `wave11/mword §7` |
| The page-scale clustering ratio is a test the models fail | shuffling within a page leaves the ratio at 2.64 against 2.66, because every word stays on its own page | the statistic measures page composition, not order; the section statistic is the one with label-specific power | `wave12/README.md`; `wave13/pageprocess §6` |
| Form similarity predicts distributional similarity | Spearman −0.044 to +0.021, r² ≤ 0.0035, in every corpus | withdrawn as an instrument | `wave12/semantics §4` |
| The half-split prediction test measures meaning | it is maximised by a deterministic successor table | withdrawn; it measures determinism | `wave12/semantics §4` |
| Wave 12's S2 produces 26 repeated trigrams | five seeds give 11, 14, 14, 14, 16 | the count is noisy at this size; the comparison that matters is S4's 46 against the phrase arm's 150 | `wave13/wordterm §6` |

### 5.2 What waves 14 to 17 forced

| claim as first stated | what killed it | replacement | where |
|---|---|---|---|
| Wave 13: "the same MI on two-glyph contexts is **0.546** and on three-glyph contexts **1.49**", so a coarse table is leaving form information on the table | both numbers are the diagonal of a grid in which the context width *and* the output width grow; widening only the context gives 0.342 and 0.494 raw | 0.546 and 1.49 are `ctx2->first2` and `ctx3->first3`; the corrected ladder is 0.261, 0.342, 0.494 raw and 0.228, 0.240, 0.244 cross-validated | `wave14/boundary §1`, §9; `data/e02_tables.json` |
| Wave 12: the 8×8 onset table is "coarse rather than wrong" | the alphabet, not the context, is the binding constraint: the MI from the final glyph to the 8-class onset is 0.229, and the unconstrained 15-glyph `x` class carries 14% of onsets | the table was at 79% of what its alphabet allows; with the exact first glyph as output it reaches 91% of the bias-corrected information | `wave14/boundary §3-§4`, §9; `data/e03_generate.json` |
| Wave 10: "the collocation rule is why the sandhi looks line-scoped" | on the real token stream the pair count moves the cross-line gap from 0.337 to 0.304 against the corpus's 0.054, and independent line starts reproduce 0.054 on their own | the rule's break-rate gradient stands (0.124, 0.052, 0.037, 0.015, 0.000); its role in the sandhi does not. The line-scope is the line boundary itself | `wave14/boundary §6-§7`, §9; `data/e05_collocation.json` |
| Wave 13: the type count and hapax share are "the vocabulary model's own inflation" and belong to a word-to-word term | half is the character model's word-length tail, an instrument artefact reproduced on all 24 real corpora and larger there; the other half is section B | then withdrawn entirely: a model fitted on B's own pages reproduces B's type count at 1.11, and nothing is left for a word-level term to explain | `wave15/inventory §7`; `wave16/repetition §6`; `data/e02_real.json`, `data/e04_pooling.json` |
| Wave 13's open item: "the generator gives 5,612 types against 4,823 (+16%); reaching 4,683 types needs a section rate of 0.25, at which hapax is 0.591 and the doubleton 0.164" | the surplus is not a property of the text: the manuscript's own generated-to-real ratio is 1.22, the smallest of 25, and the length control removes half of it | the inventory comes off the open list as a missing mechanism; what remains is the 1.06 to 1.20 residual of the section-fitted model (§4.1) | `wave15/inventory §2-§4`; `wave16/repetition §3` |
| Wave 15: "B's types per token is 0.224 against the model's 0.341, and its hapax share 0.666 against 0.724. That is a fact about the text" | 0.341 and 0.724 are the pooled model's predictions for B, not the character machine's; the same model fitted on B gives 0.266 in sample and 0.321 held out | both pairs of numbers kept, the attribution lost: the residual is 1.50 and it is evidence about the corpus's character-level heterogeneity | `wave16/repetition §6`; `data/e04_pooling.json` |
| Wave 15: B is "the one place where the character machine cannot follow" | fitted on B's own even pages the model gives 944 types against 848, a ratio of 1.11; every section lands between 1.06 and 1.20 | the first half is confirmed and sharpened: B is where the manuscript reuses words most. At its own size that is an ordinary number, eleven of 28 real corpora are at or below it | `wave16/repetition §2`, §6; `wave17/register §1-§2` |
| Wave 15: "the one signal that does cross is the page's mean width ... there is a slower process at the page scale, in width rather than in words, and it is a hint and not a result" | the null was a global shuffle; pages come in section blocks, and permuting inside the section gives 0.225 ± 0.071 against the corpus's 0.260, p 0.31 | withdrawn in full: there is no page-scale process in the width of Currier B. The 0.260 is the section mixture, and the failure to replicate on words is the same mixture on a smaller between-section share (0.291 against 0.408) | `wave16/pagewidth §2-§5`, §10; `data/e02_nulls.json` |
| Wave 15: "the page-mean width correlation of 0.260 (z 2.5, n 81) does cross page boundaries and nothing in this lane explains it; it is the one surviving page-scale serial signal" | the z was measured against a null of −0.011 for a manuscript whose pages come in section blocks; section-centred the correlation is −0.021 | withdrawn; any within-section page-scale width process above 0.17 is excluded at 95% | `wave16/pagewidth §4`, §10; `data/e03_within.json` |
| Wave 15: "the only page-scale signal is a weak correlation of mean width between adjacent pages" | as above | withdrawn; the page-scale signal that survives within section is in mean word length (0.369 against 0.134), and it does not survive the quire null | `wave16/pagewidth §7`, §10 |
| Wave 15's open item 2: "the page-mean character width correlation, 0.260 at z 2.5 on 81 pages, unexplained" | the section mixture explains it | closed as explained | `wave16/pagewidth §10` |
| Wave 14's open item: "the word-length distribution as line character width (cv 0.277 against 0.330)" | the word-length distribution is right; what the models miss is the coupling between words per line and line mean word length, which is −0.313 in the corpus | restated: break the pairing and the cv moves from 0.277 to 0.3237, and every generator arm sits at 0.313 to 0.335. It is line-fill covariance, not a word-length error | `wave16/pagewidth §8`, §10; `data/e07_cv.json` |
| Wave 15: "the writer's line lengths come in runs", quoted as 0.344 against a null of 0.221 | the pooled correlation mixes pages with different means, so its null is 0.220; the within-page part is 0.111 at z 6.4, +0.579 in B and −0.151 in S | withdrawn in that form. What stands: in B, lines shorten down the page and reset at it; in S, lengths are set by the entry and the page is not a container. Nothing crosses the page boundary (−0.013 against −0.16 for a transplant) | `wave15/linelength §2-§9`; `data/e02_lagprofile.json`, `data/e04_crosspage.json` |
| Wave 12, §3 and the §7 row "unrelated collocation excess, d = 1": "**1.68 bits**", stated as a property of the text | the estimator's expectation was a five-shuffle average and was exactly zero for four of the 330 attested pairs, which carried 16.5% of the number; with the exact expectation the same estimator reads 1.659 against a null of 0.529 | **1.13** at the iid rung, **0.63** at the line rung, **0.49** at the edge rung. The number stands as the output of wave 12's estimator and is withdrawn as a property of the text | `wave17/distributional §1-§3`, §7; `data/e01_null.json`, `data/e02_chain.json`, `data/e06_withdraw.json` |
| Wave 12: "the manuscript is last of 25 again ... the next lowest is english_index at 2.69, 1.6 times the manuscript's value" | 52% of english_index's number was the same arithmetic | english_index is **1.53** and the ratio is **1.35** at the iid rung, **1.02** at the line rung, 1.13 on matched lines | `wave17/distributional §7`; `tables/t01_published_vs_exact.csv` |
| Wave 12, §8 verdict row 4: "the form generator sits at the shuffle floor, 0.59 against the manuscript's 1.68" | wave 18 re-measured the arm with the exact expectation: the generator is 0.395 against a null of 0.575, **8.0 standard errors above its own floor**, and the 0.59 was an excess read as a floor | the ratio survives at **2.86** and the gap falls from 1.085 to **0.735 bits**; the arm does not separate the manuscript from a real text, whose ratio to its own generator runs 2.00 to 8.49, and the manuscript's generator keeps **35.0%** of its excess against a real median of **17.1%** | `wave18/rulegen §2-§4`; `data/e01_reproduce.json`, `data/e02_chain.json`, `data/e03_cross.json` |
| "The one non-form signal that survived a null", and §3.2's row "the distributional residue, 1.68 bits of form-independent collocation, last of 25" | it survived the null it was given and does not survive the composition null: 0.50 of the 1.13 is composition and 0.14 is edge grammar | it is not zero: 0.49 bits of adjacency inside the line among the text's frequent words, last of 26, margin 0.014 to 0.19 bits depending on the line geometry, profile `german_pharm`'s | `wave17/distributional §3-§7`; `data/e05_robust.json`, `data/e06_withdraw.json` |
| Wave 12, §9: "the instrument says only how much association there is that form does not explain" | it says that about pairs sharing a line, and it has no null for line composition | with a composition null it stops separating the manuscript from a weak real text | `wave17/distributional §7` |
| Wave 16's open item 1: whether any real corpus of B's size shows a 0.62 page-level types-per-token profile | 28 real corpora at B's size: eleven are at or below B, and the measure is the unigram restated at R² 0.912 | closed: the page measure cannot separate B's register from B's grammar. What is open in its place is the character-level disagreement (§1.12, §3.3) | `wave17/register §1-§2`; `data/e01_pages.json` |

---

## 6. Where two waves disagree, which one stands, and why

Fifteen disagreements are on the record. Each is also a lesson about method, which is why they
are kept rather than tidied away.

**6.1 The repetition anomaly. Wave 6 against wave 7. Wave 7 stands.**
Wave 6 put the manuscript's 110 repeated trigram types outside every real corpus it had
(242 to 1,239) and called it the one feature no real language shares
(`wave6/fingerprint §2`). Wave 7 reran the same instrument on 15 size-matched non-narrative
corpora and got an envelope of 107 to 1,790, with Pliny at 107 and Columella at 129
(`wave7/genre §4`). Wave 7 stands, and the reason is not a better measurement of the manuscript
but a better comparison set: every wave-6 corpus was narrative prose, which repeats dialogue
tags, names and formulaic openings. **Lesson: an anomaly is a claim about a comparison set, and
a comparison set drawn from one register cannot support one.** The surviving claim is narrower
and more useful: this text repeats phrases at the level of a technical or natural-history
register with a large vocabulary.

**6.2 The 823. Wave 12 against wave 13. Wave 13 stands.**
Wave 12's joint report prints "repeated trigrams 26 against 823" twice, and its own data file
`wave12/joint/data/e06_features.json` carries `rep3: 110` in the real column. 823 is the
**median of the 23-corpus real band** (10th to 90th percentile 273 to 1,475), read into the
corpus's column (`wave13/wordterm §1`). Wave 13 stands because it recomputed the value under
four definitions (110 within-line, 117 over the flat stream, 155 whole manuscript, 155
digraph-merged) and because the data file agreed with it all along. **Lesson: the number in the
prose is not evidence; the data file behind it is. And a band statistic and a corpus statistic
look identical in a table.**

**6.3 The 446 of 481. Wave 10 against wave 11. Wave 11 stands.**
Wave 10 reported that 481 lines contain exactly one `-m` word and "446 of them (93 per cent)"
end at it (`wave10/linebreak §4`). 446 is the count of `-m` tokens in the last position of a
line, 28 of which sit in lines holding two or more `-m` words. The rate is **418 of 481, 86.9%**
(`wave11/mword §1`). Wave 11 stands; the finding survives at 87%. **Lesson: check that the
numerator and the denominator are counts of the same thing. A correction that leaves the
conclusion standing still has to be made, because the next reader will build on the number.**

**6.4 The page-level process. Wave 12 against wave 13. Wave 13 stands.**
Wave 12 named the page-level process as one of two remaining generative failures, with the
clustering at 2.66 against 1.26 for independent words and 15.2 for a page pool
(`wave12/joint §3`, §9). Wave 13 decomposed the same statistic by scale: 1.44 at the section
level times 1.77 for page-within-section, and only a section-scale memory lands both
(`wave13/pageprocess §1`, §4). Wave 13 stands. The 2.66 was never a page statistic; it is a
section effect seen through a page-shaped window. **Lesson: match the scale of the mechanism to
the scale that carries the statistic.**

**6.5 The look-ahead. Wave 11 against wave 12. Wave 12 stands.**
Wave 11 concluded that no memoryless procedure works and that the `-m` law and the width
distribution pull against each other, because every procedure that stops at `-m` words gets the
law and loses the width (`wave11/lookahead §4`). Wave 12 showed that both conclusions came from
generators that kept the real token stream and generated only the breaks. In a joint model the
law and the width decouple: S2 gets both, and with every line forced to nine words the width
collapses while the law is unchanged at 0.801 (`wave12/joint §1`, §3). **Lesson: a model class
can make a real property look impossible.**

**6.6 The last-word draw. Wave 7 against wave 8. Wave 8 stands.**
Wave 7 assumed the line-final word is not conditioned on the previous word and freed that draw
to improve the six endings. Wave 8 measured the last pair against a permutation null for the
bias of an MI estimate: **0.259 bits** of excess association on ZL3b against 0.252 for interior
pairs, and 0.259 against 0.235 on IT2a. Freeing the draw removed real association, which is why
it cost boundary MI (`wave8/line-endings §6`). **Lesson: an assumption made to make a model
work is a hypothesis, and it needs its own measurement.**

**6.7 The doubleton paradox. Wave 9 against wave 13. Wave 13 stands, with a smaller paradox.**
Wave 9 fitted the doubleton share and left the clustering at 8.8 to 11.6, or fitted the
clustering and got a doubleton share of 0.058 with 10,745 types, and concluded no
single-parameter mechanism produces both (`wave9/doubleton §6`). Wave 13 reproduced wave 9's
arithmetic on a generative base and then showed that a section-scale process adds **cross-page**
doubletons, which is exactly the subset the manuscript has in normal quantity: 0.120 against
0.109 on ZL3b at the section-matching rate, 0.113 at the page-matching rate, and both properties
at once on IT2a (`wave13/pageprocess §5`). Wave 13 stands. **Lesson: a process can be right at
one scale and destructive at another.**

**6.8 One failure with three faces. Wave 12 against wave 13. Wave 13 stands.**
Wave 12 called in-line MI, the sandhi gap and repeated trigrams "one failure with three faces",
on the evidence that an 8×8 onset table closed 70% of the MI and 88% of the sandhi and left the
trigrams at 44 (`wave12/joint §3`). Wave 13 injected all 240 phrase occurrences and left MI at
0.011 and the sandhi at 0.017, so the stock does not carry the boundary term either: they are
**two independent terms** (`wave13/wordterm §1`, §6). **Lesson: closing one statistic with one
mechanism does not show that the others share its cause.**

**6.9 Whether the `-m` law is a Currier B law. Wave 8 against wave 11. Wave 11 stands.**
Wave 8 measured the law on B and described it as a Currier B law, noting that it weakens on A
(`wave8/line-endings §1`). Wave 11 measured A for the first time: 171 of 331 `-m` tokens
line-final, **0.517** against a 0.137 baseline, lift 3.76, and 141 of 212 single-`-m` lines
ending at it (`wave11/mword §7`). Wave 11 stands: the law is graded and corpus-wide, full
strength in B and half in A. **Lesson: "weakens on A" and "is a B law" are different claims, and
only the first was measured.**

**6.10 The trigram residual. Wave 5 against wave 6. Wave 6 stands, and wave 12 explains the
split.** Wave 5 measured the generator at 28 repeated trigrams against 110 and treated the
deficit as a separate repetition channel (`wave5/reuse §5`). Wave 6 forced the corpus's own
count multiset and got **154 against 110**: the deficit inverted, so wave 5's excess was a
symptom of the generator's flattened spectrum (`wave6/generator-failure §4`). Wave 6 stands for
a generator that carries word identities. The residual reappears at 26 in wave 12 because S2
generates words from a character model, which cannot produce the corpus's actual phrases
(`wave12/joint §3`); wave 13 then closes it with a phrase memory (`wave13/wordterm §6`).
**Lesson: a residual measured against one generator is a statement about that generator until a
second, structurally different generator is scored on the same statistic.**

**6.11 The two-glyph MI. Wave 13 against wave 14. Wave 14 stands.**
Wave 13 read 0.546 and 1.49 as the same statistic at a wider context and concluded the 8×8
table was coarse. Both numbers are the diagonal of a grid in which the context and the output
widen together; widening only the context gives 0.342 and 0.494 raw, 0.240 and 0.244
cross-validated (`wave14/boundary §1`, §9). Wave 14 stands because it re-derived the ladder from
the table itself and reproduced wave 13's numbers exactly as a different cell of the same grid.
**Lesson: a definitional error can look like a finding, and the way to catch it is to rebuild
the number from the table rather than to quote it.**

**6.12 The collocation rule. Wave 10 against wave 14. Wave 14 stands.**
Wave 10 explained the sandhi's line-scope as an avoidance of the strongest collocation: the
break avoids `-y` → `qo-`, so the pair rarely crosses a break. Wave 14 measured what the rule
does: the cross-line gap falls from 0.337 to 0.304 against the corpus's 0.054, and independent
line starts reproduce 0.054 without any rule (`wave14/boundary §6-§7`). Wave 14 stands. The
break-rate gradient by pair count is real; the causal role is not. **Lesson: a rule that
correlates with a boundary can be a consequence of it rather than its cause, and the test is
whether the rule can produce the observed value.**

**6.13 The type count. Wave 13 against waves 15 and 16. Waves 15 and 16 stand.**
Wave 13 attributed the type surplus and the hapax excess to a word-to-word term. Wave 15 found
half of it to be the character model's word-length tail, reproduced on all 24 real corpora and
larger there, and the other half section B; wave 16 found that a model fitted on B's own pages
reproduces B's type count at 1.11 and left nothing for a word-level term to explain
(`wave15/inventory §7`; `wave16/repetition §6`). Waves 15 and 16 stand. **Lesson: localise
before fitting. One number that looks like one failure can be two causes in two places, and one
of them can be the instrument.**

**6.14 B's attribution. Wave 15 against wave 16. Wave 16 stands.**
Wave 15 read B's 0.224 types per token against the model's 0.341 as a fact about B's
vocabulary. Those are the pooled model's predictions for B; the model fitted on B gives 0.266 in
sample and 0.321 held out, and the residual is 1.50 rather than 1.52
(`wave16/repetition §6`). Wave 16 stands: the numbers survive, the attribution does not.
**Lesson: fit the instrument where the question is. A model fitted on a five-section corpus and
applied section by section measures the sections' distance from the mixture.**

**6.15 The 1.68. Wave 12 against wave 17. Wave 17 stands.**
Wave 12 published 1.68 bits of form-unrelated collocation against 0.59 for its rule generator
and 2.69 to 11.20 in real corpora. Wave 17 found the expectation had been estimated from five
shuffles, recomputed it in closed form, and got 1.13 against a null of 0.529, with the same
artefact inflating every real corpus's number by 48.5% to 80.3% (`wave17/distributional §1-§2`).
Wave 17 stands. **Lesson: an expectation estimated by Monte Carlo is zero for the small counts
that carry a plug-in divergence, and the corpora that suffer most are the sparsest ones.**

The generator half of that comparison is no longer hanging. Wave 17 withdrew the 0.59 against
1.68 until the generator arm was re-measured, and wave 18 did it: 0.395 against a null of 0.575
with the exact expectation, 8.0 standard errors above its own floor, so wave 12's sentence is
wrong on both of its numbers and wrong in what it called a floor. The ratio survives at 2.86 and
the gap halves to 0.735 bits, but the arm cannot carry an inference about the manuscript: every
real corpus sits 2.00 to 8.49 times above its own generator, the manuscript is rank 2 of 25 in
that range, and its form generator keeps a larger share of its excess than 23 of the 24 real ones
keep of theirs (`wave18/rulegen §3-§4`). Wave 18 stands over wave 12 on this question and adds
nothing to wave 17's verdict on the 1.13. **Lesson: a floor is a null, not the smaller of two
excesses, and a null fitted to the text it is scored on flatters that text.**

---

## 7. Method rules this branch earned the hard way

1. **Every claim gets a null built from the same corpus and the same construction.** The five
   kinds of null in §0.4 are not interchangeable, and a tolerance calibrated on one is not
   transferable.
2. **Match the scale of the mechanism to the scale that carries the statistic.** Page processes
   cannot produce section structure; a page-shaped window hides it (§6.4).
3. **A count is not the phenomenon.** 110 repeated trigrams is matched by a first-order chain
   that reproduces 0 or 1 of the 110 types at 0.04 occurrences each against the real 2.18
   (`wave13/wordterm §4`). Score the material, not the count.
4. **A model class can make a real property look impossible.** Break-only generators produced a
   tension that a joint model dissolved (§6.5).
5. **A generator that reproduces a metric set is one member of the set of processes that do.**
   Wave 12's S2 reproduces eleven line measurements from four structural choices and two
   numbers, and nothing in it says what a word means (`wave12/joint §3`).
6. **Check the comparison set before calling something an anomaly.** Narrative prose was the
   wrong control for phrase repetition (§6.1); 24 real corpora at the same size were the wrong
   control for a type surplus that every one of them also shows (§6.13).
7. **Quote the parse, the scope and the denominator with every number.** Three corpus baselines,
   two `H1`/`H2` conventions, two line-final rate sets, and one 823 that was a band median
   (§0, §5).
8. **Withdraw in the open, and keep the withdrawal in the text.** Every correction in §5 is
   still visible where it happened, because the correction trail is part of the result.
9. **A statistic that rises with the number of types in the set needs its types matched.**
   Minimal-pair density goes from 0.522 at 1,000 types to 0.820 at 4,823 (`wave4/generator §6`);
   the near-neighbour density behaves the same way (`reports/24-verifier-metric-note.md`).
10. **Compute the expectation in closed form, and compare excesses, not raw values.** A
    plug-in divergence restricted to attested pairs reads positive on a sample from its own
    null, and a five-shuffle expectation is zero for the small counts that carry it (§6.15).
11. **A null must keep the grouping the statistic mixes over.** Permuting inside the section,
    the page, the line and the line's two ends took 0.50 of 1.13 in composition and 0.14 in edge
    grammar; a global shuffle took none of it and made a mixture look like a process
    (`wave16/pagewidth §2`; `wave17/distributional §3`).
12. **Fit the instrument where the question is.** A model fitted on a five-section corpus and
    applied section by section measures the distance between the section and the mixture
    (§6.14).

---

## 8. What a new researcher should do next, in order

Each item is bounded and has a number attached. Nothing here requires a decipherment.

1. **Explain the 1.06 to 1.20 residual of the section-fitted model** (§4.1). It is the smallest
   live generative gap in the branch and the only one left in the type inventory.
2. **Test the page's mean word length at the quire scale** (§4.2). Nine quires is too few for
   the null it dies under; a wider set of gatherings, or a within-quire design, would decide
   whether it is a register hint or nothing.
3. **Attack the phrase stock's content** (§4.3). Three mechanisms land the count and reproduce
   0 or 1 of the 110 types. Any account has to produce the material, not the count.
4. **Recover the length-position ratio under the form table** (§4.4). 1.664 in the corpus,
   1.234 under F2. The table buys in-line MI and pays here, and no arm has both.
5. **Measure Currier A properly** (§4.10). Every generator here is a B generator, and A's `-m`
   law is half strength (0.517) with a sandhi strength of 49.7 against 78.1. A is the cheapest
   untested half of the manuscript.
6. **Settle the EVA question with a non-EVA witness** (§4.6). The line-scoping of the sandhi and
   the line-final class both rest on two EVA transcriptions. CD2a, FG2a and GC2a need an
   alphabet mapping, and that mapping is a bounded piece of work.
7. **Do not rerun the corpus-level language test to identify a language.** It cannot: every real
   language is 11.0 to 30.1 bands away and a substitution cipher of Latin scores identically to
   Latin (`wave6/fingerprint §3`, §5). It is a test for "not one of our generators" and nothing
   more.

---

## Appendix A. Where the numbers live

| topic | lane | key files |
|---|---|---|
| parse, scale, entropy, cipher lanes | `reports/01` to `reports/24` | each report names its own scripts and JSON in `code/` |
| independent verification, both labs | `reports/20` to `reports/24` | verifier's own code in `code/05`, `code/06` |
| 13-round generator arc | `generator/` | `reports/FINAL_REPORT.md`, `metrics/REAL_PINNED.json` |
| meaning, morphology, registers | `wave2/`, `wave3/` | `reports/`, `verification/` |
| sandhi mechanism, rule generator, labels | `wave4/` | `mechanism/data/a*.json`, `generator/data/e0*.json`, `labels/json/e*.json` |
| phrase stock, corpus discriminator | `wave5/` | `reuse/data/e0*.json`, `discriminator/data/c0*.json` |
| what the 13 features detect, language cloud | `wave6/` | `generator-failure/data/e0*.json`, `fingerprint/data/e0*.json` |
| stateful models, genre control | `wave7/` | `stateful/data/e0*.json`, `genre/data/e0*.json` |
| line-final law, homophonic cipher | `wave8/` | `line-endings/data/e0*.json`, `homophonic/data/e0*.json` |
| line-final class, doubleton deficit | `wave9/` | `sublexicon/data/e0*.json`, `doubleton/data/e0*.json` |
| the break, page clustering | `wave10/` | `linebreak/data/e0*.json`, `pageclustering/data/e0*.json` |
| look-ahead, the `-m` word | `wave11/` | `lookahead/data/e0*.json`, `mword/data/e0*.json` |
| joint generation, distributional space | `wave12/` | `joint/data/e0*.json`, `semantics/data/e0*.json` |
| section-scale process, phrase stock | `wave13/` | `pageprocess/data/e0*.json`, `wordterm/data/e0*.json` |
| boundary form table, its ceiling, the open list | `wave14/` | `boundary/data/e0*.json`, `boundary/tables/t0*.csv` |
| type surplus, line-length decomposition | `wave15/` | `inventory/data/e0*.json`, `linelength/data/e0*.json` |
| section B, page width, cv | `wave16/` | `repetition/data/e0*.json`, `pagewidth/data/e0*.json` |
| B at its own size, the corrected distributional signal | `wave17/` | `register/data/e0*.json`, `distributional/data/e0*.json`, `distributional/data/e06_withdraw.json` |

## Appendix B. The statistics named in this document

**Boundary MI**: mutual information between the last glyph of one word and the first glyph of
the next, in bits, with a within-line shuffle null. Within a line and across a break are
different quantities and must be labelled.

**Sandhi lift and gap**: lift is P(next starts `qo-` | previous ends `-y`) divided by the base
rate P(next starts `qo-`); the gap is the difference in percentage points between the `-y`
conditional and the bare-`o-` conditional.

**Clustering ratio**: the number of doubletons whose two occurrences fall in the same block,
divided by the chance level set by the block sizes. Computed at page scale, section scale, and
page-within-section (the quotient).

**Doubleton share, r21, kink**: the share of types occurring exactly twice; r21 = n2/n1; kink =
log n2 − mean(log n1, log n3), which is negative when count 2 is locally thin.

**rep3**: distinct trigram types occurring at least twice within a line, and its occurrence
count.

**Class and coverage**: the 803 types used mostly line-finally, and the share of line-final
slots they fill.

**MPD**: minimal-pair density, the share of types with at least one neighbour one glyph
substitution away, on the glyph-tuple definition (digraphs merged). It rises with the number of
types in the set.

**AUC in this branch**: the accuracy of a classifier separating synthetic pages from real ones.
Lower is "harder to tell apart". It is not a measure of progress toward reading the text.

**Exact `E` and the rungs**: `E` is the expected pair count under a frequency-matched shuffle,
computed in closed form rather than estimated from shuffles; each rung is a null that permutes
inside one more grouping (iid, section, page, line, the line's two ends), and the excess is the
statistic minus that rung's own null.

**Head and tail bands**: the share of a section's token mass in the top ten ranks (head) and
beyond rank 400 (tail), divided by the same share for the corpus.

**Lift**: the observed count of an attested pair divided by its expectation; the profile of a
corpus is its median, ninetieth percentile and maximum lift, and the share of the total carried
by pairs above a threshold.
