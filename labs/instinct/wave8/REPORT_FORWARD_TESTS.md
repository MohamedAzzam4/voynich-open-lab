# Wave 23 lane: forward tests of the three cipher families that survived the record

**Instinct lab, 30 December 2026. English. Descriptive and negative results only: nothing here reads the text.**

This lane takes the four untested targets the prior-work survey ranked highest for it and runs the two that fit one instrument: the **Hebrew anagram hypothesis of Hauer and Kondrak (2016)**, run *forward* (Zandbergen's named test), the **abbreviated-Latin** explanation, and a structural test of the **Naibbe cipher** (Greshko 2025). The Naibbe *inversion* the survey asks for is not attempted: its six tables are printed as images in the publisher's HTML and the fetched text carries no table contents, so the cipher cannot be rebuilt from what I could read. What I did instead is test the **mechanism** of Naibbe with the manuscript's own affix inventory standing in for its codebook, which is enough to decide the positional laws.

All criteria below were fixed before the numbers were computed, and every candidate is scored against the manuscript on the same code.

---

## Bottom line

1. **The Hebrew hypothesis fails when run forward, on two counts and by wide margins.** With a per-type anagram (the variant that preserves word identity), the inventory lands almost exactly on the manuscript's — Mishnah gives 8,058 types against the manuscript's 8,210 — but its conditional entropy is **3.96 bits against the manuscript's 2.155**, a gap of **1.8 bits**. A substitution cipher is a function of its plaintext: a relabeling cannot change that number, and a 35-symbol homophonic map moves it by a tenth of a bit, to 3.90 in my run.
2. **The anagram-invariant repeat structure also fails.** 40.4% of manuscript tokens contain a repeated symbol; Hebrew gives 19.7% (Mishnah) and 24.7% (Tanach). A bijective map preserves that fraction exactly, and the manuscript has it *higher* than a 22-letter language despite using 32 glyphs, which is the wrong direction.
3. **The only map that closes the entropy gap is lossy, and then the inventory dies.** Merging Hebrew's letters into *k* classes brings the conditional entropy down, but it takes the type count with it: at the Mishnah, k=5 gives 2.28 bits with a type-token ratio of 0.129, and k=4 gives 1.95 bits with 0.051. To match the manuscript's 0.211 you need k=6, where the entropy is still **0.39 bits too high**; to match its repeat structure you need k≈11, where the entropy is 1.17 bits too high; to match its entropy you need k=4, where the inventory is a quarter of the manuscript's. **No single merge level of anagrammed Hebrew reaches the manuscript on all three.** The same three targets sit at k≈27, k=3 and k=5 for Latin, Italian and German.
4. **Abbreviated Latin fixes the other side of the problem and none of this one.** With a medieval abbreviation layer at p=0.9, Columella gives TTR 0.273, mean word length **4.92 against the manuscript's 4.97**, word-length distance **0.111**, and a pair trace of **1.08, the manuscript's own value**. Its conditional entropy stays at **3.41 against 2.155**.
5. **The Naibbe mechanism cannot produce the positional laws.** In a surrogate built with the manuscript's own word and affix inventory, six tables drawn 5:2:2:2:1:1 per letter, and 50/50 respacing: line-final `-am` reads **0.157** against the manuscript's **0.724**, the `-y`→`qo-` sandhi lift reads **1.00** against **1.80**, and gallows are **21.8% line-initial against 21.2% interior** where the manuscript has **16.9% against 8.3%**. Nothing in the cipher looks at the line, so no codebook can change this; only an added line-planning layer could, and that is not in the published cipher.
6. **The published word-pair trace does not reproduce in my hands.** On my implementation the manuscript reads 1.08 and ten plaintexts read 1.05–1.61, so the manuscript sits *inside* the plaintext range rather than at half the weakest. I am not claiming the published result is wrong — my statistic is my own and is probably less sensitive — but I cannot use it as evidence, and nothing below depends on it.
7. **What the three surviving families now look like.** Letter-level codes of every language tested (Latin, Italian, German, Hebrew, Arabic) are excluded by the manuscript's own entropy budget, not by a failed search: their plaintexts carry 3.1–3.6 bits per symbol where the manuscript carries 2.16, and a cipher cannot remove information without becoming non-invertible. Abbreviation explains the vocabulary, the word lengths and the repetition, and leaves the entropy. The Naibbe structure explains the glyph grammar by borrowing it, and leaves every positional law.

---

## 1. Sources, verified before use

| source | what I read | what it gave |
|---|---|---|
| Zhang & Sheng, arXiv 2610.34499v2 (fetched 30 Dec 2026) | abstract, §1–2, the four contributions, the word-pair trace and its calibration on 28 texts in 16 languages | the definition of the trace ("pairs that share lines in one half also share in the other, against words shuffled within pages"), the two-key nomenclator as the last surviving family, and the claim that abbreviated Latin is the one plaintext whose pairs recur weakly |
| Rozanova & Temerev, arXiv 2608.17096 | abstract and method summary | the unit conventions that move the entropy numbers (collapse of `ch`, `sh`, `cth`, `iin`, `in`, `ee`), and 2.7 bits conditional entropy for Voynichese against ~3.5 for Latin, Italian, English |
| Hauer & Kondrak, TACL 2016 (Q16-1006) | abstract and method as described by Zandbergen | the pipeline: per-word anagram, then a substitution over a 35-symbol Currier alphabet; 43 Currier-B pages, 17,597 words; the authors' own caveat that the result may be "artifacts of the combinatorial power of anagramming" |
| Zandbergen, voynich.nu/misc/misc_01.html | full page | the two decisive criticisms: the fit is on Currier B while the "translation" is of f1r (Currier A), and **nobody ran the procedure forward on a real Hebrew text** |
| Greshko, Cryptologia 2025 | §2.1–2.4 in full, §3 headings | the cipher's structure: strip and respace the plaintext into ~50/50 unigrams and bigrams, six tables (α, β1–β3, γ1–γ2) drawn at 5:2:2:2:1:1 per letter, each table mapping a unigram to a whole Voynich word and a bigram's first and second letters to a prefix and a suffix; tables populated from the manuscript's own 138 commonest affixes |

The Naibbe tables themselves are images in the HTML and are not in the fetched text; the surrogate below therefore tests the mechanism, not Greshko's codebook.

## 2. Instrument

**Corpus.** ZL3b-n.txt v3b (13/05/2025), parsed here with the repo's parse rule: `<->` and `<~>` as separators, `{...}` stripped, remaining inline tags dropped, greedy EVA glyph tokenisation. My parse gives **38,991 tokens, 8,210 types, `daiin` 850**, against the repo's canonical 38,982 / 8,163 / 849 — a 0.02% deviation that does not move any statistic below (my full-scope repeated-4-gram count is 19, the repo's number). The single-glyph f57v band line is excluded.

**Plaintexts.** All already in the repo, so no fetch was needed: Pliny *Naturalis Historia*, Columella, Augustine, Italian recipe books, Dante, two German corpora, the Quran plain text, Genesis, and two Hebrew corpora I fetched from Sefaria on 30 Dec 2026 — the Tanach (11 books, 119,468 tokens) and the Mishnah (8 tractates, 36,375 tokens). Each is cut or cycled to 38,991 tokens, wrapped into lines sampled from the manuscript's own line-length sequence, and cut into pages of 24 lines, so the positional statistics are computed under the manuscript's layout.

**Statistics (fixed before results).**
- **H2**: conditional entropy of a glyph given the previous glyph, with `^` and `$` boundary symbols, in bits per glyph.
- **TTR**: distinct types / tokens at matched token count.
- **Repeat fraction**: share of tokens containing at least one repeated symbol. This is *invariant* under anagram plus any bijective relabelling, which is what makes it a test of the Hauer–Kondrak family rather than a stylistic description.
- **Word-length TVD**: total-variation distance of the token-level word-length distribution from the manuscript's.
- **Pair trace**: for word-type pairs sharing a line in the first half of the book, the share that also share a line in the second half, over the same quantity after tokens are shuffled within pages (5 shuffles). Reported as observed/null.
- **Line-final rates, sandhi lift, gallows at line start** — the repo's own definitions, recomputed on every candidate.

**Decision rule (fixed in advance).** A family counts as *live* only if a member reaches the manuscript's H2 within 0.2 bits **and** its TTR within 0.02 **and** its repeat fraction within 0.05. Anything else is a negative for that family, reported with the size of the miss.

## 3. Baselines

Manuscript (ZL3b, this parse): 38,991 tokens, 8,210 types, TTR 0.211, H1 3.865, **H2 2.155**, mean word length 4.97 glyphs, repeat fraction **0.404**, pair trace 1.08 (obs 0.141, null 0.131).

Under the collapsed convention the survey warns about (`ch`/`sh`/`cth`/`ckh`/`cph`/`cfh`/`iin`/`in`/`ee` as single symbols): H1 3.96, **H2 2.42**, mean length 4.06. The gap to natural language survives the convention, so every comparison below is quoted in the EVA convention with the collapsed value beside it where it matters.

Currier split (per-page `$L`): A 11,602 tokens, TTR 0.293, H2 2.171; B 24,071 tokens, TTR 0.213, H2 2.023.

**Second witness.** IT2a (Takahashi), parsed with the same code: 37,886 tokens, 8,078 types, TTR 0.213, **H2 2.151**, mean word length 5.06, **repeat fraction 0.415**. Every manuscript-side number this report rests on holds across the two witnesses to within 0.004 in H2 (2.155 / 2.151) and 0.011 in the repeat fraction (0.404 / 0.415), so the gaps reported below are not a property of one transcription.

| corpus (38,991 tokens) | types | TTR | H2 | mean len | wl TVD | repeat | pair |
|---|---:|---:|---:|---:|---:|---:|---:|
| **manuscript** | **8,210** | **0.211** | **2.155** | **4.97** | — | **0.404** | **1.08** |
| Hebrew, Tanach | 11,259 | 0.289 | 3.58 | 4.41 | 0.243 | 0.247 | 1.15 |
| Hebrew, Mishnah | 8,116 | 0.208 | 3.54 | 4.07 | 0.306 | 0.197 | 1.61 |
| Arabic, Quran | 8,928 | 0.229 | 3.48 | 4.26 | 0.250 | — | 1.22 |
| Latin, Pliny | 13,805 | 0.354 | 3.42 | 5.95 | 0.263 | 0.519 | 1.13 |
| Latin, Columella | 11,787 | 0.302 | 3.32 | 5.97 | 0.279 | — | 1.08 |
| Latin, Augustine | 10,142 | 0.260 | 3.30 | 5.30 | 0.297 | — | 1.16 |
| Italian, recipes | 6,045 | 0.155 | 3.12 | 4.83 | 0.300 | 0.452 | 1.08 |
| Italian, Dante | 8,664 | 0.222 | 3.19 | 4.62 | 0.317 | — | 1.05 |
| German, recipes | 3,920 | 0.101 | 3.19 | 5.67 | 0.307 | — | 1.46 |
| German, pharmacopoeia | 9,752 | 0.250 | 3.42 | 5.69 | 0.344 | — | 1.16 |

The Mishnah is the closest inventory match in the set (8,116 types against 8,210) and the closest register: a technical, repetitive, largely non-narrative Hebrew corpus. It is the fair test case for Hebrew, and it is the one used below.

## 4. Test 1 — Hauer and Kondrak, run forward

**Pipeline as published.** Per-word anagram, then substitution onto a 35-symbol cipher alphabet; fit on 43 Currier-B pages (17,597 words). Run forward: take real Hebrew, anagram each word, apply the substitution, and ask whether the result lands inside the manuscript's ranges.

| variant (38,991 tokens) | types | TTR | H2 | repeat |
|---|---:|---:|---:|---:|
| Tanach, plain | 11,259 | 0.289 | 3.584 | 0.247 |
| Tanach, per-type anagram (deterministic, word identity kept) | 11,140 | 0.286 | **4.004** | 0.247 |
| Tanach, anagram per occurrence | 25,171 | 0.646 | 4.029 | 0.247 |
| Tanach, anagram + 35-symbol homophonic map | 27,446 | 0.704 | 3.90 | — |
| Mishnah, plain | 8,116 | 0.208 | 3.544 | 0.197 |
| **Mishnah, per-type anagram** | **8,058** | **0.207** | **3.962** | 0.197 |
| manuscript | 8,210 | 0.211 | 2.155 | 0.404 |

Three things are settled by this table.

- **Inventory is not the problem.** A per-type anagram of the Mishnah gives 8,058 types against 8,210: the hypothesis can have the manuscript's vocabulary size for free. (An anagram drawn per *occurrence* cannot: it inflates types to 25,171, more than three times the manuscript's. Only the deterministic reading survives the inventory, and as the published model is described the transposition is drawn per word token rather than per type, which is the harsher of the two for this statistic.)
- **Entropy is the problem, and it is not close.** 3.96 against 2.155. An anagram raises conditional entropy rather than lowering it (3.544 → 3.962) because it destroys the within-word order that a language model exploits; the substitution then preserves the number (a bijection is a relabelling) or moves it by a tenth of a bit (3.90 for a 35-symbol proportional homophonic allocation).
- **Repeat structure is a second, independent failure.** 19.7% of Mishnah tokens contain a repeated letter against 40.4% of manuscript tokens, and a bijective map preserves that fraction exactly.

**The merge frontier.** If the substitution is allowed to be lossy — several Hebrew letters onto one cipher symbol, which is what a 35-symbol alphabet *smaller* than the plaintext's distinctions would force — the entropy falls. Greedy maximum-H2 merging, three targets:

| target | level that hits it | H2 there | TTR there | repeat there |
|---|---:|---:|---:|---:|
| repeat = 0.404 | k = 11 | 3.321 | 0.457 | 0.421 |
| TTR = 0.211 | k = 6 | **2.546** | 0.209 | 0.733 |
| H2 = 2.155 | k = 4 | 1.953 | 0.051 | 0.870 |

**No single k reaches two of the three, let alone all three.** At the level that matches the inventory exactly (k=6, TTR 0.209), the entropy is 0.39 bits too high. At the level that matches the entropy (k=4, H2 1.953), the inventory is 1,985 types, 24% of the manuscript's 8,210 and a TTR of 0.051. The same pattern holds for every language tested, at k≈26–28 (repeat), k=3 (TTR) and k=5 (H2): Latin Pliny, Columella, Italian recipes and German pharmacopoeia all sit on the same frontier, so this is a property of the manuscript's position, not of Hebrew.

**Resampling.** A page-level bootstrap of the manuscript (60 resamples) puts H2 at 2.127–2.181 and the repeat fraction at 0.391–0.416, so the gaps quoted here (0.39 to 1.8 bits; 0.16 to 0.21 in repeat fraction) are far outside sampling noise. (The same bootstrap understates TTR, 0.143–0.165 against 0.211, because resampling pages duplicates them; it is not quoted as a TTR interval.)

**Currier-B size check.** At Hauer and Kondrak's own scale (24,071 tokens, Hebrew cut to match): per-type anagram H2 4.004, TTR 0.676; the merge level that matches Currier B's TTR (0.213) is k=5, where H2 reads 2.283 against B's 2.023 — 0.26 bits too high. The conclusion is unchanged at their size.

**Verdict.** Hebrew as the source language, run forward, lands on the manuscript's inventory and misses its conditional entropy by 1.8 bits and its repeat structure by a factor of two; the only map that closes either gap destroys the other. The hypothesis is falsified as stated. What survives is the weaker statement Hauer and Kondrak themselves make — that anagramming plus a language model can produce Voynich-shaped syllables from Hebrew — which is a property of the method, not evidence about the manuscript.

## 5. Test 2 — abbreviated Latin

The 2026 paper's one surviving plaintext-side explanation is a word code of **abbreviated Latin**: abbreviation multiplies word forms, so word pairs recur weakly, and the trace falls toward the manuscript's. That is testable on the length and vocabulary side, which the paper does not report.

Abbreviation layer applied here (a documented subset of brachigraphy): suspension of final `-m`, `-que`→`q`, `-bus`→`b`, `-rum`/`-ris`→`r`, `-tis`/`-tur`→`t`, `-ur` dropped, a set of common contractions (`est`, `autem`, `enim`, `quod`, `per`, `pro`, `prae`, `sed`), and suspension of words of eight letters or more; applied per token with probability p so that both full and abbreviated forms occur, as in a real manuscript.

| corpus (38,991 tokens) | types | TTR | H2 | mean len | wl TVD | pair |
|---|---:|---:|---:|---:|---:|---:|
| manuscript | 8,210 | 0.211 | 2.155 | 4.97 | — | 1.08 |
| Pliny, p=0.3 | 14,440 | 0.370 | 3.46 | 5.62 | 0.196 | 1.11 |
| Pliny, p=0.9 | 12,814 | 0.329 | 3.50 | **4.97** | **0.084** | 1.12 |
| Columella, p=0.3 | 12,518 | 0.321 | 3.37 | 5.61 | 0.216 | 1.07 |
| **Columella, p=0.9** | 10,629 | 0.273 | 3.41 | **4.92** | **0.111** | **1.08** |
| Augustine, p=0.9 | 9,157 | 0.235 | 3.36 | 4.45 | 0.212 | 1.15 |

Abbreviation does exactly what the paper says it does on the length side: mean word length falls from 5.97 to 4.92 and the word-length distribution moves from TVD 0.279 to 0.111. On my pair statistic it changes nothing (Columella 1.08 before and 1.07–1.08 after), which is the one place my measurement disagrees with the paper's — see §7.

It does nothing to the entropy: 3.41 against 2.155, a gap of **1.26 bits**. Abbreviating a text shortens its words; it does not make the next symbol more predictable. A letter-level code of abbreviated Latin is still a letter-level code, and inherits the same impossibility as every other one.

## 6. Test 3 — the Naibbe mechanism

Greshko's cipher is the strongest published *generator*: a verbose homophonic substitution that encrypts Latin and Italian into text he reports as Voynich-like on many measures at once. Its inversion needs the six printed tables, which the fetched text does not carry, so I tested the mechanism instead: six tables, three states per letter (unigram word, bigram prefix, bigram suffix), tables drawn per letter at 5:2:2:2:1:1, plaintext respaced 50/50 into unigrams and bigrams, and **codes drawn from the manuscript's own word list and its 400 commonest prefixes and suffixes** — which is how Greshko populates his tables (the 138 commonest VMS affixes). This is a surrogate, not his codebook; it is enough for the positional laws because those depend on the cipher's *structure*, not on which affix sits in which cell.

| measure | manuscript | Naibbe surrogate, Columella | Naibbe surrogate, Italian recipes |
|---|---:|---:|---:|
| tokens | 38,991 | 34,647 | 34,733 |
| types (TTR) | 8,210 (0.211) | 4,927 (0.142) | 4,784 (0.138) |
| H1 / H2 | 3.865 / **2.155** | 3.932 / **2.861** | 3.927 / **2.835** |
| mean word length | 4.97 | 5.29 | 5.34 |
| line-final `-am` | **0.724** | 0.157 | 0.150 |
| line-final `-ry` | **0.693** | 0.170 | 0.123 |
| line-final `-om` | **0.586** | 0.126 | 0.112 |
| line-final `-an` | **0.402** | 0.119 | 0.124 |
| `-y`→`qo-` sandhi lift | **1.80** | 1.00 | 0.96 |
| gallows, line-initial vs interior | **16.9% / 8.3%** | 21.8% / 21.2% | 21.9% / 22.6% |
| repeat fraction | 0.404 | 0.497 | 0.502 |
| pair trace | 1.08 | 1.00 | 1.00 |

Two readings, kept separate.

- **The positional laws are structurally out of reach, and this is not an artifact of my codebook.** Table selection is a per-letter card draw and respacing is a die roll; nothing in the cipher consults the line. So line-final endings must appear at their base rate, which is what the surrogate measures (0.15 for `-am` against a 0.142 line-final baseline, against the manuscript's 0.724), the sandhi must be flat (1.00 against 1.80), and line-initial gallows must equal interior gallows (21.8% against 21.2%, where the manuscript doubles from 8.3% to 16.9%). Any codebook inserted into this structure gives the same answer. To reproduce the manuscript's line-final system the cipher would need a line-planning layer — a scribe choosing respacing to place particular affixes at the line edge — and that layer is not in the published cipher.
- **The entropy result is suggestive, not decisive.** The surrogate reads 2.86 bits, well below a plain letter cipher's 3.3–3.5 and 0.7 above the manuscript's. That is what the mechanism predicts: because the code units are the manuscript's own affixes, the ciphertext inherits the manuscript's glyph grammar by construction. Greshko's rank-matched tables could plausibly close part of the remaining 0.7 bits; I cannot say without them. What can be said is that **the cipher's success at reproducing glyph statistics is inherited from its codebook, not generated by it**, which is also why it is an encryption result rather than evidence about the manuscript.

## 7. Test 4 — the word-pair trace, reimplemented

The 2026 paper's central new instrument is a trace that needs no decipherment: pairs of words that share lines in one half of the book share lines in the other half more than words shuffled within pages do, and the manuscript shows it at half the strength of the weakest of 28 texts in 16 languages.

My implementation follows their description (half split, pairs sharing a line, null by shuffling tokens within pages, five shuffles) and does **not** reproduce the separation:

| corpus | observed | null | ratio |
|---|---:|---:|---:|
| manuscript | 0.141 | 0.131 | **1.08** |
| Hebrew, Tanach | 0.043 | 0.037 | 1.15 |
| Hebrew, Mishnah | 0.165 | 0.103 | 1.61 |
| Latin, Columella | 0.082 | 0.076 | 1.08 |
| Latin, Pliny | 0.046 | 0.041 | 1.13 |
| Italian, recipes | 0.197 | 0.182 | 1.08 |
| Italian, Dante | 0.111 | 0.106 | 1.05 |
| German, recipes | 0.409 | 0.279 | 1.46 |

The manuscript sits inside the plaintext range on my ratio, and abbreviation does not move it (§5). Either their statistic is materially more sensitive than the description allows for — a degree-preserving null, a pair-frequency weighting, a different half split — or my reimplementation is too coarse. **I am not claiming their result is wrong.** I am recording that it did not reproduce here, that no number in this report depends on it, and that anyone quoting it should quote it from their code.

## 8. What this changes in the record

- **The Hebrew family is closed on the forward test.** Not "we could not crack it": the encrypting direction lands on the manuscript's inventory (8,058 against 8,210 types) and misses its conditional entropy by 1.8 bits and its repeat structure by a factor of two, and the merge frontier shows the three targets are reachable only at incompatible key sizes. This is the test Zandbergen named in 2019 and the survey found nobody had run.
- **Abbreviation is a real partial explanation, and its boundary is now measured.** It reaches the manuscript's mean word length (4.92 vs 4.97), its word-length distribution (TVD 0.111) and, on my statistic, its pair trace exactly (1.08). It leaves a 1.26-bit entropy gap. Any future statement that abbreviated Latin explains the text should carry that boundary.
- **The Naibbe structure is excluded by the positional laws, not by its own failures.** Greshko lists type diversity and long-range correlations as the cipher's limits. The line-final system, the sandhi and the line-initial gallows are a third and sharper limit, and unlike his two it cannot be fixed by a better table: the cipher has no line state.
- **A new invariant worth carrying: the repeat fraction.** 40.4% of manuscript tokens contain a repeated symbol. That fraction is preserved exactly by any anagram plus bijection and can only rise under a lossy merge, so it separates the families without a solver, and it points the opposite way from the entropy: the manuscript repeats symbols *more* than Hebrew and *less* than Latin or Italian.

## 9. Limits

- The manuscript side is computed on ZL3b and checked on IT2a (§3): H2 2.155 / 2.151 and repeat 0.404 / 0.415 across the two witnesses, so the gaps reported here are not a transcription artifact. The plaintext side has no second transcription to check against.
- My parse differs from the repo's canonical one by 9 tokens and 47 types (38,991 / 8,210 / 850 against 38,982 / 8,163 / 849). H2 is my own convention (glyph-level, boundary symbols), which is why it reads 2.155 where the repo records 2.277; every comparison in this report is computed with one code, so the gaps are the quantities to read, not the absolute values.
- The Hebrew corpora are the Tanach and the Mishnah, not a 15th-century Hebrew technical text. The Mishnah is the closest register available to me and is the case used for the decisive comparison.
- The anagram is modelled two ways (per type and per occurrence) because the published model is ambiguous at that point; both are reported.
- The Naibbe surrogate uses the manuscript's own inventory to populate its tables, which favours the cipher on every glyph statistic and cannot affect the positional laws.
- Line wrapping of plaintexts is sampled from the manuscript's line lengths; a different layout would move the positional numbers for the plaintexts, not for the manuscript.
- Not attempted: the two-key nomenclator with a miscopy rate capped by a stemmatic ceiling (it is a word-level code, so the letter-level entropy bound does not touch it, and it needs a miscopy model I do not have); the Naibbe inversion (needs the printed tables); the single-hand restatement of the laws; the directionality replication.

## 10. Files

All in the lane workspace, `w23/`:

- `REPORT_FORWARD_TESTS.md` — this report.
- `core.py`, `parse.py` — parser and the statistics (H1, H2, TTR, word length, repeat fraction, pair trace, line-final, sandhi, gallows).
- `e1.py`, `e1b.py`, `final.py`, `final2.py`, `final3.py`, `final4.py`, `final5.py` — baselines, the Hebrew forward test, the merge frontier, the per-type anagram variant.
- `e2.py` — abbreviated Latin.
- `e4_naibbe.py` — the Naibbe mechanism surrogate.
- `invariants.py` — the repeat-fraction invariants.
- `currier.py` — the A/B split.
- Result JSON: `e1_plain.json`, `e1b_merge.json`, `e2_abbrev.json`, `final_part1.json`, `final_part2.json`, `final3_curve.json`, `final5_typeanagram.json`, `e4_naibbe.json`, `invariants.json`, `currier.json`.
- `hebrew_tanach.txt`, `hebrew_mishnah.txt` — fetched from Sefaria 30 Dec 2026, niqqud stripped at load.

Reproduction: `python3 final.py; python3 final2.py; python3 final3.py; python3 final4.py; python3 final5.py; python3 e2.py; python3 e4_naibbe.py` (python3 + numpy not required; standard library only, about 60 s total).
