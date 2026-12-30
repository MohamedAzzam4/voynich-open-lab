# Voynich MS 408: consolidated descriptive reference

**Instinct lab, branch `Instinct-3`. Compiled 30 December 2026.**

This document consolidates the verified results of one lab's work on Beinecke MS 408 into a single descriptive reference. It is a catalogue of measurements and falsifications. **It is not a decipherment, and nothing in it reads, decodes or translates the text.** Where a number measures how separable a synthetic corpus is from the real one, that is stated as a classifier result, not as progress toward meaning.

Every figure below is copied from a source file or lane record in this repository; the source is named at the end of each section. Where an earlier claim was withdrawn or corrected, the withdrawal is kept in the text and collected again in §12, because the correction trail is part of what the lab produced.

Evidence grades used throughout:

- **Verified (3 witnesses)** — reproduced independently on ZL3b, RF1b-e and the IT2a/VT0e witness, by a verifier working from the primary transcription with its own code.
- **Verified (single witness)** — measured, with nulls, on one transcription or one image set.
- **Reported** — produced by one lane, not independently recomputed.
- **Speculative** — an interpretation the data permits but does not establish.
- **Retracted / withdrawn** — superseded, with the reason stated.

---

## 1. Sources and witnesses

**Transcriptions.** This repository contains the EVA transcriptions `data/ZL3b-n.txt` (Zandbergen–Landini, IVTFF 2.0) and `data/IT2a-n.txt` (Takahashi). RF1b-e and VT0e are cited in prior robustness results but are **not committed in this repository**; claims based on those files cannot be independently reproduced from this checkout alone. The reported parsed token counts are 36,950 (ZL3b), 35,919 (IT2a), 36,451 (RF1b-e) and 36,779 (VT0e).

An earlier robustness analysis reports that the cleaned word lists of IT2a and VT0e are **identical at all 5,196 shared loci**, treating them as two IVTFF encodings of one underlying transcription. Because VT0e is not committed here, that comparison cannot be re-derived from this checkout alone. CD2a, FG2a and GC2a use non-EVA alphabets and are not compared without a mapping.

**The parse.** In IVTFF 2.0, `<->` marks a drawing intrusion and implies a word space, and the specification lists comma, period, `<->` and `<~>` as separators. ZL3b holds 758 `<->` and 6 `<~>`. On the corrected parse the canonical corpus is **38,982 tokens, 8,163 types**, `daiin` **849** (848 if apostrophes are treated as breaks). Every wave from 4 onward uses a parser that reproduces these three numbers exactly.

**Images.** Page images come from the Beinecke's own IIIF service for MS 408 (manifest `https://collections.library.yale.edu/manifests/2002046`), and, for the ink work, the 2014 Lazarus multispectral set (ten folios; §10). Page images are not redistributed in this repository.

*Sources: `labs/instinct/README.md`, `PROVENANCE.md`, `wave3/reports/02-key-tests-and-transcription-robustness.md`, `wave4/mechanism/README.md`.*

---

## 2. Corpus scale and baseline statistics

| quantity | value | scope / note |
|---|---|---|
| word tokens | 38,982 | canonical parse, ZL3b |
| types | 8,163 | same |
| `daiin` | 849 (848) | apostrophe handling changes it by one |
| H1 | 3.880 bits | corpus-wide |
| H2 | 2.277 bits | corpus-wide; Latin at matched size 3.305, Italian 3.126 |
| index of coincidence | 0.0813 digraph-merged / 0.0766 raw EVA | corpus-wide |
| Zipf slope | −1.02 | ranks 1–1,000 |
| lag-1 self-repeat | 0.88–0.95% | four files, §3 |
| `q-` share | 14.8% prose, 0.8% labels | prose vs label loci |
| `o-` share | 20.6% to 53.9% | by section; 67.7% in the zodiac |

The second-order entropy sits roughly one bit below natural language at matched size, and a simulated-annealing substitution solver recovers a known Latin plaintext completely while stalling on the Voynich text at **3.943 bits per symbol against 2.777** for the Latin control — a gap of 1.17 bits. A monoalphabetic or near-monoalphabetic reading is out. (The gap was 1.05 bits before the parse correction.)

For prose-only A+B comparisons used in the register work (§6) the baseline column is **34,963 tokens, 7,070 types, TTR 0.2022, H2 2.0694, IoC 0.0766, boundary MI 0.1947, hapax share 0.6812**. That column, not `REAL_PINNED.json` (which is Currier B prose only), is the correct baseline for any mixed A+B corpus.

*Sources: `labs/instinct/README.md` ("What holds up"); `wave4/REPORT_REGISTER_FINAL.md`, baseline table and correction note.*

---

## 3. Verified structural laws

These are the measurements that survived independent recomputation across the three witnesses. The verdict recorded in wave 3 is **8 of 8 measured categories robust across three independent witnesses** — not a claim of literal exactness, and not literal zero repetition.

| law | IT2a | ZL3b | RF1b-e | VT0e | reading |
|---|---:|---:|---:|---:|---|
| boundary MI (bits) | 0.192 | 0.211 | 0.180 | 0.188 | stable; within-line shuffled nulls 0.018–0.022 |
| sandhi KL | 0.859 | 0.945 | 0.791 | 0.816 | stable, ~19% spread |
| P(next word starts `qo-` \| previous ends `-y`), within line | 26.3% | 26.0% | 26.3% | 25.7% | stable |
| lag-1 self-repeat | 0.91% | 0.88% | 0.80% | 0.95% | stable |
| repeated 4-gram types, running text | 2 | 1 | 0 | 2 | stable once the f57v band line is excluded |
| P(line-final \| `-am`) | 73% | 72% | 72% | 72% | stable |
| P(line-final \| `-ry`) | 64% | 66% | 66% | 60% | stable |
| P(line-final \| `-om`) | 60% | 59% | 61% | 58% | stable |
| P(line-final \| `-ly`) | 41% | 40% | 41% | 38% | stable |
| P(line-final \| `-an`) | 39% | 38% | 39% | 37% | stable |
| P(line-final \| `-ls`) | 35% | 38% | 32% | 33% | stable |
| stems carrying ≥2 of 9 endings | 23.8% | 24.0% | 23.9% | 26.7% | stable |
| page share of `e` | 0.129 | 0.129 | 0.134 | 0.128 | stable |
| between-page SD of `e` share vs binomial SD | 0.041 vs 0.0096 | 0.042 vs 0.0096 | 0.041 vs 0.0098 | 0.043 vs 0.0098 | stable, ~4.2× binomial |

Two further laws are established with a single witness each and should be quoted with that limit:

- **Boundary MI is real and not a word-table artifact.** In Currier B prose it is **0.2484 bits**, against **0.0096 bits** for independent draws from the same word distribution. An independent word table cannot produce that.
- **The `-ol` to `-edy` shift between Currier A and B is robust** (rank 1 in three of four measurement variants). The `dol`→`dal` mapping reported by the other lab is not reproducible under any variant tried, and neither are the rank-1 self-matches of core words.

**Corrections kept with these laws.** The first robustness summary called the repeated-4-gram result a 7/8 law and compared counts at different scopes; the larger counts came from the f57v single-glyph band being counted as a text line. With that line excluded consistently, running text has **0–2** repeated 4-gram types per file, while full-scope counts are 19, 16, 18 and 16 for ZL3b, IT2a, RF1b-e and VT0e. The corrected verdict is 8/8 categories across three witnesses. The cross-line `-y`→`qo-` figure of 13.1% is valid only under its stated definition (Scope A: P/C/R loci, within folio, denominator = line-to-line transitions whose preceding word ends in `-y`), where it reads 13.04–13.09% across the four files; Scope B, over all loci including folio boundaries, gives 3.88–4.00% of all transitions and 38.79–39.17% conditional on the next word beginning with `qo-`. Both scopes show about a 2× drop at the break, not 2.6×.

*Sources: `wave3/reports/02-key-tests-and-transcription-robustness.md`; `labs/instinct/README.md`; `wave3/README.md` (corrections).*

---

## 4. The sandhi: a line-scoped property, not a language law

The single most consequential result of the whole campaign is that the word-boundary dependency is **scoped to the physical line**.

**Within a line** the previous word's final glyph conditions the next word's onset: `-y` lifts the next word's `qo-` rate **1.66×**, `-n/-r/-l` suppress it to **0.36 / 0.29 / 0.52** of base. **Across a line break** the same associations fall to **1.09** and **0.81 / 1.08 / 1.32**. Boundary MI drops from **0.246 to 0.074 bits** across the break. Across an ordinary comma the effect is stronger than within a line (**3.60**); across a `<->` drawing gap it is mostly absent (**1.17**). Only about **13%** of the boundary state survives a line break.

A rule of a spoken language cannot know where the scribe's line ended, and a comma is a stronger linguistic break than a line end. That pattern rules out, as explanations, a phonological rule, a clitic particle and a syntactic class selection, and leaves a property of how the line was produced.

Supporting measurements from the same lane:

- **The conditioning class is the two descenders.** `-y` lifts 1.73×, `-d` 1.34×, every other final glyph sits below 0.5×.
- **It is an onset effect.** Beyond the first glyph, the previous word's final glyph carries *less* information about the next word (0.58 bits) than a random interior glyph of the same word does (1.01).
- **Boundary MI is mostly not the sandhi.** Delete the `q-` layer and keep everything else: **0.188** of the 0.246 bits remain. The sandhi contributes about **0.06 bits**. Any model scored against boundary MI as a sandhi target is being scored against the wrong quantity.
- **Direction is forward.** Lift for `-y` ending → `qo-` onset is **1.79**; the reverse (word starts `qo-`, next ends `-y`) is **1.14**.
- **The span of the conditioning table is about 8.4-fold, not 30-fold.** With one consistent ends-with definition over 31,024 pairs (baseline P(next starts `qo-`) = 0.1505): `-edy` 0.382 (lift 2.54), `-eedy` 0.394 (2.62), `-dy` 0.338 (2.24), `-ey` 0.265 (1.76), `-y` 0.269 (1.79), `-n` 0.073 (0.49), `-in` 0.074 (0.49), `-aiin` 0.076 (0.51), `-l` 0.080 (0.53), `-ol` 0.087 (0.58), `-m` 0.091 (0.60), `-r` 0.050 (0.33), `-or` 0.047 (0.31). The 30-fold figure mixed two suffix definitions and is **withdrawn**.

**What this does not say.** It does not say the sandhi is a cipher artifact or a scribal tic in particular: cipher state and copyist state both fit every measurement here. The drawing-gap survival (0.25 and 0.09 at a gap against 0.13 at a line break) leans toward the copyist, but those samples are 224 and 217 pairs and the two transcriptions disagree. Whether the line-scoping is a property of the writing procedure or of conventions shared by both EVA transcriptions is **open**; a non-EVA witness would settle it.

*Sources: `wave4/README.md`, `wave4/mechanism/README.md`, `wave4/mechanism/reports/01-mechanism.md`; `wave3/reports/01-timm-copying-register-sandhi.md`.*

---

## 5. Line-final morphology is a second, separate system

Six endings are enriched at line ends: **`-am`, `-ry`, `-om`, `-ly`, `-an`, `-ls`**, at the rates in §3. The lane that found them reported them as an enrichment over a **0.105** baseline: `-am` 0.796, `-om` 0.840, `-ry` 0.661, `-ly` 0.532, `-ls` 0.471, `-an` 0.267, with the sandhi carriers **depleted** at line ends (`-edy` 0.057). Gallows onsets are **24.0%** of line-initial words against **4.7%** of interior words.

A unification test says **no**: the line-final effect is not the sandhi seen from the other side. The sandhi-promoting endings (`-hedy`, `-eedy`, `-dy`, `-hey`, `-heey`, `-kedy`, `-chey`, `-eody`) all sit at or below the line-final baseline, and the endings that are actually line-final carry almost no next-word `qo-` promotion (`-am` has next-`qo-` 0.076 against `-dy`'s 0.326). The two sets are essentially disjoint. The rank correlation across all endings is noise in both directions and should not be quoted as support; the disjointness is visible in the extremes of the table and does not need it.

The manuscript therefore has **two positional systems**: one at the line edge, one at the word boundary inside the line. That is a property of written language rather than of speech, and it is the kind of thing a copying or dictation process produces.

**Definitional caveat, unresolved.** The rates in this section come from the mechanism lane's own parse and scope, and they differ from the token-level cross-witness rates in §3 (`-am` 0.796 here against 0.72–0.73 there). Both are reproducible in their own scope; the difference is in the denominator, not the direction. Quote whichever set you use with its scope attached, and do not mix them.

**One recorded model failure.** A stateful arrangement model built in wave 7 reproduces the boundary statistics but gives the six line-final endings at `-am` **0.47** and `-om` **0.15** against that lane's real values of 0.80 and 0.87 — the largest unreported failure in the branch, now on the record.

*Sources: `wave3/reports/01-timm-copying-register-sandhi.md`; `wave4/mechanism/README.md`; `wave7/README.md`.*

---

## 6. Registers: A, B, and the final form of the register arc

### 6.1 What the registers are

Currier's A/B split is a statistical dialect, not a division of hands. Lisa Fagin Davis's five-scribe analysis (digital palaeography) puts the balneological section (quire 13) entirely in Scribe 2 and the starred recipes mostly in Scribe 3, both writing Language B — so a single dialect is written by more than one hand.

Measured structure:

| quantity | manuscript | verifier |
|---|---|---|
| register occupancy, low/mid/high share of pages | 51 / 8 / 41 | 51 / 7 / 42 |
| section-level register–sandhi correlation | +0.881 | +0.900 |
| page-level correlation | +0.233 | +0.375 (both treated as a between-band artifact) |

The register is **continuous, not binary**: A sits at one extreme of a continuum, and B is not a single type. Page-level `-edy` share is strongly bimodal in practice, with the A pages concentrated near the low end, and the sandhi contrast rises across `-edy` quintiles without being strictly monotone.

The register–sandhi link survives a page-length control: partial rho **+0.311, p = 0.010, n = 67** pages at the strict filter (≥100 tokens, ≥15 sandhi contexts). It weakens on the largest-page subset, which is the honest strength to report. The verifier's later reading is that it is a **between-section effect with no within-register slope** (+0.127 low band, +0.051 high band, both non-significant) — which is exactly the signature of registers set per scribal unit. Wave 4's finding that the sandhi is line-scoped means this correlation survives as a correlation and **needs reinterpreting** as a production effect.

### 6.2 Vocabulary: "the registers select different vocabulary from one system"

A has 3,243 prose types, B has 4,810, union 6,953, and the overlap is **1,100 types — 15.8% of the union** (verifier: 3,261 / 4,831 / 6,986 / 1,106).

That number is meaningless without a control, because two halves of the *same* register do not share their whole vocabulary either. Twenty random half-splits of each register's folios give within-A **22.7%** (sd 0.45) and within-B **24.1%** (sd 0.26). A–B overlap at 15.8% is therefore about **0.68 of the within-register baseline** — lower, but not a different order of thing.

The correct reading, and the one the final report states, is: **the registers select different vocabulary from one system.** They do not draw on separate lexicons. A per-unit lexicon is a working approximation that reproduces the manuscript's inventory and register structure, not a claim that A and B were built from disjoint word lists.

### 6.3 The register-arc corpus and what it costs

The arc's shipped corpus is **`SYNTH_SECHAND_ZL3b-n.txt`** — section × hand per-unit lexicon, pooled manuscript-level line widths, register held per unit. It is the best *structural* description the generator produced:

| | manuscript | verifier | generated |
|---|---|---|---|
| occupancy low/mid/high | 51/8/41 | 51/7/42 | 53/9/38 |
| section rho | +0.881 | +0.900 | +0.815 |
| types | 7,070 | — | 6,449 |

Head-to-head against the alternative (`SYNTH_INTEG_FINAL`, INTEG1 with pooled widths), under the verifier's paired quire-held-out protocol:

| corpus | B-side AUC | A-side AUC |
|---|---:|---:|
| SECHAND | **0.879** | **0.796** |
| INTEG_FINAL | 0.927 | 0.962 |

INTEG_FINAL lost on both registers by margins far outside the reported noise (±0.008 B-side, ±0.011 A-side): 0.048 on B and 0.166 on A. Cause: the pooled-width change broke per-page H2, overshooting by about **+0.16 bit**, which alone gives a single-feature AUC of **0.810**. The per-unit `repeat_mult` / `dom_boost` calibration it carried is therefore **untested on its own**; applying it without the width change is recorded as a documented future improvement, not outstanding work.

**The standing caveat, stated plainly.** This corpus is the best structural description of the manuscript the generator produced — it reproduces the register occupancy and the section-level register-sandhi correlation (+0.881 manuscript, +0.900 verifier, +0.815 generated). It is **not** the least detectable corpus. That remains the dedicated Currier B fit at **0.726** (**0.719** on the six-feature set); the dedicated A fit is 0.805 / 0.784. Structural fidelity and indistinguishability are two separate achievements, and the register arc bought the first at a cost to the second.

**What "AUC" means here and does not mean.** These figures are the accuracy of a statistical classifier separating synthetic from real pages. They are **not** a percentage of the manuscript decoded, not evidence about meaning, and not a measure of how close anyone is to reading the text. A corpus that scores 0.879 is *more* distinguishable from the real text than one that scores 0.726; lower is "better" only in the narrow sense of being harder to tell apart.

**What the winning version still misses.** Lag-1 word repetition 0.751 against 0.937 — the one statistic that got worse as the model got structurally right, because per-unit lexicons split the repetition loop. Glyph variety 0.9105 against 0.9161 and H1 gap 0.110 against 0.124 are slightly under. Boundary MI 0.181 against 0.195 and page max count 8.78 against 8.00 are slightly over. Everything else sits inside the seed band: H1, H2, IoC, both minimal-pair densities, the sandhi conditional and its cross-line collapse, page letter TVD (0.1558 vs 0.1572), dominant-word variety, `q-` share, hapax share, tokens, mean word length.

### 6.4 Retractions inside the register arc

- **"The shared lexicon fixed the inventory problem" — backwards, withdrawn.** The first three reports compared mixed A+B corpora against `REAL_PINNED`, which is Currier B prose only. Against the real A+B corpus the per-unit-lexicon version gives 6,449 types against 7,070 (TTR 0.189 against 0.202), close rather than inflated; the shared-lexicon version gives **4,489** types against 7,070, which is the version that breaks inventory. One pooled vocabulary cannot produce 7,070 types at all, whatever the register settings.
- **The register–boundary-MI correlation — withdrawn entirely.** Raw MI and shuffle-corrected MI give opposite signs and both track page length. Neither survives as evidence.
- **"A 30-fold sandhi range" — withdrawn**, replaced by 8.4-fold (§4).
- **Per-unit line widths — recommended dropped.** Same skeleton, same parameters: H2 2.105 pooled vs 2.211 per-unit; page MPD 0.450 vs 0.362; types 6,449 vs 5,768; hapax 0.646 vs 0.403. The width distribution is a manuscript-level property.
- **`REAL_PINNED.json` carried pre-correction minimal-pair values** (0.768 / 0.527); it now carries 0.8196 / 0.6156, with the old file kept beside it. Its `daiin` field of 305 is the Currier B prose count and is not an error.

*Sources: `wave4/REPORT_REGISTER_FINAL.md`, `wave4/REPORT_INTEGRATION.md`, `wave4/REPORT_INTEG_FINAL.md`, `wave2/README.md`, `wave3/README.md`, `wave5/README.md` (housekeeping); `reports/09-visual-bio-recipes.md` (hands).*

---

## 7. Labels: the jar class

The 40 label loci on the pharmaceutical jar pages (`Lc` in IVTFF) are almost absent from the running prose: **3 of 40 types appear in prose (7.5%)**, against **52.8%** of ordinary labels (210 tokens, 197 types). Fisher exact **p = 4.1e-8**; on the jar subset alone, 3/40 against 101/196 gives **p = 5.8e-8**. All 40 jar strings are distinct with zero exact repeats, though pairs share stems (`okara-`, `oral-`, `opar-`), so they read as related forms rather than a flat list. A character-bigram language model scores the jar labels **2.1–2.2× worse** than length-matched prose.

Widened to all **1,029 label loci**, the result survives as a **class-level fact** and does not generalise: `Lc` is the only class whose words are not prose words (3/40 types in prose against **0.44 or above (0.29 for a 7-type class)** for the other classes). It is not a general law of labels, and not a law of the pharmaceutical section either (`Lf` on the same pages is 51%). The generalisation that does hold is the opposite one: **labels are prose words.**

The verifier's limits: jar inscriptions use uncommon endings as a class-level pattern, the absolute rates are definition-sensitive, and nothing establishes a vessel-specific meaning or a within-page object link.

*Sources: `labs/instinct/README.md`; `wave4/README.md`; `wave4/labels/README.md`; `wave2/README.md`.*

---

## 8. The f57v band: a 17-sign sequence wrapping five times

**Description.** f57v carries a large circular diagram whose second ring from the outside holds a sequence of **17 signs run continuously around the ring and wrapping five times**: 85 glyph cells, **17 × 5**. All five passes carry real ink and align columnwise — position 1 is the `o`-with-tail form at cells 01/18/35/52/69, position 17 a `y`-like form at 17/34/51/68/85, position 14 a gallows at 14/31/48/65/82. Stolfi's assembled grid numbers 85 cells; his note title "the 4 times 17 sequence" counts the **repeats**, not the occurrences (1 + 4 = 5). **The load-bearing number is 17.** The five-fold count is a consequence of ring length, not a scribal choice, so any argument that leans on "exactly four repetitions" as a designed feature has lost its support.

**Composition.** Thirteen of the band's signs are standard EVA glyphs: `{c, d, f, k, l, m, o, p, r, t, v, x, y}`. `r` appears twice. Four positions carry non-EVA shapes (Stolfi's @169 "Lo^", @170 "h with detached top", @171 "gallows with three loops", @172 "upside-down lambda"); @169 occurs nowhere else in the text. `v` occurs essentially nowhere in the body — one occurrence (`vor`, f3r) on the verifier's parse.

**Test 1, coverage — decisive.** **46.3%** of corpus glyph-token mass is signs the band does not contain (verifier: **44.7%**), including `e` 11.64%, `a` 8.18%, `i` 7.08%, `ch` 6.47%, `n`, `q`, `sh`, `s`. Only **9.44%** of body word tokens can be spelled from the band's glyph set alone (verifier: **11.0%**). A substitution key that cannot spell the text is not a key.

**Test 2, keyed decode with nulls.** Band position *i* → letter a..q, decode the f57v ring text, score with a Vulgata quadgram model, band line excluded: **−2.092 log10 per quadgram** over 101 quadgrams. Order-shuffled null of the same 17 glyphs, 5,000 draws: −2.481 ± 0.254 (94.3rd percentile, p = 0.057). Coverage-matched random 17-glyph sets, 452 draws: −2.558 ± 0.289 (94.9th percentile). Real Latin on the same model: **−0.640**. Best score any ordering of the band's own glyph set can reach (40 hill-climbing restarts on a fixed mask): **−1.520** — still 0.9 log units short of language, in the same range as the failed substitution attacks. Leave-one-out: no single glyph drives the effect (dropping `y` gives −1.996, dropping `c` −2.111).

**Test 3, order information.** Band-adjacent pairs average 0.0029 corpus bigram frequency against 0.00175 for random pairs from the same 13 glyphs, but the whole excess is the single pair `o l` (0.043); without it band-adjacent pairs fall below random. Spearman between band position and corpus frequency rank: **rho 0.331, p = 0.27, n = 13**. No table structure in the order.

**Verdict.** The band **is not a key and cannot be one**: it lacks 46% of the glyph tokens of the script including its second most frequent sign, carries a sign that never occurs in the text, four signs that occur nowhere else, and one sign twice. What it can still be — an incomplete abecedary, a decorative or ritual ring, or a counting scale (4×18 = 72 = 360/5) — the data cannot choose between. The reading the evidence excludes is "this is the key to the manuscript."

**What remains unresolved.** The four non-EVA shapes are not resolved spectrally, because **f57v is not in the 2014 multispectral set** (§10). The single lead that could settle them is a 700 nm band file named `f57v-ring2-0700.png` in Stolfi's Note 075 tree, whose directory returns HTTP 403 on every route tried; there is no Wayback copy.

*Sources: `wave3/reports/02-key-tests-and-transcription-robustness.md` (coverage and the first key test); `wave4/REPORT_KEY_SEQUENCES_AND_INK.md` §1, which records the five-pass count, the columnwise alignment, the Stolfi grid and the full null battery; figures `wave4/f57_4x17-complete_annotated.png`, `wave4/row5.png`.*

---

## 9. The f1r right margin: a 17th-century hand, transcribed in 2024

**What it is.** The right margin of f1r carries **three columns, not one**: a Roman alphabet a–z, a column of Voynich characters, and a second Roman alphabet offset by one letter. About **24 rows** (the period's Latin alphabet: i/j merged, no v/w). The hand is **Marci's**, added between **1662 and 1665** while he owned the book, in Humanistic bookhand, identified letterform by letterform against Marci's letter to Kircher of 12 September 1640 (APUG 557, f.127r): loopless b/d/f/h/p/q/s/y, open-bowl g, the m whose first stroke is taller than its last, a distinctive z.

**The transcription is Lisa Fagin Davis's, published in 2024** with the multispectral images (the first transcription of these columns at all). Her stated limits: `g` and `h` are not legible in the first column and are taken from the third; some glyphs "cannot be clearly discerned as of yet"; the letter under the green blob was recovered only after Bill Endres subtracted the show-through (the blob is a leaf showing through from f1v). **Two of the Voynich characters in the column appear nowhere else in the manuscript** (next to y and z), plausibly from one of the 16+ missing leaves. The `[k]` gallows is absent from the column.

**What it does not do.** Davis, citing Claire Bowern, states that the Voynich column **does not correspond to the glyph sequences on f49v, f57v or f66r**. So the f57v band is not the source of Marci's alphabet and Marci's column is not a key to the band. The manuscript holds at least two independent 17th-century glyph inventories of the same script, and their orders disagree. Her conclusion is that these alphabets will likely not help decipher the manuscript, because the text is almost certainly not a simple substitution and the substitutions yield nonsense. The reason is worth stating in our own terms: a 24-glyph one-to-one mapping cannot produce Voynichese's entropy, word-length and positional statistics (§2, §3).

**Status of the attribution.** That the table is a genuine 17th-century artifact written by Marci: **confident**. Whether it is a decryption attempt or Marci building his own cipher: **speculative**. That the transcription is Davis's reading and not ours: a limit to state plainly — the legibility comes from single UV bands and show-through subtraction, and the full-resolution files sit in a Drive folder that could not be opened.

**This supersedes an earlier verdict.** Wave 3 recorded the 24-row key as **untestable**, because no machine-readable mapping of all 24 rows existed and only three middle-column pairs were legible (Reeds: a→d, c→r, y→g). The three-anchor partial decode (−1.855 log10 per quadgram over 22 quadgrams, 0.02% of positions, 69th percentile of a three-glyph null) was reported as *not a test* and should not be rerun. The 2024 transcription removes the "no mapping exists" obstacle; it does not make the column a key, for the reasons above.

*Sources: `wave4/REPORT_KEY_SEQUENCES_AND_INK.md` §2 (sources, anchors, shared-order and abbreviation tests, the 2024 transcription); `wave3/reports/02-key-tests-and-transcription-robustness.md`; figure `wave4/f1r_transcription_table.png`.*

---

## 10. Ink, retouching and the multispectral negatives

**The 2014 set.** The Lazarus Project imaged MS 408 multispectrally at the Beinecke on 19 August 2014 (Phelps, Heyworth, Van Duzer, Boydston, Easton). The set was never published and was released by Lisa Fagin Davis on 8 September 2024. It covers exactly **ten folios: 1r, 8r, 17r, 26r, 47r, 70v1, 71r, 93r, 102v1, 116v**. **f57v is not among them**, at any band, so no spectral question about the band can be answered from this set. The public mirror's individual band files return HTTP 403 (a broken server configuration, not rate limiting), so the usable copies are the figures in Davis's release.

**Negative 1 — no separable second ink population in the composites.** On f1r's main text the ink distribution is unimodal and strongly left-skewed (mean grey 52.5, sd 12.7, skew −1.54): one dense core with a soft anti-aliased edge, no second peak. On f70v1's upper text ring it is broader and near-symmetric (mean 89.1, sd 27.2, skew −0.26), which is what show-through and uneven lighting do to a single ink. **Confident that no second ink population is separable by threshold in these composites** — which is not the same as there being no retracing, since a retrace in the same ink is invisible to this test by construction.

**Negative 2 — the darkest ink sits on the drawings, not the text.** The darkest class (mean grey 45 against 86) falls on the central animal, several tubs, two nymphs' patterned dresses, and page edges. That is consistent with Stolfi's "Restorer" (figure details and a few heavy strokes) **and** equally with a painter, because in a pseudocolour composite darkness tracks pigment density and band weighting rather than ink layering. **Speculative**, not a demonstration.

**Negative 3 — the colour scans do not show the retouching at all.** Stolfi's prediction (retouching starts at Aries, its ink "darker and greyer") was tested by comparing Aries (f70v1) with the preceding Pisces panel (f70v2) on the public full-resolution colour scans, page-interior only, parchment-referenced. Darkness contrast: mean **113** (Pisces) vs **133** (Aries), both unimodal and right-skewed, sd 6–7 in both; the apparent Aries "dark tail" is 46 pixels above 150 contrast, of which 30 sit in one page corner — shadow, not ink. Chroma: saturation **0.318 vs 0.328**, median difference **0.003**, R−G **18.2 vs 18.3**, G−B **19.9 vs 19.9**. The two pages' ink is chromatically the same. **The standard colour photography does not resolve the Restorer**, which is precisely why the multispectral pass was worth doing and why the raw bands, not the composites, are the only way to confirm it.

**Negative 4 — the blue "text" on f70v1 is show-through, not hidden text.** The pale blue Voynichese visible between the outer text rings in the MSI is show-through from f70r1; Davis proved it by inverting the MSI and matching it to 70r1. This is the standing trap in the method and belongs on the record before anyone reads those letters as new text.

**Other observations from the set, single-witness.** f71r is the only zodiac page with significant colour; under MSI its turquoise glows yellow while the green turns light blue, so probably different pigment compositions — XRF ran on selected pages in 2009 but **f71r was not among them**, which is the cheap next test. f93r's stain matches the flower's pigment and the text is written over the stain, so **artist before scribe** on that page. f26r carries an MSI-only mirror-image offset from f25v, invisible in visible light.

**What would settle the retracing question.** The raw single bands for 070v1 and 071r (two pages, about twenty files), compared band by band on the same patch with a parchment reference — Stolfi's method in Note 080. The composites cannot carry that measurement: their per-band normalisation is tuned for legibility and the colour mapping is arbitrary, so any two-ink claim built on them is unfalsifiable.

*Sources: `wave4/REPORT_KEY_SEQUENCES_AND_INK.md` §3; figure `wave4/ink_classes_70v1.png`; `reports/08-visual-astronomy.md` (image provenance).*

---

## 11. Later waves: what was withdrawn, what stands

These results are descriptive and negative. They are recorded because they bound what the corpus statistics can be said to show; the generator work they came from is documented separately in `generator/` and `wave4/`–`wave7/` and is not a decipherment claim.

**The per-page discriminator was read against an uncalibrated floor.** A second transcription of the same manuscript (IT2a) scores **0.737** on the per-page test; the tuned generator scores 0.597 and an untuned rule-built generator 0.675. The 0.493 floor the branch had been quoting is a split-half of the real corpus, 0.24 AUC below the transcription floor. **A test that scores a second transcription of the same text below a generator is not measuring forgery.** A corpus-level 13-feature test does separate them: the transcription control passes **0 of 13**, every generator fails between 3 and 11.

**The corpus-level verdict is mostly the frequency spectrum, and it does not identify a language.** Eleven size-matched real corpora all sit **11.0 to 30.1 bands** from the manuscript, and every pair of real languages separates on 5 to 12 of the 13 features. Against a between-language null the manuscript is an ordinary member of the cloud (33rd percentile of 36 pairs, nearest neighbour unstable across feature subsets). A strict word-substitution cipher of Latin scores identically to Latin on all 13. **Passing this test means "not one of our generators" and nothing more**; it is not evidence that the text resembles a natural language, because no real text passes it either. One feature (`growth`) was measuring page order: it reads 1.216 in transcription order against 1.001 under random page orders, so every rejection resting on it is an artefact.

**The repetition anomaly is withdrawn.** The manuscript's phrase repetition (110 repeated trigram types) had sat outside every real corpus then tested, at 242 to 1,239. Every one of those corpora was narrative prose, which repeats dialogue tags, names and formulaic openings. Against 15 size-matched **non-narrative** corpora the envelope runs **107 to 1,790** and the manuscript sits inside it (Pliny's *Naturalis Historia* 107, Columella 129). At the matched 9-token definition it is 72 against a minimum of 77 — a margin of four to five trigrams against a within-text window-to-window spread of up to 805. The hapax-share departure is withdrawn on the same evidence. **The surviving claim is narrower and more useful: the manuscript repeats phrases at the level of a technical or natural-history register with a large vocabulary.**

**What survives as an unfalsifiable class.** A stateful arrangement model containing no cipher reproduces the whole profile (within-line lift 1.66 against 1.72, cross-line 1.13 against 1.07, boundary MI 0.242 against 0.261, gallows at line starts 23.6% against 6.0% interior, H2 1.923 against 1.931). Every line-local cipher fails the inventory family: types go from 4,823 to 5,956 at two states and 8,773 at eight, because with 2,467 lines a word used twice almost surely falls in two states. What is left is a homophonic word-level cipher with a few extra forms for frequent types and a line-local choice rule — reported as **unfalsifiable by these instruments**, the same way the copyist hypothesis is. Of the candidate production processes, a writer with a topic is ruled out twice, a cipher with a state is ruled out, a deterministic table-lookup is ruled out, and a copyist with a source passes but cannot be distinguished from the original by this instrument.

**Verified cross-lab measurements worth keeping.** f49v's margin column is periodic at lag 7 (**0.3684 against a 0.0762 null, p = 0.0005**), though it is one 7-glyph formula written three times rather than a grid. Conjugate bifolio symmetry holds in all eight testable quires (Z **+1.6 to +2.3**) in the direction the other lab reports; their exact ranks are not reproducible (6/720 and 20/720 here against 2/720 and 6/720 there).

*Sources: `wave5/README.md`, `wave6/README.md`, `wave7/README.md`, `wave4/README.md`.*

---

## 12. Retraction register

| claim as first stated | status | corrected form |
|---|---|---|
| 7/8 structural laws robust; repeated 4-grams wobbly | retracted | 8/8 categories across three witnesses; running-text repeated 4-grams 0–2 per file |
| cross-line `-y`→`qo-` = 13.1%, unqualified | retracted | valid only under Scope A (13.04–13.09%); Scope B gives 3.88–4.00% of transitions; ~2× drop at the break |
| sandhi range 30-fold | retracted | 8.4-fold under one ends-with definition (0.047–0.394) |
| line-final enrichment = sandhi at a line break | refuted | two disjoint systems; rank correlation across endings is noise |
| register–boundary-MI correlation (+0.447 / −0.387) | withdrawn | length-confounded, sign depends on MI definition; not established |
| "the shared lexicon fixed the inventory problem" | backwards, withdrawn | per-unit lexicon gives 6,449 types vs 7,070; the shared lexicon gives 4,489 and breaks inventory |
| A–B vocabulary = "two lexicons" | narrowed | registers select different vocabulary from one system; 15.8% against a 22.7/24.1% within-register baseline |
| per-unit line widths help the profile | withdrawn | harmful: H2 2.211 vs 2.105, types 5,768 vs 6,449 |
| `daiin` = 798, minimal-pair density 0.768/0.527 | retracted | `<->` is a separator; `daiin` 849; MPD 0.815 corpus-wide / 0.557 per page on the corrected parse |
| "neither 848 nor 739 is a token count" | withdrawn | 848/849 is right; 739 is the artefact |
| f57v band "repeated four times" (4×17) | corrected | 17 signs, five inked passes, 85 cells; 4×17 counts repeats |
| f57v band is a candidate key | refuted | 46.3% of glyph tokens outside its set; best possible ordering −1.520 vs −0.640 for Latin |
| f1r 24-row key "untestable, no mapping exists" | superseded | Davis 2024 transcribed the three columns; the column still does not make it a key |
| manuscript's phrase repetition is anomalous | withdrawn | inside the non-narrative envelope (107–1,790) |
| per-page discriminator measures forgery | refuted | a second transcription of the same text scores 0.737, above every generator |
| the `growth` feature is a language property | retracted | it measures page order (1.216 vs 1.001) |
| `dol`→`dal` A/B mapping; rank-1 self-matches | not reproducible | `-ol`→`-edy` half of the shift does reproduce |

---

## 13. Methods and provenance

**Who did what.** The work was done on 30 December 2026 by a swarm of specialist lanes (text statistics, cipher hypotheses, label analysis, visual reading of the pages, mechanism modelling) plus an **independent verifier** that recomputed every claim from the primary transcription with its own code and was instructed not to read or re-run the swarm's scripts. Cross-lab claims from a second, independent laboratory were recomputed the same way, and where their numbers were right and ours wrong, that is recorded.

**Standing method rules.** Every measured law is reported with a null built from the same corpus (shuffled word order, split halves, coverage-matched random glyph sets, random page orders). Every statistic that can be computed on more than one transcription is. Corrections are kept in the text rather than tidied away. Percentages are never merged across scopes with different denominators, and B-only, A-only and pooled columns are reported separately and never mixed.

**What was reproduced and what was not.** Six lane reports survived only as report messages; they are marked at the top of the file and reproduced verbatim in `reports/`. Scripts and the JSON they wrote are shipped per wave, so a number can be traced to the run that produced it, but the bundles are not a standalone reproduction environment: some scripts expect helper modules or transcription files that are not included, and the compressed input archives are deliberately not committed. External corpora (Vulgata Clementina, Luther 1545, Diodati, unvocalised Hebrew, the Quran plain text, the IAU star-name list, the non-narrative controls) are named with URL and fetch date in each report so they can be rebuilt.

**What is not in the repository.** The 59.5 MB page scan of MS 408 and the visual lanes' page crops (a few hundred JPEGs). Page images are not redistributed; the Beinecke IIIF manifest is cited instead. Transcriptions belong to their transcribers and to the Beinecke Rare Book and Manuscript Library.

**Limits stated once, and they apply to everything above.** Nothing here identifies the manuscript's language, meaning or mechanism. The measurements describe statistical structure and its boundary conditions; they do not read the text. Two of the strongest results — the line-scoping of the sandhi and the register structure — are descriptions of *how the writing was produced*, not of what it says.

*Sources: `labs/instinct/README.md`, `PROVENANCE.md`, and the per-wave READMEs.*

---

## 14. Open questions this document leaves

1. **Cipher state or copyist state** for the line-scoped sandhi: both fit every measurement; the drawing-gap survival leans copyist on 224 and 217 pairs and the transcriptions disagree.
2. **Is the line-scoping a property of the writing or of the EVA conventions** shared by both witnesses? A non-EVA witness (CD2a, FG2a, GC2a) would settle it, and needs an alphabet mapping first.
3. **A modest residual lexical component in the `-y` class** survives page stratification (chi² 805 on 588 df) and is not explained by anything measured.
4. **The four non-EVA band glyphs on f57v** are unresolved and need either a targeted MSI/UV pass on that folio or the 403'd 700 nm band file.
5. **The raw multispectral bands** for 070v1 and 071r would settle the retracing question; the composites cannot.
6. **The jar-label dictionary** rests on 40 loci on four pages: a real effect on a small sample, needing a second reader and a wider net over illustration labels.
7. **The two line-final rate sets** (§3 vs §5) differ by scope and the difference is unresolved; anyone quoting these numbers should state the denominator.
