# Lane report: labels beside drawings, and the crib question

**Lane:** link the words written next to the drawings (plants, jars, zodiac and star figures) to the drawings themselves, and test whether they can serve as cribs for sound or meaning values.

**Data:** `data/ZL3b-n.txt` (Zandbergen-Landini 3b, 13/05/2025) as the primary witness; `data/IT2a-n.txt` (Takahashi 2a) as the second witness. Parser: `labs/instinct/wave4/labels/ivtff.py`, the branch's own independent parser, conventions unchanged.

**Method rule:** success criteria and nulls were written in `plan.md` before the new tests ran. Every number below carries its witness and its denominator. Negatives are results.

---

## 0. Headline

1. **Two of the three tests this lane was asked to run have already been run in the published literature, in a stronger form than text alone allows.** Zhang & Sheng (arXiv:2610.34499, v2, Nov 2026, §7) paired 22 herbal plants with their pharmaceutical counterparts and tested exactly the "does the label name the plant" question, and they tested zodiac-figure numbering directly. Both are negative. I replicate their label-page test independently and get the same null.
2. **The one requested test that had not been done is the star-label inventory, and it is negative in the strongest form available:** 86 star labels, 85 distinct words, one repeat. A catalogue that names the same stars on three pages predicts 32 to 74 repeats. Falsified for every list size from 12 to 85.
3. **New: the label register is not a line-fill artefact.** Using the drawing-intrusion markers in the transcription to build the same positional cohorts as Steckley & Steckley (arXiv:2404.13069), labels sit off the scale of every drawing-adjacent and line-edge cohort on all four metrics, in the direction opposite to "before a drawing". So the earlier label findings survive the confound the lane was warned about.
4. **New: a jar inscription's stem is not concentrated in its own page's prose** (excess 6.3 hits, p = 0.11 on ZL3b; 8.5, p = 0.07 on IT2a). Borderline on both witnesses, significant on neither. Reported as a null with its effect size.
5. **Net: the label layer yields no crib.** No closed inventory in any class, no page-locality, no link to the plant page, no name-list match, and not a positional artefact. The last crib direction was then run and is also negative: **0 of 36 usable jar words match any of 366 period *materia medica* names under strict or permissive letter matching, and under the two fuzzy schemes that have any power the observed count is at or below chance** (§7.1).

---

## 1. Corpus and parse (calibration, not a new claim)

| | ZL3b | IT2a |
| --- | --- | --- |
| pages / loci | 227 / 5,385 | 225 / 5,215 |
| label loci | 1,029 | 883 |
| label tokens (multi-glyph) | 1,190 (1,106) | 1,046 (962) |
| prose tokens | 35,067 | 34,491 |

Label class table, share of distinct label words that also occur in running prose. **Reference corpus stated up front: "prose" here is `P` loci only (paragraph text), 35,067 tokens / 7,191 types on ZL3b.** Widening the reference to all non-label text (`P`, `C`, `R`, `T`; 37,801 tokens / 7,817 types) moves these rates by at most 3.6 points on this parse: `Lz` 0.496 → 0.532, `L0` 0.512 → 0.532, `Lc` 0.075 → 0.075 (both witnesses in `tables/overlap_two_references.json`). The verifier reports a larger swing under its own definition (Lz 0.783 vs 0.395), so quote any overlap figure with its reference corpus and with the denominator (types or tokens) attached; the jar-versus-rest gap does not depend on the choice. (`tables/class_table.csv`)

| class | ZL3b tokens / types / in prose | IT2a tokens / types / in prose |
| --- | --- | --- |
| `Lc` jar | 40 / 40 / **0.075** | 40 / 40 / **0.175** |
| `Lf` plant fragment | 210 / 197 / 0.518 | 216 / 198 / 0.515 |
| `Ls` star | 86 / 85 / 0.565 | 82 / 81 / 0.519 |
| `Lt` tube | 56 / 54 / 0.611 | 55 / 52 / 0.596 |
| `Ln` nymph | 65 / 61 / 0.787 | 68 / 63 / 0.762 |
| `Lz` zodiac figure | 350 / 286 / 0.500 | 367 / 297 / 0.505 |
| `L0` untyped | 359 / 266 / 0.530 | 204 / 126 / 0.524 |

This reproduces the branch's published table (`reports/22-verification-labels.md`, `wave4/labels/README.md`) on both witnesses. `Lc` is the only class 40 points below the rest, on both.

Pooled, 43.9% of multi-glyph label tokens (486 / 1,106) never occur in the prose at all on ZL3b, 43.0% on IT2a.

---

## 2. What was already answered before this lane started

### 2.1 Jar/pharma labels against the herbal page of the same plant

This is the test the lane was asked for, and Zhang & Sheng (2026, §7) ran it with the images in front of them: they paired 22 plants of the herbal section with their counterparts in the pharmaceutical section, where the same plant is drawn again with labels. Result: *"The label of a pharmaceutical drawing is no more similar to the text of its herbal page than to the text of neighbouring herbal pages (a difference of −0.12, p = 0.99), and in only one of 22 pairs does the label appear on its page."*

Text alone cannot reproduce the pairing, but it can reproduce the weaker half, and it agrees. Of the 40 jar words, **2 occur anywhere in the 11,545 tokens of herbal prose**: `okain` and `otaldy`. Both are among the commonest words in the whole corpus and occur on dozens of pages in every section, so neither is a plant name returning where the plant is drawn. 37 of the 40 jar words occur in no prose at all, in any section.

### 2.2 Zodiac inventories against period name lists

Exact letter-level matching against 76 Latin star names, 40 Arabic star forms, 24 month names, 12 constellation names and 46 Latin plant names was run in `reports/06-labels-and-star-names.md`: zero matches under a strict mapping, one four-letter coincidence under a permissive one.

The numbering hypothesis — the labels are a notation that numbers the figures, so the same labels recur in every sign — was tested by Zhang & Sheng against numbered controls in the same rings: *"They do the opposite (z = −14.0 and z = 8.6), while numbered controls in the same rings are detected in 90 to 100 percent of cases."*

My own arithmetic agrees and puts a bound on the closed-list family (`tables/zodiac_pages.csv`). Over 350 zodiac label tokens and 286 types the commonest word appears **6 times**:

| model | predicted commonest-word frequency | observed |
| --- | --- | --- |
| 12 sign names | ~29 | 6 |
| 24 month names | ~15 | 6 |
| 36 decan names (each for 10 days) | ~10 | 6 |
| one unique name per figure | ~1 | 6 |

Every closed list is falsified by the frequency arithmetic alone. The open-ended "unique name per figure" model is not falsified by arithmetic, but it fails on vocabulary: 50.0% of zodiac label types are prose words, and the repeated tokens are the prose-common ones — **47 of the 105 repeat tokens are in the 100 commonest prose words, against 18 of the 245 non-repeated tokens (Fisher p = 2.8e-18; IT2a p = 9.5e-30)**. Under a naming model, repeats would be spread across the name inventory; they are concentrated exactly where the ordinary vocabulary is. The same holds for nymph labels (`Ln`, 65 tokens / 61 types, commonest 2) and tube labels (`Lt`, 56 / 54, commonest 2).

### 2.3 Star labels against a star catalogue

Not previously tested, and the cleanest negative in the lane. The star labels sit on the four star-catalogue pages f67r2 (17), f68r1 (29), f68r2 (25), f68r3 (15): **86 tokens, 85 distinct words, one repeat** (the word `dchol`, twice; same on IT2a). A catalogue that names the same stars on more than one page must reuse its names; with a fixed list of N names and 86 draws the expected number of repeats is:

| N names | 12 | 20 | 30 | 36 | 50 | 85 |
| --- | --- | --- | --- | --- | --- | --- |
| expected repeats | 74.0 | 66.2 | 57.6 | 53.2 | 44.8 | 31.7 |

Observed: 1. The probability of one repeat or fewer is effectively zero for every N ≤ 85. Whatever the star labels are, they are not a reused list of star names.

---

## 3. New: the drawing-adjacency control

The concern raised for this lane is real and published: token distributions vary with adjacency to the drawings, so a positional effect can masquerade as a label effect (Steckley & Steckley, *Subtle Signs of Scribal Intent in the Voynich Manuscript*, arXiv:2404.13069, 2024). The transcription marks drawing intrusions inline (`<->`, 758 occurrences in ZL3b), so the same cohorts can be rebuilt from text alone.

Cohorts are mutually exclusive: `BEFORE` = token immediately before a `<->`, `AFTER` = immediately after, `INIT` = first token of a line, `FINAL` = last, `MIDDLE` = everything else. ZL3b, `tables/cohorts.csv`:

| cohort | n | mean length | o- share | q- share | top-100 share | type/token |
| --- | --- | --- | --- | --- | --- | --- |
| MIDDLE | 25,212 | 4.99 | 0.213 | 0.170 | 0.489 | 0.19 |
| BEFORE drawing | 790 | **4.25** | 0.149 | 0.099 | 0.439 | 0.55 |
| AFTER drawing | 795 | 4.81 | 0.242 | 0.040 | 0.429 | 0.54 |
| INIT (line start) | 4,270 | **5.42** | 0.135 | 0.135 | 0.300 | 0.44 |
| FINAL (line end) | 4,302 | 4.74 | 0.229 | 0.087 | 0.347 | 0.43 |
| **all labels** | 1,106 | **5.63** | **0.567** | **0.010** | **0.157** | **0.77** |
| jar labels `Lc` | 40 | 7.00 | 0.525 | 0.000 | 0.025 | 1.00 |

The replication of Steckley's own result is clean (before-drawing tokens shorter, line-initial tokens longer, both witnesses), which validates the cohort machinery. Against that scale, labels are not a positional artefact:

* **length** 5.63 exceeds every prose cohort, including line-initial 5.42, and runs opposite to the before-drawing cohort (4.25), which is the one that would have explained short label forms;
* **o- share** 0.567 against a prose range of 0.135 to 0.242 — 4.2x the line-initial rate and 2.3x the highest prose cohort, and the before-drawing cohort is the *lowest*, not the highest;
* **q- share** 0.010 against 0.040 to 0.170;
* **top-100 share** 0.157 against 0.300 to 0.489;
* **type/token** 0.77 against 0.19 to 0.55.

The same ordering holds on IT2a. And the words that labels use are not preferentially used at drawing boundaries in the prose: of the 11,245 prose occurrences of label words, 2.69% sit immediately before a drawing against a 2.23% baseline, an enrichment of 1.20× (IT2a: 1.07×). If labels were line-fill residue, the second number would be large and the first row would match a prose cohort. Neither is true.

**Conclusion:** the label register is a property of the labels, not of their position on the page. The confound does not explain the branch's earlier label results, and it does not create them.

---

## 4. New: does a jar inscription reach its own page's text?

Within the pharmaceutical section, each jar word was tested against the prose of the page it is written on, with a proportional-allocation null: for each stem (first 4 and first 5 glyphs), the occurrences across the twelve pharmaceutical pages are compared with what the page's share of pharma prose tokens predicts, and the jar-to-page assignment is permuted 2,000 times.

| witness | stem | own-page hits / pharma hits | excess over expectation | p |
| --- | --- | --- | --- | --- |
| ZL3b | 4 glyphs | 16 / 86 | +6.27 | 0.111 |
| ZL3b | 5 glyphs | 3 / 18 | +1.67 | 0.102 |
| IT2a | 4 glyphs | 29 / 188 | +8.50 | 0.066 |
| IT2a | 5 glyphs | 14 / 131 | +1.20 | 0.279 |

A consistent positive direction on both witnesses, significant on neither, and it shrinks when the stem is made longer and more specific. At the exact-word level no jar word occurs in its own page's prose at all on ZL3b. Recorded as an unconfirmed trend, not a result.

---

## 5. Replication of the label-page test

The published test asks whether a label word occurs in the text of its own page more often than in the text of a random other page. Zhang & Sheng report 0.144 observed against a null of 0.123–0.146, p = 0.09, and note that a generator that copies labels from the page reaches 0.30–0.36.

My parse gives a lower absolute level (definition differences: I count tokens over all label loci including the letter columns, and permute only within the same section):

| witness | observed | null mean (range) | p |
| --- | --- | --- | --- |
| ZL3b | 0.079 | 0.0722 (0.0555–0.0924) | 0.21 |
| IT2a | 0.065 | 0.0644 (0.0535–0.0784) | 0.51 |

Same conclusion, on both witnesses, with a stricter null (same section). A second, type-based statistic (mean containment of a page's label types in its own prose minus other pages' prose, same 250-token window, labels permuted among pages of the section) gives −0.0006, p = 0.35 on ZL3b and −0.0019, p = 0.58 on IT2a.

---

## 6. Second reader on the jar class (open item 6 of the reference document)

`DESCRIPTIVE_REFERENCE.md` §14 item 6 asks for a second reader on the 40 jar loci. Images from the Beinecke IIIF manifest (`https://collections.library.yale.edu/manifests/2002046`):

* **f88r** (canvas 1037112): three painted tower-vessels in the left column, **one inscription on each body**; the transcription carries exactly 3 `Lc` loci on f88r (loci 1, 12, 23). 3 = 3.
* **f99v**: four jars, one inscription each, 4 `Lc` — the earlier lane's reading, unchanged.
* **f102r** (foldout, canvas 1006251): 8 `Lc` loci on the sheet; the fold and the resolution of the available scan make a reliable vessel count impossible without a higher-resolution region request, so I did not score it.

So the object distinction the jar result rests on — one inscription per vessel, not a scattering of marks — holds on the two page sides checked (7 of 40 loci). The remaining ten page sides are unverified.

---

## 7. What this closes, and the crib test that was still open

**Closed as crib sources, with numbers:**

* closed-list naming (signs, months, decans, star catalogue, numbered figures) — falsified by frequency arithmetic and, for the zodiac, by the published one-to-one matching test;
* letter-level matching to period name lists — zero beyond chance, and zero against a full period *materia medica* list (§7.1);
* the label-page coupling and the pharma-label-to-herbal-page coupling — null on both witnesses, and independently null in the published test;
* "labels are line-fill" — the label register is more than double the o- rate and higher in type/token than any positional cohort.

The bound "0.50–0.79 for other label classes" in `DESCRIPTIVE_REFERENCE.md` §7 is too high, as the verifier notes: on my parse the other classes run 0.43 to 0.80 by witness and class size, with the small classes (7–10 types) the noisy ones; 0.44 is the defensible floor. The jar figure itself (3/40 on ZL3b) reproduces exactly.

**One direction nobody had run: the 40 jar words against a period *materia medica* lemma list. It has now been run, and it is negative.**

## 7.1 The jar words against period drug names (pre-registered, then executed)

**Lemma list** (`tables/materia_medica_lemmas.txt`, 366 names): the Latin chapter headings and synonyms of the Irish *Materia Medica* attributed to Ó Cuinn (CELT edition, `celt.ucc.ie/document/G600005/`), whose principal source is the *Circa instans* — 286 distinct names, extracted from 289 chapter entries — unioned with the 83 names in the *Circa instans* table of contents of Platearius (Lyon 1525, `grahama9.msu.domains/table-of-contents/`). Every lemma is a simple-drug name: aloe, absinthium, agaricus, aristologia, camphora, coloquintida, cinamomo, costo, croco, cubebe, ydor, butirum and so on.

**Words** 40 jar loci on ZL3b; 36 usable (4 carry an uncertain-glyph marker: `ok?rolda`, `oshea??l`, `so???dch`, `d?indy`). IT2a annotates 34 jar loci and only **21 of the 40 readings are identical between the two witnesses** (19 differ), which is the instability the stability rule was written for.

**Rules** (as fixed in the plan): S1 strict, letter for letter, lemma must consist only of EVA letters; S2 permissive, u→o, c→k, letters with no EVA sign dropped, then exact; S3 consonant skeleton, vowels removed from both. Two nulls, 300 draws each: **shuffle** (each lemma's letters permuted, length and letter multiset preserved) and **random vocabulary** (length-matched strings drawn from the lemma list's own letter frequencies).

| scheme | hits | null mean (p95, max) | reading |
| --- | --- | --- | --- |
| S1 strict | 0 / 36 | 0.00 (0, 0) | no power: chance is 0, so the zero says nothing |
| S2 permissive | 0 / 36 | 0.00 shuffle (0, 0); 0.01 random (0, 1) | no power |
| S3 consonant skeleton | 4 | 6.21 shuffle (9, 11); 4.34 random (8, 10) | **below chance** |
| S4 edit distance ≤1 on S2 | 0 | 0.18 (1, 2) | at the null's median |
| S5 first four letters of S2 | 2 | 1.02 shuffle (3, 6); 0.78 random (3, 5) | **at chance** |

S4 and S5 were added after S1–S3 showed that exact matching has zero expected hits by chance and therefore cannot discriminate; they are reported with their own nulls, and they are the only schemes with power.

The six raw hits, named:

| jar word | page.locus | matched lemma | skeleton / prefix | stable in IT2a |
| --- | --- | --- | --- | --- |
| otoram | f88v.11 | butirum, uitrum | `trm` | yes |
| odory | f89r2.1 | ydor | `dr` | yes |
| yorain | f89r2.30 | aaron, bernix, oxiren, oxiriun, uernix | `rn` | yes |
| okolky | f102v2.24 | calce | `klk` | no (IT2a: `otolky`) |
| korainy | f89r2.16 | corallo | `kora` | no (locus absent in IT2a) |
| koeeorain | f89v1.21 | cubebe | `koee` | yes |

All six are two- and three-consonant skeletons or four-letter prefixes of unrelated strings, produced at the rate chance produces them. **Verdict: the jar inscriptions are not period drug names under any letter-level mapping tested, and the schemes with power return fewer matches than chance.** With 40 words, 47% reading instability between witnesses and no plaintext, a letter-level crib cannot be closed more tightly than this.

**Also still open, and not text work:** item-level classification of the 194 plant-fragment labels against the drawings (needs the images; the earlier lane stopped at 42 rows rather than guess), and the `o-` morphology question, which needs position on the page, not the transcription.

---

## 8. Files

```
lane_labels/plan.md              pre-registered questions, criteria and nulls
lane_labels/analyze.py           class table, page locality, jar stems, zodiac, stars, herbal
lane_labels/analyze2.py          same, parameterised for two witnesses, writes results2.json
lane_labels/adjacency.py         Steckley cohorts, label register vs cohorts, paper-style test
lane_labels/results.json         first pass, all numbers
lane_labels/results2.json        both witnesses, all numbers
lane_labels/adjacency.json       cohort metrics and enrichment, both witnesses
lane_labels/tables/class_table.csv
lane_labels/tables/cohorts.csv
lane_labels/tables/zodiac_pages.csv
lane_labels/tables/overlap_two_references.json   class rates under both reference corpora
lane_labels/tables/materia_medica_lemmas.txt      366-name period drug list used in 7.1
lane_labels/jar_materia_medica.py                the pre-registered jar test
lane_labels/jar_mm_results.json                  hits, nulls, both witnesses
lane_labels/img/f88r.jpg         Beinecke IIIF 1037112, 2000x2752 (evidence for §6)
lane_labels/img/f102r.jpg        Beinecke IIIF 1006251, 2200x1040 (unscored, §6)
```

**Sources cited:** Zhang, X. & Sheng, V. S., *Can Statistics Tell Whether an Undeciphered Text Is Language? Calibrated Tests on the Voynich Manuscript*, arXiv:2610.34499v2 (2026-11-04), §7. Steckley, A. & Steckley, N., *Subtle Signs of Scribal Intent in the Voynich Manuscript*, arXiv:2404.13069 (2024-04-14). Beinecke MS 408 IIIF manifest, `https://collections.library.yale.edu/manifests/2002046`. Transcriptions: ZL3b (Zandbergen-Landini, 13/05/2025), IT2a (Takahashi, 02/02/2023).

**Limit, stated once:** nothing in this lane reads a word. It measures what the labels are not, and it closes routes with numbers.
