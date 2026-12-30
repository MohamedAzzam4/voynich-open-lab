# State of knowledge: Beinecke MS 408, branch `Instinct`, after wave 13

Compiled 30 December 2026. This is the document to read before touching anything in
`labs/instinct/`. It says what the branch has established, what it has falsified, which
results come with a mechanism and which are only descriptions, what is still open with the
number that shows it is open, and every claim the branch had to withdraw.

**This is not a decipherment.** Beinecke MS 408 is officially undeciphered. Nothing here
reads, decodes or translates the text. Where a number measures how separable a synthetic
corpus is from the real one, it is a classifier result and not progress toward meaning.

**How to check anything in it.** A citation of the form `wave9/doubleton §5` means section 5
of `labs/instinct/wave9/doubleton/README.md`. A citation of the form `wave9/doubleton
data/e04_clustering.json` means that file inside the lane's folder. Wave-level summaries are
`labs/instinct/waveN/README.md`. Where a number is quoted in both a wave summary and a lane
report, the lane report is the source and the wave summary is the digest.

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
prose, the workhorse of waves 4 to 13 (82 pages, 2,467 lines, **23,143 tokens, 4,823 types,
`daiin` 305**, line-final baseline 0.1066). A+B prose (34,963 / 7,070, TTR 0.2022, H2 2.0694),
which is the correct baseline for any mixed-register corpus and is not `REAL_PINNED.json`.
Mixing the B-prose baseline with an A+B corpus produced one of the retractions in §5.

**0.3 `H1` and `H2` are not used consistently.** In `reports/01-text-statistics.md`, H0/H1/H2
are the information-theory ladder: unigram 3.869, given the previous character 2.363, given
the previous two 2.119 (all loci). In waves 4 to 13, `H1` is the unigram character entropy
(3.860 for Currier B prose) and `H2` the word-internal conditional entropy (1.931 on
that convention, 2.001 boundary-inclusive). The corpus-wide figures quoted as "H1 3.880, H2 2.277" in
`labs/instinct/README.md` are the verifier's, on the all-loci corpus. The substantive claim is
the same in every convention: **unigram entropy is language-like, second-order entropy is
about one bit below natural language**, and that gap is the branch's central anomaly.

**0.4 A statistic is only as good as its null, and the nulls differ.** The branch uses four:
the within-line shuffle (order destroyed, frequencies and line lengths kept), split halves of
the real corpus, the second transcription IT2a as a real-corpus pair, and 24 size-matched real
corpora in two registers. A tolerance calibrated on one of these is not transferable to
another. The per-page test's floor was wrong for exactly this reason (§5, §6).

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

This is the branch's most consequential result.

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

A rule of a spoken language cannot know where the scribe's line ended, and a comma is a
stronger linguistic break than a line end. That pattern excludes a phonological rule, a clitic
particle and a syntactic class selection. The dependency is a property of how the line was
produced.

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
| the break avoids collocations | break rate 0.124, 0.052, 0.037, 0.015, 0.000 across pair-count bands; gradient holds with both words' frequencies fixed | 2 | `wave10/linebreak §5` |
| the page is a marked unit | 41 of 82 pages end on a short line against 9.1% of mid-page lines (z 12.8); 74 of 82 start with a gallows word against 21.8% (z 15.0) | 2, and Currier A (86/114, 97/114) | `wave10/pageclustering §3` |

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

### 1.8 The one non-form signal that survived a null

Built from the text's own co-occurrence, the manuscript's distributional neighbourhoods are
tighter than a frequency-matched shuffle (0.1416 against 0.1260) and than a form-law generator
(0.1294), by +0.0122 bits, on both transcriptions. Pairs sharing no glyph bigram and no first
or last glyph still collocate at **1.68 bits** against **0.59** for the rule-built generator.
But the manuscript is last of 25 on every distributional measure (0.1416 against 0.1443 to
0.2524), the unrelated collocation is 1.68 against 2.69 to 11.20 in real corpora, the clusters
are glyph shapes rather than meanings, and the fifty most frequent words are the most
context-bound set in the text (swap cost 3.177 against 0.512 for mid-frequency words), which is
the opposite of a function-word signature. Source: `wave12/semantics §2-§6`;
`wave12/README.md`.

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
| Why the sandhi looks line-scoped | the break avoids collocations, and `-y` → `qo-` is the strongest collocation in the text | 1 (pair count) | break rate gradient 0.124 to 0.000; form-only breaks carry 0.246 to 0.286 bits across the break against the corpus's 0.071; adding the pair count gives 0.227 | `wave10/linebreak §5` |
| The rare-word clustering at 2.66 | a self-citation memory at the section scale | 1 rate (0.040), 2 at most when the page rate is also fitted | section 1.44 (1.44), page-within-section 1.80 (1.77), page 2.59 (2.56), distance profile to 1,000 tokens, IT2a 1.45 / 2.06 / 2.98 | `wave13/pageprocess §4` |
| The line-final class | a form rule on the last three glyphs; the class is what the definition produces plus a shape | 0 | frequency-matched expectation 475.8 types against 803 observed; backed-off last-3-glyph model explains 72% of the excess; routing rare types by measured line-final share closes `-am` to 0.885 and the contrast to 34.3 (34.6) | `wave9/sublexicon §2`; `wave8/line-endings §5` |
| The phrase stock's placement | a phrase memory on top of the line machine | 1 | repeated trigrams 46 to 150 (corpus 110) with the line layer, types and doubleton share unmoved | `wave13/wordterm §6` |
| The boundary form term, coarsely | an 8×8 table of P(onset \| previous word's final glyph) | 64 cells | in-line MI 0.011 to 0.182 (70% of 0.261); sandhi gap −0.002 to 0.355 (88% of 0.401); trigrams unmoved at 44 | `wave12/joint §3` |
| The page as a unit of composition | the page is marked at both ends and the break across it is at its shuffle floor | 0 | 41/82 short last lines, 74/82 gallows first words, both replicated on IT2a and Currier A | `wave10/pageclustering §3-§4` |
| The registers as one system with a tilt | section and hand per-unit lexicon plus a continuous register parameter | several | occupancy 53/9/38 (51/8/41), section rho 0.815 (0.881), types 6,449 (7,070) | `DESCRIPTIVE_REFERENCE.md` §6.3 |

Two of these deserve a warning, because the branch spent waves on them before getting them
right. The line layer was reproduced only once the generator produced **words and breaks in the
same step**; every break-only generator in waves 10 and 11 was structurally unable to, and
their apparent tension between the `-m` law and the width distribution was an artefact of that
(`wave12/joint §1`). And the clustering was reproduced only once the mechanism was placed at the
**section** scale; every page-scale process failed the section statistic while overshooting the
page one (`wave13/pageprocess §3`).

### 3.2 Described but not explained

| result | the description | what is missing | source |
|---|---|---|---|
| The `-m` word's identity | any `-m` word can end any line: swapping two of the 446 line-final `-m` tokens between their lines changes the line's association with its neighbours by 0.004 bits (z 0.54), against 0.42 bits for interior words | what selects a particular one. Not its context, not its line, not its frequency | `wave11/mword §4`; `wave12/semantics §5` |
| Which words are frequent | the top 50 words are the most rigidly placed in the text (swap cost 3.177 against 0.512 for mid-frequency words) | a frequency-generating process. The inventory is a parameter in every model here, not an output | `wave12/semantics §5` |
| The 65/35 section-to-page split | 0.158 of 0.242 bits is section, 0.085 page-within-section | what makes a section a section, beyond its label and its sizes | `wave10/pageclustering §2`; `wave13/pageprocess §6` |
| The doubleton deficit | one bin, 57 types, r21 0.160 against a real minimum of 0.163, kink −0.550 (rank 1 of 25), 17 within-page repeats against a real median of 72 | a process that thins the rare end without destroying the clustering | `wave9/doubleton §1-§5` |
| The phrase stock's content | 110 types from 70 words, median component rank 9, third word the modal continuation in 90 of 110, median gap 2,679 tokens, 3 of 110 in both halves | any process starting from frequencies. The stock is second-order information and must be carried | `wave13/wordterm §3-§5` |
| The distributional residue | 1.68 bits of form-independent collocation, last of 25 | whether it is meaning, formulaic repetition, or a weak lexical habit. The branch cannot separate these | `wave12/semantics §8` |
| The serial dependence of line lengths | within a page, corr(length[i], length[i+1]) = 0.344 against a within-page shuffle null of 0.221 (z 7.8) | any model. No generator here produces it | `wave11/lookahead §6` |
| The section structure's origin | five sections, 65% of page association | curatorial, codicological, or compositional. Nothing measured | `wave10/pageclustering §8` |

### 3.3 Mechanisms that are not unique

Three places where the data cannot choose, and the branch says so rather than picking:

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

---

## 4. What remains open, each with the number that shows it is open

Ordered by how close they are to closing. The number after each is the gap, not the value.

**4.1 The finer boundary form table. The nearest thing to closed.**
The 8×8 onset table reaches in-line MI 0.182 against 0.261 and the sandhi gap 0.355 against
0.401. The remaining **0.079 bits of MI** is a finer form term, not a missing word identity:
the same MI computed on two-glyph contexts is **0.546** and on three-glyph contexts **1.49**,
so a coarse table is leaving form information on the table. Wave 14 lane A is building that
table. The ceiling exists: a finite table cannot exceed the corpus's own conditional
entropy. Source: `wave13/wordterm §6`; `wave12/joint §3`.

**4.2 The inventory. The largest residual, and it is not a page effect.**
At the fitted section rate the generator gives **5,612 types against 4,823 (+16%)** and hapax
**0.707 against 0.682**; the doubleton share overshoots on ZL3b (**0.120 against 0.109**) and
lands on IT2a (**0.1163 against 0.1168**). Reaching 4,683 types needs a section rate of 0.25,
at which hapax is 0.591 and the doubleton 0.164. The cross-transcription gap in the doubleton
share is 0.0077, about two thirds of the ZL3b residual, so part of the gap is the reading, not
the mechanism. Source: `wave13/pageprocess §5`, §7.

**4.3 The doubleton deficit itself.** 526 doubletons where 583 would put the share at the real
minimum, a deficit of **57 types**; r21 **0.160** against a real minimum of 0.163; kink
**−0.550** (rank 1 of 25); 442 real windows of the same size put it 0.75 of a within-corpus
standard deviation below all of them; the decisive split is **17 within-page repeats against a
real median of 72**, and conditional on cross-page recurrence the share is 0.1055 against a
real minimum of 0.1045. A page-local process cannot supply those repeats without taking the
clustering to 10.3; a section-local one can, and on ZL3b it overshoots by 0.011. Source:
`wave9/doubleton §1-§5`; `wave13/pageprocess §5`.

**4.4 The phrase stock's content.** 240 occurrences against **35.5** expected from the
corpus's own first-order chain; three frequency-based mechanisms fitted to the count reproduce
**0 or 1 of the 110** types at 0.04 occurrences each; the growth curve is the null at every
fifth (z +0.65, −0.38, +1.06, +0.19, −1.37); only **3 of 110** types recur in both halves of
the text. Carrying the stock reproduces 98 of 110 at 2.10 occurrences. So the stock is
information a process must hold, not something a process can derive. Source:
`wave13/wordterm §3-§5`; `wave5/reuse §4`.

**4.5 Meaning.** Distributional neighbourhood concentration **0.1416**, last of 25 (real range
0.1443 to 0.2524, z −1.6 after inventory size is partialled out); form-independent collocation
**1.68 bits** against 2.69 to 11.20 in real corpora; the clusters are glyph shapes; there is no
second interchangeable class (`-m` swap cost 0.714, the lowest in the corpus, against 1.09 to
2.35 for the other twelve classes). The residue is real against its null and the weakest of 25.
Source: `wave12/semantics §2-§6`.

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
13 is a Currier B generator. Source: `wave11/mword §7`; `wave4/generator §9`.

**4.12 The serial dependence of line lengths.** corr(length[i], length[i+1]) **0.344** against a
within-page shuffle null of 0.221, z 7.8. No model in the branch produces it, and it is the only
planning signature that survived the look-ahead tests. Source: `wave11/lookahead §6`.

**4.13 Two physical questions.** The four non-EVA glyphs on f57v are unresolved because f57v is
not in the 2014 multispectral set; and the retracing question needs the raw single bands for
070v1 and 071r, which the composites cannot replace. Source: `DESCRIPTIVE_REFERENCE.md` §8,
§10.

**4.14 What the sections are.** The section statistic is the one that carries label-specific
information (1.44 against 1.10 permuted), and nothing in the branch says what a section is
beyond its label and its size. Source: `wave13/pageprocess §6`.

---

## 5. Claims this branch withdrew, with what replaced them

Kept in the open, in the branch's own style. The replacement is the number or statement to use
instead.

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

---

## 6. Where two waves disagree, which one stands, and why

Ten disagreements are on the record. Each is also a lesson about method, which is why they are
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
the scale that carries the statistic. A composite ratio can hide the scale that holds the
information, and the wrong scale makes the target look unreachable (the "missing middle"
between 1.26 and 15.2 was the gap between the wrong scale and the strongest version of the
right one).**

**6.5 The look-ahead. Wave 11 against wave 12. Wave 12 stands.**
Wave 11 concluded that no memoryless procedure works and that the `-m` law and the width
distribution pull against each other, because every procedure that stops at `-m` words gets the
law and loses the width (`wave11/lookahead §4`). Wave 12 showed that both conclusions came from
generators that kept the real token stream and generated only the breaks. In a joint model the
law and the width decouple: S2 gets both, and with every line forced to nine words the width
collapses while the law is unchanged at 0.801 (`wave12/joint §1`, §3). **Lesson: a model class
can make a real property look impossible. Before reporting a tension between two measurements,
check that the model is allowed to produce both.**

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
one scale and destructive at another. The paradox was about the page-local version of the
mechanism, not about mechanism as such.**

**6.8 One failure with three faces. Wave 12 against wave 13. Wave 13 stands.**
Wave 12 called in-line MI, the sandhi gap and repeated trigrams "one failure with three faces",
on the evidence that an 8×8 onset table closed 70% of the MI and 88% of the sandhi and left the
trigrams at 44 (`wave12/joint §3`). Wave 13 injected all 240 phrase occurrences and left MI at
0.011 and the sandhi at 0.017, so the stock does not carry the boundary term either: they are
**two independent terms** (`wave13/wordterm §1`, §6). **Lesson: closing one statistic with one
mechanism does not show that the others share its cause. Test the mechanism against each
statistic separately.**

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

---

## 7. Method rules this branch earned the hard way

1. **Every claim gets a null built from the same corpus and the same construction.** The four
   nulls in §0.4 are not interchangeable, and a tolerance calibrated on one is not transferable.
2. **Match the scale of the mechanism to the scale that carries the statistic.** Page processes
   cannot produce section structure; a page-shaped window hides it (§6.4).
3. **A count is not the phenomenon.** 110 repeated trigrams is matched by a first-order chain
   that reproduces 5 of the 110 types and gives them 0.30 occurrences each against the real 2.18
   (`wave5/reuse §4`). Score the material, not the count.
4. **A model class can make a real property look impossible.** Break-only generators produced a
   tension that a joint model dissolved (§6.5).
5. **A generator that reproduces a metric set is one member of the set of processes that do.**
   Wave 12's S2 reproduces eleven line measurements from four structural choices and two
   numbers, and nothing in it says what a word means (`wave12/joint §3`).
6. **Check the comparison set before calling something an anomaly.** Narrative prose was the
   wrong control for phrase repetition (§6.1).
7. **Quote the parse, the scope and the denominator with every number.** Three corpus baselines,
   two `H1`/`H2` conventions, two line-final rate sets, and one 823 that was a band median
   (§0, §5).
8. **Withdraw in the open, and keep the withdrawal in the text.** Every correction in §5 is
   still visible where it happened, because the correction trail is part of the result.
9. **A statistic that rises with the number of types in the set needs its types matched.**
   Minimal-pair density goes from 0.522 at 1,000 types to 0.820 at 4,823 (`wave4/generator §6`);
   the near-neighbour density behaves the same way (`reports/24-verifier-metric-note.md`).

---

## 8. What a new researcher should do next, in order

Each item is bounded and has a number attached. Nothing here requires a decipherment.

1. **Finish the boundary form table** (wave 14 lane A). Condition on two and three glyphs of the
   previous word's end, with smoothing and a held-out check, and report how much of the 0.079
   remaining bits and the 0.046 remaining sandhi gap it closes. The ceiling is the corpus's own
   conditional entropy, and the two- and three-glyph MI (0.546, 1.49) says where to look.
2. **Attack the inventory at the source, not at the page.** The residual is types +16% and hapax
   +0.025 at the fitted section rate (`wave13/pageprocess §7`). Any mechanism that supplies
   types must do it without moving the doubleton share off 0.109 or the clustering off 2.56.
3. **Measure Currier A properly.** Every generator here is a B generator, and A's `-m` law is
   half strength (0.517) with a sandhi strength of 49.7 against 78.1. A is the cheapest untested
   half of the manuscript.
4. **Settle the EVA question with a non-EVA witness.** The line-scoping of the sandhi and the
   line-final class both rest on two EVA transcriptions. CD2a, FG2a and GC2a need an alphabet
   mapping, and that mapping is a bounded piece of work.
5. **Do not rerun the corpus-level language test to identify a language.** It cannot: every real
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
