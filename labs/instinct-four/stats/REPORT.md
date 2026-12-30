# Statistics of the Voynich text: battery, controls, verdicts

> **Read this first: this package is not on the pinned convention.**
> Every number below was computed on `IT2a-n.txt` (Takahashi), not on `ZL3b-n.txt`, and with this package's own parser: 36,589 body words, which is 6.1% above the 34,491 that the branch's pinned convention (`PARSE_CONVENTION.md`) gives on the same file and 4.3% above the 35,075 it gives on ZL3b. No absolute count here may be quoted on this branch until the package is re-run on ZL3b under the pinned convention. Until then, read every number as "on IT2a, under this package's parser", and do not pool them with anything from `corpus/`. `PARSE_CONVENTION.md` §4 says what a re-run would move.

Statistics lane. No decipherment is proposed, and none is implied by anything below.

Every number here comes from a script in this directory, run on a named file. Raw results are in
`out/*.json`. Reproduce with `./run_all.sh` (about 3 minutes).

---

## 0. Summary

Seven things about the text are objectively strange, and five famous claims are not strange at all
once you put a control next to them. The strange ones are all about **local constraint**, not about
vocabulary: the text is far more predictable glyph-to-glyph than any of nine natural-language
controls, its vocabulary is organised into a handful of rigid prefix families, its symbols are
locked to word position, it repeats adjacent words 2.6 times more often than its own word
frequencies predict, and the two Currier hands are four times further apart than random halves of
the same text while having identical word-length statistics.

What does **not** survive a control: the Zipf violation, the anomalous word-length distribution, the
type-token/hapax anomaly, the claim that word order is unstructured, and (mostly) the claim that
the text lacks repeated phrases.

Between a sixth and a third of the famous entropy anomaly is a transcription convention rather than
a property of the manuscript, depending on which glyph encoding you adopt. That is quantified in
section 6.

---

## 1. Data

**Voynich text.** Takahashi's EVA interlinear transcription, `IT2a-n.txt`, version 2a of 2023
(modified 2025), downloaded from `https://www.voynich.nu/data/IT2a-n.txt`; it declares itself
extracted from `LSI_ivtff_0d.txt`. Parsed by `parse_vms.py` into 225 pages and 37,026 words, of
which 36,589 are body text and 437 are labels and marginalia.

- Currier language tag (`$L=` on the page header): A = 114 pages / 10,845 words, B = 82 pages /
  22,974 words, untagged = 29 pages / 2,770 words (the untagged pages are mostly the
  astronomical/balneological and foldout pages).
- Line breaks marked `<->` inside a word were joined. Uncertain characters (`?`) were dropped.
  Paragraph markers `<%>`/`<$>` were kept as structure.
- 28 distinct glyphs after collapsing the EVA digraphs `ch sh cth ckh cph cfh` to single symbols;
  22 distinct characters before collapsing.

**Two other copies of the same text exist and they do not agree.** `chirila/Voynich-public`
"Maximal" has 33,111 tokens against my 36,589 (-9.5%), yet it has *more* instances of the commonest
word, `daiin`, than mine (817 vs 800, +2%). A uniform page exclusion cannot do that; the copies
differ in how they segment words. Anyone pooling counts across copies should settle this first.
`chirila` "Minimal" is the same 33,111 tokens re-encoded with one symbol per glyph.

**Controls.** All cut to equal token budgets before comparison, because TTR and hapax share are
sample-size artefacts otherwise.

| control | tokens | source |
|---|---|---|
| Latin, Albert of Aix, *Historia Hierosolymitana* | 125,986 | `chirila_Latin_Aix.txt` |
| Latin, *Secreta Secretorum* | 39,348 | `chirila_Secreta_Secretorum_LAT.txt` |
| Old Occitan, Bartsch *Chrestomathie provençale* (1868), text section | 83,272 | archive.org `chrestomathiepro00bart` |
| Hebrew, Genesis, unpointed | 17,644 | Sefaria API |
| Hebrew, Genesis, pointed | 17,644 | Sefaria API |
| Arabic, Quran (Uthmani, diacritics stripped) | 77,881 | tanzil.net |
| Italian, Brunetto Latini, *Rettorica* | 32,230 | `chirila_Rettorica.txt` |
| Middle English, *Cirurgie* | 91,529 | `chirila_Cirurgie.txt` |
| Old Norse, *Codex Wormianus* | 31,570 | `chirila_Codex_Wormianus_dip.txt` |
| Old Spanish, *Picatrix* | 110,684 | `chirila_Picatrix.txt` |

**Cipher controls**, applied to the same 10,000-word Latin window: monoalphabetic substitution,
Vigenère (key length 8), homophonic (60 symbols allocated by plaintext frequency), columnar
transposition, and a bigram-expansion ("verbose") cipher in which each plaintext letter becomes one
of two or three fixed two-letter codes.

**Nulls from the manuscript itself**: glyphs shuffled; words shuffled; words drawn i.i.d. from the
manuscript's own frequency distribution (right vocabulary, right frequencies, no syntax); text
generated from the manuscript's own order-1, order-2 and order-3 glyph Markov models.

---

## 2. Method

- **Entropies.** H0 is the plug-in unigram entropy. H1 and H2 are plug-in conditional entropies
  H(X_k | X_0..X_{k-1}) = H_k - H_{k-1}. Plug-in estimates are biased low, so every claim rests on
  the **held-out** number instead: a k-th order Markov model with add-0.25 smoothing, trained on
  4/5 (or 2/3) of the data and scored on the held-out fifth, reported in bits per symbol. Held-out
  bits are comparable across corpora with different alphabet sizes, which plug-in estimates are not.
- **Equal budgets.** Character-level comparisons use 120,000 symbols per corpus; word-level
  comparisons use 10,000 tokens. Where a corpus is smaller than the budget, its whole text is used
  and the size is reported.
- **Prediction.** Out-of-sample top-1 accuracy of an order-k model, with the most-frequent-symbol
  rate as baseline.
- **Repetition.** Rate of `w[i] == w[i+d]` for each distance d, divided by the same quantity under
  an i.i.d. draw from the corpus's own word frequencies (Σp²). A ratio of 1.0 means "no structure
  beyond the vocabulary"; below 1 means active avoidance.
- **Distance between corpora.** Jensen-Shannon divergence between word distributions (top 1000
  types plus a REST bucket), on equal 10,000-token samples, with a permutation null built from
  random splits of the manuscript's own pages.

---

## 3. Word-level statistics

| corpus | tokens (full) | TTR @10k | hapax share of types | mean word len | len CV | top-1 word share | Zipf slope (r1-1000) | Heaps beta |
|---|---|---|---|---|---|---|---|---|
| VMS all | 36589 | 0.327 | 0.732 | 5.08 | 0.388 | 0.025 | -1.011 | 0.757 |
| VMS Currier A | 10845 | 0.343 | 0.742 | 5.14 | 0.407 | 0.044 | -0.985 | 0.781 |
| VMS Currier B | 22974 | 0.252 | 0.686 | 5.11 | 0.334 | 0.027 | -1.108 | 0.729 |
| Latin (Albert of Aix) | 125986 | 0.389 | 0.681 | 6.13 | 0.491 | 0.064 | -0.778 | 0.787 |
| Latin (Secreta Secretorum) | 39348 | 0.348 | 0.671 | 5.71 | 0.541 | 0.097 | -0.797 | 0.856 |
| Old Occitan (Bartsch) | 83272 | 0.321 | 0.690 | 4.06 | 0.527 | 0.045 | -0.897 | 0.792 |
| Hebrew (Genesis, unpointed) | 17644 | 0.407 | 0.672 | 4.42 | 0.310 | 0.021 | -0.786 | 0.838 |
| Hebrew (Genesis, pointed) | 17644 | 0.407 | 0.672 | 4.59 | 0.354 | 0.021 | -0.786 | 0.838 |
| Arabic (Quran) | 77881 | 0.357 | 0.679 | 4.19 | 0.364 | 0.039 | -0.849 | 0.795 |
| Italian (Rettorica) | 32230 | 0.262 | 0.718 | 5.15 | 0.684 | 0.042 | -1.121 | 0.765 |
| Middle English (Cirurgie) | 91529 | 0.164 | 0.547 | 4.13 | 0.547 | 0.087 | -1.130 | 0.693 |
| Old Norse (Codex Wormianus) | 31570 | 0.311 | 0.701 | 4.03 | 0.467 | 0.054 | -0.921 | 0.803 |
| Old Spanish (Picatrix) | 110684 | 0.274 | 0.750 | 4.90 | 0.795 | 0.064 | -1.046 | 0.856 |

Voynich sits inside the natural range on every column. TTR 0.327 against 0.164-0.407; hapax share
0.732 against 0.547-0.750; word-length CV 0.388 against 0.310-0.795; Zipf slope -1.01 against
-1.13 to -0.78; Heaps exponent 0.757 against 0.693-0.856.

Note that word length in *characters* is not comparable across scripts (EVA writes one glyph as one
to three characters, and Hebrew and Arabic are written without vowels). At glyph level the
manuscript's mean word length is 4.63 glyphs with sd 1.75, i.e. short like Hebrew (4.44) and Arabic
(4.22), not anomalous.

### Zipf by rank range

| corpus | ranks 1-50 | ranks 1-200 | ranks 1-1000 | ranks 1-5000 |
|---|---|---|---|---|
| VMS all | -0.528 | -0.760 | -1.013 | -1.073 |
| VMS Currier A | -0.631 | -0.763 | -0.966 | -0.758 |
| VMS Currier B | -0.550 | -0.796 | -1.049 | -0.916 |
| Latin (Albert of Aix) | -0.804 | -0.736 | -0.797 | -0.957 |
| Old Occitan | -0.826 | -0.858 | -0.973 | -1.027 |
| Italian | -0.748 | -0.899 | -1.121 | -0.960 |
| Hebrew | -0.548 | -0.651 | -0.797 | -0.818 |
| Arabic | -0.744 | -0.795 | -0.920 | -0.987 |

---

## 4. Character and glyph statistics

| corpus | symbols | H0 | H1 | H2 | held-out b1 | held-out b2 | held-out b3 |
|---|---|---|---|---|---|---|---|
| VMS EVA characters | 20 | 3.844 | 2.305 | 2.057 | 2.336 | 2.134 | 2.187 |
| VMS glyphs | 28 | 3.863 | 2.505 | 2.291 | 2.550 | 2.412 | 2.522 |
| VMS glyphs Currier A | 26 | 3.896 | 2.640 | 2.409 | 2.715 | 2.625 | 2.843 |
| VMS glyphs Currier B | 26 | 3.851 | 2.341 | 2.141 | 2.370 | 2.241 | 2.339 |
| Latin (Albert of Aix) | 26 | 4.033 | 3.504 | 3.029 | 3.522 | 3.147 | 2.929 |
| Latin (Secreta) | 24 | 4.009 | 3.460 | 2.974 | 3.483 | 3.126 | 2.978 |
| Old Occitan (Bartsch) | 39 | 4.139 | 3.537 | 3.134 | 3.569 | 3.324 | 3.495 |
| Hebrew (Genesis, unpointed) | 27 | 4.220 | 3.860 | 3.237 | 3.938 | 3.665 | 3.720 |
| Hebrew (Genesis, pointed) | 28 | 4.292 | 3.879 | 3.191 | 3.958 | 3.629 | 3.686 |
| Arabic (Quran) | 36 | 4.531 | 4.009 | 3.222 | 4.038 | 3.540 | 3.497 |
| Italian (Rettorica) | 28 | 4.052 | 3.311 | 2.735 | 3.341 | 2.904 | 2.677 |
| Middle English (Cirurgie) | 27 | 4.218 | 3.620 | 2.989 | 3.649 | 3.194 | 2.934 |
| Old Norse (Codex) | 41 | 4.440 | 3.786 | 3.209 | 3.831 | 3.517 | 3.701 |
| CIPHER Latin->substitution | 26 | 4.041 | 3.499 | 2.955 | 3.526 | 3.145 | 3.021 |
| CIPHER Latin->Vigenere | 26 | 4.642 | 4.440 | 3.694 | 4.461 | 4.119 | 3.940 |
| CIPHER Latin->homophonic | 66 | 5.944 | 5.361 | 3.697 | 5.493 | 5.763 | 5.964 |
| CIPHER Latin->bigram expansion | 26 | 4.435 | 3.083 | 2.542 | 3.094 | 2.614 | 2.556 |
| NULL VMS glyphs shuffled | 27 | 3.878 | 3.875 | 3.814 | 3.884 | 3.955 | 4.333 |
| NULL VMS glyph order-1 Markov | 28 | 3.879 | 2.543 | 2.515 | 2.550 | 2.591 | 2.752 |
| NULL VMS glyph order-2 Markov | 28 | 3.876 | 2.538 | 2.313 | 2.546 | 2.384 | 2.535 |
| NULL VMS glyph order-3 Markov | 28 | 3.879 | 2.537 | 2.314 | 2.545 | 2.385 | 2.434 |

The pattern is consistent and it is not marginal: **unigram** entropy is only slightly below the
natural range (3.85 vs 4.01-4.53), but **conditional** entropy is a full bit below every natural
corpus at order 1 and stays below at order 2. The manuscript has an ordinary-sized alphabet and an
ordinary frequency profile; what is unusual is how tightly each symbol constrains the next.

### Out-of-sample prediction

| corpus | symbols | most-frequent baseline | order-1 | order-2 | order-3 |
|---|---|---|---|---|---|
| VMS glyphs | 28 | 0.148 | 0.354 | 0.422 | 0.419 |
| VMS EVA chars | 22 | 0.132 | 0.392 | 0.469 | 0.467 |
| Latin | 26 | 0.115 | 0.209 | 0.292 | 0.398 |
| Old Occitan | 39 | 0.129 | 0.226 | 0.286 | 0.321 |
| Hebrew | 27 | 0.116 | 0.178 | 0.261 | 0.293 |
| Arabic | 36 | 0.117 | 0.211 | 0.328 | 0.408 |
| CIPHER Latin->substitution | 26 | 0.115 | 0.211 | 0.297 | 0.392 |
| CIPHER Latin->bigram expansion | 26 | 0.088 | 0.311 | 0.380 | 0.413 |

"Given the previous two glyphs, the next glyph is correct 42% of the time" is the plainest way to
state the anomaly. Latin is at 29%, Arabic at 33%. Monoalphabetic substitution changes nothing
(21.1%/29.7% against Latin's 20.9%/29.2%), which is the expected result: a substitution is a
bijection and leaves every conditional entropy invariant. So the manuscript's predictability cannot
be produced by substituting a natural language, whatever alphabet is used.

Note the third column: at order 3 Latin (39.8%) and Arabic (40.8%) nearly catch up with the
manuscript (41.9%), because natural language keeps yielding structure from longer context while the
manuscript stops gaining almost immediately. That asymmetry - high local predictability, no
long-range gain - is the signature to explain.

### Error bars

| corpus | held-out b1 | held-out b2 | held-out b3 |
|---|---|---|---|
| VMS glyphs | 2.614 +/- 0.040 | 2.477 +/- 0.039 | 2.595 +/- 0.044 |
| VMS EVA chars | 2.408 +/- 0.043 | 2.205 +/- 0.042 | 2.262 +/- 0.045 |
| Latin | 3.514 +/- 0.007 | 3.127 +/- 0.015 | 2.924 +/- 0.020 |
| Old Occitan | 3.579 +/- 0.027 | 3.324 +/- 0.036 | 3.479 +/- 0.043 |
| Hebrew | 3.938 +/- 0.000 | 3.665 +/- 0.000 | 3.720 +/- 0.000 |
| Arabic | 4.017 +/- 0.022 | 3.502 +/- 0.037 | 3.455 +/- 0.044 |

---

## 5. Repetition

| corpus | adjacent-repeat excess (x i.i.d.) | excess d=2-5 | excess d=6-10 | repeated bigram coverage | repeated trigram coverage | repeated 4-gram coverage |
|---|---|---|---|---|---|---|
| VMS all | 2.63 | 2.93 | 2.57 | 0.199 | 0.008 | 0.000 |
| VMS Currier A | 2.18 | 1.85 | 1.52 | 0.115 | 0.003 | 0.000 |
| VMS Currier B | 1.85 | 2.21 | 2.02 | 0.215 | 0.009 | 0.000 |
| Latin (Albert of Aix) | 0.00 | 0.84 | 1.08 | 0.241 | 0.037 | 0.007 |
| Old Occitan | 0.10 | 1.78 | 1.78 | 0.282 | 0.038 | 0.009 |
| Italian | 0.02 | 1.53 | 1.61 | 0.421 | 0.121 | 0.034 |
| Hebrew | 0.62 | 4.93 | 5.68 | 0.204 | 0.053 | 0.019 |
| Arabic | 0.03 | 1.91 | 1.78 | 0.410 | 0.194 | 0.106 |
| Old Norse | 0.03 | 1.19 | 1.48 | 0.299 | 0.065 | 0.014 |

Two different things live in this table and they should not be merged.

**Adjacent repetition is a genuine anomaly.** The manuscript repeats the immediately preceding word
2.63 times more often than its own word frequencies predict. Every natural corpus is *below* its own
baseline - Latin 0.00, Italian 0.02, Arabic 0.03, Old Norse 0.03, Occitan 0.10, Hebrew 0.62.
Natural languages avoid `word word`; this text produces it. The effect is spread evenly through the
line (rate 0.9-1.2% at positions 1-9, only 0.4% at position 0), so it is not a line-initial rubric.

**The absence of long phrases is mostly a vocabulary effect.** Repeated-trigram coverage is 0.8% of
tokens against 3.7-19.4% for the controls, which looks dramatic, but normalised against each
corpus's own i.i.d. null the manuscript scores 6.5x, Old Occitan 6.1x, Latin 11.2x, Italian 14.0x.
Once vocabulary size is controlled for, the manuscript is at the bottom of the natural range, not
outside it.

### Vocabulary organisation

| corpus | distinct 2-symbol prefixes | mean types per prefix | largest family | share of tokens in top-20 prefixes |
|---|---|---|---|---|
| VMS all | 217 | 38.4 | 1134 | 0.789 |
| VMS Currier A | 145 | 25.1 | 531 | 0.796 |
| VMS Currier B | 187 | 27.0 | 657 | 0.820 |
| Latin (Albert of Aix) | 202 | 47.6 | 597 | 0.482 |
| Old Occitan | 298 | 27.1 | 331 | 0.502 |
| Hebrew | 400 | 15.9 | 465 | 0.466 |
| Arabic | 618 | 14.3 | 721 | 0.431 |

This is the strongest single word-level anomaly in the battery. 78.9% of the manuscript's tokens
begin with one of the top 20 two-glyph prefixes; no control exceeds 50%. The number of *distinct*
prefixes (217) and the mean family size are both unremarkable - what is remarkable is the
concentration. The text is built from a small set of openings, each with many continuations.

---

## 6. Transcription convention: how much of the anomaly is EVA?

| transcription | tokens | types | mean word len | H1 | H2 |
|---|---|---|---|---|---|
| EVA (Takahashi IT2a) body | 36589 | 8336 | 5.17 | 2.362 | 2.118 |
| Maximal (chirila) | 33111 | 6936 | 5.07 | 2.334 | 2.083 |
| Minimal (chirila) | 33111 | 6879 | 3.94 | 2.798 | 2.615 |
| Maximal Simplified (chirila) | 33111 | 6924 | 5.07 | 2.332 | 2.083 |
| EVA labels/marginalia only | 437 | 355 | 5.30 | 2.523 | 2.038 |

Same text, three conventions, three different answers for H1: 2.36 in EVA characters, 2.51 with
digraphs collapsed to single glyphs, 2.80 in the chirila glyph-collapsed encoding. Mean word length
moves from 5.07 to 3.94 characters.

Held-out order-1 bits move the same way: 2.34 (EVA characters) to 2.55 (glyphs). So roughly
**0.2 to 0.45 bits of the famous low entropy is an artefact of writing one glyph as several
characters**, and about 0.7 to 0.9 bits remains in the text itself. The anomaly shrinks under the
correction; it does not go away. Any published entropy figure for this manuscript that does not
state its glyph convention is not comparable to any other.

Labels and marginalia behave like the body text (H1 2.52 on 437 words), so their inclusion is not
driving anything.

---

## 7. Currier A and B

| comparison | word-distribution JSD (bits) | mean word length difference | H0 difference |
|---|---|---|---|
| Latin vs Latin (two halves) | 0.158 | 0.003 | 0.014 |
| Latin vs Occitan | 0.647 | 2.088 | 0.110 |
| Latin vs Italian | 0.670 | 0.956 | 0.038 |
| Occitan vs Italian | 0.632 | 1.063 | 0.065 |
| Hebrew vs Arabic | 0.679 | 0.281 | 0.338 |
| VMS A vs VMS B | 0.342 | 0.038 | 0.041 |
| permutation null for A vs B (300 random 114/82 page splits) | 0.089 +/- 0.005 | 0.057 +/- 0.042 | 0.010 +/- 0.007 |

A and B are not the same distribution: the observed word-distribution divergence is 0.342 against a
permutation null of 0.089 +/- 0.005 (no random split of the same pages came close in 300 draws).

They are also not two different languages. On the same scale, two halves of one Latin text sit at
0.158 and two different Romance languages sit at 0.63-0.67. The two hands are four times further
apart than random halves of one text and half as far apart as two languages. Their word-length
statistics are indistinguishable (5.14 vs 5.11 characters, difference 0.04) and their symbol
inventories are the same size. The honest description is: **one system, two vocabularies**, with B
more constrained than A (A: H1 2.64, held-out b1 2.72; B: H1 2.34, b1 2.37 - and B is the larger
sample).

---

## 8. Scorecard

Every statistic, the manuscript's value, and the range spanned by the nine natural-language
controls. "Outside" means no control reaches it. Two rows are marginal and should not be read as
anomalies: repeated bigram coverage (0.199 against a control minimum of 0.204) and repeated trigram
coverage, both discussed in section 5.

| statistic | Voynich | controls min | controls median | controls max | outside control range? |
|---|---|---|---|---|---|
| TTR @10k tokens | 0.327 | 0.164 | 0.321 | 0.407 | no |
| hapax share of types @10k | 0.732 | 0.547 | 0.681 | 0.750 | no |
| mean word length (EVA chars) | 5.081 | 4.031 | 4.421 | 6.135 | no |
| word-length CV (EVA chars) | 0.388 | 0.310 | 0.527 | 0.795 | no |
| Zipf slope (ranks 1-1000) | -1.011 | -1.130 | -0.897 | -0.778 | no |
| Heaps beta | 0.757 | 0.693 | 0.795 | 0.856 | no |
| H0 unigram (bits/symbol) | 3.847 | 4.007 | 4.135 | 4.526 | **yes** |
| H1 conditional (plug-in) | 2.371 | 3.292 | 3.530 | 3.966 | **yes** |
| H2 conditional (plug-in) | 2.104 | 2.670 | 2.966 | 3.131 | **yes** |
| held-out bits, order 1 (EVA chars) | 2.336 | 3.341 | 3.649 | 4.038 | **yes** |
| held-out bits, order 2 (EVA chars) | 2.134 | 2.904 | 3.324 | 3.665 | **yes** |
| held-out bits, order 1 (glyphs) | 2.550 | 3.341 | 3.649 | 4.038 | **yes** |
| held-out bits, order 2 (glyphs) | 2.412 | 2.904 | 3.324 | 3.665 | **yes** |
| next-symbol accuracy, order 1 | 0.354 | 0.178 | 0.211 | 0.226 | **yes** |
| next-symbol accuracy, order 2 | 0.422 | 0.261 | 0.292 | 0.328 | **yes** |
| adjacent-repeat excess over iid | 2.628 | 0.000 | 0.034 | 0.621 | **yes** |
| repeated bigram coverage | 0.199 | 0.204 | 0.299 | 0.421 | **yes** |
| repeated trigram coverage | 0.008 | 0.037 | 0.065 | 0.194 | **yes** |
| top-20 prefix share of tokens | 0.789 | 0.431 | 0.482 | 0.502 | **yes** |
| mean types per 2-symbol prefix | 38.415 | 14.320 | 27.131 | 47.569 | no |
| symbol positional concentration | 0.732 | 1.048 | 1.157 | 1.230 | **yes** |
| word bigram held-out bits | 10.929 | 10.474 | 11.445 | 11.817 | no |

---

## 9. Claims that survive

1. **Abnormally low conditional entropy.** H1 2.37 bits against 3.29-3.97; held-out 2.34 against
   3.34-4.04. Survives the EVA correction (2.55 at glyph level), survives every cipher control
   except the deliberately verbose ones, and survives every language control.
2. **Abnormally high short-range predictability.** 42% correct next-glyph prediction at order 2
   against 26-33%.
3. **Rigid prefix structure.** 79% of tokens in 20 openings against 43-50%.
4. **Positional rigidity.** Symbols are locked to word-initial, medial or final position far more
   tightly than in any control (weighted positional entropy 0.73 against 1.05-1.23).
5. **Adjacent word repetition.** 2.6x the i.i.d. baseline where every natural corpus is at or below
   it.
6. **Currier A and B are different populations** (JSD 0.342 against a null of 0.089), but the same
   system: identical word-length profile, same alphabet, comparable entropy.
7. **No long-range character structure.** The manuscript gains essentially nothing from context
   beyond order 2 (held-out b2 2.41, b3 2.52 - it gets *worse*), while Latin gains 0.20 bits and
   Italian, with the same 28-symbol alphabet, gains 0.23.

## 10. Claims that do not survive

1. **"Voynichese violates Zipf's law."** Slope -1.01 over ranks 1-1000, inside the natural range at
   every rank band tested.
2. **"The word-length distribution is anomalously narrow."** CV 0.388 against 0.310-0.795; Hebrew
   and Arabic are narrower.
3. **"Type-token ratio and hapax share are anomalous."** Both inside the natural range at matched
   sample size. This claim usually rests on comparing a 36,000-word text to a 500,000-word one.
4. **"Word order is unstructured."** Word-bigram held-out bits 10.93 against 10.47-11.82. Only the
   character level is anomalous.
5. **"The text has no formulaic repetition."** Absolute trigram repetition is the lowest in the
   battery, but relative to its own vocabulary it is within the natural range.

---

## 11. What else would explain this, other than a cipher

Four mechanical accounts were tested against the same measurements.

- **A second-order Markov generator.** Text generated from the manuscript's own order-2 glyph model
  reproduces its entropy profile almost exactly: held-out b1 2.55, b2 2.38, b3 2.53, against the
  manuscript's 2.55 / 2.41 / 2.52. In other words, the manuscript's character statistics are
  indistinguishable from those of a second-order Markov process - the text is *locally* rich and
  *globally* structureless. That is consistent with generation, and also with any encipherment that
  destroys structure beyond two symbols.
- **A verbose (bigram-expansion) cipher.** Gets prediction accuracy to 38.0%/41.3% against the
  manuscript's 42.2%/42.2%, and lands in the same entropy band. It also inflates word length, which
  the manuscript does not show.
- **A reduced-alphabet or class-based shorthand.** Collapsing Latin's vowels to a single symbol
  gives held-out b1 2.65 against the manuscript's 2.55; stripping vowels leaves the entropy
  unchanged (3.47). So alphabet reduction can buy most of the entropy effect without any cipher.
- **Ordinary language in an unusual script.** Fails: Hebrew and Arabic, both consonantal and both
  written without vowels, sit at 3.94 and 4.02 bits - nowhere near the manuscript.

| transformation of the same 10k Latin words | types | mean word len | H1 | held-out b1 | held-out b2 |
|---|---|---|---|---|---|
| Latin vowels stripped | 2737 | 3.44 | 3.443 | 3.474 | 3.365 |
| Latin vowels -> one symbol | 3198 | 6.11 | 2.631 | 2.645 | 2.488 |
| Latin consonants -> one symbol | 2741 | 6.11 | 1.774 | 1.776 | 1.723 |

None of these accounts reproduces the *combination*: low conditional entropy **and** prefix
concentration **and** adjacent-word repetition **and** the line-position effects below. Each is easy
to produce alone.

### Line-position effects (no control available)

| position in line | n (matched) | types | TTR | mean word len | H of final glyph | top final glyphs |
|---|---|---|---|---|---|---|
| line-initial | 4163 | 1880 | 0.452 | 5.50 | 2.533 | y(1326), r(840), n(834), l(621), o(246) |
| line-final | 4163 | 1865 | 0.448 | 4.81 | 2.580 | y(1623), m(687), n(623), l(465), r(360) |
| line-medial | 4163 | 968 | 0.233 | 5.12 | 1.878 | y(2268), l(775), n(610), r(379), s(58) |

Line-initial words are twice as diverse as line-medial words at matched sample size, line-final
words are shorter and end in `m` about six times more often than medial words do. Whatever produces
the text is sensitive to where it sits on the page, which no substitution cipher and no simple
Markov generator predicts.

---

## 12. Reproduction

| script | what it does |
|---|---|
| `parse_vms.py` | EVA interlinear file to word table with page/line/paragraph/Currier tags and glyph tokenisation |
| `corpora.py` | loads every control corpus, normalises it, builds the cipher controls |
| `vstats.py` | entropy, held-out cross-entropy, Zipf, Heaps, repetition, JSD, null generators |
| `battery.py` | main table at 10k-token windows (out/results.json) |
| `battery2.py` | equal-budget held-out entropy at orders 0-4 (out/heldout_equal.json) |
| `battery3.py` | Currier A/B with permutation test, conventions, line positions (out/part3.json) |
| `battery4.py` | normalised repetition, Zipf detail, prefix families, transformations (out/part4.json) |
| `battery5.py` | positional entropy, prediction accuracy, bootstrap (out/part5.json) |
| `scorecard.py` | positional concentration, word-bigram predictability, scorecard (out/scorecard.json) |
| `make_report.py` | fills this report from the JSON |

Run `./run_all.sh`. Python 3 standard library only; no dependencies.

Input checksums (sha256, first 16 hex):

| file | bytes | sha256 |
|---|---|---|
| `data/IT2a-n.txt` (Voynich EVA, from voynich.nu) | 342104 | 7f27a8b0feed8f6d |
| `data/chirila_Latin_Aix.txt` | 900782 | ddf79d5cb957ade7 |
| `data/bartsch_chrestomathiepro00bart.txt` (archive.org OCR) | 1236702 | dd2f51a49ae8f1dd |
| `data/dl_032d241c.out` (Sefaria Genesis JSON) | 443132 | c1f2691b4f9fa36f |
| `data/dl_9899c7bc.out` (tanzil Quran) | 1370878 | bf4f57b968d03f41 |

Sources: `https://www.voynich.nu/data/IT2a-n.txt`; `https://raw.githubusercontent.com/chirila/Voynich-public/HEAD/Corpora/Historical_texts/<name>`;
`https://archive.org/download/chrestomathiepro00bart/chrestomathiepro00bart_djvu.txt`;
`https://www.sefaria.org/api/v3/texts/Genesis?version=hebrew`;
`https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=txt-2&agree=true`.

## 13. Not done, and open

- No test of the "hoax/gibberish" hypothesis beyond the Markov nulls. A proper test needs a
  generation model with the manuscript's word-length and prefix statistics, which would be a
  modelling exercise, not a measurement.
- No entropy-rate estimate that controls for alphabet size analytically (the order-3 comparison is
  confounded by context-space size; the Italian comparison, same 28 symbols, is the workaround used
  here).
- The two transcription copies disagree by 9.5% of tokens; the source of the difference is not
  localised.
- Line-position effects have no natural-language control here because the control corpora have no
  line structure. A verse corpus with line breaks would settle whether the effect is literary
  formatting or something else.
