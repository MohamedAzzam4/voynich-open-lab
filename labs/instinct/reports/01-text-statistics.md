# Voynich Manuscript (Beinecke MS 408): computational text analysis

All numbers below were computed by me from the EVA transliteration file listed in Sources, using Python 3 (standard library only). Nothing here is copied from a secondary source except where marked "published".

## 1. Corpus and parsing

- File: `ZL3b-n.txt`, "ZL transliteration file", **version 3b of 13/05/2025**, IVTFF format `Eva- 2.0`, 411,671 bytes, sha256 `bf5b6d4a...eccafc`. Source: https://www.voynich.nu/data/ZL3b-n.txt
- Parsed: 227 folios with text, 5,385 text lines (5,356 non-empty), **38,841 word tokens, 8,142 word types** (TTR 0.210). 150 tokens (0.4%) dropped because they contain `?` or a non-EVA symbol.
- Mean 7.25 tokens per line.
- Validation: Reddy & Knight (2011) report 37,919 tokens / 8,114 types for the older Currier transcription. My counts land within 2.4% / 0.3% of that, so the parse is sound.
- Cross-transcription check (same parser, same rules): IT2a (Italian transcription) 37,759 tokens / 8,026 types; RF1b-e 38,411 / 8,568. Top-100 word overlap with ZL3b: 95/100 and 92/100.
- Cleaning rules: `<...>` IVTFF markup removed (comments, `<%>`, `<->`, `<$>`), `@nnn;` non-EVA codes removed, `[a:b]` alternative readings reduced to the first reading, `{...}` braces unwrapped, `.` and `,` both treated as word separators, lowercased.

## 2. Frequency

Top 20 word tokens (count, % of tokens):

| # | word | n | % | # | word | n | % |
|---|---|---|---|---|---|---|---|
| 1 | daiin | 848 | 2.18 | 11 | dar | 323 | 0.83 |
| 2 | ol | 561 | 1.44 | 12 | qokeey | 307 | 0.79 |
| 3 | aiin | 508 | 1.31 | 13 | qokeedy | 307 | 0.79 |
| 4 | chedy | 507 | 1.31 | 14 | y | 306 | 0.79 |
| 5 | shedy | 434 | 1.12 | 15 | qokain | 279 | 0.72 |
| 6 | ar | 406 | 1.05 | 16 | shey | 278 | 0.72 |
| 7 | chol | 397 | 1.02 | 17 | qokedy | 277 | 0.71 |
| 8 | or | 392 | 1.01 | 18 | dy | 274 | 0.71 |
| 9 | chey | 352 | 0.91 | 19 | qokaiin | 265 | 0.68 |
| 10 | s | 351 | 0.90 | 20 | al | 261 | 0.67 |

Hapax legomena: 5,645 = **69.3% of types** (occur once).

## 3. Zipf

Least-squares fit of log10(frequency) on log10(rank):

| text (tokens) | slope, all ranks | R² | slope, top 1000 | R² |
|---|---|---|---|---|
| **Voynich (38,841)** | **-0.909** | **0.913** | **-1.019** | **0.979** |
| Latin, Caesar (40,000) | -0.908 | 0.959 | -0.847 | 0.994 |
| Italian, Dante (40,000) | -0.934 | 0.949 | -1.053 | 0.993 |
| English, Austen (40,000) | -1.151 | 0.976 | -1.081 | 0.991 |

Heaps' law exponent (vocabulary growth) for the Voynich text: **0.744** (317 types at 500 tokens → 8,142 at 38,841). Zipf's law of abbreviation (word length vs log frequency, types): r = **-0.317**.

Verdict: rank-frequency behaviour is **indistinguishable from a natural language** by this test. Zipf alone excludes almost nothing.

## 4. Entropy (bits per character)

Alphabet = 26 EVA letters; H0 = unconditional, H1 = given the previous character, H2 = given the previous two. "with space" treats the word space as a 27th symbol.

| text | H0 | H1 | H2 | H0 (with space) | H1 (with space) | H2 (with space) |
|---|---|---|---|---|---|---|
| **Voynich** | **3.869** | **2.363** | **2.119** | 3.873 | 2.150 | 1.890 |
| Voynich, Currier A | 3.838 | 2.387 | 2.124 | – | – | – |
| Voynich, Currier B | 3.867 | 2.211 | 1.971 | – | – | – |
| Latin, Caesar | 3.99 | 3.45 | 2.95 | – | – | – |
| Italian, Dante | 4.12 | 3.46 | 3.08 | – | – | – |
| English, Austen | 4.19 | 3.60 | 3.03 | – | – | – |

Published comparisons (Bennett 1976, reproduced on voynich.nu; note his "first order" = my H0, "second order" = my H1):

| order | normal European languages | Voynich MS |
|---|---|---|
| H0 | 3.91 – 4.14 | 3.66 |
| H1 | 3.01 – 3.37 | 2.22 |
| H2 | 2.12 – 2.62 | 1.86 |

Bennett per-language H1: English (Shakespeare) 3.308, German 3.337, French 3.14, **Latin (Caesar) 3.27**, Hawaiian 2.22, Voynich 2.454. Bowern & Lindemann (2020) report H1 ≈ 2.16 for the full text, 2.17 for A, 2.01 for B in a maximal transcription (their figures sit between mine and Bennett's; transcription conventions shift the value by ~0.2–0.3 bits). Stolfi's technical report gives h1 3.83 / h2 2.21 for Voynichese vs 3.97 / 3.06 for English and 3.91 / 3.21 for Latin.

**This is the central anomaly: H1 ≈ 2.2–2.4 against 3.2–3.6 for every European language tested.** VMS characters are far more predictable from the preceding character than Latin, Italian or English. H0 is normal; the loss is entirely in the transition structure.

Word-level: unigram word entropy **10.40 bits** (plug-in over 8,142 types). Held-out cross-entropy of words, same protocol for every text: Voynich 10.72, Latin 11.43, Italian 10.08, English 9.23. Reddy & Knight publish 9.666 bits for Voynich B alone.

Conditional word entropy is not usable here: with 88% of word pairs unique, any smoothing-dominated estimate just measures sparsity. I used held-out predictability instead (below).

## 5. Word length

Tokens: mean **4.99**, median 5, sd **1.82**, range 1–14.

| length | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11+ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Voynich % | 3.62 | 6.36 | 9.17 | 17.89 | **24.61** | 19.39 | 11.51 | 4.82 | 1.82 | 0.55 | 0.25 |
| Latin % | 0.74 | 12.71 | 9.11 | 9.90 | 12.00 | 12.21 | 12.24 | 9.77 | 7.81 | 5.65 | 7.55 |
| Italian % | 12.35 | 21.09 | 17.42 | 9.62 | 16.05 | 9.51 | 6.72 | 3.97 | 1.81 | 0.92 | 0.54 |
| English % | 4.05 | 19.35 | 22.52 | 17.25 | 9.55 | 7.66 | 7.32 | 4.12 | 4.04 | 1.91 | 2.21 |

Voynich: 19.2% of tokens are ≤3 letters, 2.6% are ≥9. Latin is wide and right-skewed (mean 6.10); Voynich is **narrow and near-symmetric around 5**, which is the well-known anomaly (Stolfi; Zandbergen 2021 shows a three-wheel table method reproduces a near-binomial length distribution exactly). Reddy & Knight show devowelled scripts (Arabic in Buckwalter, devowelled English) are also near-binomial, so a narrow distribution does not by itself rule out a language or point to an abjad.

## 6. Repetition and word order

Immediate repetition of the same word (token i equals token i-1):

| text | actual % of adjacent pairs | % expected if words were drawn independently from the same frequencies | ratio |
|---|---|---|---|
| **Voynich** | **0.808%** (314 / 38,840) | 0.320% | **2.53×** |
| Latin | 0.000% (0 / 39,999) | 0.273% | 0.00× |
| Italian | 0.045% | 0.700% | 0.06× |
| English | 0.045% | 0.816% | 0.06× |

Within lines only: 0.908% (304 / 33,485 pairs). Runs of identical words: 281 of length 2, 10 of length 3, 1 of length 4 (longest: `qokedy qokedy qokedy qokedy`, f75r). Real examples of doublets: `chol chol`, `keey keey`, `shol shol`, `daiin daiin`, `chor chor`, `cthar cthar`.

**Natural languages avoid immediate repetition (0.05–0.06× chance). The manuscript repeats words 2.5× more often than chance.** That is a genuine anomaly and it runs opposite to the usual "no repetition" claim, which is about phrases, not single words.

Phrase-level word order — distinct word bigrams actually present vs. the same count after shuffling the words inside fixed 7-token windows (mean of 7 shuffles):

| text | real bigram types | shuffled | ratio |
|---|---|---|---|
| **Voynich** | 27,987 | 29,475 | **0.950** |
| Latin | 28,798 | 31,981 | 0.900 |
| Italian | 24,552 | 28,038 | 0.876 |
| English | 20,646 | 25,438 | 0.812 |

Held-out next-word predictability (train on even lines, test on odd; contexts seen ≥2 times in training):

| text | most-frequent-word baseline | best word given previous word | gain |
|---|---|---|---|
| **Voynich** | 2.23% | **3.02%** | **+35%** |
| Latin | 2.50% | 5.9% | +136% |
| Italian | 4.0% | 8.5% | +113% |
| English | 4.0% | 11.6% | +190% |

So word order carries roughly **a quarter to a fifth of the information** it carries in ordinary prose. The text has almost no grammar of sequence: knowing the previous word barely helps. (Reddy & Knight got the same result with a different method: +8.85% for Voynich B vs +151% for English.)

## 7. Line-initial and line-final biases

Line-initial character vs. the word-initial baseline (all 5,356 lines):

| char | at line start | baseline | delta |
|---|---|---|---|
| y | 13.41% | 5.12% | **+8.29 pp** |
| p | 7.17% | 1.40% | +5.77 |
| t | 7.58% | 2.64% | +4.94 |
| d | 14.06% | 9.39% | +4.66 |
| s | 13.09% | 11.81% | +1.28 |
| o | 23.95% | 22.83% | +1.12 |
| q | 10.18% | 13.88% | -3.70 |
| c (i.e. ch-) | 4.54% | 18.11% | **-13.58** |

Line-final character vs. the word-final baseline:

| char | at line end | baseline | delta |
|---|---|---|---|
| m | 13.33% | 2.65% | **+10.68 pp** |
| g | 1.98% | 0.36% | +1.62 |
| d | 2.88% | 1.70% | +1.17 |
| n | 13.35% | 15.64% | -2.29 |
| l | 11.61% | 15.42% | -3.80 |
| r | 9.39% | 15.07% | -5.68 |
| y | 40.29% | 40.41% | -0.12 |

Line-final word endings: `-y` 40.3% of line-final words (40.4% baseline, no bias), `-dy` 16.1% (17.5% baseline), `-m` **13.3% vs 2.6% baseline**. Line-final words are disproportionately `-am/-dam/-eam` shaped.

Most common line-initial words: daiin 161 (3.0% of lines), y 74, saiin 57, dain 49, dar 42, sol 37. Most common line-final words: daiin 132 (2.5%), dy 101, am 63, dam 56, dal 49, y 48.

Interpretation: `ch-` and `q-` words are suppressed at line starts; gallows-initial and `y-` words are favoured; `-m` words are pulled to line ends. This is a *scribal/positional* regularity with no known counterpart in medieval European manuscripts, and it is one of the strongest arguments that the text was laid out by a mechanical rule rather than written as running prose.

Positional character entropy inside the word (Voynich vs Latin vs Italian): first character 3.14 / 4.11 / 3.98; second 3.14 / 3.55 / 3.47; third 3.20 / 4.15 / 3.95; penultimate 2.97 / 3.26 / 4.01; final **2.53 / 3.29 / 3.23**. The entropy deficit is concentrated at the **word edges**, especially the final character, while word interiors are about as free as in Latin.

## 8. Word-internal structure (crust / mantle / core)

Affix inventories used (greedy longest match, must leave a non-empty core): 22 EVA prefixes `qok qot qo ok ot op of yt ch sh ct ck cp cf o d y s k t p f`; 29 suffixes `aiin aiir eedy eey edy ady ody eody chy cthy shy kedy keedy iin in dy ol or ar al ey y m n l r s d o`.

Decomposition coverage:

| | both prefix and suffix | prefix only | suffix only | neither |
|---|---|---|---|---|
| all 29 suffixes | **77.2%** of tokens | 8.5% | 10.5% | 3.8% |
| suffixes of ≥2 letters only | 47.2% | 38.6% | 6.2% | 8.1% |

Residual "core" inventory: **2,367 distinct cores** (3,087 with the strict suffix list) for 8,142 types — i.e. the vocabulary is built from a few thousand short stems plus affixes, not from thousands of unrelated word shapes.

Prefix productivity (tokens, % of tokens, distinct cores it attaches to, most frequent forms):

| prefix | tokens | % | cores | examples |
|---|---|---|---|---|
| ch- | 6,130 | 15.8 | 526 | chedy, chol, chey, chor |
| d- | 3,581 | 9.2 | 339 | daiin, dar, dy, dal |
| sh- | 3,214 | 8.3 | 263 | shedy, shey, shol, sheey |
| o- | 3,177 | 8.2 | 395 | ol, or, odaiin, oly |
| qok- | 3,095 | 8.0 | 102 | qokeey, qokeedy, qokain, qokedy |
| ok- | 2,526 | 6.5 | 197 | okaiin, okeey, okal, okain |
| ot- | 2,476 | 6.4 | 233 | otedy, otaiin, otar, oteey |
| k- | 1,256 | 3.2 | 190 | kaiin, keedy, kar, keey |
| y- | 1,171 | 3.0 | 254 | ykeey, ykaiin, ykar, ykeedy |
| qot- | 1,105 | 2.8 | 76 | qotedy, qoty, qotaiin, qoteedy |
| s- | 1,021 | 2.6 | 183 | saiin, sar, sol, sain |
| qo- | 1,012 | 2.6 | 155 | qol, qodaiin, qopchedy, qoaiin |
| t- | 1,011 | 2.6 | 198 | tol, taiin, tar, tedy |
| p- | 538 | 1.4 | 183 | pchedy, pol, pchor, pcheol |
| yt- | 510 | 1.3 | 72 | ytaiin, yteey, yteedy, ytar |
| ct- | 504 | 1.3 | 50 | cthy, cthol, cthey, cthor |
| op- | 395 | 1.0 | 100 | opchedy, opchey, opchdy, opaiin |
| ck- | 196 | 0.5 | 28 | ckhy, ckhey, ckhol, ckheey |
| cp- | 129 | 0.3 | 35 | cphol, cphy, cphey, cphedy |
| f- | 111 | 0.3 | 53 | fchedy, fcheey, far, fcheody |
| of- | 95 | 0.2 | 40 | ofar, ofchedy, ofchdy, ofchey |
| cf- | 34 | 0.1 | 12 | cfhy, cfhol, cfhaiin, cfhar |

Suffix productivity (top 12):

| suffix | tokens | % | cores | examples |
|---|---|---|---|---|
| -y | 4,219 | 10.9 | 629 | chey, shey, chdy |
| -r | 2,934 | 7.6 | 112 | ar, dar, chor |
| -dy | 2,928 | 7.5 | 223 | chedy, shedy, qokedy, otedy |
| -iin | 2,817 | 7.3 | 66 | daiin, aiin, qokaiin |
| -l | 2,575 | 6.6 | 75 | chol, al, dal, qokal |
| -ey | 2,332 | 6.0 | 223 | qokeey, okeey, cheey |
| -edy | 2,021 | 5.2 | 125 | qokeedy, lchedy, okeedy |
| -in | 1,727 | 4.5 | 150 | qokain, dain, okain |
| -ol | 1,596 | 4.1 | 233 | cheol, sheol, okeol, cthol |
| -aiin | 1,389 | 3.6 | 228 | odaiin, raiin, olaiin |
| -ar | 1,178 | 3.0 | 256 | chear, ykar, chedar |
| -or | 1,116 | 2.9 | 206 | cheor, sheor, cthor |

Other structural facts:
- `q` occurs 5,425 times; **132 (2.4%) are not followed by `o`**. `qo-` is essentially a fixed digraph.
- Gallows characters (k, t, p, f): 2,963 word-initial, 17,061 word-medial, **196 word-final** — they are near-exclusively non-final.
- Slots are productive but not free: among 560 cores that take ≥2 different prefixes and ≥2 different suffixes, there are 17,476 possible prefix+core+suffix combinations and **6,087 are actually attested (34.8%)** (strict affix list: 425 cores, 12,670 possible, 4,683 attested, 37.0%). So this is a *constrained* lexicon with a slot grammar, not an open combinatorial table.

This reproduces Stolfi's crust/mantle/core picture quantitatively: a small affix inventory, a few thousand cores, high but bounded productivity, a hard positional rule for gallows, and a hard digraph rule for `q`.

## 9. Currier A vs Currier B

Language tags come from the file (`$L=A` / `$L=B`, page level). 114 A pages, 83 B pages; 30 pages carry no tag and are excluded here (3,286 tokens).

| | Currier A | Currier B |
|---|---|---|
| pages / lines | 114 / 1,806 | 83 / 2,801 |
| tokens / types | 11,562 / 3,410 | 23,993 / 5,060 |
| TTR | 0.295 | 0.211 |
| hapax % of types | 69.8 | 68.5 |
| H0 / H1 / H2 | 3.838 / 2.387 / 2.124 | 3.867 / **2.211** / **1.971** |
| mean word length | 4.81 | 5.08 |
| Zipf slope (top 1000) | -0.962 | -1.066 |
| immediate repetition | 0.856% | 0.838% |
| next-word predictability (uni → bi) | 4.32% → 2.69% | 2.10% → 3.29% |

Top words A: daiin 498 (4.31%), chol 278 (2.40), s 201 (1.74), chor 180 (1.56), dy 125 (1.08), shol 118 (1.02), chy 114 (0.99).
Top words B: chedy 497 (2.07), ol 439 (1.83), shedy 424 (1.77), aiin 378 (1.58), daiin 313 (1.30), qokeedy 307 (1.28), ar 284 (1.18).

Character frequencies, A → B (percentage of letters): o 15.77 → 11.73, h 11.56 → 8.46, c 9.08 → 6.02, e 6.73 → 11.89, d 5.64 → 7.47, y 8.15 → 9.67, q 2.03 → 3.46, k 4.88 → 6.15.

Vocabulary overlap: A has 3,410 types, B has 5,060, shared **1,136**, Jaccard **0.155**. They are two mostly disjoint vocabularies over one script — consistent with two languages, two dialects, or two ciphers/registers, and inconsistent with one uniform text with noise.

Note the striking A/B asymmetry in word order: in B the bigram model beats the unigram baseline (+57%); in A it is *worse* than always guessing `daiin` (-38%). B is the "smoother" variety, A the more formulaic one.

## 10. Can a generating process reproduce this?

I built three crude generators and ran the same statistics on 38.8k-token synthetic corpora.

| statistic | Voynich | (a) slot table | (b) self-citation, preferential | (c) self-citation, uniform |
|---|---|---|---|---|
| types | 8,142 | 13,600 | 5,200 | 17,766 |
| TTR | 0.210 | 0.350 | 0.134 | 0.457 |
| H0 | 3.87 | 3.87 | 3.78 | 3.90 |
| H1 | **2.36** | 2.90 | 2.79 | 3.01 |
| H2 | **2.12** | 2.72 | 2.60 | 2.84 |
| mean word length | 4.99 | 4.99 | 4.05 | 5.16 |
| % length ≤3 | 19.2 | 20.7 | 41.5 | 23.6 |
| immediate repetition | 0.81% | 0.05% | 0.23% | 0.05% |
| Zipf slope (all / top1000) | -0.91 / -1.02 | -0.78 / -0.66 | -1.15 / -1.02 | -0.62 / -0.79 |

(a) Sample prefix, core and suffix independently from the empirical marginals: reproduces the word-length distribution and H0 exactly, but over-generates vocabulary (13.6k types), **inflates H1 by 0.54 bits**, flattens Zipf and destroys the repetition.
(b) Preferential-attachment self-citation (copy a frequent word, truncate at a random point, append an ending): reproduces the **Zipf slope** (R² 0.96) but gets word length and H1 wrong and collapses the vocabulary.
(c) Uniform self-citation: reproduces nothing.

What this says: Zipf and word length are *cheap* — almost any fragment-recombination process gets them, which is exactly Rugg & Taylor's (2017) published result for their table-and-grille method (Zipf-like frequencies, symmetric word-length distribution, non-homogeneous word distribution). The low conditional entropy is harder: it is not produced by free slot concatenation, because it requires the affixes to be **correlated** with each other. A grille with fixed hole offsets supplies exactly that correlation, so a table-and-grille mechanism remains a live explanation for H1 too; my crude sims do not demonstrate it, and I did not reimplement Rugg's actual table.

The one statistic no published generator explains is the combination of **2.5× chance immediate repetition** with **near-random word order**: a generator that picks words independently gets the near-random order but not the doublets.

## 11. What the numbers argue for and against

**For a natural language**
- Zipf slope -1.02 (top 1000), R² 0.98; TTR 0.210, essentially Latin's 0.230; hapax share 69.3%; Heaps 0.744 — all ordinary.
- Word entropy (10.4 bits) and word-length mean (4.99, sd 1.82) sit inside the range of real texts.
- Real morphology: 22 prefixes and 21+ suffixes with bounded productivity (34.8% of possible combinations attested), a fixed `qo` digraph, gallows never word-final. That is what a language's word grammar looks like, not what a random cipher looks like.
- Narrow word-length distribution is *not* an argument against language: devowelled scripts and Pinyin behave the same way (Reddy & Knight 2011).
- Two coherent, largely disjoint vocabularies (Jaccard 0.155) over one script, with different character frequencies, are what you get from two languages/dialects/registers — or from two encipherment keys.

**Against a natural language (as written)**
- H1 = 2.36 vs 3.2–3.6 for Latin/Italian/English; H2 = 2.12 vs 2.95–3.08. No European vernacular is close.
- Word order carries ~1/4 of the information it carries in prose (bigram gain +35% vs +113…+190%); the bigram inventory is only 5% smaller than a random shuffle's.
- Immediate repetition 2.5× chance where natural languages run 0.05×.
- Systematic line-edge character biases (`ch-`/`q-` suppressed at line start, `-m` pulled to line end) that no known vernacular produces.

**For a cipher**
- The entropy profile rules out the simple families. A monoalphabetic substitution preserves H1 exactly (relabelling cannot change conditional entropy), so it is dead. A polyalphabetic cipher flattens H0 toward log2(alphabet); H0 here is 3.87 against a maximum of 4.70 for 26 letters, with a steep frequency curve, so that is dead too.
- What survives is a cipher whose *output alphabet is constrained* — a syllabary/nomenclator/verbose cipher that maps plaintext onto a small inventory of syllables. Such a scheme would naturally produce low H1, a small affix inventory, and the observed word grammar, while still encoding real language.
- Against: no nulls, no obvious key material, no corrections, and the text is far more regular than any known 15th-century cipher. The line-edge biases are a cipher artefact waiting to be explained (a table read row-wise would produce them).

**For a hoax / meaningless generator**
- A table-and-grille process reproduces Zipf, the symmetric word-length distribution and non-homogeneous word distribution (Rugg & Taylor 2017, published), and Zandbergen (2021) shows a three-wheel variant reproduces the near-binomial length distribution exactly.
- The near-absence of word order and the mechanical line-edge rules fit a table read left-to-right far better than they fit prose.
- Against: it still has to explain the 2.5× chance repetition and the *bounded* (34.8%) rather than free productivity. My slot-table sim shows free combinatorics gives the wrong H1 and the wrong type count, so a hoax model must be more constrained than "draw three fragments at random".

**My honest summary**: the character statistics (H1/H2) and the word-order statistics are the two facts any explanation has to carry, and they point in different directions from the usual debate. H1/H2 say "the output alphabet is tiny and mechanically constrained" — that is compatible with a verbose/syllabic cipher, with a table generator, or with a language written in a very restricted orthography; it is not compatible with ordinary European prose in a simple substitution. Word order says "there is no syntax here" — which is compatible with a generator and hard on a natural language. Zipf and morphology say "there is word-level structure that looks linguistic". No single published explanation covers all of it, and I would not claim the numbers settle the question.

## 12. Method (one paragraph)

I parsed the IVTFF file line by line with a regular expression that separates the locus tag (`<f1r.1,@P0>`) from the body, kept the page-level attributes (`$L=A/B`, `$Q`, `$I`, `$H`), stripped IVTFF markup (comments, `<%>`, `<->`, `<$>`), non-EVA `@nnn;` codes and bracket alternatives, split on `.` and `,`, and dropped the 0.4% of tokens containing uncertain glyphs; every statistic was then computed from that token stream with plain Python: Counter-based entropies (H0/H1/H2 as absolute, conditional and second-conditional character entropy over the letter stream, both with and without the space symbol), least-squares log-log Zipf fits, Heaps' law by incremental type counting, held-out next-word predictability (even lines train / odd lines test, backoff to unigram, contexts seen ≥2 times), a within-window shuffle permutation test for bigram inventory, an iid-repetition baseline from the unigram distribution, positional character entropies, a greedy longest-match affix decomposition with a loose (29-suffix) and a strict (multi-character) suffix inventory plus a prefix×core×suffix cross-product coverage test, and three synthetic generators (independent slot sampling, uniform self-citation, preferential-attachment self-citation) run through the identical pipeline. Comparison corpora were processed the same way at 40,000 tokens: Caesar's Gallic Wars I–VIII (Latin), Dante's Divina Commedia (Italian), Austen's Pride and Prejudice (English).

## 13. Caveats and things I could not compute

- **Transcription dependence.** Absolute entropy values move by 0.2–0.3 bits with transcription alphabet and with maximal vs minimal EVA (Bowern & Lindemann 2020). My alphabet is 26 EVA letters; Bennett's was his own 22-character alphabet. Rankings and gaps are stable; absolute values are not.
- **My comparison texts are edited modern editions**, not 15th-century manuscripts: classical Latin (1st c. BC), 14th-c. Italian verse, 19th-c. English prose. Word-length and entropy comparisons are indicative, not matched.
- **Section labels** in the file (herbal / astronomical / biological / …) are inconsistent for the diagram pages, so I did not report per-section statistics.
- **I did not reproduce the semantic/co-occurrence analyses** (Montemurro & Zanette's topical word-clustering result), which is the main published evidence *for* meaningful content. That is a real gap in any verdict from my lane.
- **I did not reimplement Rugg's actual table-and-grille**, only crude analogues; my generator numbers are my own and are labelled as such.
- **30 pages (3,286 tokens) carry no Currier language tag** and are excluded from the A/B split.
- **The affix inventories are my choice.** Different inventories change the decomposition percentages and the core count (I report both a loose and a strict variant for that reason); the productivity finding (34.8–37.0% of possible combinations attested) is stable across the two.

## 14. Sources

Transcription and format
- ZL transliteration, version 3b (13/05/2025), IVTFF `Eva- 2.0`: https://www.voynich.nu/data/ZL3b-n.txt (directory: https://www.voynich.nu/data/)
- Alternative transcriptions used for the robustness check: https://www.voynich.nu/data/IT2a-n.txt , https://www.voynich.nu/data/RF1b-e.txt
- EVA alphabet and IVTFF format background: https://www.voynich.nu/transcr.html

Published figures I compared against
- Bennett (1976) entropy table, reproduced by René Zandbergen: https://voynich.nu/a2_char.html
- Bowern & Lindemann, "Character Entropy in Modern and Historical Texts": https://lukelindemann.com/docs/voy_entropy_wp_2020.pdf (also https://alumniacademy.yale.edu/sites/default/files/2021-07/Character%20Entropy%20in%20Modern%20and%20Historical%20Texts%20Comparison%20Metrics%20for%20an%20Undeciphered%20Manuscript.pdf)
- Reddy & Knight, "What We Know About the Voynich Manuscript" (ACL-LaTeCH 2011): https://aclanthology.org/W11-1511.pdf
- Stolfi, statistical report on Voynichese: https://www.ic.unicamp.br/~stolfi/EXPORT/projects/voynich/pendrive/stolfi-2012-05-11/more/stats/techrep/stat-report.pdf
- Bowern & Lindemann, "The Linguistics of the Voynich Manuscript", Annual Review of Linguistics 2020: https://www.annualreviews.org/content/journals/10.1146/annurev-linguistics-011619-030613
- Rugg & Taylor, "Hoaxing statistical features of the Voynich Manuscript", Cryptologia 41(3): https://doi.org/10.1080/01611194.2016.1206753
- Zandbergen, "The Cardan grille approach to the Voynich MS taken to the next level" (2021): https://arxiv.org/abs/2104.12548

Comparison corpora
- Latin: Caesar, De Bello Gallico I–VIII — https://www.thelatinlibrary.com/caesar/gall1.shtml … gall8.shtml
- Italian: Dante, La Divina Commedia — https://www.gutenberg.org/cache/epub/1012/pg1012.txt
- English: Austen, Pride and Prejudice — https://www.gutenberg.org/cache/epub/1342/pg1342.txt
