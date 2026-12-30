# Wave 4, lane B: the labels, widened

**Question given:** the jar-label result rests on 40 loci on a handful of pages. Widen the net to every illustration label in the transcription, split by section, and answer four questions with numbers.

**Short answer:** the jar effect does not generalise. `Lc` is the only label class whose words are not the prose vocabulary, and it stays a 40-word fact on twelve page sides. Everything else in the label corpus is drawn from prose words, in every section, at 50 to 79 percent. What separates labels from prose is a *register* (form and sampling), not a second vocabulary: there is no label-internal vocabulary to find — 465 of the 473 label-only strings occur exactly once. Nothing in the transcription's positional information predicts a label's string.

This is not a decipherment and does not support one. It is a widening, three nulls that came back null, and two of the branch's own explanations corrected.

---

## 1. Corpus, parser, reproduction

Independent parser (`ivtff.py`, this folder), no earlier lane's code reused. Conventions, all stated because they move counts:

* `<->` (drawing intrusion) and `<~>` become word separators — the README's known pitfall;
* other inline tags (`<!...>`, `<%>`, `<$>`) removed; `[a:b]` keeps `a`, the reading of that transcription; `{...}` unwrapped;
* separators are `.` `,` and whitespace; an apostrophe stays inside the word.

Result on `data/ZL3b-n.txt`: 227 pages, 5,385 loci, 1,029 label loci, 1,190 label tokens, 864 label types, 35,067 prose tokens (`P` loci), `daiin` = 848.

Reproduction against the branch's published figures — this is the calibration, not a new claim:

| quantity | branch (report 06 / 22) | this parse |
| --- | --- | --- |
| label loci | 1,029 | 1,029 |
| `Lz` / `L0` / `Lf` / `Lc` / `Ls` / `Ln` / `Lt` loci | 299 / 297 / 194 / 40 / 76 / 63 / 47 | identical |
| `Lc` types in prose | 3 / 40 (7.5%) | 3 / 40 (7.5%) |
| `Lf` types in prose | 101 / 196 (51.5%) | 102 / 197 (51.8%) |
| `Ls` types in prose | 48 / 85 (56.5%) | 48 / 85 (56.5%) |
| `daiin` | 848 | 848 |

**A mixture the earlier numbers hid.** 84 of the 1,190 label tokens (7.1%) are single glyphs, and **80 of those 84 "occur in prose"** — trivially, because every single letter is also a prose word. Three of the label pages are letter columns rather than text: f49v (20 tokens, the `f o r y e k s p d` Roman key), f66r (28), f76r (9), f75v (6). Any statistic over "all labels" pools those with real label words and pays for it in the overlap rate. Recomputed on multi-glyph tokens only, the class rates move by at most 2 points, and the biggest mover is `L0`, 0.530 → 0.512:

| class | types in prose, all tokens | multi-glyph only |
| --- | --- | --- |
| Lc | 0.075 | 0.075 |
| Lf | 0.518 | 0.513 |
| Ls | 0.565 | 0.543 |
| Lt | 0.611 | 0.596 |
| Ln | 0.787 | 0.787 |
| Lz | 0.500 | 0.496 |
| L0 | 0.530 | 0.512 |
| La / Lp / Lx | 0.500 / 0.600 / 0.667 | unchanged |

The conclusion does not move. But a "label" that is one letter is not a word. The herbal section's 31 label tokens, for instance, are 20 single Roman letters on f49v, five tokens of plant names on three pages (`ytoail`, `keeredal`, `otaim dam alam`), and six other short tokens. That is the entire herbal label corpus.

---

## 2. Q1 — Does the jar effect generalise?

Widened counts, every subtype × section (`tables/widened_counts.csv`). `rate` is the share of that class's distinct types that occur anywhere in running prose.

| class | section | loci | tokens | types | mean len | types in prose | rate | o- | ot-/ok- | qo- | LM ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lc jar | P | 40 | 40 | 40 | 7.00 | 3 | **0.075** | .525 | .375 | .000 | **2.21** |
| Lf fragment | P | 194 | 210 | 197 | 5.65 | 102 | 0.518 | .495 | .300 | .000 | 1.55 |
| Ls star | A | 76 | 86 | 85 | 5.77 | 48 | 0.565 | .593 | .372 | .012 | 1.33 |
| Lz zodiac | Z | 299 | 350 | 286 | 5.65 | 143 | 0.500 | .677 | .466 | .003 | 1.41 |
| Ln nymph | B | 63 | 65 | 61 | 5.12 | 48 | 0.787 | .554 | .385 | .031 | 1.21 |
| Lt tube | B | 47 | 56 | 54 | 5.66 | 33 | 0.611 | .696 | .464 | .018 | 1.22 |
| L0 astro | A | 39 | 63 | 58 | 5.21 | 30 | 0.517 | .286 | .127 | .000 | 1.64 |
| L0 cosmol. | C | 166 | 211 | 188 | 5.27 | 102 | 0.543 | .540 | .261 | .005 | 1.64 |
| L0 letter cols. | H,T,B | 41 | 35 | 11 | 1.00 | 10 | 0.909\* | — | — | — | — |
| L0 f66r (key?) | T | 49 | 46 | 28 | 2.22 | 21 | 0.750\* | — | — | — | — |
| Lp plant | H | 3 | 5 | 5 | 5.20 | 3 | 0.600 | .200 | .200 | .000 | 2.11 |
| La / Lx | A,C,H,T | 10 | 19 | 19 | — | 11 | 0.579 | — | — | — | 1.37/1.40 |

(LM ratio = character-bigram prose perplexity of that class divided by length-matched held-out prose, section 5. \* inflated by single-glyph tokens: 35 of the 35 letter-column tokens and 28 of f66r's 46 are one character long, and a one-character token is always a prose word.)

**No other class comes near.** Fisher exact, `Lc` against each class on prose presence: `Lf` p = 5.2e-8, `Ls` p = 5.9e-8, `Lz` p = 9.0e-8, `Ln` p = 3.6e-13, `Lt` p = 4.7e-8, `L0` p = 1.2e-8. The lowest rate outside `Lc` is 0.500; `Lc` is 0.075. The gap is 42 points wide, with no class in between.

**Within the same pages.** `Lc` and `Lf` sit on the same twelve page sides, same section, same hand. On those pages: `Lc` 3/40 = 7.5%, `Lf` 75/147 = 51.0%, Fisher p = 1.7e-7. The effect is the class, not the quire, the hand, or the pharma register.

**Three nulls, all passed.** Observed `Lc` rate 0.075.

| null | null mean | null 5–95% | p(null ≤ obs) |
| --- | --- | --- | --- |
| 40 types drawn from all non-`Lc` labels | 0.473 | 0.35–0.60 | < 5e-5 (0 of 20,000 draws) |
| 40 types drawn from non-`Lc` labels, length-matched to the jar words | 0.306 | 0.20–0.42 | < 5e-5 |
| 40 types drawn from `Lf` on the same twelve pages, length-matched | 0.294 | 0.20–0.39 | 5e-5 |

Length matters and does not explain it: the jar words are long (mean 7.0 characters, 25% are 8, 15% are 9; `Lf` mean 5.65), and matching on length drops the expected rate from 0.51 to 0.29. The observed 0.075 is still four times below that.

Folio-stratified c/f shuffle inside each page (5,000 permutations, counts per page fixed): observed difference −0.435, null 0.020 ± 0.085, p < 2e-4. This reproduces the verifier's result by a different route.

**The jar words are morphologically ordinary.** 82.5% of the 40 begin with a proper prefix that is itself a prose word (longest such prefix, length ≥ 3), against 80.8% ± 6.0% for length-matched non-jar labels, p = 0.68. `okaradag`, `okaramy`, `okoldody`, `otorchety` are prose stems plus unusual endings, not alien strings. So the jar effect is a whole-word vocabulary effect sitting on ordinary morphology, which is exactly what a substance name over a prose stem would look like — and also what a scribal invention over prose stems would look like. This does not discriminate between the two.

**Does anything else on any page look like this?** Per-page prose-overlap for all 57 label pages (`json/e1b_page_prose_overlap.json`). Pages with ≥10 label tokens below 0.40: f102v1 (0.111), f72r3 (0.350), f88v (0.357). The first and third are jar pages. The second is a zodiac page, and it is the only non-jar page that gets close. No page anywhere else in the manuscript shows the jar behaviour.

**Verdict on Q1.** The 40-locus result survives as a class-level fact and shrinks to a page-and-class-specific curiosity. It is not a general law of labels, it is not a general law of the pharmaceutical section (`Lf` on the same pages is 51%), and it does not extend to a single other locus class. What generalises is the opposite: labels are prose words.

---

## 3. Q2 — Label vocabulary, or section vocabulary?

Three tests. All at fixed sample sizes, because containment between samples depends on how much of a group's vocabulary the sample covers.

**(a) Containment at k = 30 tokens per side** (`tables/containment_k30.csv`). Mean share of one sample's types found in the other:

| pair type | range |
| --- | --- |
| label ↔ label, same section | 0.124–0.255 |
| label ↔ label, different sections | 0.009–0.083 |
| label ↔ prose | 0.012–0.073 |
| prose ↔ prose, same section | 0.089–0.168 |

(The two single-letter groups, `L0` on the herbal and text-only pages, share 0.32 with each other and nothing with anything else: they are the same Roman alphabet, which is the clearest confirmation that those 35 loci are not Voynichese labels at all.)

Read the middle two rows together: a label set overlaps another label set in a *different* section no more than it overlaps prose. There is no label-internal vocabulary that crosses sections. At k = 100 (`tables/containment_k100.csv`) the same ordering holds, but that matrix's diagonal is inflated for small groups (a 100-token sample nearly exhausts a 150-token group), so only the k = 30 matrix is used for the claim.

**(b) Label-only strings are one-offs.** 473 label types never occur in prose. Of those, **8 (1.7%)** occur in a second section. Of the 391 label types that do occur in prose, 99 (25.3%) occur in a second section. A hidden label vocabulary shared across sections would have to be built out of the prose-attested types, which is another way of saying it is the prose vocabulary.

**(c) Which prose words do labels use?** 43.9% of multi-glyph label tokens never occur in prose. Conditional on length:

| | top-100 share | median prose frequency | absent from prose |
| --- | --- | --- | --- |
| label tokens (multi-glyph) | 15.7% | 1 | 43.9% |
| running prose tokens | 44.7% | 41 | 0% |
| prose types, length-matched to the labels | 2.1% | 1 | 0% |

Labels avoid the commonest words relative to running text, and prefer the commoner part of the long-word vocabulary relative to rare long prose types. Both statements are true and they point the same way: labels sample the middle of the prose vocabulary at longer lengths.

**(d) Do labels carry their section's register?** Per-section prose character-bigram models, equal 700-token training sets, 20 resamples. Each label type is assigned to the section whose prose model likes it best.

* label types assigned to their own section: **169 / 515 = 32.8%**
* null (section labels permuted among types): 22.3% ± 1.6%, p < 0.001
* prose types put through the same procedure: **35.8%**

So labels carry their section's register at essentially the same strength prose does. Section membership is a real predictor of a label's string; being a label is a real predictor of its form. Neither is a separate vocabulary.

**Verdict on Q2.** The split is label versus prose, and it is a register split: `o-`/`ot-`/`ok-` initial, no `q-`, longer words, near-total type diversity, drawn from the prose vocabulary with the commonest words filtered out. The section signal inside labels is the same size as the section signal inside prose, so it is not a label-specific effect either.

---

## 4. Q3 — Zodiac and astronomical labels against the rest

**The 67.7% is exact and it is a label effect, not a zodiac effect.** `Lz` `o-` share: 237/350 = 0.677, the branch's figure to the digit. But **the twelve zodiac pages carry no prose at all** — zero `P` loci — so there is no zodiac prose to compare with, and the number cannot be a zodiac-register artefact of running text. Prose `o-` share is flat across every section that has prose: A 22.2%, B 21.2%, C 21.8%, P 21.6%, χ² p = 0.95. Labels are elevated above their own section's prose in every section: +24.4 points (A), +28.4 (P), +32.3 (C), +38.6 (B).

**But the zodiac increment is real at page level.** Zodiac label pages (12) mean `o-` share 0.676 against 0.511 for the other 34 label pages, Mann-Whitney p = 0.009; against the 14 pharma pages (0.500), p = 0.006. Per-page zodiac values run 0.50–0.84. This replaces the inconclusive page-bootstrap χ² in `json/e4_section_register.json`, which resamples pages with replacement and is biased upward; the rank test on page-level shares is the defensible version.

**Astronomical versus zodiac.** Star labels (`Ls`, 86 tokens) are at 0.593 `o-`; the untyped labels on the same five astronomical pages (`L0`, 63 tokens) are at 0.286. That contrast is significant on its own (Fisher p = 2.4e-4) but is confounded with page: the `L0` labels sit on f67r2 and f67v1, the star labels on f68r1–f68r3. On f67r2, the one page carrying both, the two classes still differ (within-page permutation p = 0.0065, section 6). One page, one contrast, recorded as a lead.

**Herbal has no labels to compare.** 129 herbal pages, 6 with any label locus, and the entire herbal label material is 3 plant-name strings (`ytoail`, `keeredal`, `otaim dam alam`, 5 tokens) plus 26 single Roman letters on f49v. The requested herbal-versus-zodiac label comparison cannot be made; there is no herbal label corpus. What can be said is that the `o-` elevation is present in every section that has real labels and absent from every section's prose.

**`q-` is suppressed in every label class** (0.0–3.1%, prose 14.8%), including the astro labels whose `o-` share is low. That is a label-wide property, not a zodiac property.

---

## 5. Q4 — Does position predict the string?

**What "position" can mean here.** The transcription carries no x/y coordinates. What it carries is locus ordinal in reading order, block structure (which label follows which), the subtype (which drawn object the label sits beside), and the qualifier character. Page images are not in the repo and I did not fetch them, per the assignment; the crops in `exhibits/` cover six pages. So this section tests the positional proxies that exist and says plainly what it cannot test.

| test | statistic | null | p |
| --- | --- | --- | --- |
| within-page ordinal vs word length | mean Spearman ρ = 0.003 (43 pages) | ±0.041 | 0.93 |
| within-page ordinal vs `o-` initial | ρ = 0.029 (44 pages) | ±0.040 | 0.46 |
| within-page ordinal vs `ot-`/`ok-` | ρ = −0.016 (43 pages) | ±0.041 | 0.69 |
| adjacent labels in reading order, all classes | cos 0.2089 (49 pages) | 0.2001 | 0.37 |
| zodiac: k-th label on one page vs k-th on another | cos 0.2233 (66 page pairs) | 0.2157 | 0.38 |
| pharma: jar label vs its own row's fragments | cos 0.1587 (32 rows) | 0.1504 ± 0.013 | 0.25 |
| pharma: fragments within a row vs across rows | cos 0.1700 (29 rows) | 0.1651 | 0.40 |
| pharma: row index vs jar-label length | ρ = 0.045 | — | 0.81 |
| `Lc` vs `Lf` nearest-centroid on character bigrams | accuracy 0.543 (199 tokens) | 0.505 ± 0.088 | 0.35 |
| `Lc` within-page clustering, all 12 pages | cos 0.1694 | 0.1484 ± 0.018 | 0.13 |

The zodiac test is the one worth describing: if the labels were a fixed sequence of names (thirty decans, say), the k-th label on one zodiac page would resemble the k-th on another. Across 66 page pairs it does not (41 of 66 pairs above their shuffled null, mean excess 0.008 cosine). The labels are not a fixed list in a fixed order.

**The one positive.** Pooled within-page subtype discrimination across the 18 pages that carry two label subtypes: 11 of 18 pages positive, Fisher combined p = 0.0036. It is carried by f66r (`L0` vs `Lx`, where `Lx` is 7 tokens) and f67r2 (`L0` vs `Ls`). On the eleven pharmaceutical pages, where `Lc` vs `Lf` is the contrast the whole jar result rests on, 4 of 11 are positive and none reaches p < 0.03. So: no usable relation-to-drawn-object mapping, one page worth a follow-up with images.

**A correction to the branch's own explanation of the `qo-` deficit.** The peer brief explains the absence of `qo-` in labels as sandhi: labels have no preceding `-y` word, so the sandhi rule does not fire. On this corpus the arithmetic does not support that as the mechanism. Prose `qo-` rate is 26.9% after a `-y` word and 7.0% after a non-`-y` word. Labels are at 0.9%. Before a label block the preceding prose word ends in `-y` 47.4% of the time — so the context is not systematically non-`-y` — and `qo-` appears 0 of 54 times after `-y` and 1 of 60 times after non-`-y`. Labels suppress `qo-` regardless of context. The sandhi story is at best a partial account; the honest description is that `q-` is a prose-position property that labels never carry.

---

## 6. Cross-transcription check (ZL3b vs IT2a)

882 label loci are shared by the two transcriptions; **273 of them (30.9%) have a different reading**, matching the earlier lane's 29.8%. Examples: f100r.11 `sofam`/`sofal`, f100v.6 `oraro`/`osaro`, f101v.13 `oraeep`/`or?`.

Every headline rate recomputed on IT2a with IT2a's own prose:

| class | types in prose, ZL3b | types in prose, IT2a | `o-` share, ZL3b | `o-` share, IT2a |
| --- | --- | --- | --- | --- |
| Lc jar | 3/40 = 0.075 | 7/40 = 0.175 | .525 | .450 |
| Lf fragment | 0.518 | 0.515 | .495 | .491 |
| Lz zodiac | 0.500 | 0.505 | .677 | .657 |
| Ls star | 0.565 | 0.519 | .593 | .585 |
| Ln nymph | 0.787 | 0.762 | .554 | .544 |
| Lt tube | 0.611 | 0.596 | .696 | .691 |

The class gap replicates on IT2a: `Lc` 0.175 against `Lf` 0.547, Fisher p = 2.8e-5. The **absolute** jar rate does not: 7.5% on ZL3b, 17.5% on IT2a. So the finding is "jars are 40 points below every other label class", not "3 of 40".

One limit the widening exposes: IT2a annotates 883 label loci against ZL3b's 1,029, and only 158 `L0` against 297. The label annotation itself is transcription-dependent, so the widened net is a ZL3b net; IT2a can check the rates, not the counts.

---

## 7. What this changes

1. **The 40-locus result survives, as a class-level fact.** It is the only label class whose words are not the prose vocabulary, it survives length matching, within-page contrast, folio shuffling, a second transcription and an independent language-model metric (2.21× prose perplexity, the only class above 2×).
2. **It does not become a law.** Nothing else in the manuscript's 1,029 label loci behaves that way, including the fragment labels on the same twelve page sides.
3. **Corrected: the label corpus is a mixture.** 84 of 1,190 label tokens are single glyphs, three label pages are Roman letter columns rather than text, and 80 of the 84 single letters count as prose words by construction. On multi-glyph tokens only, `L0` overlaps prose at 0.512 rather than 0.530; no conclusion moves, but the letter columns should not be quoted as label vocabulary.
4. **Corrected: sandhi does not explain the `qo-` deficit in labels.** Labels suppress `q-` even when the preceding word ends in `-y` (0 of 54).
5. **Added: the zodiac's `o-` elevation is real at page level** (p = 0.009) and cannot be a prose-register effect, because zodiac pages have no prose. It is a label effect plus a zodiac increment.
6. **Nothing in position predicts a string.** Nine positional tests, nine nulls, one single-page exception.

## 8. What is still open, and what I could not test

* **The drawings.** Per-item class (which fragment is which shape) needs the images. The `exhibits/` crops cover six pages; the assignment says not to fetch more. On f99v the crops do confirm the structure the whole result rests on: four jars, one painted inscription on each jar body, and a separate column of fragment labels beside the plant parts — so `Lc` versus `Lf` is an object distinction, not a transcriber's artefact. That is a second reader for one page, not a shape classification for 194 fragments.
* **Real position.** Ordinal in reading order is not position on the page. A genuine spatial test (label near top vs bottom, left vs right, distance to the drawn object) needs coordinates, which the transcription does not carry.
* **`f72r3`.** 40 label tokens, 35% prose overlap, the lowest non-jar page in the manuscript. One page, unexplained.
* **`f67r2`.** The only page where star labels and untyped labels coexist, and they differ (p = 0.0065). One page.
* **The stem-sharing lead.** Adjacent jar labels on the four pages with four or more jars are more alike than a within-page shuffle (p ≈ 0), but the general within-page clustering test on all twelve pages is p = 0.13. I record it and do not claim it.

## 9. Files

```
wave4/
├── README.md                 # this report
├── ivtff.py                  # parser (independent re-implementation)
├── labels_widen.py           # every experiment; run: python3 labels_widen.py all
├── json/                     # one JSON per experiment, raw numbers
│   ├── e1_widened_counts.json          e1b_page_prose_overlap.json
│   ├── e2_jar_generalisation.json
│   ├── e3_vocabulary_split.json
│   ├── e4_section_register.json
│   ├── e5_position_tests.json
│   ├── e6_cross_transcription.json
│   └── e7_prose_lm.json
└── tables/
    ├── widened_counts.csv    # class × section, all metrics
    ├── jar_words.csv         # the 40 jar words: length, in-prose, frequency, LM perplexity
    ├── containment_k30.csv   containment_k100.csv
    └── page_o_shares.csv     # per-page o- share, the clustered zodiac test
```

Seeds are fixed (`numpy.random.default_rng(20261230)`), so every p-value in the JSON is reproducible. Runtime for `all`: about 3 minutes, dominated by the permutation tests in `e3` and `e5`.
