# State of knowledge: Beinecke MS 408, branch `Instinct`, after wave 24

Compiled 30 December 2026. This is the document to read before touching anything in
`labs/instinct/`. It says what the branch has established, what it has falsified, which
results come with a mechanism and which are only descriptions, what is still open with the
number that shows it is open, and every claim the branch had to withdraw.

It was rewritten in full after wave 17 and updated after wave 18, which closed the rule
generator arm, after waves 19 and 20, which closed the section-fitted residual, the
character-level transcription question, the quire-scale word-length item and the
length-position ratio, after wave 21, which folded the branch's two remaining facts into one
fitted grammar and left the open list a residual and a one-parameter test, and after wave 22,
which put the nine-glyph cap on all fifteen measurements at once, replaced that one-parameter test
with an answer and a boundary term, and reduced the residual to a level shift shared by every
manuscript object, and after wave 23, which fitted the boundary term at section B's own size,
closed the in-line boundary mutual information at fourteen of fifteen on a per-seed count, and found the closing to be
a smoothing effect rather than a structural fact about the text, and after wave 24, which put the
table's weight and the cap's bound on one surface of ninety-nine arms, found that no single arm
holds the fifteen, that the ceiling is thirteen once a measurement has to hold on all three seeds,
and that the doubleton share is the one measurement no arm holds. The earlier version
was compiled after wave 13 and stated things that
waves 14 to 24 have since withdrawn, corrected, narrowed or reattributed.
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
six kinds: the within-line shuffle (order destroyed, frequencies and line lengths kept),
split halves of the real corpus, the second transcription IT2a as a real-corpus pair, 24 (now
28) size-matched real corpora in two registers, **nested composition
nulls** that permute inside the grouping the statistic mixes over: section, then page, then
line, then the line's two ends, and, since wave 19, the middle word of a trigram
(`wave17/distributional §3`; `wave19/phrasestock §9`), and a **permutation or
resampling at the object's own size**, which corrects an estimate rather than testing a text:
the 1.003 ± 0.033 and 0.999 ± 0.019 that B's head and tail tilt is read against at 6,259
tokens, and the 0.0250 subtracted from B's own in-line MI at 5,514 pairs (`wave22/headroom §4`;
`wave23/boundaryfit §2`). A tolerance calibrated on one of
these is not transferable to another. The count was five until wave 23, and the construction
that makes it six was in use before the list said so.

Three lessons were paid for. The per-page test's floor was wrong because its null assumed the
manuscript's pages were exchangeable when 70 of 81 adjacent pairs sit inside one section
(§5, wave 16). And a plug-in divergence restricted to attested pairs reads positive on a
sample from its own null, so the expectation has to be computed exactly rather than estimated
from five shuffles, and the null subtracted, before any corpus is compared with any other
(wave 17). The third is that a threshold set against a corrected estimate inherits that estimate's
own error: the in-line floor of 0.2716 is 93 per cent of B's corrected 0.2911, and the 0.0195
between them is four fifths of the plug-in bias the correction removes, so a closure of that
measurement is a claim about two estimates and not about a known constant
(`wave23/boundaryfit §10`). A statistic that is not compared as an **excess over its own null**
is not a comparison.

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
| the boundary term fitted at B's own size | weighted at 0.95, generated in-line MI **0.279** against a floor of 0.2716, where B's own population quantity is **0.2911** bias-corrected and the raw value is 0.3161 | `wave23/boundaryfit §2, §5, §7`; `data/e01_bdiag.json`, `data/e05_lamarms.json` |
| where the floor sits at B's size | 0.2716 is **93 per cent** of the corrected 0.2911, so what no fitted table recovers at this size is 0.02 to 0.04 bits of estimation cost on 5,514 pairs and not a statement about what the previous word's end carries | `wave23/boundaryfit §2, §5`; `data/e01_bdiag.json` |
| context width at B's size | two glyphs of context beat one, **0.2385** generated against 0.1963 and **0.2470** held-out against 0.2310, which is the reverse of the corpus-size finding above | `wave23/boundaryfit §3`; `tables/t02b_width_B.csv` |

A rule of a spoken language cannot know where the scribe's line ended, and a comma is a
stronger linguistic break than a line end. That pattern excludes a phonological rule, a clitic
particle and a syntactic class selection. The dependency is a property of how the line was
produced. Wave 14 removed the last competing explanation: the collocation rule that wave 10
put in charge moves the cross-line gap from 0.337 only to 0.304, and a rule that reads the
pair count cannot reach 0.054. Wave 23 then fitted the same table at B's own size, closed the
in-line MI at fourteen of fifteen on a per-seed count, and found that the last 0.02 to 0.04 bits at
that size are the estimator's and not the text's; §1.21 carries it, and §1.22 reads the same arms as
thirteen on the rule that a measurement must hold on all three seeds.

### 1.4 The line layer

| claim | number | witnesses | source |
|---|---|---|---|
| `-m` law | P(line-final \| token ends `-m`) = **0.808**; 446 of 552 `-m` tokens line-final, 106 interior | ZL3b and IT2a (0.808 both) | `wave8/line-endings §1`; `wave11/mword §1` |
| the `-m` law at a B-sized object | **0.983** on 59 `-m` tokens, 58 of them line-final, against the corpus-wide 0.808 on 552: both are correct and they are not the same quantity | 1 | `wave21/saturation §9`; `tables/t01_reference.csv` |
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
to 0.785), and **82% of it sits on pairs of the corpus's 70 most frequent words**, at 88% of the
attested mass. Wave 19 took that slice apart: wave 13's 70 stock words are 56 of the top 70, and
the two slices differ by **0.002 bits at the iid rung** and 0.032 at the line rung, so the
sentence says only what "82 per cent of it sits on the corpus's 70 most frequent words" says.
The concentration on the head is real and strong, since the same head-70 slice carries 0.32 to
0.60 of the bits in real corpora; the attribution to the stock adds nothing
(`wave19/phrasestock §8`; `data/e07_decomp.json`, `data/e05_robust.json`, `data/e07_lift.json`,
`data/e03_pairs.json`).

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

Wave 19 ran the same held-out protocol on 28 real corpora, and the residual is not the
instrument's: a real corpus over-produces its own held-out type count by **1.24 to 3.13**, mean
1.75, the manuscript's four fittable sections give **1.05 to 1.26**, and no real corpus is at or
below B, S or H, with one below T. At a matched held-out inventory, where a real corpus's odd
pages hold 673 to 932 types, the real range is 1.82 to 2.82 against B's 1.11 and H's 1.05, and
the manuscript's ratio is the smallest of 29 objects. What it measures is the novel-form share
(§1.14) (`wave19/residual §3-§4`; `data/e03_real.json`, `tables/t04_matched.csv`).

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
below 0.69. Wave 22 measured the same tilt on all five sections and on the second transcription,
with a null at B's own size: it is B's alone (§1.20). Against an i.i.d. resample of the corpus unigram at B's 6,259 tokens, B has 1,403
types (z −16.8) but a *higher* hapax share, 0.666 against 0.608 (z +7.4), and 145 doubletons
against 301 (z −10.0): heavy head, thin middle, full tail. Top-100 coverage is 0.648 against S's
0.494, and B's repeated bigrams have a median distance of 906 tokens with 0.16% inside one line,
so the repetition is in the body of the line and is not phrase copying
(`wave16/repetition §5`; `wave17/register §3`; `data/e03_bands.json`).

The character level points the other way, and the branch does not hide the disagreement. B's
next-glyph breadth is **1.63 bits at order four**, against 2.33 to 2.88 in every real corpus,
outside at that order and still outside after normalising by each corpus's own glyph entropy
(0.43 against 0.56 to 0.69). At order one the estimator mixes 0.2 of the probability mass, so the
branch no longer quotes **0.83** as a conditional entropy; normalised it reads **1.78** against
3.09 to 3.61 in the real corpora, and every comparison drawn at order one stands (§5.4, §6.21).
The word measure says ordinary; the character measure says outside every real text; neither alone
identifies a cause
(`wave17/register §4`; `data/e05_sensitivity.json`). The scope of that sentence was wave 17's
error: wave 19 measured all five sections and every one of them is outside every real corpus,
with C the extreme at 1.53 and B only third, so the sentence is about the manuscript's character
grammar and not about section B (§1.14).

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
quire null (0.369 against 0.270, z 1.2; 0.374 against 0.265, z 1.4), and wave 20 closed the item
as a bound rather than a result: quires differ in level, and no page-scale serial process in
mean word length is demonstrated (§1.17) (`wave16/pagewidth §7`; `data/e02_nulls.json`).

### 1.14 The residual is the novel-form share, and the narrow breadth is the corpus's

Wave 16 left the 1.06 to 1.20 residual open and wave 17 left the character-level disagreement
open. Wave 19 ran both through the same instrument and read them as two facts rather than one.
Wave 21 finds them two readings of one fitted grammar, at R² 0.876 on a headroom that includes
the inventory, and §1.18 carries that result.

The residual is the share of generated forms the text never uses: **0.17 to 0.33** in the
manuscript's sections against **0.42 to 0.77** in all 28 real corpora, no overlap, and the
generated type count is predicted by that share at **R² 0.825** (§1.11 carries the ratio itself).

The breadth belongs to the corpus. At wave 16's held-out estimator the five sections run
**C 1.527, B 1.608, T 1.818, S 1.839, H 1.878** at order four against a real range of 2.332 to
2.778, and 0.826 to 0.883 at order one against 1.082 to 1.185. Zero of 28 corpora is below any
section, and B is not the extreme of its own corpus.

Wave 19 read them as not one phenomenon because across real texts they move in opposite
directions: the residual falls as breadth rises at **R² 0.645, slope −3.30, Spearman −0.87**, and
it holds inside English (R² 0.51, ρ 0.71) and inside Latin (R² 0.90, ρ 0.93). The manuscript has
the narrowest breadth of all 33 objects and the lowest residual of 32 of them. Wave 19 took that
as outside any monotone extension of the real relation; wave 21 reads it as the floor of a
relation that includes the inventory, and the 0.645 stands as measured and is withdrawn as the
reading (§1.18). Breadth and held-out inventory are collinear at R² 0.738, which is why a
relation on breadth alone cannot say which of the two drives the other.

The alphabet is not the cause of either: merging `english_recipes` from 36 symbols to 21 moves its
breadth 2.406 to 2.405 and its residual 3.13 to 3.19, and `latin_nat` from 23 to 14 moves 2.745 to
2.703 and 1.279 to 1.276. Nor are the word and character numbers a contradiction: eight streams
fitted on the whole corpus at B's budgets land at **0.841 to 0.855 types per token** at 100, inside
the real range of 0.547 to 0.903, and at **1.835 to 1.867 bits** of breadth, outside it. One
process produces both.
Source: `wave19/residual §5-§8`; `data/e01_sections.json`, `data/e03_real.json`,
`data/e04_alphabet.json`.

### 1.15 The character level is not a transcription measurement

EVA writes one manuscript glyph as one, two or three ASCII letters, so the symbol stream the
branch measures is the transcription's. Wave 20 applied the same operation to both sides, and the
convention turns out to be matched rather than confounding: it moves the manuscript and the real
corpora by the same amount, so it explains none of the manuscript's position.

The merge degree is calibrated, not chosen. EVA's six rules absorb **9.42%** of section B's symbol
positions, and the number of top-pair merges that absorbs the same share of a real corpus runs
**3 to 7, mean 5.1** over the 28.

Merging the manuscript's own digraphs raises its breadth rather than lowering it: **ZL:B 1.608 to
1.699**, S 1.839 to 1.944, H 1.878 to 1.983, T 1.818 to 1.914, C 1.527 to 1.560, IT2a's B 1.604
to 1.692, at 8.7 to 10.1% of positions absorbed. Real corpora do the same: breadth rises **0.041
to 0.121, mean 0.088**, and novel share falls 0.060 on both sides. The gap does not move: ZL:B
against the real mean is 0.931 bits before the merge and 0.935 after, and against the real minimum
0.724 before and 0.695 after.

The size of the effect is a property of how much text the merge absorbs, not of which pairs are
chosen: the six rarest attested pairs absorb 0.02% and move breadth by 0.000, six pairs drawn at
random in proportion to their count absorb 2.5 to 5.4% and move it −0.007 to +0.063, and the six
commonest absorb 9 to 14% and move it +0.06 to +0.13. The slope is **0.80 bits per unit of
absorbed share** across the 28 and 0.96 in the manuscript's sections. No merge count reaches the
manuscript's pair of numbers, since breadth rises monotonically in every corpus and the lowest
value anywhere in the lane is **2.332**; the one corpus that reaches the novel-share band,
`english_prayer` at 0.323 with ten merges, sits at breadth 2.626. Swept the other way, ZL:B needs
twelve to sixteen merges, absorbing 39 to 44% of its positions, to reach the breadth a real corpus
has with none, and its novel share is then 0.098.

Two corrections came with that. The branch does not measure glyphs: the character model trains on
EVA letter strings, so the digraphs are already split, and section B's inventory is **21 letters**;
merging the six rules the branch's own map knows gives 27 glyphs and takes mean word length from
5.00 to 4.53, and the map is `cth`, `ckh`, `cph`, `cfh`, `ch`, `sh`, which does not include `ct`
(both readings run, differing by 0.006 bits). And the estimator's own control: held-out breadth
rises with sample size in every real corpus, by 0.146 to 0.331 bits per decade of symbol
positions, and is flat in section B at **0.015**, reading 1.603 at 4,998 positions and 1.602 at
31,274. A merge removes about 10% of positions, worth roughly −0.02 bits against the +0.09 it
produces, so the movement is the merge and not the count.
Source: `wave20/transcription §2-§6`; `data/e01_degree.json`, `data/e07_estimator.json`.

### 1.16 The phrase stock is the frequency head recombined

Wave 13's stock is 110 repeated trigram types built from 70 words. Wave 19 asked what the 70 words
are.

They are the frequency head. 56 of them are the corpus's top 70, the set covers **40.7%** of all
tokens, and its other fourteen words are mid-frequency members of the same 34 stem families. Its
rank depends on what is counted: **9** occurrence-weighted over the 330 component slots, and
**35.5** over the 70 distinct words, because the fourteen outside the top 70 sit at ranks 71 to
313. Its glyph shape is the shape of frequent words, not a shape of its own:
short (4.13 glyphs against 5.64 for the vocabulary), 49% of types ending in `-y`, 0.3% gallows,
and the corpus's own top 70 have the same profile to within 0.01 on every measure. It sits in the
middle of the line: 86.7% of its tokens interior against 78.7% for the corpus, and the 110 types
are depleted at the first slot (7.5% against 13.4%), the most depleted of 26 stocks where 20 of 24
real ones are enriched there. It is not a closed class (70 forms over 34 stem families) and not a
set of function words: after right-neighbour entropy is regressed on log count its words sit
**0.043 bits below** what their frequency predicts, inside a real range of −0.075 to +0.162. And
it is the same set on both transcriptions: 61 of the 70 words and 77 of IT2a's 93 types are
identical strings.

The same procedure on 24 real corpora returns the same kind of object with three numbers outside
their range. Real stocks are also made of frequent words, also modal continuations, also
quire-local, also re-coined across halves, and six of nine measures sit inside the real range.
Outside are the head concentration (median frequency rank **35.5** over the 70 distinct words
against 155 to 673.5), the size
(**110 types from 70 words** against 107 to 1,790 types from 182 to 1,010 words) and third-word
fixity (**0.382** against 0.484 to 0.746); relining every real corpus to the manuscript's own line
lengths, or matching the stock size, leaves all three outside.

Frequency alone does not produce it, and the properly nulled second-order excess is the lowest of
26. An i.i.d. draw from the manuscript's own unigram with its line lengths gives 7 to 18 repeated
types from 15 to 28 words, at most 1 of the 110 types, and a modal continuation of 1.00 against
the real 0.382. Measured as I(w1;w3|w2), with a null that permutes the outer words inside each
middle word's own group and reads 0.0003 on i.i.d. controls, the manuscript gives **0.0045 bits per
trigram** against a real range of 0.0071 to 0.399: the least second-order structure of the 26, 1.6
times the next lowest and 15 times the i.i.d. floor. Inside the 240 slots of its own stock it
carries 0.571 bits per trigram, which is ordinary, but those slots are 1.3% of the corpus's 18,224
and the selection that picks them is what makes them look strong. The stock is where the text's
second-order structure sits because it is the only place it has any.
Source: `wave19/phrasestock §2-§9`; `data/e01_anatomy.json`, `data/e02_control.json`,
`data/e05_it2a.json`.

### 1.17 Quires differ in mean word length; the length-position ratio is a cost of the prefix

Wave 16's page-scale word-length correlation, 0.369 against a mixture null of 0.134, died under a
nine-quire null and was carried as a hint about quire-level register. Wave 20 ran the wider set of
gatherings and a within-quire design, and neither design decides it. What the quire null was
buying is a level fact.

**0.397 of the page variance is between quires** on ZL3b and 0.381 on IT2a, against 0.099 expected
from exchangeable pages, F 6.01 and 5.63, and after the section means are removed 0.266 and 0.173
of what is left is still between quires. The serial part does not generalise. On wave 16's corpus
the within-cell correlation is 0.505 against a null of 0.320 on ZL (z 2.25) and 0.543 against
0.319 on IT2a (z 2.90), and it is quire M alone: M gives 0.514 and 0.556, and dropping M leaves
−0.06 and +0.01. M is nineteen of section B's twenty pages, so the one quire that carries the
effect is the one quire that is a section. The wider design, 207 pages, sixteen quires and 155
within-cell pairs, gives 0.488 against 0.341 and 0.426 against 0.284 and survives dropping any
single quire except I, but on its 153 labelled pages it is **0.020 and 0.046**, so the pooled
positive leans on the eleven unlabelled astronomical and cosmological pages. Power is why: the
nine-quire design needs a within-quire correlation of about **0.35** to see it at 80%, the
sixteen-quire design about 0.26, and what is measured is 0.09 to 0.17. The 95% upper bound on any
within-quire serial process in mean word length is **0.16**.

The length-position ratio is a fact about the text, and the drop under a form table is the
prefix's cost rather than the table's. The corpus reads **1.664** on ZL3b and **1.524** on IT2a, a
third of the gap. The six form-table arms run **1.202 to 1.251**, with F2 at 1.234. Against the
same character model with no form term (1.605 and 1.722) the prefix costs 0.39 and 0.47; the same
table imposed by substitution at the same in-line MI of 0.21 costs 0.05 and 0.05 (1.553 and 1.676).
The oracle arm that conditions the corpus's own vocabulary on the imposed onset collapses to
1.056, which is why the ratio is a joint fact about length and onset rather than something the
table can carry.
Source: `wave20/wordlength §2-§7`; `data/e01_instrument.json`, `data/e02_wider.json`,
`data/e03_within.json`, `data/e04_ratio.json`.

### 1.18 The two remaining facts are two readings of one fitted grammar, and the form space is not exhausted

Wave 19 left the branch with two facts and wave 20 removed the transcription as the cause of
either. Wave 21 asked what kind of process produces a saturated form space, and built eight
candidates to answer it. The answer is that the novel share is not a property of the text's form
space at all. It is a property of the ratio between the fitted grammar's reach and the text's
inventory.

| predictor of the novel share, 33 objects | R² | slope |
|---|---|---|
| breadth at order four | 0.665 | 0.431 |
| breadth times mean word length | 0.816 | 0.062 |
| **breadth times mean length minus log2 types, the headroom** | **0.876** | 0.073 |
| log2 of the inventory | 0.133 | 0.113 |
| the long-word share | 0.589 | 1.775 |

The headroom is not a mechanism and the lane says so: it is two measured properties of the
grammar and one measured property of the text predicting a fourth number, with an intercept of
0.451 and no free constant. What it says is that the novel share is the distance between how far
the grammar reaches and how much of that reach the text used. Breadth alone reads 0.665 because a
broader grammar also has a larger inventory, and the inventory alone reads 0.133.

The manuscript is at the floor of that relation and not off it. Its headrooms are B **−2.42**,
S −1.98, H −1.24 and T −0.73, against a real range of **−0.87 to +5.29** in which
`english_prayer` (−0.87) and `hebrew` (−0.78) are the only negatives: B, S and H are below every
real corpus, and T sits above those two negatives and below the rest of the set. The fit leaves
every section **0.07 to 0.10** of token share below the line, in the direction of more saturation
than its grammar's reach predicts, and the two negative real corpora above it (+0.03 and +0.06):
B is predicted 0.274 and reads 0.174, S 0.307 and 0.223, H 0.361 and 0.264, T 0.398 and 0.327.
That residual is what §4.2 carries, and wave 22 took it apart: most of it is the relation's own
form, and what survives is a level shift shared by all five manuscript objects (§1.20).

**The space itself is not exhausted.** Type discovery, which the branch had not run on this
question, gives section B a slope of **0.673** between 1,000 and 6,259 tokens, inside the real
range of **0.489 to 0.953** (mean 0.709) and 0.036 below that mean. Every candidate in the set
that builds a bounded form space flattens it: the slot grammar reads 0.051 to 0.463, the closed
inventory 0.466 and the syllabary 0.344, all below B's 0.673 and three of them below the real
minimum. A text that has exhausted its form space stops finding new forms, and the manuscript
does not. A text can have a grammar narrower than its inventory without having a space smaller
than its text, and both halves of that sentence are measured.

**Eight candidates on fifteen measurements.** Each arm was built at B's size on B's pagination
and scored on the fifteen standing measurements, with a pass band taken from the manuscript's own
section range widened 15 per cent and the type count at B plus or minus 12 per cent.

| arm | the process | passed |
|---|---|---|
| `s2_lenctrl` | S2 with the corpus's word-length distribution imposed | 13 |
| `s2_plain` | wave 12's S2 | 12 |
| `s2_bound9` | S2 with words longer than nine glyphs rejected and redrawn | 11 |
| `lex_pos` | a closed form inventory drawn by position role | 10 |
| `lex_iid` | a closed form inventory drawn with replacement | 7 |
| `template` | a five-slot template grammar over B's glyph classes | 5 |
| `syl_exhaust` | one to two syllables over B's own 55 CV syllables | 4 |
| `recombine` | seed forms, then copies, splices and mutations of used forms | 3 |

Two arms that are not the branch's own land inside the manuscript's corner on both facts: the
closed inventory with position vocabularies at novel 0.194 and breadth 1.622, and the slot
grammar at 0.222 and 1.654, against the manuscript's rectangle of 0.174 to 0.327 and 1.608 to
1.878. Both buy the pair by breaking the profile. The closed inventory reads 1,041 types against
1,403, a hapax share of 0.391 against 0.666 and a doubleton share of 0.222 against 0.103; the
slot grammar reads a hapax share of 0.214, a page types per token of 0.857 against 0.734 and
0.118 on the `-m` law, because a template cannot make `-m` a marked class, and it realizes 865 of
its 1,024 reachable forms, which is saturation measured from the inside and is what the
manuscript does not do. The syllabary is out on breadth alone at 2.673 and 2.882, above every
real corpus. The copying process is out on the inventory, at 219 to 522 types, and its page
measure falls to 0.359. The branch's own S2 passes both facts and 12 of 15, and its
length-controlled form 13, and neither is an explanation: both are fitted on B, so passing is a
restatement, and S2 still misses the type count, the in-line boundary MI and the top-ten mass.

**What the pair constrains.** Not the space, three properties:

1. **A per-glyph branching of about three.** Breadth 1.53 to 1.88 bits is 2.9 to 3.7
   continuations per glyph, against 5.0 to 6.9 in the real corpora.
2. **A word-length tail that stops early.** With branching fixed the reach is the branching to
   the power of the length, so at 3.0 per glyph the reach at nine glyphs is 81 times the reach at
   five; the manuscript's share of tokens at ten glyphs or more is 0.005 against 0.019 to 0.15 in
   the real corpora.
3. **An inventory ordinary at its size.** 1,403 types in 6,259 tokens, page types per token
   0.734, which eleven of 28 real corpora are at or below (§1.12).

**One parameter closes the form gap, and it does not close the battery.** Bounding S2 at nine
glyphs, B's own 99.5th percentile, moves its types from 1,600 to 1,443 and its novel share from
0.187 to 0.157, at a cost in breadth (1.595 to 1.562) and the doubleton share (0.113 to 0.126).
The one-seed sweep at the same bound reads
1,467 types, 0.159 novel, 0.667 hapax, 0.728 page types per token, a type slope of 0.68 and an
in-line MI of 0.219, against the corpus's 1,403, 0.174, 0.666, 0.734, 0.673 and 0.316. It is one
parameter wide and it is added to the line machine rather than replacing it: the `-m` law, the
boundary MI and the length-position ratio are not reproducible by any form mechanism in the set,
so a process that produces the two facts is compatible with waves 10 to 14 only if it is added to
them. Wave 22 then scored the cap on all fifteen rather than on the two it was chosen for, and
withdrew "one parameter closes the gap" as a statement about the battery: the cap's own ceiling is
thirteen,
nine holds twelve in the implementation wave 21 ran and eleven in the one it named, the frontier
is eleven, and the top-ten mass and the in-line boundary MI sit outside their bands at every
bound from seven to sixteen (§1.19, §5.5). Wave 23 then put a boundary term fitted at B's own size
beside the cap and closed the in-line MI at the cost of the type count, which it read as a ceiling
of fourteen; wave 24 runs the two together and reads thirteen on the rule that a measurement must
hold on all three seeds (§1.21, §1.22, §5.6, §5.7).
Source: `wave21/saturation §2-§9`; `data/e01_reference.json`, `data/e02_decompose.json`,
`data/e03_arms.json`, `data/e04_sweeps.json`, `data/e05_verdict.json`, `data/e06_constraint.json`;
`tables/t01_reference.csv`, `tables/t03_arms.csv`, `tables/t04_sweeps.csv`,
`tables/t05_verdict.csv`.

### 1.19 The nine-glyph cap does not hold the fifteen, and its frontier is eleven

Wave 21 left one parameter and one question: whether bounding S2 at nine glyphs holds all fifteen
of its standing measurements at once. It could not answer that, because it scored the cap on the
two facts it was chosen for and the other thirteen on arms it was not. Wave 22 built the cap in
the two implementations that differ by what happens to a word that is too long, ran both at wave
19's three replications on the full battery at every bound from seven to sixteen, and answered it.
The answer is no at every bound, and nine is not the best of them.

| what the cap does | number | source |
|---|---|---|
| the ceiling on the fifteen | **thirteen** for the cap alone, reached by six arms, and **thirteen** for the cap and the boundary table together on the rule that a measurement must hold on all three seeds; fourteen is a per-seed reading of the same arms (§1.21, §1.22) | `wave22/combination §6, §8`; `wave23/boundaryfit §7`; `wave24/armone §2, §5`; `tables/t04_counts.csv`, `tables/t05_counts.csv`, `tables/t01_grid.csv` |
| at nine glyphs | **twelve** in the deletion, **eleven** in the redraw | `tables/t02_endpoint.csv` |
| what nine fails, deletion | the doubleton by 0.067 of a band width, the top-ten mass by 0.135, the in-line MI by 0.538 | same |
| what nine fails, redraw | the same three plus breadth by 0.004; the doubleton by 0.219, the top-ten mass by 0.150, the in-line MI by 0.675 | same |
| the frontier | **bound eleven** in the deletion, **ten and eleven** in the redraw | `tables/t05_frontier.csv` |
| what no bound reaches | the top-ten token mass and the in-line boundary MI | same |
| the gradient, type count | **1,578** at sixteen to **1,328** at seven, monotone; B is 1,403 | `tables/t03_gradient.csv` |
| the gradient, novel share | 0.186 to 0.141, crossing B's 0.174 between ten and eleven | same |
| the gradient, doubleton share | 0.109 to 0.123, crossing the band's 0.116 between ten and eleven in the deletion and between nine and ten in the redraw | same |
| the gradient, breadth | 1.585 unbound, 1.572 at nine, 1.555 at seven | same |
| the gradient, top-ten mass | 0.262 to 0.280 against a ceiling of 0.249, outside at every bound | same |
| the gradient, in-line MI | 0.230 to 0.245 against a floor of 0.2716, outside at every bound | same |

The six arms that reach thirteen are the cap at eleven in both implementations, the redraw at ten,
wave 15's length law as wave 21 ran it, and the cap plus wave 14's form table at eleven and
unbounded. Wave 23 added a boundary term beside the line machine rather than inside the cap and
read fourteen; wave 24 puts the two mechanisms on one surface, holds no cell at fourteen, and
leaves the ceiling at thirteen with wave 23's count scoped to a single seed (§1.21, §1.22). The pass count is a summary and not the verdict, because fifteen measurements have
bands of different widths and B sits at one end of its own band for thirteen of them: every margin
in this lane is signed and quoted in band widths, and a pass inside one seed range of an edge is
called out rather than counted.

**The top-ten mass is the parameter's and the in-line MI is the mechanism's.** The cap makes the
top-ten mass worse as it tightens, 0.280 at seven to 0.262 at eleven against a ceiling of 0.249,
and no bound comes within 0.013 of it, while wave 15's length control reads **0.230** and passes
with a seventh of the band to spare and wave 14's table reads 0.244 to 0.246 and passes by a
fortieth. A cap leaves the grammar's short-word mass alone and adds nothing at the head; a length
distribution takes mass out of the head as a side effect. The in-line MI moves 0.230 to 0.245
across the whole grid, less than one seed range, where the type count moves 250 over the same
range: it is set by which boundary table the line machine carries and by nothing else in this
lane. With wave 14's finer table it reads **0.196 to 0.198**, and in the length control that never
passes the sandhi table it reads 0.0228.

**Nine is the right setting for the type count and the wrong one for the profile.** At nine the
types read 1,499 against B's 1,403 and the novel share 0.163 in the deletion and 0.166 in the
redraw, which is more saturated than the manuscript rather than on it; at eleven the types read
1,561, inside the band by ten, and the novel share 0.176 and 0.177, on B's 0.174. The doubleton
and the type count pull the same way and the novel share and the doubleton pull opposite ways,
which is why nine cannot hold both, and why the frontier is one bound wide. Wave 21 scored this
same arm at eleven of fifteen on two seeds, with 1,443 types and breadth 1.562; wave 22's
three-seed run of the same code reads twelve, with 1,499 and 1.5716. The two are not the same
measurement, and each is quoted here with the run it came from.

**The two implementations are not the same mechanism, and wave 21 scored the one it did not
name.** Wave 21's prose says every word longer than nine glyphs is "rejected and redrawn"; its
`c_s2` deletes the long word from its line and generates more lines until the token budget is met.
The two differ at nine by one measurement of the fifteen, by 1.4 types, 0.005 of breadth, 0.002 of
the doubleton share and 0.007 of the in-line MI, and the deletion scores higher because deleting
long words leaves the lines short. The redraw is the mechanism the record describes and it is the
one that is worse at nine.

**The doubleton is nobody's.** The unbound line machine passes it by 0.476 of a band width and the
cap at eleven by 0.23 to 0.30, and every length arm in the lane fails it by 0.30 to 0.36. It is
the one measurement where the cap is better than the length law, and the only one where the two
mechanisms pull against each other.

**The length control's repair does not work as it stands.** Restoring the sandhi to wave 15's
length control raises its in-line MI to 0.247 and collapses the length-position ratio from 1.286 to
0.969, because an exact length target and a prefix cannot both be imposed by rejection without the
acceptance test failing. That is a defect of the lane's implementation and it is reported as a
limit: adding the boundary term back needs a generator that draws the length and the prefix
jointly, which the branch does not have.

**Breadth at nine is a coin flip, not a failure.** Two seeds read 1.562 against a floor of 1.5681;
three seeds read 1.5716 with a range of 1.5595 to 1.5798 in the deletion and 1.5666 with a range of
1.5581 to 1.5725 in the redraw, and both straddle the floor. The honest statement is that the cap
costs 0.030 to 0.040 of a bit at nine and that the cost lands on the band's edge rather than across
it. What nine does not do is hold the four measurements to the left of the breadth column and the
doubleton at the same time as the type count.
Source: `wave22/combination §2-§9`; `data/e01_bands.json`, `data/e02_profile.json`,
`data/e03_gradient.json`, `data/e04_counts.json`, `data/e05_frontier.json`; `tables/t01_bands.csv`,
`tables/t02_endpoint.csv`, `tables/t03_gradient.csv`, `tables/t04_counts.csv`,
`tables/t05_frontier.csv`.

### 1.20 The headroom residual is the relation's form and then a level shift, and B's tilt is B's alone

Wave 21's fit reproduces exactly, to 0.000 on two objects re-measured from the corpora by its own
battery: 33 objects, novel share = 0.4512 + 0.0731 × headroom, **R² 0.8764**, residual sd 0.0580.
Wave 22 asked what the residual below that line is, and whether section B's head concentration is
the same thing. Neither is a mechanism, and they are not the same thing.

| form, fitted on the same 33 objects | R² | leave-one-out RMSE | the manuscript's residual | source |
|---|---|---|---|---|
| linear (wave 21's) | 0.8764 | 0.0613 | **−0.090** (−0.071 to −0.101) | `data/e02_form.json`; `tables/t02_forms.csv` |
| quadratic | **0.9516** | **0.0384** | **−0.031** (−0.001 to −0.070) | same |
| cubic | 0.9553 | 0.0377 | −0.027 | same |
| logistic, free asymptote | 0.9475 | 0.0405 | −0.034 | same |
| logistic, asymptote fixed at 1 | 0.8873 | 0.0581 | −0.088 | same |
| token-weighted reach | 0.5425 | 0.1185 | −0.130 | same |
| headroom plus the long-word share | 0.9305 | — | −0.037 | same |
| headroom plus a manuscript indicator | 0.9711 | — | 0.000, by construction | same |

**The line is the wrong form.** Inside the 28 real corpora alone the residual is a function of its
own predictor at **Spearman −0.798** (p < 0.001), which is the signature of a curve read with a
straight edge and is present where no manuscript object contributes; across all 33 the same
correlation is −0.157, because the manuscript's five points sit at the low end where the line is
already too high. A quadratic reads R² 0.9516 with a curvature of −0.0094 at t −6.8 and cuts the
leave-one-out error from 0.0613 to 0.0384, and the free-asymptote logistic reads 0.9475 and 0.0405.
The other half of the form problem is the reach's mean-length summary: a long-word share of 0.005
in the manuscript against 0.019 to 0.15 in the real corpora is exactly what a mean length cannot
carry, and adding it reads −1.358 at t −4.8 and takes the manuscript to −0.037. Two of the three
ways the form could be wrong are ruled out: the headroom's equal and opposite weights on the reach
and on log2 of the inventory are not rejected (0.0761 and −0.1020, a ratio of 1.34, F 1.40, p
0.246), and a token-weighted reach that moves the mean inside the power is worse, not better.

**What survives every form is one number for one text.** Fitted on the 28 real corpora alone and
applied to the manuscript, every form over-predicts: the line by 0.14 to 0.20, the quadratic and
cubic by 0.12 to 0.15, the free logistic by 0.12 to 0.17, the token-weighted reach by 0.19 to
0.33. The 33-object figure is small because the manuscript's five objects carry **25.2 per cent**
of the fit's leverage on 15 per cent of the objects, and the largest single leverage is one of them
(0.145). The shift that is left is **0.12 to 0.15** of token share under the forms tested and
**0.09** under the 33-object line. It is shared by all five manuscript objects, B −0.100, S
−0.084, H −0.097, T −0.071 and IT2a's B −0.101, a within-manuscript sd of **0.013** against
**0.045** across the 28 real corpora, whose residual range is −0.106 to +0.075, and only one of the
28 sits below the manuscript's mean. Four sections whose inventories span 1,327 to 3,087 types and
whose breadth spans 1.608 to 1.878 share one residual, and the second transcription reproduces it.
A quantity shared by objects that differ in everything the relation measures is not a property of
any of them: it is a property of the text they belong to, and the relation has no term for one
text.

**A constraint that comes with it.** A residual below the line is not by itself a separation, since
the same regression's real residuals run to **−0.106** on `latin_arch`. No sentence in this
document claims one, and the size of the manuscript's shift is not quotable without the form it was
measured under, since it is 0.031 under the quadratic, 0.037 with the length tail in, 0.090 under
the line and 0.12 to 0.20 under any form fitted on the real corpora alone.

**B's head concentration is B's, and it is not the residual.** Measured on all five sections with
one instrument, observed over expected token mass by reference-unigram rank band:

| object | ranks 1-10 | 11-25 | 26-50 | 51-100 | 101-200 | 201-400 | beyond 400 | 401-800 |
|---|---|---|---|---|---|---|---|---|
| **ZL:B** | **1.42** | **1.17** | **1.07** | **1.13** | **0.98** | **0.89** | **0.70** | **0.68** |
| IT:B | 1.50 | 1.15 | 1.09 | 1.09 | 0.97 | 0.89 | 0.69 | 0.69 |
| ZL:S | 0.85 | 0.92 | 0.98 | 0.96 | 0.95 | 1.06 | 1.13 | 1.09 |
| ZL:H | 0.81 | 0.92 | 1.00 | 0.93 | 1.07 | 1.05 | 1.11 | 1.24 |
| ZL:T | 0.87 | 1.08 | 0.97 | 0.98 | 1.17 | 0.92 | 1.01 | 1.08 |
| ZL:C | 0.93 | 0.84 | 0.66 | 0.90 | 1.34 | 0.97 | 1.14 | 1.14 |
| *28 real corpora* | *0.63 - 1.31* | | | | | | *0.76 - 1.35* | |

The other four sections sit inside the real corpora's range in both bands, and B is tilted in both
directions at once. The null says the tilt is not sampling noise: 1.003 ± 0.033 on the head at
6,259 tokens, so B's 1.42 is **z +12.8**, and 0.999 ± 0.019 on the tail, so its 0.70 is **z
−15.5**; the real corpus with the most extreme head in the other direction, `english_prayer` at
0.93, is z −3.3, and its tail of 0.87 is z −7.0, which is what a real text's register can do and
how far it is from B. Wave 16 and wave 17 record B's tail as **0.68** beyond rank 400 against a
real minimum of 0.61; this instrument reads **0.70** cumulated beyond rank 400 and 0.68 for ranks
401 to 800, and 0.76 for the real minimum. The 0.02 between the two tail figures is not resolved
here, and both instruments put B below every real corpus.

The tilt is not the residual: over the five manuscript objects the residual's range is 0.030 and
the head tilt's is 0.69, and across 33 objects the head tilt predicts the residual at R² 0.005 and
the tail tilt at 0.007. Among the 28 real corpora alone the head tilt does predict it, at R² 0.167
and slope +0.112, a heavier head going with a *higher* residual, the opposite of what the
manuscript does. What the tilt does track is breadth: across the 28 real corpora the head band
falls with breadth at −0.726 per bit (R² 0.217, p 0.013) and the tail band rises at +0.812 (R²
0.395, p < 0.001), so it is the frequency-profile face of the narrow grammar rather than a second
quantity. It does not explain B's 1.42, which sits beyond the real maximum of 1.31.

**No process in the branch generates the tilt.** Six of wave 21's eight generators, one seed each
at B's token count: S2 fitted on B reads head **1.48** and tail **0.91**, the bound at nine 1.57
and 0.81, the length control 1.26 and 0.89, and the two closed inventories 1.41 / 0.68 and 1.44 /
0.70. The head half is the fitted lexicon restated, since S2 carries B's position vocabularies; the
tail half is reached only by copying B's own forms at B's own frequencies, which is what the closed
inventories do and which wave 21 already failed on the inventory itself (1,032 and 1,041 types
against 1,403, hapax 0.386 and 0.391 against 0.666). The two are not one lever: the bound and the
length control move the head and the tail in opposite directions. The tilt therefore lands as
described rather than explained.
Source: `wave22/headroom §2-§6`; `data/e01_relation.json`, `data/e02_form.json`,
`data/e03_tilt.json`, `data/e04_mechanism.json`; `tables/t01_relation.csv`, `tables/t02_forms.csv`,
`tables/t03_tilt.csv`, `tables/t04_mechanism.csv`.

### 1.21 The in-line boundary mutual information closes at B's own size, and the closing is smoothing

Wave 22 left one measurement that no arm in the branch reaches and no length term moves: the
in-line boundary MI, 0.196 to 0.198 at B's 6,259-token protocol with wave 14's finer table imported,
against a band floor of 0.2716 and B's own 0.316. Wave 14 had closed 81 per cent of the corpus's
0.261 at 23,143 tokens; imported to B's size the same table read 62 per cent, and wave 22 named the
size as the reason. Wave 23 fitted the table at B's own size instead, from B's own 5,514 in-line
pairs, held out by line the way the branch holds everything out, and ran it through the same
machine at the same protocol.

| the question at B's size | number | source |
|---|---|---|
| B's in-line MI, raw / permutation-corrected | **0.3161 / 0.2911**, null 0.0250, z 138.2 | `wave23/boundaryfit §2`; `data/e01_bdiag.json` |
| where the floor sits | 0.2716 is **93 per cent** of the corrected 0.2911, and the gap between them is 0.0195 | same |
| the table at weight 0.95, three seeds | **0.2748 / 0.2873 / 0.2737**, all above the floor, margins +0.04 to +0.31 of a band width | `data/e05_lamarms.json`; `tables/t04_profile.csv` |
| the same table at the criterion's weight 0.90 | 0.2334 / 0.2626 / 0.2612, mean **0.2524**, 0.019 below the floor | same |
| held-out information at k = 1 / 2 / 3 | 0.2310 / **0.2470** / 0.2460 bits | `tables/t02b_width_B.csv` |
| generated MI at k = 1 / 2 / 3 | 0.1963 / **0.2385** / 0.2332 | `data/e04_arms.json` |
| a corpus-fitted table read at B's size, 0.90 / 0.95 | **0.1956 / 0.2108**, on four times the data | `data/e06_size.json`; `tables/t06_size.csv` |
| a Dirichlet prior toward the marginal, a = 35 | held-out cross-entropy **2.8176** against 2.8312, asserted MI **0.2633** against 0.2499, generated 0.2719 / 0.2537 / 0.2619 | same |
| on the fifteen at weight 0.95 | **fourteen**, fourteen and thirteen on the three seeds, which is **thirteen** on the rule that a measurement must hold on all three (§1.22); types 1,633 against a ceiling of 1,571 | `tables/t05_counts.csv`, `tables/t04_profile.csv` |

**It closes, and what closes it is smoothing.** At weight 0.95 the three streams read 0.2748,
0.2873 and 0.2737 against a floor of 0.2716, at a cost of 0.0053 bits per pair of held-out
cross-entropy. The population quantity is above that floor: B's own in-line MI at B's size is
0.3161 raw and 0.2911 corrected, and 0.2716 is 93 per cent of the corrected value, so the gap the
band asks a fitted table to close is not a statement about what the previous word's end carries.
What no fitted table recovers at this size is the last 0.02 to 0.04 bits, and that is estimation
cost on 5,514 pairs. The population quantity is itself an estimate: 0.2911 is a permutation
correction at 5,514 pairs, and the 0.0195 gap is four fifths of the plug-in bias the correction
removes.

**It closes at a weight the branch's own criterion does not pick, and that is the finding.** The
held-out likelihood peaks at 0.90, where the cross-entropy is 2.8312 bits per pair, and the
held-out information peaks there too at 0.2341, and at 0.90 the arm reads 0.2334, 0.2626 and
0.2612, a mean of 0.2524, which fails.
Crossing to 0.95 costs 0.0053 bits per pair of cross-entropy and 0.0053 bits of held-out
information. Two defensible estimators on the same data therefore differ by **0.027**, larger than
the 0.02 gap being closed, so the measurement at B's size is not identified by the branch's
fitting criterion, and a reader who requires the likelihood optimum has to record it as failing at
0.252. The lane reports both numbers side by side and calls this its central judgement. **A later
wave should overrule it if it can**, by finding an estimator whose criterion and whose assertion
agree at this size; nothing in the lane shows that a weight chosen for prediction would pick 0.95.

**A different prior reaches more information at a better likelihood.** The Dirichlet table
`p(g|c) = (n(c,g) + a p(g)) / (n(c) + a)`, with `a` picked by the same five-fold line-held-out
cross-entropy, has its optimum at `a = 35`, where the held-out cross-entropy is **2.8176** against
the best Jelinek-Mercer weight's 2.8312 and the asserted MI at B's contexts is **0.2633** against
0.2499. Fitted and generated at B's size it reads 0.2719, 0.2537 and 0.2619, landing on the floor
rather than below it with one seed of three over. So the family wave 14 used, and not only its
weight, was leaving information on the table, and the arm a reader who distrusts the weight choice
should prefer is the one that crosses the floor at a better likelihood.

**It is not the sample size.** A table fitted on the whole 23,143-token stream, four times the
data, reads a held-out cross-entropy of 2.8702 on B against 2.8312 for the table fitted on B,
asserts 0.1726 at B's contexts against 0.2499, and generates 0.1956 to 0.2108 against 0.2524 to
0.2786. Fitting the same table on a larger, more heterogeneous stream makes it a worse model of B,
because B's boundary structure is stronger than the rest of the corpus's and a pooled table splits
the difference. **What binds is whether the table's context distribution is B's**, not how much
text it was fitted on.

**Two glyphs of context beat one at B's size, which reverses wave 14's corpus-size finding.** The
held-out information rises from 0.2310 at one glyph to **0.2470** at two, and the generated MI from
0.1963 to **0.2385**, above the sandhi's 0.2316; on the corpus the same ladder read 0.208 asserted
at one glyph and 0.199 at two. The reason is the second glyph's worth at this size, 0.038
corrected bits, estimated from 62 pairs per cell against 119 at corpus size. Wave 22 imported only
the one-glyph table, so its finding that at B's size the finer table reads below the coarser one is
a fact about that import and not about context width.

**On the fifteen it holds fourteen, and the cost is the type count.** The in-line MI moves from the
plain machine's 0.232 to **0.279** and the top-ten token mass from 0.264 to **0.240** against a
ceiling of 0.249; the type count moves from 1,578 to **1,633**, outside the band's ceiling of 1,571
by 62 types, 0.10 to 0.25 of a band width. Constraining the first glyph makes it less predictable
from nothing but its own marginal, so more distinct words are drawn, and the type count is what
pays. The nine-glyph cap buys the types back, at 1,520 to 1,577 with the table, and spends the
doubleton, which rises to 0.1048 to 0.1309 against a ceiling of 0.116. The two mechanisms want
opposite things, and no arm in the lane holds fifteen. The lane reads that as a ceiling of
**fourteen**, up from wave 22's thirteen, on a count that lets a measurement pass on two seeds of
three; wave 24 ran the two mechanisms together and reads **thirteen** on the all-three-seeds rule,
with fourteen reached on a single seed (§1.22, §5.7).

**The generated MI tracks the assertion, not the held-out information.** At 0.95 the table asserts
0.2812 at B's contexts and the streams read 0.2748 to 0.2873; at 0.90 it asserts 0.2499 and the
streams read 0.2334 to 0.2626. The machine realises what the table asserts to within one seed
range, so the shortfall at 0.90 is not the character model's context distribution, which is the
reason wave 14 gave for the same shortfall at corpus size. An instrument that keeps the corpus's
words, lines and breaks and draws only each word's first glyph reads 0.3013 and 0.3068 at 0.95,
95 to 97 per cent of B's raw 0.3161, so the machine costs about 0.02 bits and the smoothing costs
the rest.

**Nothing else on the fifteen moves outside its band.** The `-m` law, the length-position ratio at
1.533 against B's 2.140, the line-initial gallows rate, the page measure, the hapax share, breadth,
the novel share and the type-discovery slope pass in every table arm, and the cross-break MI misses
by 0.005 of a band width on one seed of each of two arms and is not a systematic failure.
Source: `wave23/boundaryfit §2-§8`; `data/e00_check.json`, `data/e01_bdiag.json`,
`data/e02_fit.json`, `data/e04_arms.json`, `data/e05_lamarms.json`, `data/e06_size.json`,
`data/e07_caps.json`; `tables/t01_ladder_B.csv`, `tables/t02_smoothing_B.csv`,
`tables/t02b_width_B.csv`, `tables/t03_arms.csv`, `tables/t04_profile.csv`,
`tables/t05_counts.csv`, `tables/t06_size.csv`.

### 1.22 No single arm holds the fifteen, and the doubleton share is the measurement that binds

Wave 23 measured the two mechanisms apart: the boundary table closes the in-line MI and the top-ten
mass and costs the type count, the cap buys the type count back and opens the doubleton. Wave 24 ran
them together. The table's weight is one axis at four values, 0.85, 0.90, 0.95 and 1.00; the cap's
bound is the other at six, 8, 9, 10, 11, 12 and 14; every cell is three replications on wave 21's
battery at wave 19's protocol. A Dirichlet strip of two concentrations across three bounds and
three cells of the cap's other implementation sit beside the grid: **thirty-three cells, ninety-nine
arm-seeds**, and the bands are wave 21's, unchanged and one-sided.

| what the surface shows | number | source |
|---|---|---|
| the cells that hold thirteen on all three seeds | (0.95, 9), (0.95, 14) and every bound from eight to fourteen at weight 1.00; the lane's summary counts **nine** cells over the whole surface | `wave24/armone §2`; `tables/t01_grid.csv` |
| the cells that hold fourteen | **none** | same |
| the single seeds that reach fifteen | `jm095_b8` seed 217, `jm100_b8` seed 15 and `dir12_b9` seed 15, each in a different cell, and no cell twice | `wave24/armone §5`; `data/e05_surface.json` |
| cells holding the doubleton / the type count / the in-line MI / the top-ten mass | **1 / 4 / 16 / 27** of thirty-three | `wave24/armone §3`; `tables/t03_per_measure.csv` |
| the doubleton's worst margin over the surface | **−1.47** band widths, against −0.28 for the type count and −0.05 for the top-ten mass | same |
| the doubleton's seed range inside one cell | 0.0062 to 0.0261, **0.44 to 1.82 band widths** on a band 0.0143 wide | `tables/t01_grid.csv` |
| the two transcriptions of the same pages | B reads 0.10335 in ZL and 0.11286 in IT2a, **0.0095 apart, 0.66 of the band** | `data/e00_instrument.json` |
| at the type count's own ceiling | the fitted relation puts the doubleton at 0.1146, a **tenth of a band width** inside its ceiling | `wave24/armone §4`; `tables/t05_relation.csv` |
| weight 1.00 | the maximum-likelihood table, held-out information **−0.0309**, holding **thirteen** at every bound with an in-line MI of 0.307 to 0.316 | `wave24/armone §2`; `data/e00_instrument.json` |

**No cell holds all fifteen, and the ceiling is thirteen on the branch's own rule.** On the reading
this lane adopts, a measurement is held when all three replications are inside its band, and the
plateau is thirteen: (0.95, 9), (0.95, 14) and the whole weight-1.00 row. Wave 23's fourteen is the
per-seed reading of the same arms, and fifteen is reached on a single seed in three different cells
and never twice in one. Both counts are reported, so a reader who prefers wave 23's reading gets
fourteen back from the grid table. What decides the document's number is the branch's own rule,
stated in wave 22 §9 and wave 23 §9 and applied here literally: a pass within one seed range of an
edge is called out rather than counted.

**The hole is the doubleton share, and it is the only measurement the surface never holds.** One
cell of thirty-three, against four for the type count, sixteen for the in-line MI and twenty-seven
for the top-ten mass. Its worst margin is 1.47 band widths, which is not a near miss. Eight of the
fifteen are held in every cell: mean length, top-100 coverage, breadth, the novel share, the page
measure, the `-m` law, the length-position ratio and the type-discovery slope. Three more miss on a
single seed on one row: the hapax share at the tightest cap, the line-initial gallows rate at (0.85,
9), and the cross-break MI in the weight-0.90 row.

**The two requirements do not conflict in their means; they conflict inside the noise.** At bound
eight with weight 0.95 and 1.00 both the type count's and the doubleton's means sit inside their
bands, 0.1128 and 0.1168 against a ceiling of 0.116, and one seed in three is outside. What decides
the cell is which of three marginal measurements a seed lands inside. The doubleton's seed range
inside a single cell is 0.44 to 1.82 band widths, against 0.03 to 0.63 for the in-line MI and 0.02
to 0.09 for the top-ten mass, so it is the only one of the three whose range crosses its own band.
Where a requirement's band is narrower than its own replication error, one seed in three will
satisfy it.

**The recommendation is to stop scoring the doubleton share, and it is a recommendation rather than
a result.** Four reasons, in the lane's order. No arm holds it with the type count, and one arm in
thirty-three holds it at all, so a requirement no cell of a two-parameter surface meets is outside
the surface rather than hidden in it. Its band of 0.0143 is narrower than the arm's own replication
error, whose residual about the type-count relation is 0.0082, 0.57 of a band width. It is narrower
than the disagreement between the branch's own two transcriptions of the same pages, 0.66 of a band.
And at the type count's own ceiling the fitted relation leaves it a tenth of a band width inside its
ceiling, so an arm that uses the whole of the type-count band has nothing left. The measurement
stays a description of B, where it reads 0.103, and of every arm; what the lane recommends is that
it stops being one of the fifteen a generator must satisfy. That is a decision about the record and
not about the text, and it is recorded as open rather than taken (§4.3).

**The type count stays.** It is held in four cells, all at bound eight, which is where the table's
smoothing and the cap agree; the hapax share, the page measure and the type-discovery slope follow
it, so dropping it would move three others; and it is the only band in the fifteen built on a
different rule from the rest, B plus or minus 12 per cent rather than the sections' range widened 15
per cent, which makes it the one band a later wave can re-derive without touching the other
fourteen.

**What the surface confirms.** The cap does not touch the in-line MI at any bound: held in no cell
at weight 0.85 or 0.90, in four of six at 0.95 and in six of six at 1.00, and moving less than one
seed range between bound eight and fourteen at a fixed weight. That is wave 22's result confirmed
from a fourth direction. Wave 23's weight-0.95 closure and its likelihood-optimum caveat both stand,
since the closure is available only above the held-out optimum. And eight of the fifteen held in
every cell is waves 10 to 16 standing on the whole surface.

**And the observation worth keeping.** Weight 1.00 is the maximum-likelihood table, with a held-out
information of −0.0309 because an unsmoothed table asserts what it memorised, and it holds thirteen
at every bound from eight to fourteen, failing only the type count and the doubleton, with the
highest in-line MI in the lane, 0.307 to 0.316 against a floor of 0.272. **The branch's fifteen are
within two measurements of being held by the one estimator its own criterion rejects.**
Source: `wave24/armone §2-§9`; `data/e00_instrument.json`, `data/e01_repro.json`,
`data/e02_grid.json`, `data/e03_dir.json`, `data/e04_drop.json`, `data/e05_surface.json`;
`tables/t01_grid.csv`, `tables/t02_holds.csv`, `tables/t03_per_measure.csv`,
`tables/t05_relation.csv`, `tables/t06_repro.csv`, `tables/t07_objects.csv`.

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
| The 1.06 to 1.20 residual is the character model's own over-production | the same held-out protocol on 28 real corpora over-produces by **1.24 to 3.13** (mean 1.75, sd 0.43), the manuscript's sections give **1.05 to 1.26**, and no real corpus is at or below B, S or H | `wave19/residual §3`; `data/e03_real.json` |
| The narrow character breadth, or the novel-form share behind it, is a transcription artefact | merging the manuscript's own digraphs at EVA's absorbed share raises its breadth by +0.09 bits, and merging a real corpus's commonest pairs at the same absorbed share raises breadth by 0.041 to 0.121 (mean 0.088); no merge count brings any real text to 1.6 | `wave20/transcription §2-§5`; `data/e01_degree.json`, `tables/e03m_matched.csv` |
| The phrase stock is information a process must hold, beyond the frequency head | the stock's 70 words are 56 of the top 70 and the two slices differ by 0.002 bits; the properly nulled second-order excess is **0.0045 bits per trigram, the lowest of 26**, against a real 0.0071 to 0.399 | `wave19/phrasestock §8-§9`; `data/e02_control.json` |
| The length-position drop under a form table is a cost of the table | the same table imposed by substitution at the same in-line MI of 0.21 costs 0.05 of the ratio where the prefix costs 0.39; the corpus reads 1.664 on ZL3b and 1.524 on IT2a | `wave20/wordlength §6-§7`; `data/e04_ratio.json` |
| The distributional signal beyond form is 1.68 bits and the manuscript is far behind every real text | with the expectation computed exactly it is 1.13 at the iid rung and 0.49 after composition and edge nulls, against a real range of 0.496 to 1.468 at the edge rung, a ratio of 0.99 | `wave17/distributional §2-§3`; `data/e02_chain.json` |
| The novel-form share is a property of the text's form space | across 33 objects it is predicted by breadth times mean length minus log2 of the inventory at **R² 0.876**, against 0.665 for breadth alone and 0.133 for the inventory alone: it is a property of the ratio between the grammar's reach and the inventory | `wave21/saturation §3`; `data/e02_decompose.json` |
| The saturated form space is an exhausted, bounded space | type discovery gives B a slope of **0.673** inside the real 0.489 to 0.953 (mean 0.709), and every bounded-space candidate reads 0.051 to 0.466, the closed inventory included | `wave21/saturation §6`; `tables/t01_reference.csv`, `tables/t04_sweeps.csv` |
| A form-space process reproduces both standing facts and keeps the profile | eight candidates on fifteen measurements: the two that land in the manuscript's corner on both axes break the inventory (1,041 types, hapax 0.391) or the `-m` law (0.118) and the page measure (0.857), and no independent arm reaches both | `wave21/saturation §5, §8`; `tables/t05_verdict.csv`, `tables/t03_arms.csv` |
| The nine-glyph cap holds the fifteen standing measurements at once | the cap's ceiling is **thirteen of fifteen at any bound**, twelve at nine in the deletion and eleven in the redraw, and two measurements are outside at every bound from seven to sixteen: the top-ten mass, which the cap makes worse as it tightens, and the in-line MI, which moves 0.230 to 0.245 across the whole grid | `wave22/combination §3-§5`; `tables/t02_endpoint.csv`, `tables/t03_gradient.csv`, `tables/t05_frontier.csv` |
| The headroom residual is a form-space mechanism's to supply | the five manuscript objects share one residual to within **0.013** while their inventories span 1,327 to 3,087 types and their breadth 1.608 to 1.878, and the second transcription's B reads it identically at −0.101: a quantity four form spaces share is not supplied by a form-space mechanism | `wave22/headroom §3, §6`; `data/e02_form.json` |
| The headroom residual is section B's head concentration | over the same five objects the residual's range is **0.030** and the head tilt's **0.69**, and across 33 objects the head tilt predicts the residual at **R² 0.005** | `wave22/headroom §4`; `data/e03_tilt.json` |
| The in-line boundary MI at B's size is out of reach because 5,514 pairs are too few | a table fitted on B's own 5,514 in-line pairs and weighted at 0.95 reads **0.2748, 0.2873 and 0.2737** against a floor of 0.2716, and B's population value is 0.2911 bias-corrected, of which the floor is 93 per cent | `wave23/boundaryfit §2, §5`; `data/e05_lamarms.json`, `tables/t04_profile.csv` |
| The shortfall at B's size is the stream's size | a table fitted on the whole 23,143-token stream and generated at B's size reads **0.1956 to 0.2108**, worse than the table fitted on B at 0.2524 to 0.2786, and its held-out cross-entropy on B is 2.8702 against 2.8312 | `wave23/boundaryfit §6`; `data/e06_size.json`, `tables/t06_size.csv` |
| Wave 14's smoothing family was adequate, and only its weight was at issue | a Dirichlet prior toward the marginal at a = 35 reaches a held-out cross-entropy of **2.8176** against the best Jelinek-Mercer weight's 2.8312 and asserts **0.2633** of MI against 0.2499, so the family was costing information | `wave23/boundaryfit §4, §5`; `data/e06_size.json`, `tables/t02_smoothing_B.csv` |
| At B's size context width does not pay | two glyphs of context read **0.2385** generated against one glyph's 0.1963 and **0.2470** held-out against 0.2310, above the sandhi's 0.2316 | `wave23/boundaryfit §3, §5`; `tables/t02b_width_B.csv`, `data/e04_arms.json` |
| The ceiling on the fifteen is thirteen | a boundary term fitted at B's size holds fourteen, fourteen and thirteen on three seeds, and the cap at nine with the table holds fourteen, thirteen and fourteen, so the per-seed ceiling is **fourteen**; on the rule that a measurement must hold on all three seeds it is **thirteen**, and wave 24's surface of ninety-nine arms reaches fourteen in no cell | `wave23/boundaryfit §7, §8`; `wave24/armone §2, §5`; `tables/t05_counts.csv`, `tables/t01_grid.csv` |
| A single arm holds the fifteen standing measurements | on a surface of the table's weight against the cap's bound, thirty-three cells and ninety-nine arm-seeds, **no cell holds fourteen** and the plateau is thirteen; fifteen is reached on one seed in three cells and never twice in the same cell | `wave24/armone §2, §5`; `tables/t01_grid.csv`, `tables/t02_holds.csv` |
| The doubleton share is a requirement no arm can meet, or one that no arm has ever met | it is held in **one cell of thirty-three**, `jm090_b12`, and that cell fails the type count by 0.26 of a band width, so no arm holds both. Its band, 0.0143 wide, is narrower than the 0.0095 that separates the two transcriptions of the same pages | `wave24/armone §3, §6`; `tables/t03_per_measure.csv`, `data/e00_instrument.json` |
| The two mechanisms want opposite things and each fixes what the other breaks | the opposition is real in the means, since the cap moves the doubleton's mean by half a band width between bound eight and fourteen and the type count by 0.4 of a band width the other way, and it is smaller than the arm's own seed range, 0.44 to 1.82 band widths: at bound eight with weight 0.95 or 1.00 both means are inside their bands | `wave24/armone §4, §7`; `tables/t01_grid.csv`, `tables/t05_relation.csv` |
| The closure at weight 0.95 is identified by the branch's own fitting criterion | the criterion picks 0.90, where the same table reads a mean of **0.2524** and fails; two defensible estimators on the same data differ by **0.027** against a 0.02 gap, so the measurement at B's size is not identified and is recorded with the weight that carries it | `wave23/boundaryfit §4, §9`; `tables/t02_smoothing_B.csv`, `data/e05_lamarms.json` |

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
| The boundary form term | a table of P(first glyph \| the previous word's last glyph), with the exact first glyph as output rather than an 8-class onset | 24 cells, one smoothing parameter | generated in-line MI 0.211 against 0.261; sandhi gap 0.363 against 0.401; cross-validated 0.228 against a bias-corrected 0.250 (91%); two and three glyphs of context add information (0.240, 0.244) but generate less MI; and the length-position ratio the prefixed arms pay, 1.213 against the corpus's 1.664, is the prefix's cost and not the table's, since the same table imposed by substitution at the same in-line MI of 0.21 reads 1.553. Fitted at B's own size the same table, at a weight of 0.95, generates **0.2748 to 0.2873** against a floor of 0.2716 where the imported one-glyph table read 0.196 to 0.198, and two glyphs of context at that size read higher again (0.2385 against 0.1963); a Dirichlet prior toward the marginal crosses the same floor at a better held-out cross-entropy than the best weight of wave 14's family | `wave14/boundary §2-§4`; `data/e03_generate.json`, `data/e04_oracle.json`; `wave20/wordlength §7`; `data/e04_ratio.json`; `wave23/boundaryfit §3-§5`; `data/e05_lamarms.json`, `data/e06_size.json` |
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
| The doubleton deficit | one bin, 57 types, r21 0.160 against a real minimum of 0.163, kink −0.550 (rank 1 of 25), 17 within-page repeats against a real median of 72; confirmed at B's size, where 0.103 is below every real corpus's minimum of 0.106; and on wave 24's surface the one measurement no arm of thirty-three holds, with a band 0.0143 wide against a 0.0095 disagreement between the two transcriptions of the same pages | a process that thins the rare end without destroying the clustering. The model side of this item closed in wave 15, where the length control moves the generated doubleton share from 0.103 to 0.109, exactly the corpus's; what is left is the manuscript's own deficit against real texts, and, since wave 24, whether a band that narrow survives re-derivation from the branch's own objects, since a band narrower than the instrument is measuring the instrument (§1.22, §4.3) | `wave9/doubleton §1-§5`; `wave15/inventory §4`; `wave17/register §5`; `wave24/armone §3, §6`; `tables/t03_per_measure.csv` |
| The phrase stock's content | 110 types from 70 words, median component rank 9 occurrence-weighted and 35.5 over the 70 distinct words, third word the modal continuation in 90 of 110, median gap 2,679 tokens, 3 of 110 types in both halves though all 70 of its words are | nothing in the content: the stock is the frequency head recombined, its glyph profile the top 70's to within 0.01, and its second-order excess the lowest of 26. What is unexplained is its smallness and its head-boundedness: 110 types from 70 words where a real corpus at this size has 107 to 1,790 from 182 to 1,010, with third-word fixity 0.382 against 0.484 to 0.746 | `wave19/phrasestock §2-§10`; `data/e02_control.json`, `data/e08_withdraw.json` |
| The distributional residue | 0.49 bits of adjacency inside the line among the text's frequent words, last of 26, broad and weak, 82% of it on pairs of the corpus's 70 most frequent words, which are 56 of the stock's 70 | whether it is meaning, formulaic repetition, or a weak lexical habit. The branch cannot separate these, and the margin to the weakest real corpus is inside the null's standard error | `wave17/distributional §3-§6`; `wave19/phrasestock §8`; `data/e05_robust.json`, `data/e07_decomp.json` |
| The section structure's origin | five sections, 65% of page association | curatorial, codicological, or compositional. Nothing measured | `wave10/pageclustering §8` |
| B's head concentration | **1.42×** the corpus token mass in ranks 1 to 10 and **0.70×** beyond rank 400, against S 0.85 / 1.13, H 0.81 / 1.11, T 0.87 / 1.01 and C 0.93 / 1.14 and the second transcription's B at 1.50 / 0.69, with a real range of 0.63 to 1.31 on the head and 0.76 to 1.35 on the tail and a resampling null at B's size of 1.003 ± 0.033 (z +12.8 and z −15.5); top-100 coverage 0.648, repeated bigrams at a median distance of 906 tokens and 0.16% inside one line | what makes a section concentrate its head. It is not phrase copying, not a thin vocabulary, not data volume, and not the branch's own generator, whose head half is the fitted lexicon restated and whose tail half is reached only by copying B's frequencies. It tracks breadth across the real corpora at −0.726 per bit on the head and +0.812 on the tail, so it is the frequency-profile face of the narrow grammar rather than a second quantity | `wave16/repetition §5`; `wave17/register §3`; `wave22/headroom §4-§5`; `data/e03_tilt.json`, `data/e04_mechanism.json` |
| The manuscript's character breadth | next-glyph breadth 1.53 to 1.88 bits at order four across the five sections and 0.82 to 0.88 at order one on an estimator that is not a conditional entropy at that order, outside every real corpus at both orders and not section B's, since C is the extreme at 1.53. The novel share that goes with it is predicted by the headroom at **R² 0.876** across 33 objects, and the pair constrains the grammar to a branching of about three, an early-stopping length tail and an inventory ordinary at its size | the identity of the process. Not the transcription, since the merge is matched, +0.09 bits on both sides (§1.15), and not an exhausted form space, since type discovery reads 0.673 inside the real range (§1.18). What is left is the level shift under the headroom relation, 0.12 to 0.15 of token share with no covariate, which is a property of the text rather than of its form space (§1.20) | `wave17/register §4`; `wave19/residual §5`; `wave20/transcription §2-§5`; `wave21/saturation §3-§8`; `wave22/headroom §3`; `data/e01_sections.json`, `data/e02_decompose.json`, `data/e02_form.json` |
| The headroom residual | under the line every manuscript section sits **0.07 to 0.10** of token share below it, in the direction of more saturation than its grammar's reach predicts; most of that is the relation's own form, since the quadratic takes the manuscript from −0.090 to −0.031 and the long-word share to −0.037, and what survives is a **level shift of 0.12 to 0.15** fitted on the real corpora alone or **0.09** across all 33, shared by the five manuscript objects at a within-manuscript sd of **0.013** | what makes one text sit below the relation the 28 real corpora make among themselves. No measured quantity covaries with it, and a residual below the line is not by itself a separation, since the same regression's real residuals run to **−0.106** | `wave21/saturation §3, §5`; `wave22/headroom §2-§3`; `data/e02_form.json`, `data/e06_constraint.json` |
| The weight at which the in-line MI closes | the floor of 0.2716 is crossed between a Jelinek-Mercer weight of 0.90, where the same table reads a mean of **0.2524** and fails, and 0.95, where it reads **0.2786** and passes at a cost of 0.0053 bits per pair of held-out cross-entropy; a Dirichlet prior toward the marginal lands on the floor rather than below it, one seed of three over at 0.2719 against a mean of 0.2625, with a better held-out cross-entropy than either | an estimator whose criterion and whose assertion agree at B's size. Two defensible estimators on the same data differ by **0.027** against a 0.02 gap, so the closure is a property of which estimator is chosen, and nothing measured says the text was matched | `wave23/boundaryfit §4, §5, §9`; `tables/t02_smoothing_B.csv`, `data/e05_lamarms.json`, `data/e06_size.json` |

### 3.3 Mechanisms that are not unique

Six places where the data cannot choose, and the branch says so rather than picking:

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
   real registers produce B's number, and it is the unigram restated. The character measure is
   not B's at all: every section is outside every real corpus, so it is a fact about the
   manuscript's character grammar, and it does not say why either. Neither measurement alone
   identifies a cause (`wave17/register §1-§5`; `wave19/residual §5`).
5. **A curvature in the headroom relation, or a language offset.** The 28 real corpora are
   English, Latin, German, Italian, Spanish, Arabic and Hebrew at different headrooms, and a
   language offset across seven groups would produce the apparent curvature a quadratic fits; with
   28 objects the two cannot be separated, and wave 22 does not claim the curvature is a property
   of the relation rather than of the sample (`wave22/headroom §8`).
6. **A Jelinek-Mercer weight above the likelihood optimum, or a Dirichlet prior at it.** Both
   reach the in-line floor at B's size: the weighted arm on its mean, 0.2786 generated with all
   three seeds over, and the Dirichlet on one seed of three, 0.2719 against a mean of 0.2625. The
   Dirichlet arm is 0.0136 bits better on held-out cross-entropy, so the arm that fits better is the
   one that crosses less often. Nothing measured says which of the two is the record's
   estimator, and the lane says so rather than picking: the measurement is quoted with the
   estimator that carries it (`wave23/boundaryfit §4, §5, §9`; `data/e05_lamarms.json`,
   `data/e06_size.json`).

---

## 4. What remains open, each with the number that shows it is open

Ordered by how close they are to closing. The number after each is the gap, not the value.

Wave 17's list was five items. Wave 18 closed one of them, the rule generator re-measured with
the exact expectation (§1.8), and wave 19 closed the residual, which left the transcription
question; wave 20 closed that, the quire-scale word-length item and the length-position ratio.
Wave 21 replaced the largest item, what produces a saturated form space, with two narrower ones:
the residual the headroom relation leaves, and a one-parameter test that the pair and the rest of
the battery hold at once (§1.18). Wave 22 answered that test, so the cap leaves this list with the
ceiling at thirteen and the frontier at eleven, and the measurement it could not reach becomes
§4.3; wave 22 also measured B's head concentration on the other four sections and found it is B's,
so that item leaves the list for §3.2. Items 4.1 to 4.5 are what those waves left, plus the
stock's size, which wave 19 narrowed and did not close. Wave 23 answered §4.3, so the boundary term
leaves this list with the ceiling at fourteen, and the item it leaves in its place is which of the
two measurements the table cannot hold at once, the type count and the doubleton, the record should
keep; wave 23 also moved §4.5 from a statement about the stream to a statement about the smoothing.
Wave 24 answered §4.3 in turn: no arm of a two-parameter surface holds the fifteen, the ceiling is
thirteen on the all-three-seeds rule, and the doubleton share is the one measurement that stops it,
so the item it leaves is the doubleton's band and whether the record keeps scoring it.
Everything from 4.6 down was already open
before wave 14 and no later wave has closed it; it is carried here because it is still open, not
because a later wave restated it.

**4.1 A generator that holds both the length-position ratio and the onset condition.**
The corpus's ratio is **1.664** on ZL3b and 1.524 on IT2a. Prefixing the onset costs 0.39 and
0.47; imposing the same table by substitution at the same in-line MI of 0.21 costs 0.05 and 0.05
but is not a mechanism that generates words. Whether one coherent generator holds both is
untested, and wave 13's word-table machine is where to try it. Wave 22 tried the cheapest repair
and it fails: restoring the boundary term to the length control raises its in-line MI to 0.247 and
collapses the ratio from 1.286 to 0.969, because an exact length target and a prefix cannot both be
imposed by rejection. The item therefore needs a generator that draws the length and the prefix
jointly, which the branch does not have (§1.19, §5.5). Wave 23's boundary arms pay the same price
from the other side: the table at weight 0.95 reads a ratio of 1.533 and the cap at nine with the
table 1.651, against B's 2.140 and inside the band, so a generator that holds the onset and the
ratio is still the branch's missing piece and no arm in either wave is one. Wave 24's thirty-three
cells are not candidates either: the table arms are wave 14's mechanism with a weight and the cap is
wave 21's parameter, so no cell on the surface is a process the branch would defend as a generator
of Voynichese (§1.22).
Source: `wave20/wordlength §7`; `wave22/combination §6`; `wave23/boundaryfit §7`;
`wave24/armone §9`; `data/e04_ratio.json`, `tables/t02_endpoint.csv`, `tables/t04_profile.csv`.

**4.2 The level shift under the headroom relation.**
The novel-form share is predicted across 33 objects by breadth times mean length minus log2 of the
inventory at **R² 0.876**, and under that line every manuscript section sits **0.07 to 0.10** of
token share below it: B predicted 0.274 and reading 0.174, S 0.307 and 0.223, H 0.361 and 0.264, T
0.398 and 0.327, while the two negative real corpora sit above it (+0.03 and +0.06). Wave 22 showed
that most of that shortfall is the relation's own form rather than the text's, since the quadratic
takes the manuscript to −0.031 and the long-word share to −0.037. What survives every form is a
level shift of **0.12 to 0.15** of token share fitted on the 28 real corpora alone, or **0.09**
under the 33-object line, shared by all five manuscript objects at a within-manuscript sd of
**0.013** against 0.045 across the real corpora and reproduced by the second transcription. The
whole of what is open is that no measured quantity covaries with it: the shift is shared by objects
whose breadth differs by 0.27 bits, whose inventory differs by 2.3 times and whose head tilt
differs by 0.69, and the relation has no term for one text (§1.20). A residual below the line is
also not by itself a separation, since the same regression's real residuals run to −0.106.
Source: `wave21/saturation §3, §5`; `wave22/headroom §2-§3`; `data/e02_decompose.json`,
`data/e02_form.json`, `data/e06_constraint.json`.

**4.3 The doubleton's band, and whether the record keeps scoring it.**
Wave 24 answered the question this item used to carry: no arm of a surface of thirty-three cells and
ninety-nine arm-seeds holds the fifteen, the ceiling is thirteen on the rule that a measurement must
hold on all three seeds, and the measurement that stops it is the doubleton share, held in one cell
of thirty-three against four for the type count, sixteen for the in-line MI and twenty-seven for the
top-ten mass (§1.22). Two questions are left and both are about the bands rather than the text. The
first: whether the doubleton's band survives re-derivation from the branch's own objects, since it
is the only band whose width, 0.0143, is smaller than the 0.0095 that separates two transcriptions
of the same pages, and a lane that re-cuts a band would be answering its own question, so it was not
done in wave 24. The second: whether the record keeps scoring the doubleton at all, which the lane
recommends against for four sourced reasons and records as a recommendation, not a result (§1.22,
§5.7). Neither question can be settled by generating anything, and until they are, the fifteen stay
fifteen and the ceiling stays thirteen.
Source: `wave24/armone §3, §6, §7, §9`; `tables/t03_per_measure.csv`, `tables/t05_relation.csv`,
`data/e00_instrument.json`.

**4.4 The phrase stock's size and head-boundedness.**
110 types from 70 words where a real corpus at this size has 107 to 1,790 types from 182 to 1,010
words, median frequency rank **35.5** over the 70 distinct words against 155 to 673.5, and
third-word fixity **0.382**
against 0.484 to 0.746. The content is the frequency head recombined (§1.16); what is unexplained
is why this text's stock is so small and so tightly bound to its head.
Source: `wave19/phrasestock §6-§10`; `data/e02_control.json`.

**4.5 The breadth estimator's behaviour with sample size.**
Held-out breadth rises **0.146 to 0.331 bits per decade** of symbol positions in every real corpus
and is flat in section B at **0.015** over four cut points, which is what a bounded grammar
predicts and is reported as a hint from one corpus. Wave 21 reads the opposite on another
instrument: type discovery at 0.673 is a real text's, so the flat breadth and the open form space
disagree, and which of the two is measuring the grammar is open (§1.18). Wave 23 answered it for
the boundary table and for that table only: fitting the same table on four times the data makes it
a worse model of B, 0.1956 to 0.2108 generated against 0.2524 to 0.2786, so what binds there is
the context distribution and not the sample size (§1.21). The breadth estimator's own sweep is
written and partly run. Source: `wave20/transcription §6`; `wave23/boundaryfit §6`;
`data/e07_estimator.json`, `data/e06_size.json`;
`tables/t01_reference.csv`.

**4.6 Cipher state or copyist state.** The drawing gap separates them weakly: survival 0.25
(ZL3b) and 0.09 (IT2a) at a gap against 0.13 at a line break, on **224 and 217 pairs**, and the
two transcriptions disagree on the size. Source: `wave4/mechanism §2`, §4.

**4.7 Whether the line-scoping is in the writing or in the EVA conventions.** Both witnesses
are EVA. A non-EVA witness (CD2a, FG2a, GC2a) would settle it and needs an alphabet mapping
first. Source: `wave4/mechanism §4`; `DESCRIPTIVE_REFERENCE.md` §14.

**4.8 A residual lexical component in the `-y` class.** chi² **805 on 588 df** after page
stratification: the segmental account is dominant and not the whole story. Source:
`wave4/mechanism §4`.

**4.9 The two line-final rate sets.** `-am` reads 0.72 to 0.73 in the four-file sweep and 0.796
to 0.803 in the mechanism lane. Both are reproducible in their own scope; the difference is the
denominator. Anyone quoting these must state it. Source: `DESCRIPTIVE_REFERENCE.md` §5.

**4.10 The jar labels.** 40 loci on four pages. A real effect on a small sample. It needs a
second reader and a wider net over illustration labels. Source: `wave4/labels §2`, §8.

**4.11 Currier A.** Never fitted. The `-m` law is **0.517** on A against 0.808 on B (171 of 331
tokens, lift 3.76), and the sandhi strength is 49.7 against 78.1. Every generator in waves 4 to
17 is a Currier B generator, and the one Currier A measurement since, on page width, found a
layout property rather than a composition unit. Source: `wave11/mword §7`; `wave4/generator
§9`; `wave16/pagewidth §7`.

**4.12 Two physical questions.** The four non-EVA glyphs on f57v are unresolved because f57v is
not in the 2014 multispectral set; and the retracing question needs the raw single bands for
070v1 and 071r, which the composites cannot replace. Source: `DESCRIPTIVE_REFERENCE.md` §8,
§10.

**4.13 What the sections are.** The section statistic is the one that carries label-specific
information (1.44 against 1.10 permuted), and nothing in the branch says what a section is
beyond its label and its size. Source: `wave13/pageprocess §6`.

---

## 5. Claims this branch withdrew, with what replaced them

Kept in the open, in the branch's own style. The replacement is the number or statement to use
instead. The first table is the record up to wave 13 and every row in it still stands as
written. The second is what waves 14 to 17 forced. The third is what waves 19 and 20 forced, and its rows are the ones a reader is most likely to
meet in an older quotation. The fourth is what wave 21 forced. The fifth is what wave 22 forced,
and it is the one a reader quoting the cap or the residual will need. The sixth is what wave 23
forced, seven sentences, and it is the one a reader quoting the boundary closure will need. The
seventh is what wave 24 forced, four scopings, and it is the one a reader quoting the ceiling or
the doubleton will need.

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
| Wave 13's open item: "the generator gives 5,612 types against 4,823 (+16%); reaching 4,683 types needs a section rate of 0.25, at which hapax is 0.591 and the doubleton 0.164" | the surplus is not a property of the text: the manuscript's own generated-to-real ratio is 1.22, the smallest of 25, and the length control removes half of it | the inventory comes off the open list as a missing mechanism; the residual it left, 1.06 to 1.20, wave 19 closed as the novel-form share (§1.14, §5.3) | `wave15/inventory §2-§4`; `wave16/repetition §3` |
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

### 5.3 What waves 19 and 20 forced

| claim as first stated | what killed it | replacement | where |
|---|---|---|---|
| Wave 16: "It is the character model's own over-production, the same in every section once the section is fitted on itself" | the same held-out protocol on 28 real corpora over-produces by **1.24 to 3.13**, the manuscript's four sections give **1.05 to 1.26**, and the manuscript is the smallest of 29 objects | the residual is the manuscript's **novel-form share**, **0.17 to 0.33** against **0.42 to 0.77** in every real corpus, with the generated type count predicted by it at R² 0.825 | `wave19/residual §3`, §9; `data/e03_real.json` |
| Wave 17: "B's next-glyph breadth is 1.63 bits at order 4 and 0.83 at order 1 ... so B is outside every real text" | every number stands; the scope does not: C 1.527, B 1.608, T 1.818, S 1.839, H 1.878 at order four, all outside every real corpus, and B is not the extreme | the sentence is about the manuscript's character grammar, not section B's; it is now a corpus-wide statement | `wave19/residual §5`, §9; `data/e01_sections.json` |
| Wave 17 §4 and §1.8: "82 per cent of it sits on pairs of the 70 words wave 13 already carries as its phrase stock", and "the stock is where the signal is located" | the stock's 70 words are 56 of the top 70, and the top-70 slice and the stock slice differ by **0.002 bits** at the iid rung and 0.032 at the line rung | 82% sits on pairs of the corpus's **70 most frequent words**, which is a real and strong concentration, since real corpora carry 0.32 to 0.60 of their bits on the same slice. The attribution to the stock adds nothing | `wave19/phrasestock §8`, §10; `data/e07_decomp.json` |
| Wave 13: "So the stock is information a process must hold, not something a process can derive", and §3.2's "the stock is second-order information and must be carried" | a frequency-only control reproduces 0 or 1 of the 110 types in *every* corpus, so the measurement does not separate this text from a real one; the properly nulled second-order excess is **0.0045 bits per trigram, the lowest of 26**, and inside its own 240 slots 0.571 bits per trigram is ordinary and is the selection that defines them | narrowed twice: the stock is the **frequency head recombined**, and its second-order structure is the weakest in the set, not evidence of a strong one. Its 240 slots are 1.3% of the corpus's 18,224 | `wave19/phrasestock §9-§10`; `data/e02_control.json` |
| Wave 13's headline "240 occurrences against 35.5 expected from the corpus's own first-order chain" | the ratio is inflated for sparse stocks: an i.i.d. text from the manuscript's own unigram reads **17 to 33** on it | withdrawn as a headline; the statistic is I(w1;w3\|w2), **0.0045 bits** against a real 0.0071 to 0.399 | `wave19/phrasestock §9`; `data/e02_control.json` |
| Wave 13: "The stock is regional, not global ... 0.654 against 0.355" and "the combinations are re-coined" | the quire ratio is 1.85 against a real 1.39 to 4.10, and the split-half share 0.291 against 0.142 to 0.549, both ordinary for repeated trigrams and both in the same direction in real corpora | narrowed: both are in the real range and carry no claim about this text | `wave19/phrasestock §10`; `data/e02_control.json` |
| Wave 19: "EVA merges `ch`, `sh`, `ct` and the rest into single glyphs, which shrinks the form space and tightens the measured bigram structure" | the character model trains on EVA **letter strings**, so the digraphs are already split and section B's inventory is 21 letters; the branch's map is `cth`, `ckh`, `cph`, `cfh`, `ch`, `sh` and has no `ct`; and the test run on both sides moves both by the same amount | withdrawn in its mechanism. The merge is worth **+0.09 bits** of breadth and −0.06 of novel share on both sides at EVA's degree, and the glyph-level reading for B is 1.70 | `wave20/transcription §1`, §7; `data/e01_degree.json` |
| Wave 19: "If an English corpus with five digraphs merged lands at breadth 1.6 and novel share 0.2, the whole character level is a transcription measurement" | at six merges `english_pp` lands at **2.644 and 0.504**; at ten, 2.669 and 0.455; at twenty-eight, 2.771 and 0.367 | answered and it fails: the character level is not a transcription measurement | `wave20/transcription §5`, §7; `tables/e06_long.csv` |
| Wave 19: "this lane's numbers should be quoted with that caveat until it does" | the caveat is now measured | lifted. What replaces it is the merge allowance, +0.09 bits of breadth at EVA's absorbed share | `wave20/transcription §7` |
| Wave 19: the character-level question "is owned by open item 4.6" | 4.6 in wave 19's numbering, now §4.7, is whether the line-scoping is in the writing or in the EVA conventions, a different question about a different statistic | corrected: the character-level item was entered separately and is **closed**, not open | `wave20/transcription §7`; §1.15 |
| Wave 16 §4: "It does not survive the quire null ... so most of it is quires differing in register rather than a page-scale process" | quires differ in level with a number: **0.397** of the page variance against 0.099 expected, F 6.01. And the nine-quire design detects a 0.2 process four times in ten | the first clause stands and now has a number; "rather than a page-scale process" is withdrawn, because the design could not have seen one | `wave20/wordlength §2-§5`, §9; `data/e01_instrument.json` |
| Wave 16 §10: "the page-scale signal that survives within section is in mean word length, not in width" | on the wider design characters per line carries the same excess as mean word length (z 2.06 and 2.45 on ZL, 2.05 and 2.42 on IT2a) | withdrawn: the specificity was the 82-page design's limit, not a fact about the manuscript | `wave20/wordlength §9`; `data/e02_wider.json` |
| Wave 16 open item 3 and §4.2: the page's mean word length "dies under the quire null ... a hint about quire-level register, not a result", and "it needs a quire-level test with more quires than nine" | the wider set is sixteen quires and the within-quire design exists; neither decides it, and the labelled pages read 0.020 and 0.046 | closed as a bound: quires differ in level, no page-scale serial process in mean word length is demonstrated, and one above about **0.16** is excluded at 95% | `wave20/wordlength §5`, §9; `data/e02_wider.json`, `data/e03_within.json` |
| Wave 14 §4: "Every model here, S4 included, drops the length-position ratio from 1.664 to 1.20, because prefixing a word with a chosen first glyph distorts its length" | the six form-table arms run **1.202 to 1.251** and F2, the open item's own "best" row, is **1.2344**; 1.20 is S4's. The corpus also reads 1.664 on ZL3b and **1.524** on IT2a | corrected as a number and reattributed: the cost is the **prefix**, not the table, and the family's floor was being quoted as the family | `wave20/wordlength §6-§7`, §9; `data/e04_ratio.json` |
| Wave 14 §10: "A form table over a character model can only impose the first glyph by prefixing, which costs the length-position ratio (1.20 against 1.66)" | substitution imposes the same glyph at the same in-line MI of 0.21 and costs **0.05** (1.553 and 1.676), where the prefix costs 0.39 and 0.47 | withdrawn: an imposition that leaves the length distribution alone does not pay the prefix's price | `wave20/wordlength §7`, §9; `data/e04_ratio.json` |
| §4.4 and §8 item 4: "no arm in the branch has both" | true of the arms that exist and false as a statement about the mechanism | closed as a cost of the prefix; whether a coherent generator holds both is open (§4.1) | `wave20/wordlength §7`, §9 |

### 5.4 What wave 21 forced

| claim as first stated | what killed it | replacement | where |
|---|---|---|---|
| Wave 19: "Two numbers that order texts oppositely are not one phenomenon", and "those are two facts about one writing system rather than one fact seen twice" | the relation those sentences rest on, the novel share on breadth alone at **R² 0.645**, omits the inventory, and the inventory is half of what the novel share measures. With the inventory in it, breadth times mean length minus log2 of the inventory predicts the novel share at **R² 0.876** across 33 objects, and the manuscript is at the bottom of a real continuum rather than off it (headroom −2.42 against a real −0.87 to +5.29) | withdrawn as an interpretation, and the numbers stand: the two facts are **two readings of one fitted grammar**, and the relation that orders the real corpora is confounded by inventory size | `wave21/saturation §3`, §9; `data/e02_decompose.json`, `data/e06_constraint.json` |
| Wave 17: "1.63 bits at order four and **0.83** at order one", repeated in waves 19 and 20 | the estimator mixes **0.2** of the probability mass at order one, so the value is not a conditional entropy: the entropy of a fifth of a distribution is not that distribution's entropy, and the number is about **2.3 bits low** | withdrawn as a label, not as a comparison, since both sides use the same estimator: quote order four, and quote order one normalised at **1.78 to 2.10** for the manuscript's sections against **3.09 to 3.61** in every real corpus, with every comparison drawn at that order standing | `wave21/saturation §9`; `tables/t01_reference.csv`, columns `breadth1.heldout.breadth` and `breadth1_norm.heldout.breadth` |
| Wave 17: the manuscript's character level is "outside every real corpus", stated as one fact | held-out cross-entropy, how surprised the model is by the glyph the text wrote, is a different number from the entropy of the model's own predictive distribution: the sections read **1.67 to 2.04** against a real **1.895 to 3.376**, with B at 1.687 and S at 1.843 below the real minimum and H at 2.037 and T at 2.038 inside the range, above `german_recipes` at 1.895 and `english_recipes` at 1.971. The two measures correlate at 0.80 | true of breadth and false of predictability: the character level is outside every real corpus on the fitted model's **uncertainty**, and outside on **predictability** only for B and S, which are the two most predictable objects in the set | `wave21/saturation §9`; `tables/t01_reference.csv`, column `xent4` |
| Wave 15: the length-controlled arm is S2 plus a length control, and wave 19's `own_held_len` inherits the name | `gen_len_controlled` draws each word from a single vocabulary with the length imposed by rejection and never passes the sandhi table, so the arm reads an in-line boundary MI of **0.023** against S2's 0.238 and the corpus's 0.316 | it is **S2 minus its boundary term**: wave 19's type-ratio numbers from that arm are unaffected, because the arm was used for the type ratio and not for the boundary, and the arm's name in the record is | `wave21/saturation §7`, §9; `tables/t03_arms.csv`; `wave15/inventory/code/w15lib.py` line 414 |
| The `-m` law's rate as "0.808", applied to any object at B's size | 0.808 is the corpus-wide value on **552** `-m` tokens; section B holds **59**, of which 58 are line-final | restated: a B-sized object's rate is **0.983** on 59 tokens. Both are correct and they are not the same quantity, and anyone comparing a B-sized generator to "0.808" is comparing it to a corpus-sized number | `wave21/saturation §9`; `tables/t01_reference.csv`, column `line.m_law` |

### 5.5 What wave 22 forced

| claim as first stated | what killed it | replacement | where |
|---|---|---|---|
| Wave 21: "**One parameter closes the gap**", bounding S2 at nine glyphs | the sentence is true of the type count and the novel share, which is what it was measured on; on the fifteen it is a trade. At nine the cap closes the type count and opens breadth and the doubleton, and it holds **twelve** of fifteen in the implementation the lane ran and **eleven** in the one it named. No bound holds the fifteen: the ceiling is thirteen, and wave 23 raises it to fourteen with a boundary term beside the cap rather than with a bound (§5.6) | **the cap closes the form gap at the cost of breadth and the doubleton, its best setting is eleven rather than nine, and no setting reaches the fifteen because the top-ten mass and the in-line MI are not length measurements** | `wave22/combination §6, §8`; `tables/t04_counts.csv`, `tables/t05_frontier.csv` |
| Wave 21: **nine glyphs** as the setting | nine is B's own 99.5th percentile and it is the setting that lands the type count; it is not the setting that lands the profile. The novel share crosses B between ten and eleven and the doubleton crosses its ceiling between ten and twelve, and eleven is the only bound both implementations hold. At nine the novel share reads 0.163 and 0.166, more saturated than B's 0.174 | **the cap's frontier is eleven glyphs, one value wide in the deletion and two in the redraw, and nine sits two measurements outside it.** Nine stands as the mechanism's own setting and not as the battery's | `wave22/combination §8`; `tables/t03_gradient.csv`, `tables/t05_frontier.csv` |
| Wave 21: "every word longer than nine glyphs **rejected and redrawn**" | not what `w21lib.c_s2` does: it deletes the long word from its line and generates more lines until the token budget is met, so the word is not drawn again | **the arm wave 21 scored deletes and the mechanism wave 21 named redraws, they differ at nine by one measurement of the fifteen, 1.4 types, 0.005 of breadth, 0.002 of the doubleton share and 0.007 of the in-line MI, and the deletion scores higher** | `wave22/combination §8`; `tables/t02_endpoint.csv`; `wave21/saturation/code/w21lib.py`, the `bound` branch of `c_s2` |
| Wave 21: the cap's **breadth cost at nine**, 1.562 against a floor of 1.568 | three seeds read 1.5716 with a range of 1.5595 to 1.5798 in the deletion and 1.5666 with a range of 1.5581 to 1.5725 in the redraw, and both straddle the floor, so the two-seed value was seed noise | **the cap costs 0.030 to 0.040 of a bit of breadth at nine and the cost lands on the band's edge, not across it** | `wave22/combination §3, §8`; `data/e02_profile.json`, `tables/t02_endpoint.csv` |
| Wave 14: the finer form table closes **81 per cent** of the in-line MI | correct at 23,143 tokens and it does not carry to the 6,259-token protocol everything is now scored on, where the same table imported unchanged reads **0.196 to 0.198**, 62 to 63 per cent of B's 0.316, and reads below wave 12's coarser table at the same size | **the boundary term closes about four fifths of the in-line MI at corpus size and about three fifths at B's size, and at B's size the finer table does not beat the coarser one.** Nothing in wave 14's own numbers is withdrawn; its ratio is scoped. Wave 23 withdraws both halves of that replacement: fitted at B's size the table reads 88 per cent at a weight of 0.95, and two glyphs of context beat one (§5.6) | `wave22/combination §7-§8`; `tables/t02_endpoint.csv`; `wave14/boundary §1-§3`; `wave23/boundaryfit §5-§6` |
| Wave 15's length control, carried since wave 21 as **S2 minus its boundary term** | confirmed, and the repair does not work as it stands: restoring the sandhi raises the arm's in-line MI from 0.0228 to 0.247 and collapses the length-position ratio from 1.286 to 0.969, because an exact length target and a prefix cannot both be imposed by rejection | **wave 15's length arm is S2 minus the boundary term, and adding the boundary term back needs a generator that draws the length and the prefix jointly, which the branch does not have** | `wave22/combination §6, §8`; `tables/t02_endpoint.csv`; `wave15/inventory/code/w15lib.py` line 414 |
| Wave 21: "**That residual is what a form-space mechanism would have to supply**" | the residual is shared by five objects whose inventories span 1,327 to 3,087 types and whose breadth spans 1.608 to 1.878, and by the second transcription's B identically; a quantity four form spaces share cannot be supplied by a form-space mechanism | **the residual is a level shift of the manuscript's sections against the relation, 0.12 to 0.15 of token share fitted on the real corpora alone or 0.09 across all 33, and no measured quantity in the branch covaries with it** | `wave22/headroom §3, §6`; `data/e02_form.json`, `data/e03_tilt.json` |
| Wave 21: "the manuscript is **at the bottom of a real continuum rather than off it**" | the headroom numbers stand (−2.42, −1.98, −1.24, −0.73 against a real −0.87 to +5.29); the sentence rests on a straight line whose residual is a function of its own predictor at **Spearman −0.798** inside the real corpora, and on a fit in which the manuscript's five objects carry 25.2 per cent of the leverage | **the manuscript is 0.12 to 0.15 of token share below the relation the 28 real corpora make among themselves, and 0.09 below the relation as fitted across all 33** | `wave22/headroom §3, §6`; `data/e02_form.json`, sections `residual_shape`, `range`, `extrapolate` |
| Wave 21 §3: "every manuscript section sits **0.07 to 0.10 below the line**" | the number is not a property of the text alone: it is 0.031 under the quadratic, 0.037 with the length tail in, 0.090 under the line, and 0.12 to 0.20 under any form fitted on the real corpora alone | **restated as a range with its form attached: anyone quoting one of them must quote which.** The quadratic and the long-word share are the relation's own form, and what they leave is the level shift | `wave22/headroom §2, §6`; `tables/t02_forms.csv` |
| Wave 21's open item 2: "whether the nine-glyph bound plus the line machine holds all fifteen at once" | answered: it does not, the ceiling is thirteen at eleven glyphs, and the two it cannot reach are named | **closed, and replaced by whether a boundary term fitted at B's size, rather than at the corpus's, closes the in-line MI** (§4.3). Wave 23 answered that one too, and §4.3 now carries the arm that would hold all fifteen (§5.6) | `wave22/combination §8`; `tables/t05_frontier.csv` |
| Wave 21's open item and §3.2 row: B's head concentration, "whether that is B's or the manuscript's is not measured on the other four sections" | measured on all five sections with one instrument and a null at B's size: B 1.42 / 0.70, S 0.85 / 1.13, H 0.81 / 1.11, T 0.87 / 1.01, C 0.93 / 1.14, and IT2a's B 1.50 / 0.69 | **closed as B's**: the item leaves §4 for §3.2 as described and not explained, with the description now five sections wide and the tilt's tracking of breadth at −0.726 and +0.812 per bit named | `wave22/headroom §4, §6`; `data/e03_tilt.json`, `tables/t03_tilt.csv` |

### 5.6 What wave 23 forced

| claim as first stated | what killed it | replacement | where |
|---|---|---|---|
| Wave 22: **the ceiling on the fifteen is thirteen** | a boundary term fitted at B's own size holds **fourteen** on two seeds and thirteen on the third, and the cap at nine with the table holds fourteen, thirteen and fourteen; no arm in either wave holds fifteen | **the boundary term is a second mechanism beside the cap, it holds the in-line MI and the top-ten mass, and the type count is what it costs. The ceiling is fourteen** on a per-seed count, which wave 24 scopes to a single seed and re-reads as thirteen (§5.7) | `wave23/boundaryfit §7, §8`; `tables/t05_counts.csv`, `tables/t04_profile.csv` |
| Wave 22's open item 1: whether a boundary term fitted at B's size closes the in-line MI | answered: it closes at **0.2748, 0.2873 and 0.2737** at weight 0.95, and the same table at the criterion's own weight 0.90 reads a mean of **0.2524** and fails. Two defensible estimators on the same data differ by 0.027 against the 0.02 gap being closed | **the measurement at B's size is not identified by the branch's fitting criterion: two estimators chosen by it land at 0.252 and 0.262, and a third, 0.0053 bits per pair worse on held-out cross-entropy, lands at 0.279. The closure is quoted with the weight that carries it, and a later wave should overrule this if it can** | `wave23/boundaryfit §4, §5, §9`; `tables/t02_smoothing_B.csv`, `data/e05_lamarms.json` |
| Wave 22: **at B's size the finer table reads below the coarser one**, and the size is why | two glyphs of context fitted at B's size read **0.2385** generated against the sandhi's 0.2316, and the held-out information rises 0.231 to 0.247 with the second glyph | **at B's size context width pays. Wave 22's sentence is true of the one-glyph table it imported, and wave 14's corpus-size finding that width does not pay is a property of 23,143 tokens and not of the boundary term** | `wave23/boundaryfit §3, §8`; `tables/t02b_width_B.csv`, `data/e04_arms.json` |
| Wave 22: the imported finer table closes **62 per cent** at B's size, so the shortfall is about the fit at that size | 62 per cent is a correct measurement of a table fitted at corpus size and weighted at the likelihood optimum; the same table fitted on B and weighted at 0.95 reads **88 per cent** of B's 0.3161 | **the boundary term closes about four fifths of the in-line MI at the branch's criterion and about nine tenths at a weight that costs 0.005 bits per pair of held-out cross-entropy, at B's size as at corpus size** | `wave23/boundaryfit §6, §8`; `data/e06_size.json`, `tables/t06_size.csv`; `wave14/boundary §5` for the corpus-size figure, which stands |
| Wave 22: **the top-ten mass is the cap parameter's**, since the cap makes it worse as it tightens where a length distribution takes mass out of the head | every table arm reads 0.236 to 0.246 against a ceiling of 0.249, so the boundary term reaches the same measurement from the other side | **the top-ten mass is also reachable from the boundary side, so it is not a signature of the length mechanism.** Wave 22's numbers stand | `wave23/boundaryfit §7, §8`; `tables/t04_profile.csv` |
| Wave 14: **mutual information measured on generated text is a property of the model, not of its accuracy**, read since as a warning against any closure bought by weighting the context harder | the sentence is right and wave 23 leans on it, since the generated MI tracks the assertion and not the held-out information. What is withdrawn is the reading: the trap is weight 1.00, where held-out information is negative, 0.95 is 0.0053 bits from the optimum, and a different prior reaches 0.013 more asserted MI at a **better** held-out likelihood than the optimum of wave 14's family | **the sentence stands and its warning is scoped to weight 1.00; the branch's smoothing family, not only its weight, was leaving information on the table** | `wave23/boundaryfit §4, §5, §8`; `tables/t02_smoothing_B.csv`, `data/e06_size.json` |
| Wave 22: the size, 5,514 pairs at B's 6,259 tokens, is **the reason** the imported table falls short | a table fitted on the whole 23,143-token stream, four times the data, reads **0.1956 to 0.2108** generated at B's size, worse than the table fitted on B, and its held-out cross-entropy on B is 2.8702 against 2.8312 | **what binds is whether the table's context distribution is B's, not how much text it was fitted on.** Wave 14's corpus-size numbers stand | `wave23/boundaryfit §6, §8`; `data/e06_size.json`, `tables/t06_size.csv` |

Nothing in waves 4 to 14 is withdrawn. The line layer's `-m` law, cross-break MI and length-position
ratio pass in every arm of wave 23's lane, the `-m` law reads exactly 1.000 in two arms and the
length-position ratio stays between 1.42 and 1.80. Wave 14's corpus-size numbers are untouched;
what wave 23 scopes is their transport to a 6,259-token protocol.

### 5.7 What wave 24 forced

| claim as first stated | what killed it | replacement | where |
|---|---|---|---|
| Wave 23: **the ceiling on the fifteen is fourteen** | on the rule that a measurement must hold on all three seeds, no cell of a thirty-three-cell surface holds fourteen and the plateau is thirteen; fourteen is reached on a single seed in one cell, and fifteen on a single seed in three cells, never twice in the same one | **the ceiling is thirteen on the all-three-seeds rule and fourteen on a per-seed count of the same arms, and the difference between the two readings is the doubleton's replication error. Both counts are reported** | `wave24/armone §2, §5`; `tables/t01_grid.csv`, `tables/t02_holds.csv` |
| Wave 22: "the doubleton is nobody's, and it is the measurement the record has never had an arm hold" | one arm holds it, `jm090_b12`, at 0.1087 / 0.1090 / 0.1151 on three seeds, bound twelve and weight 0.90 | **an arm holds the doubleton, and no arm holds it with the type count, which misses by 0.26 of a band width in the same cell** | `wave24/armone §7`; `tables/t02_holds.csv`, `tables/t01_grid.csv` |
| Wave 23: "the two mechanisms want opposite things and each fixes what the other breaks" | the opposition is real in the means and smaller than the noise: at bound eight with weight 0.95 or 1.00 both means are inside their bands, and the doubleton's seed range inside one cell is 0.44 to 1.82 band widths | **the two requirements conflict inside the noise rather than in their means, and what decides a cell is which of three marginal measurements a seed lands inside** | `wave24/armone §4, §7`; `tables/t01_grid.csv`, `tables/t05_relation.csv` |
| Wave 23 §7: "the two measurements pull in opposite directions in every arm of this lane" | false at bound eight, true from bound nine up | **the pull is a property of the cap from bound nine, not of the two mechanisms in every arm** | `wave24/armone §7`; `tables/t01_grid.csv` |

Nothing in waves 4 to 16 is withdrawn. Eight of the fifteen are held in every cell of the surface,
and the three that miss are single-seed misses on one row each, so the line layer, the character
model, the page measure and the discovery curve stand across the whole surface.

---

## 6. Where two waves disagree, which one stands, and why

Thirty disagreements are on the record. Each is also a lesson about method, which is why they are
kept rather than tidied away.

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

Wave 19 finished it. The one part still standing was the 1.06 to 1.20 residual as "the character
model's own over-production", and the same held-out protocol on 28 real corpora gives 1.24 to
3.13 against the manuscript's 1.05 to 1.26: the over-production is a measurement of the text and
the manuscript has the least of it in the set (`wave19/residual §3`, §9). The inventory item is
now closed on both halves, and what replaced it is the novel-form share (§1.14).

**6.14 B's attribution. Wave 15 against wave 16. Wave 16 stands.**
Wave 15 read B's 0.224 types per token against the model's 0.341 as a fact about B's
vocabulary. Those are the pooled model's predictions for B; the model fitted on B gives 0.266 in
sample and 0.321 held out, and the residual is 1.50 rather than 1.52
(`wave16/repetition §6`). Wave 16 stands: the numbers survive, the attribution does not.
**Lesson: fit the instrument where the question is. A model fitted on a five-section corpus and
applied section by section measures the sections' distance from the mixture.**

Wave 19 re-read the pooled number rather than withdrawing it, and it widened the scope of the
character measure. The pooled arm on 25 real corpora gives 1.20 to 3.10, mean 1.94, and five of
the 25 are at or below B's 1.52, so "the model misses B by half" is true and not remarkable: the
model misses every text by more (`wave19/residual §9`).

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

**6.16 The character level. Wave 17 against waves 19 and 20. Waves 19 and 20 stand.**
Wave 17 wrote the character-level disagreement as a fact about section B: B's next-glyph breadth
outside every real corpus, against a word measure on which B is ordinary. Wave 19 measured all
five sections at the same estimator and every one of them is outside every real corpus, with C
the extreme at 1.527 and B third (`wave19/residual §5`). Wave 20 then ran the transcription test
that wave 19 could not: merging the manuscript's own digraphs at EVA's absorbed share raises its
breadth by 0.09 bits, and merging a real corpus's commonest pairs at the same share raises
breadth by 0.041 to 0.121, so the convention moves both sides alike and explains none of the
position (`wave20/transcription §2-§5`). Waves 19 and 20 stand. Every number in wave 17's
sentence survives; its subject was wrong. **Lesson: a scope is a claim, and it needs the same
measurement as the number. A sentence written about one section after measuring one section can
be false about the corpus even when every digit in it is right.**

**6.17 The phrase stock. Wave 13 against wave 19. Wave 19 stands.**
Wave 13 concluded that the stock is information a process must hold, on a count of 240
occurrences against 35.5 expected from the first-order chain, and wave 17 located 82 per cent of
the distributional signal on its 70 words. Wave 19 showed the count ratio is inflated for sparse
stocks, since an i.i.d. text from the same unigram reads 17 to 33 on it; that the stock's words
are 56 of the corpus's top 70, so the two slices differ by 0.002 bits; and that the properly
nulled second-order excess is 0.0045 bits per trigram, the lowest of 26
(`wave19/phrasestock §8-§9`). Wave 19 stands. The stock is the frequency head recombined, and
what is left of the item is its size and its head-boundedness, not its content. **Lesson: a
statistic that a sparse count inflates can look like structure for a whole wave, and the fix is
a null that keeps the conditionals, not a bigger sample.**

**6.18 The length-position ratio. Wave 14 against wave 20. Wave 20 stands.**
Wave 14 reported that every form-table arm drops the length-position ratio from 1.664 to 1.20 and
read the drop as the table's cost. Wave 20 read the arms: the six run 1.202 to 1.251, F2 is
1.2344, and 1.20 is S4's, which is the family's floor quoted as if it were the family; and the
drop is the prefix's, since the same table imposed by substitution at the same in-line MI costs
0.05 where the prefix costs 0.39 (`wave20/wordlength §6-§7`). Wave 20 stands. The corpus's own
ratio is also 1.664 on ZL3b and 1.524 on IT2a, which is a third of the gap and which neither lane
had quoted. **Lesson: when a family of arms has a range, quoting its floor as the family
understates the headline arm, and a cost that survives as a number can still be wrong as an
attribution.**

**6.19 The quire null. Wave 16 against wave 20. Wave 20 stands, and it cuts both ways.**
Wave 16 read the death of the page-scale word-length signal under a nine-quire null as evidence
that the signal was quires differing in register rather than a page-scale process. Wave 20 shows
that the quire null was buying a real level fact, 0.397 of the page variance between quires
against 0.099 expected at F 6.01, and that the nine-quire design detects a within-quire
correlation of 0.20 four times in ten (`wave20/wordlength §2-§5`). Wave 20 stands. Wave 16's
first clause stands with a number, its "rather than a page-scale process" is withdrawn, and the
item closes as a bound of 0.16. **Lesson: a null that fails to reject is not evidence for the
alternative, and power belongs beside the null. Two designs that cannot see a 0.2 process cannot
say a process is absent.**

**6.20 The two facts. Wave 19 against wave 21. Wave 21 stands, and wave 19's numbers stand with
it.**
Wave 19 concluded that the residual and the breadth are "two facts about one writing system rather
than one fact seen twice", on a relation between the novel share and breadth alone at R² 0.645.
Wave 21 put the inventory into that relation: breadth times mean length minus log2 of the
inventory predicts the novel share at **R² 0.876** across 33 objects, against 0.665 for breadth
alone, and the manuscript is at the floor of a real continuum rather than off it
(`wave21/saturation §3`, §9). Wave 21 stands on the interpretation and every number in wave 19's
sentence stands: what wave 19 measured is a relation confounded by inventory size, since a
broader grammar also has a larger inventory. **Lesson: a two-variable relation can order its
objects correctly and still be the wrong relation, and the test is whether the omitted variable
is a property of the same object.**

**6.21 The order-one breadth. Wave 17 against wave 21. Wave 21 stands.**
Wave 17 published "0.83 at order one" as a conditional entropy, and waves 19 and 20 repeated it.
Wave 21 read the estimator: it mixes 0.2 of the probability mass at order one, and the entropy of
a fifth of a distribution is not that distribution's entropy, so the value is about 2.3 bits low.
Normalised, the manuscript's sections read **1.78 to 2.10** against **3.09 to 3.61** in the real
corpora (`wave21/saturation §9`). Wave 21 stands on the label and not on the comparison: both
sides use the same estimator, so every comparison wave 17 and wave 19 drew at order one stands.
**Lesson: a number can be right for every comparison it was used in and still be the wrong name
for what it measures.**

**6.22 "Outside every real corpus". Wave 17 against wave 21. Wave 21 stands, and the scope
narrows.**
Wave 17 wrote the character-level disagreement as one fact, on breadth. Wave 21 measured a second
number at the same model, held-out cross-entropy: the manuscript's sections read **1.67 to 2.04**
against a real **1.895 to 3.376**, with B at 1.687 and S at 1.843 below the real minimum and H and
T at 2.037 and 2.038 inside the range, above `german_recipes` at 1.895 and `english_recipes` at
1.971 (`wave21/saturation §9`). The two measures correlate at 0.80. Wave 21 stands: the manuscript
is outside every real corpus on the fitted model's **uncertainty**, and outside on its
**predictability** for two of its four sections and not all four. **Lesson: a narrow grammar is a
claim about the model's distribution, and how well a text can be predicted is a different
measurement.**

**6.23 The length control. Wave 15 against wave 21. Wave 21 stands.**
Wave 15's `gen_len_controlled` and wave 19's `own_held_len` arm were carried as S2 with the length
distribution imposed. Wave 21 read the code: the arm draws each word from a single vocabulary with
the length imposed by rejection and never passes the sandhi table, so it is S2 with its boundary
term removed as well as its length tail imposed, and it reads an in-line boundary MI of **0.023**
against S2's 0.238 and the corpus's 0.316 (`wave21/saturation §7`, §9). Wave 21 stands. Wave 19's
type-ratio numbers from that arm are unaffected, because the arm was used for the type ratio and
not for the boundary. **Lesson: an arm is named for what its author changed, and the name is a
hypothesis about what the code does.**

**6.24 The nine-glyph cap. Wave 21 against wave 22. Wave 22 stands.**
Wave 21 closed its largest open item with one parameter: bounding S2 at nine glyphs, B's own 99.5th
percentile, which moves its types from 1,600 to 1,443 and its novel share from 0.187 to 0.157, at a
cost in breadth and the doubleton share. It scored that arm at 11 of 15 and read the other thirteen
off arms the parameter was not fitted to. Wave 22 built the cap in both implementations, ran it at
every bound from seven to sixteen at three replications on all fifteen, and finds the ceiling is
thirteen, that nine holds twelve in the deletion and eleven in the redraw, and that the frontier is
eleven (`wave22/combination §3-§5`). Two measurements are outside at every bound: the top-ten mass,
which the cap makes worse as it tightens and which wave 15's length control passes at 0.230, and
the in-line boundary MI, which no length term moves. Wave 22 also finds that wave 21's own
description of the cap is not what its code does. Wave 22 stands. Wave 23 then raised the ceiling
to fourteen with a boundary term beside the cap and left the cap's own count where wave 22 put it,
so the two numbers are not in conflict and both are current (§1.21, §5.6). **Lesson: a parameter
scored on the two facts it was chosen for has not been tested against the battery, and a pass count
is a summary of margins that differ by an order of magnitude.**

**6.25 The headroom residual. Wave 21 against wave 22. Wave 22 stands, and wave 21's R² stands
with it.**
Wave 21 fitted the novel share on the headroom at R² 0.876 across 33 objects and read the
manuscript's 0.07 to 0.10 shortfall as the limit a form-space mechanism would have to supply. Wave
22 finds the line is mis-specified: inside the 28 real corpora its residual is a function of its own
predictor at Spearman −0.798, a quadratic takes the leave-one-out error from 0.0613 to 0.0384 and
halves the manuscript's residual to −0.031, adding the long-word share does the same, and the
headroom's equal and opposite weights are not rejected (`wave22/headroom §2`). The R² 0.876 stands
as measured. What survives every form is a level shift of 0.12 to 0.15 fitted on the real corpora
alone or 0.09 across all 33, shared by five objects whose form spaces differ by a factor of 2.3 in
inventory and 0.27 bits in breadth (`wave22/headroom §3`). Wave 22 stands, and the same regression's
real residuals run to −0.106, so the shift is a position and not a separation. **Lesson: a residual
that is a function of its own predictor belongs to the form rather than to the text, and the way to
tell is to fit the form without the objects whose position is in question.**

**6.26 The weight that closes the in-line MI. The branch's fitting criterion against wave 23. Both
numbers stand, and the measurement is recorded as unidentified.**
Wave 14 chose its table's smoothing weight by five-fold held-out cross-entropy, and wave 23 keeps
that criterion: it peaks at a Jelinek-Mercer weight of **0.90**, where the held-out information is
0.2341 and the held-out cross-entropy 2.8312 (`tables/t02_smoothing_B.csv`). At that weight the
arm reads 0.2334, 0.2626 and 0.2612, a mean of **0.2524**, and the in-line floor of 0.2716 is not
reached. At 0.95 the same table reads 0.2748, 0.2873 and 0.2737 and crosses the floor, at a cost of
0.0053 bits per pair of cross-entropy. The two estimators differ by 0.027 on the same data, larger
than the 0.02 gap the measurement is asked to close (`wave23/boundaryfit §4`). Both numbers stand
and neither is withdrawn: the lane reports them side by side, calls the choice its central
judgement, and says a later wave should overrule it if it can. A third arm settles that it is not
one family's quirk: a Dirichlet prior toward the marginal, at its own optimum of `a = 35`, lands on
the floor rather than below it, one seed of three over at 0.2719 and a mean of 0.2625, with a
held-out cross-entropy **better** than the best weight of wave 14's family, 2.8176 against 2.8312
(`data/e06_size.json`). **Lesson: a closure the fit does
not choose is a statement about the estimator until a second family reaches the same place at a
better likelihood, and the test is to run the criterion on a family the branch did not choose.**

**6.27 Context width at corpus size and at B's size. Wave 14 against wave 23. Each stands in its
own size.**
Wave 14 found that widening the context from one glyph to two and three added cross-validated
information, 0.228 to 0.240 and 0.244, but generated **less** MI, 0.208 asserted at one glyph
against 0.199 at two, so at 23,143 tokens the narrower table was the better arm. Wave 22 imported
the one-glyph table to B's protocol, read 0.196 to 0.198, and named the size as the reason. Wave 23
fitted both widths at B's own size and reads the opposite: two glyphs give a held-out information
of **0.2470** against 0.2310 and a generated MI of **0.2385** against 0.1963, above the sandhi's
0.2316 (`tables/t02b_width_B.csv`, `data/e04_arms.json`). Wave 23 also removes the size as the
explanation, since a table fitted on the whole stream and generated at B's size reads 0.1956 to
0.2108, worse than the table fitted on B (`data/e06_size.json`). Wave 14 stands at corpus size and
wave 23 stands at B's size; what is withdrawn is wave 22's inference that the smaller sample is
what costs the information. **Lesson: an import carries the fitted table and not the fit's context
distribution, so a table fitted on a larger stream is a different model of the smaller object and
not a better-estimated one.**

**6.28 The pass count. Wave 23 against wave 24. Both numbers stand, and wave 24's rule decides
which is the ceiling.**
Wave 23 read fourteen of fifteen at a boundary weight of 0.95, taking a measurement as held when it
passed on a seed: its three replications read 14, 14 and 13. Wave 24 ran the same arms inside a
surface of the table's weight against the cap's bound and adopted the rule that a measurement is
held when all three replications are inside its band, which gives thirteen, and found no cell at
fourteen (`wave24/armone §2, §5`). Neither count is withdrawn: the per-seed reading is recoverable
from the grid, and fifteen is reached on a single seed in three different cells and never twice in
one. What decides the document's number is the branch's own method rule, stated in wave 22 §9 and
wave 23 §9, that a pass within one seed range of an edge is called out rather than counted, applied
literally. **Lesson: a pass count is a count under a rule, so the rule travels with the number, and
a count that lets a measurement pass on one seed of three measures the seed.**

**6.29 The doubleton. Wave 22 and wave 23 against wave 24. Wave 24 stands, and the claim narrows
rather than falls.**
Wave 22 wrote the doubleton as "nobody's", and wave 23 carried it as the measurement no arm holds.
Wave 24's surface holds it in one cell of thirty-three, `jm090_b12`, at 0.1087 / 0.1090 / 0.1151 on
three seeds (`wave24/armone §7`). The claim that it is nobody's is therefore false as stated and
true as narrowed: no arm holds it together with the type count, which misses by 0.26 of a band
width in the same cell, and its worst margin over the surface is 1.47 band widths. Wave 24 stands.
**Lesson: "no arm holds it" is a claim about a surface, and it needs the surface's cells rather than
one lane's arms to support it.**

**6.30 The opposition of the two mechanisms. Wave 23 against wave 24. Wave 24 stands on the means
and keeps wave 23's finding as a bound.**
Wave 23 wrote that the boundary table and the cap want opposite things and that each fixes what the
other breaks, from arms measured apart: the table's 1,633 types against a ceiling of 1,571 and the
cap's doubleton at 0.121 against a ceiling of 0.116. Wave 24 ran them together and finds the
opposition real in the means, where the cap moves the doubleton's mean by half a band width and the
type count by 0.4 of one in the other direction, and smaller than the arm's own replication error:
at bound eight with weight 0.95 or 1.00 both means are inside their bands, and the doubleton's seed
range inside one cell is 0.44 to 1.82 band widths (`wave24/armone §4`). Wave 24 stands, and wave
23's sentence survives as a statement about the means. **Lesson: two mechanisms measured apart
cannot be said to conflict until they are run in the same cell, and a conflict smaller than the
replication error is a conflict the instrument cannot see.**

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
13. **Quote the form and the setting with the number.** The manuscript's residual is 0.031 under
    the quadratic, 0.037 with the length tail in, 0.090 under the line and 0.12 to 0.20 under a
    form fitted on the real corpora alone (§6.25); the in-line closure is 0.279 at a smoothing
    weight of 0.95 and 0.2524 at the weight the branch's own criterion picks (§6.26). A number
    that moves with the fit's form or with an estimator's setting is not a measurement until
    both are named beside it.
14. **Name the rule a pass count is counted under, and hold a band against the instrument's own
    replication error before calling a miss a finding.** The same arms read fourteen of fifteen on
    a per-seed count and thirteen when a measurement must hold on all three (§6.28). The
    doubleton's band is 0.0143 wide where its own seed range inside one cell is 0.44 to 1.82 band
    widths and the two transcriptions of the same pages differ by 0.66 of it, so a miss there is
    the instrument speaking (§6.29).

---

## 8. What a new researcher should do next, in order

Each item is bounded and has a number attached. Nothing here requires a decipherment.

1. **Re-derive the doubleton's band, and decide whether the record keeps scoring it** (§4.3).
   Wave 24 ran the boundary table and the cap together over thirty-three cells and ninety-nine
   arm-seeds: no cell holds fourteen, the ceiling is thirteen on the rule that a measurement must
   hold on all three seeds, and the doubleton share is the measurement that stops it, held in one
   cell against four for the type count, sixteen for the in-line MI and twenty-seven for the
   top-ten mass. Its band is 0.0143 wide, against a 0.0095 difference between the two
   transcriptions of the same pages and a seed range of 0.44 to 1.82 band widths inside a cell, so
   the band is finer than both the transcriber and the instrument. Re-deriving it from the branch's
   own objects is a bounded piece of work with no generation in it, and dropping it from the scored
   profile is a decision about the record that the lane recommends and does not take.
2. **Overrule the weight the in-line closure sits at** (§6.26, §3.3). The closure is at a
   Jelinek-Mercer weight of 0.95 and the branch's own criterion picks 0.90, where the same table
   reads 0.2524 and the measurement fails. Two defensible estimators differ by 0.027 against a 0.02
   gap. The Dirichlet arm crosses the floor at a better held-out likelihood, so the family is not
   the limit; an estimator whose criterion and whose assertion agree at B's size is what would
   settle it, and until one exists the closure is quoted with its weight. Wave 24 adds the size of
   what is at stake: the maximum-likelihood table, weight 1.00 with a held-out information of
   −0.0309, holds thirteen at every bound from eight to fourteen, so the fifteen are within two of
   being held by the estimator the criterion rejects.
3. **Say what the level shift is** (§4.2). The relation's own form accounts for most of the
   manuscript's shortfall, and what survives is 0.12 to 0.15 of token share fitted on the real
   corpora alone or 0.09 across all 33, shared by every manuscript object to within 0.013 with no
   covariate. One number for one text is the smallest open item the branch has and the one it has
   no instrument for.
4. **Build one generator that holds both the length-position ratio and the onset condition, and
   draw the length and the prefix jointly** (§4.1). 1.664 in the corpus, 1.213 with the prefix,
   1.553 with substitution at the same MI, and the oracle collapses to 1.056. Wave 22 showed the
   cheap repair fails: restoring the boundary term to the length control collapses the ratio to
   0.969, because an exact length target and a prefix cannot both be imposed by rejection. Wave
   23's table arms pay it too, at 1.533 and 1.651 against B's 2.140. Wave 13's word-table machine is
   where to try.
5. **Attack the stock's size and head-boundedness** (§4.4). 110 types from 70 words against 107
   to 1,790 from 182 to 1,010, and third-word fixity 0.382 against 0.484 to 0.746. The content
   question is answered; the size question is not.
6. **Run the breadth estimator's sample-size sweep** (§4.5). Real corpora climb 0.146 to 0.331
   bits per decade and section B is flat at 0.015 over four cut points. Wave 21 adds a second
   instrument that reads the same way: type discovery at 0.673, inside the real 0.489 to 0.953, so
   B is ordinary by one measure of an open form space and flat by another. Wave 23 answers it for
   the boundary table and not for the breadth estimator: there, four times the data is worse, so
   the constraint is the context distribution and not the sample.
7. **Measure Currier A properly** (§4.11). Every generator here is a B generator, and A's `-m`
   law is half strength (0.517) with a sandhi strength of 49.7 against 78.1. A is the cheapest
   untested half of the manuscript.
8. **Settle the EVA question with a non-EVA witness** (§4.7). The line-scoping of the sandhi and
   the line-final class both rest on two EVA transcriptions. CD2a, FG2a and GC2a need an
   alphabet mapping, and that mapping is a bounded piece of work. This is now a narrower question
   than it was: the character level has been tested against the merge and does not depend on it
   (§1.15).
9. **Do not rerun the corpus-level language test to identify a language.** It cannot: every real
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
| the rule generator re-measured with the exact expectation; the wave's other lane was the front-document rewrite and has no folder | `wave18/rulegen/` | `data/e01_reproduce.json` to `data/e06_withdraw.json`, `tables/t01_reproduce.csv` to `tables/t05_controls.csv` |
| the residual, the novel-form share, the breadth, the phrase stock | `wave19/` | `residual/data/e0*.json`, `residual/tables/t04_matched.csv`, `phrasestock/data/e0*.json`, `phrasestock/data/e08_withdraw.json` |
| the transcription merge, the quire word-length item, the length-position ratio | `wave20/` | `transcription/data/e0*.json`, `transcription/tables/e0*.csv`, `wordlength/data/e0*.json` |
| the headroom, type discovery, the eight candidates | `wave21/` | `saturation/data/e0*.json`, `saturation/tables/t0*.csv` |
| the cap on the fifteen, the headroom residual, the tilt | `wave22/` | `combination/data/e0*.json`, `combination/tables/t0*.csv`, `headroom/data/e0*.json`, `headroom/tables/t0*.csv` |
| the boundary term at B's own size, the smoothing family, the cap with the table | `wave23/` | `boundaryfit/data/e0*.json`, `boundaryfit/tables/t0*.csv` |
| the weight against the bound on one surface, the doubleton's band, the pass-count rule | `wave24/` | `armone/data/e0*.json`, `armone/tables/t0*.csv` |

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
beyond rank 400 (tail), divided by the same share for the corpus. The ratio's expectation is not
1.00 at a finite n: resampling the reference unigram at B's 6,259 tokens gives 1.003 ± 0.033 on
the head and 0.999 ± 0.019 on the tail, and that is the null a tilt is read against (§1.20).

**Lift**: the observed count of an attested pair divided by its expectation; the profile of a
corpus is its median, ninetieth percentile and maximum lift, and the share of the total carried
by pairs above a threshold.

**Novel-form share**: the share of a generated stream's tokens whose form the source text never
uses. On a held-out protocol it is the residual of the section-fitted model read as a property
of the text, and it is the number §1.11's type ratio is made of.

**Next-glyph breadth**: the conditional entropy of the next symbol given the previous k, in
bits, held out. The branch quotes order four and order one; the in-sample value runs 0.001 to
0.144 bits above the held-out one, so a breadth is not quotable without its estimator.

**Absorbed share**: the share of symbol positions a digraph merge removes. It is the calibration
variable that makes a transcription convention comparable across texts, because the effect of a
merge is a function of how much text it absorbs rather than of which pairs it chooses.

**Headroom**: breadth at order four times mean word length minus log2 of the type count, in bits.
It is a regression variable and not a mechanism: it measures the distance between how far a fitted
character grammar reaches and how much of that reach the text used, and it predicts the
novel-form share at R² 0.876 across 33 objects (§1.18).

**Type-discovery slope**: the exponent of a Heaps-law fit of distinct types against tokens between
1,000 and 6,259 tokens. An open form space keeps finding new forms, at 0.489 to 0.953 in the 28
real corpora, and a bounded one stops (§1.18).
