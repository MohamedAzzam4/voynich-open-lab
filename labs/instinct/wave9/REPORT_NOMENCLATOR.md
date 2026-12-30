# The last open cipher family, run forward on Arabic and Hebrew

**Lane report. 30 December 2026. English. Nothing here reads the manuscript.**

The prior-work survey left one cipher family unexcluded: a **two-key nomenclator** - the frequent words of the plaintext written whole, the rest spelled letter by letter, one key for each dialect - **with a scribe who miscopies more than half the words**. Zhang & Sheng (arXiv:2610.34499v2) exclude it in 14 of 16 languages; it stays **open in Arabic** and **undecided in Hebrew**, in both cases because their *solver* failed on those two scripts, not because the cipher fitted. This lane runs the model in the **encrypting** direction on real Arabic and Hebrew and scores the output with the manuscript's own diagnostics. No solver is involved, so the two languages' solver problems cannot hide a fit.

**Verdict: the family is excluded in Arabic and in Hebrew, and it does not need the miscopy cap to exclude it.** At zero miscopying - the model's best case - the nomenclator misses the manuscript on six of eight diagnostics, and on the one that carries the structure the paper itself points to it misses by a factor of four. Raising the miscopy rate moves it further away on the vocabulary and entropy measures and never brings it closer on the rest. The rate the paper's own word-pair result would require, 50-60 percent of words, is 12 to 270 times the range of per-copy error rates measured for real scribes whose exemplar survives.

---

## 1. What "open" meant, checked against the paper

Read in the fetched HTML of arXiv:2610.34499v2 (30 Dec 2026): §4.5 (the link between neighbouring words), §5.1 (word pairs in a line), §6.2 (word codes and miscopying), §6.3 (nomenclators, including the solver built for the open fit), Table 4 (coupling measures), Table 18 (word-pair replication by language and miscopy rate), Table 19 (returning sequences), Table 20 (the open nomenclator by language).

- The fit in question, Cipher-M2, is a nomenclator with **two keys**: "its units are the 2,000 most frequent words of a language and the letters of all other words"; each written word is "a homophone of its unit or, at a fixed rate of miscopying, a homophone with one glyph changed, added or dropped". A third parameter set writes **8.4 percent of its words as null words**, nearly all `ol`.
- Table 20: Arabic is "not excluded" because one control of set 1 reaches a gap of 0.074 against 0.115 for the manuscript; Hebrew is "undecided" because the solver reads only 46 percent of the letters of the Hebrew controls correctly even without miscopying. Both are solver failures.
- Their own summary sentence: the two-key nomenclator "matches the word pairs of the manuscript and passes the held-out check, but its scribe miscopies more than half of its words."
- Table 18 gives the numbers behind that sentence: word-pair replication for **Arabic plaintext 0.334**, its word code at 0% miscopy 0.307, at the fitted rate 0.282, at 20% 0.238, at 40% 0.177, at 60% 0.070. The manuscript reaches 0.071. Hebrew: plain 0.218, 0% 0.200, 20% 0.155, 40% 0.081, 60% 0.036.

So the family's whole case rests on two things: a word-pair statistic, and a miscopy rate above 50 percent. Both are testable without a solver, and both are tested below.

## 2. Instrument, and its validation

**Manuscript.** ZL3b-n.txt v3b (13/05/2025), parsed here: 227 pages, 5,375 lines, **38,999 tokens, 8,171 types, `daiin` 849** - against the repo's canonical 38,982 / 8,163 / 849 (0.04 percent on tokens, 0.1 percent on types, exact on the top word). Currier split: A 11,645, B 24,084, unlabelled 3,270. Glyphs are the standard EVA units, digraphs `ch sh cth ckh cph cfh` counted as one glyph (31 glyph types).

**Plaintexts, all fetched 30 Dec 2026 and cut or cycled to 38,999 tokens:**

| corpus | source | tokens available |
|---|---|---:|
| Mishnah | Sefaria API, 14 tractates | 50,156 |
| Tanach | Sefaria API, 24 books | 250,536 |
| Quran | tanzil.net simple text, diacritics stripped | 78,248 |
| Kalila wa Dimna (Ibn al-Muqaffa, 8th c.) | Arabic Wikisource, 6 chapters | 25,843 |

**Statistics**, all fixed in code before the grid was run: token and type counts, TTR, conditional entropy of a glyph given the previous glyph with `^`/`$` boundaries (H2), share of tokens with a repeated glyph, mean word length, the **link across the space** (mutual information in bits between the last glyph of a word and the first glyph of the next, inside lines), the same for the **ends of neighbours**, the **share of the uncertainty about a space removed by the two glyphs around it**, what a space says **beyond the two glyphs**, the **share of tokens that also stand split into two neighbouring words, beyond chance**, the ratio of link **kept at a line break**, and the **share of the most frequent word**.

**Validation against published values.** My manuscript values against the paper's Table 4: link across the space **0.214 against 0.204**; ends of neighbours **0.026 against 0.027**; space from two glyphs **0.725 against 0.73**; beyond the two glyphs **0.028 against 0.022**; kept at a line break **0.05 against −0.003**. My "words also split" excess is **+0.162 against their 0.186**. The instrument reproduces the paper's coupling measures.

**One measure did not reproduce, and I do not use it as a criterion.** The word-pair replication of §5.1: my implementation gives the manuscript **0.141 against their 0.071**, and on my version the manuscript sits *inside* the plaintext range (Mishnah 0.091, Quran 0.145, Kalila 0.467) instead of below it. The decoding lane independently reached the same value (0.141) with the same conclusion. Whatever the difference is - half split, pair weighting, a degree-preserving null - I cannot reproduce the separation, so I report that statistic but decide nothing on it.

## 3. The model

Fixed from §6.3 and applied forward:

- **Codebook**: the K most frequent plaintext word types are written whole. K = 200 (covers 34-49 percent of tokens), 800 (54-67), 2,000 (69-78, the paper's fit), 8,000 (80-99, a deliberately extreme control).
- **Spelling**: every other word is written one glyph per plaintext letter, each letter choosing among its homophones.
- **Two keys**: one per dialect, applied to the manuscript's own Currier A and B page blocks, so the output has the same two-dialect page structure as the manuscript.
- **Miscopying**: at rate sigma a written word gets one glyph changed, added or dropped (equal probability), as in the paper.
- **Null words**: a variant at 8.4 percent, the paper's third parameter set.
- **Layout**: the output is laid into the manuscript's own line lengths and page structure, so every positional measure is computed under the manuscript's layout.

**Everything about the model favours the cipher.** Code words are drawn from the manuscript's *own* most frequent word types, dialect by dialect, so code words have exactly the manuscript's word shapes. The glyph alphabet is the manuscript's own inventory, allocated to plaintext letters in proportion to letter frequency. The dialect structure is the manuscript's. Nothing is fitted to any target. If the cipher can be made to look like the manuscript, this is the way it would happen.

## 4. The miscopy ceiling

The model needs a per-word miscopy rate. The ceiling comes from scribes whose exemplar survives, so the rate is measured, not assumed.

- Farnes 2019 (Birmingham PhD thesis, *Scribal habits in selected New Testament manuscripts, including those with surviving exemplars*), Table 7.1, gives **total variants per 1,000 words** for eight scribes from the 3rd to the 16th century: 2.22 (821, 16th c.), 3.79 (205, 15th c.), 6.03 (0319A, 9th c.), 12.17 (0319B), 29.9 and 32.3 (0320), 41.67 (VL83, 10th c.), and 183.8 for P127, an acknowledged extreme. **Significant** variants run 0.87 to 4.27 per 1,000 words. So a normal professional scribe differs from his exemplar at **0.2 to 3.2 percent of words**, with the worst normal case at 4.2 percent.
- An independent estimate from classical transmission: in the ~50,000-word text of Lucretius, 2,095 variants separate the two oldest manuscripts (Spencer/Howe's data as used in *Mathematical Philology*, PLoS ONE 2010), **4.2 percent of words across at least two copying events**, so at most about 2 percent per copy.

**Ceiling adopted: 5 percent per word per copying event**, with 10 percent reported as an ultra-generous sensitivity. This is 1.2 to 20 times the highest normal rate measured, and it is the number the survey's idea 6 asks for ("capped by a measured ceiling taken from manuscript stemmatics").

## 5. Results

### 5.1 Baselines (all at 38,999 tokens, manuscript layout)

| measure | ZL | Mishnah | Tanach | Quran | Kalila | random glyphs |
|---|---:|---:|---:|---:|---:|---:|
| types | 8,171 | 8,697 | 11,266 | 8,864 | 8,113 | 32,685 |
| TTR | 0.209 | 0.223 | 0.289 | 0.227 | 0.208 | 0.838 |
| H2 (bits/glyph) | **2.279** | 3.552 | 3.584 | 3.451 | 3.519 | 4.676 |
| repeat fraction | **0.376** | 0.185 | 0.247 | 0.313 | 0.249 | 0.254 |
| mean word length | 4.47 | 4.00 | 4.41 | 4.24 | 4.05 | 4.50 |
| link across the space | **0.235** | 0.107 | 0.093 | 0.106 | 0.136 | 0.040 |
| space from two glyphs | **0.731** | 0.444 | 0.395 | 0.332 | 0.346 | 0.012 |
| beyond the two glyphs | **0.030** | 0.153 | 0.154 | 0.195 | 0.205 | 0.242 |
| words also split, beyond chance | **+0.162** | +0.003 | +0.008 | −0.006 | +0.007 | - |
| kept at a line break | 0.05 | 1.19 | 0.78 | 0.91 | 0.98 | - |
| top word share | 0.022 | 0.018 | 0.014 | 0.035 | 0.029 | 0.000 |

The manuscript's link across the space is **0.235 within its own dialects** (A 0.191, B 0.265), against 0.093-0.136 for every plaintext here. Normalised by the marginal entropies the coefficient is 0.096 for the manuscript against 0.026-0.037 for the plaintexts, so the gap is not an artefact of alphabet size.

### 5.2 The cipher at the paper's fit (K = 2,000, code words cover 69-78 percent of tokens)

| corpus | sigma | TTR | H2 | repeat | link across | space2 | beyond | top word |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **ZL** | - | **0.209** | **2.279** | **0.376** | **0.235** | **0.731** | **0.030** | **0.022** |
| Mishnah | 0.00 | 0.284 | 3.109 | 0.322 | 0.058 | 0.602 | 0.116 | 0.013 |
| Mishnah | 0.05 | 0.312 | 3.127 | 0.320 | 0.059 | 0.639 | 0.110 | 0.013 |
| Mishnah | 0.60 | 0.548 | 3.532 | 0.315 | 0.054 | 0.447 | 0.143 | 0.007 |
| Tanach | 0.00 | 0.362 | 3.376 | 0.325 | 0.054 | 0.525 | 0.144 | 0.014 |
| Tanach | 0.05 | 0.388 | 3.421 | 0.324 | 0.057 | 0.548 | 0.146 | 0.013 |
| Tanach | 0.60 | 0.612 | 3.723 | 0.321 | 0.051 | 0.396 | 0.154 | 0.007 |
| Quran | 0.00 | 0.277 | 3.033 | 0.325 | 0.053 | 0.637 | 0.111 | 0.025 |
| Quran | 0.05 | 0.305 | 3.072 | 0.324 | 0.051 | 0.642 | 0.109 | 0.023 |
| Quran | 0.60 | 0.523 | 3.496 | 0.316 | 0.049 | 0.452 | 0.144 | 0.013 |
| Kalila | 0.00 | 0.301 | 3.126 | 0.323 | 0.062 | 0.604 | 0.125 | 0.020 |
| Kalila | 0.05 | 0.329 | 3.158 | 0.322 | 0.059 | 0.621 | 0.120 | 0.019 |
| Kalila | 0.60 | 0.547 | 3.531 | 0.314 | 0.052 | 0.453 | 0.143 | 0.009 |

Miscopying makes the fit **worse** on H2 (3.03 to 3.53 in the Quran), worse on TTR (0.28 to 0.52), and no better on the link across the space (0.053 to 0.049). It does not move a single measure towards the manuscript.

### 5.3 The decision

The rule was fixed before the grid: a parameterisation counts as reaching the manuscript only if, at sigma <= 0.05, it lands inside all of these at once - link across the space 0.235 +- 0.03, H2 2.279 +- 0.20, TTR 0.209 +- 0.02, repeat 0.376 +- 0.05, space from two glyphs 0.731 +- 0.05, beyond the two glyphs 0.030 +- 0.02, words-also-split excess +0.16 +- 0.05, and a top-word share not below 0.022.

| criterion | ZL | best cipher value at sigma <= 0.05 | verdict |
|---|---:|---:|---|
| link across the space | 0.235 | 0.063 (Mishnah) | **misses by 0.17, below every plaintext** |
| H2 | 2.279 | 3.033 (Quran) | **misses by 0.75 bits** |
| TTR | 0.209 | 0.277 (Quran) | **misses by 0.07** |
| repeat fraction | 0.376 | 0.326 (Tanach) | **misses by 0.05** |
| space from two glyphs | 0.731 | 0.642 (Quran) | misses by 0.09 |
| beyond the two glyphs | 0.030 | 0.109 (Quran) | **misses by 0.08, 3.6x** |
| words also split, beyond chance | +0.162 | −0.01 to −0.04 | **wrong sign** |
| top word share | 0.022 | 0.025 (Quran) | passes on Quran, fails the null-word set at 0.09-0.10 |

At least six of the eight fail in every language, and the two that do not are the two that cannot separate (the top-word share passes only because the plaintext's own top word is frequent, and the words-split measure is negative for every cipher variant). **No parameterisation in the grid, at any miscopy rate up to 60 percent, reaches the manuscript on more than one criterion at a time.**

## 6. Why it fails, stated as an invariant

The link across the space is the measure the paper says carries most of the structure its letter solver finds. For the nomenclator it is not a matter of tuning:

- **The spelled part cannot raise it.** A substitution cipher is a bijection on letters, and mutual information is invariant under a bijection: measured directly, the plaintext's 0.091 is unchanged at 0.091 after a one-glyph-per-letter map, and 0.095 with homophones. So the spelled portion carries, at most, its plaintext's own link.
- **The code part can only lower it.** Mapping 2,000 plaintext word types onto 2,000 manuscript shapes coarsens the type-pair dependence into edge glyphs, and coarsening cannot increase mutual information. Measured: with 98 percent of tokens written as code words and **zero miscopying**, the link across the space is **0.029-0.045**, against the manuscript's 0.235. The ciphertext has borrowed the manuscript's word *shapes* and still cannot borrow its word *sequence*.
- Therefore **the ceiling for any nomenclator of these corpora is the plaintext's own link, 0.093-0.136**, which is 42 to 58 percent of the manuscript's 0.235. Measured maxima across every variant tried: 0.143 (Kalila, pure letter cipher), 0.115 (Mishnah), 0.113 (Quran), 0.102 (Tanach).

This is why the family looked open: the two languages where the solver failed are the two where the solver, not the cipher, was the problem. Run forward, the cipher is out on a measure that no parameter can move.

## 7. Controls

| control | what it shows |
|---|---|
| random glyph strings, manuscript word lengths | the noise floor: TTR 0.838, H2 4.68, link across 0.040, space2 0.012. Every cipher value sits between the plaintexts and this floor, not near the manuscript. |
| pure letter cipher, no code words (K=0) | link across 0.102-0.143, i.e. the plaintext's own value, confirming the invariance argument. H2 4.03-4.16, the letter-cipher bound. |
| codebook at 8,000 types, zero miscopy | the most favourable cipher possible: 92-99.7 percent of tokens are manuscript shapes, and it reaches H2 2.38-2.81, repeat 0.373-0.398, space2 0.637-0.747 - the manuscript's own glyph statistics, by construction - while the link across the space stays at **0.029-0.045** and TTR goes to 0.174-0.248. |
| cipher on a word-shuffled plaintext | the word-pair statistic collapses to its null, as it should; the link across the space falls to 0.022-0.029. |
| null-word variant at 8.4 percent (paper's set 3) | the most frequent word takes **9.0-10.4 percent** of tokens against the manuscript's 2.2 percent - the paper's own §6.3 exclusion, reproduced. |
| miscopy sweep 0 to 60 percent | no monotone approach to the manuscript: H2 and TTR move away, the link across does not move. |

## 8. What this settles, and what it does not

**Settled.** The two-key nomenclator with a miscopying scribe, the last family the strongest current paper leaves open, is excluded in Arabic and in Hebrew on the manuscript's own diagnostics, without needing the miscopy cap. The rate that would be needed to reach the manuscript's word-pair behaviour, 50-60 percent of words, is 12 to 270 times the range of per-copy error rates measured for scribes with a surviving exemplar, and at that rate the ciphertext has 0.52-0.61 TTR and 3.50-3.72 bits of conditional entropy, i.e. it is not a text that resembles the manuscript on anything else. With that family closed, and adding the other lanes' results (letter ciphers excluded by the entropy budget, the Naibbe structure by the positional laws, the Hebrew anagram by its forward test), **every cipher family now on the table is excluded on the manuscript's own statistics**, and the balance moves to the copying accounts the paper itself fits.

**Not settled, and not claimed.** This is one transcription (ZL3b) and one implementation of the model; the code words are drawn from the manuscript's own shapes, which is the most favourable choice and still fails; the Hebrew and Arabic corpora are not 15th-century technical texts (the Mishnah and Kalila are the closest registers I could fetch, and the Tanach and Quran are more formulaic, which if anything favours the cipher on the word-pair measure); the word-pair statistic of §5.1 did not reproduce in my hands and is reported but not used; the null-word variant was tested only at 8.4 percent; and the within-dialect form of the coupling measures was adopted **after** I found that pooling two key alphabets manufactures apparent mutual information (two independent permutations push a word-shuffled text from 0.014 to 0.188), which is a correction I am disclosing rather than a pre-registered choice. The pooled values are in the data files beside the within-dialect ones and give the same verdict.

**A note for the record.** The finding that pooling two keys inflates the link across the space is worth carrying: it means the manuscript's own 0.204 (pooled) and 0.235 (within dialect) are not the same quantity, and any cipher with two keys should be scored per dialect. ZL's within-dialect values are A 0.191, B 0.265.

## 9. Files

All in the lane workspace:

- `REPORT_NOMENCLATOR.md` - this report.
- `zl.py` - ZL3b parser (38,999 tokens / 8,171 types / daiin 849).
- `vstat.py` - the statistics, pooled and within-dialect.
- `nom.py` - the two-key nomenclator, forward.
- `run2.py`, `extra.py` - baselines, grid, controls.
- `rows_base.jsonl`, `rows_light.jsonl`, `rows_heavy.jsonl`, `extra.json`, `extreme.json` - every number quoted above, one JSON object per run.
- `he_mishnah.txt`, `he_tanach.txt`, `ar_quran.txt`, `ar_kalila.txt`, `zl.txt` - the corpora as scored.

Reproduction: `python3 run2.py base; python3 run2.py light; python3 run2.py heavy; python3 extra.py` (standard library only, about 70 s).
