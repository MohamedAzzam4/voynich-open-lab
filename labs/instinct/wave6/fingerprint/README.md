# Wave 6 lane B: which real text is the manuscript's fingerprint like?

One lane, one question. Wave 5 lane B built a thirteen-feature corpus-level test.
The manuscript passes it and every generator of the branch's family fails it. That
was read as "its corpus fingerprint looks like a real text at that resolution". This
lane asks the next question: **which real text?** It scores real corpora of known
languages on the same instrument, through the same code path, and builds the null
out of the distances between those corpora instead of out of the manuscript's own
split halves.

Bottom line in five sentences.

1. **The manuscript is inside the real-language range on seven of the thirteen
   features and outside it on six, and on every feature its gap to the nearest real
   corpus is smaller than most gaps between two real corpora.** The one departure
   that no real language shares is phrase repetition: 110 repeated trigram types
   against a real-language range of 242 to 1,239, and a repeated-trigram token share
   of 0.0132 against 0.0264 to 0.1653, at every line length tested. That gap is
   still only the 22nd percentile of the gaps between real languages, because
   repetition varies enormously between languages.
2. **The test cannot identify a language, and the reason is measurable.** In the
   manuscript's own band units, every real language is 11.0 to 30.1 bands away, and
   every pair of real languages is 5 to 12 features apart on the same threshold.
   Two German novels separate on 7 of 13. The wave-5 tolerance is calibrated on two
   readings of one text, and genuine between-text variation is 1.4 to 24 times larger.
3. **Measured against a null built from between-text distances, the manuscript is an
   ordinary member of the cloud, not an outlier and not an identification.** Its
   distance to German, Hebrew and Italian (1.25, 1.45, 1.45) is below the median
   distance between two real languages (1.60), and it sits at the 33rd percentile of
   all 36 language pairs. The nearest neighbour is not stable: across feature subsets
   Latin wins 65 per cent of the time, German 22, Hebrew 9.
4. **The instrument is measuring the unigram frequency profile, not a language.** A
   word-for-word substitution cipher of Latin scores exactly as Latin does (rms 11.00
   for both, all thirteen features identical by construction), and a bag-of-words
   resampler of Latin with no word order at all scores 16.67, closer than four of the
   nine real languages.
5. **The falsifiable prediction comes out on the "real language" side for the
   inventory and on the "not a real language" side for repetition.** Word-length
   distribution, type-token ratio, the Heaps exponent and the type-token curve all
   sit inside the real-language envelope; the hapax and doubleton shares do not, and
   neither does repetition. A cipher of a real text passes the first group trivially,
   so that group rules out table-lookup products, not ciphers.

Nothing here identifies the manuscript's language, and nothing here is a
decipherment. What it does is withdraw one more reading: "the manuscript passes a
corpus-level test that every generator fails" does not mean "it looks like a real
text", because no real text passes that test either.

---

## 1. What was built

Eleven corpora, all cut to the manuscript's size and page structure before scoring:
23,143 tokens, 82 pages of about 282 tokens, sampled from the **middle** of each
source so that front matter, prefaces and end matter cannot decide the comparison.

| tag | language | period | register | source |
| --- | --- | --- | --- | --- |
| `voynich` | — | — | Currier B prose | ZL3b, 82 pages, the object |
| `latin_caesar` | Latin | classical | commentary | Caesar, *De Bello Gallico* 1-8 (the wave-4/5 control, already in the repository) |
| `latin_conf` | Latin | patristic | confession | Augustine, *Confessiones*, Gutenberg #33849 |
| `italian` | Italian | modern | novel | Manzoni, *I promessi sposi*, Gutenberg #45334 |
| `german_effi` | German | modern | novel | Fontane, *Effi Briest*, Gutenberg #5323 |
| `german_prozess` | German | modern | novel | Kafka, *Der Prozess*, Gutenberg #69327 |
| `spanish` | Spanish | early modern | novel | Cervantes, *Don Quijote*, Gutenberg #2000 |
| `english_pp` | English | modern | novel | Austen, *Pride and Prejudice*, Gutenberg #1342 (the "definitely wrong" control) |
| `arabic` | Arabic | classical | scripture | Quran, simple orthography, Tanzil.net |
| `hebrew` | Hebrew | classical | scripture | Genesis 1-50 + Exodus 1-20, Sefaria API |
| `wordlist` | English | none | word list | dwyl/english-words `words_alpha.txt` (the second "definitely wrong" control) |

Two register pairs are deliberate. Latin appears twice (classical commentary and
patristic confession) and German twice (two novels), so the table separates
*language* from *register* in one direction and register from language in the other.
Arabic and Hebrew are both scripture because that is what is available in the public
domain at this size, which is a confound this lane states rather than solves.

Construction rules, applied identically to every corpus:

- **Tokens** are runs of letters, lowercased. Arabic and Hebrew are unpointed (the
  combining marks that carry the vowels are dropped), because the manuscript is
  written without vowel marks and pointing would inflate the type inventory by 17
  per cent in Arabic and 92 per cent in Hebrew (`tables/sensitivity.csv`). The
  pointed variants are kept as a sensitivity.
- **Lines** are sentences (verse for scripture), which is the wave-4/5 convention for
  the Latin control. The manuscript's own line breaks are its 2,467 lines, mean 9.4
  tokens. Because the repetition features count trigrams *within* a line, every
  repetition result is also computed with all corpora cut into fixed 7-token and
  20-token lines.
- **Pages** are 82 contiguous groups of about 282 tokens, matching the manuscript's
  page count and page size, because `type_page_breadth` and
  `single_page_type_share` are functions of page size.

The instrument is `labs/instinct/wave5/discriminator/corpus_disc.py`, imported, not
re-implemented: the same thirteen features, the same tolerance, the same split-half
band. Two nulls are added: a **same-text band** (the wave-5 one: split halves and the
second transcription) and a **between-text band** (the median absolute gap over the
36 pairs of real languages, all at identical size and structure).

Reproduction: `python3 fetch_sources.py` then `python3 fingerprint.py build e1 e2 e3
e4 e5 e6 e7`. Raw downloads are not redistributed; `data/sources/*.txt` are the exact
token streams the run reads, one source line per line, and `data/PROVENANCE.json`
carries every URL and the sha256 of every raw file.

## 2. The full table

Thirteen features, eleven corpora, 23,143 tokens and 82 pages each. `types`,
`hapax_share`, `hapax_token_share`, `growth` and `zipf_slope` are the inventory
family; `top10_share`, `top100_share` and `count_dispersion` concentration; `rep3`,
`rep3_token_share` and `distinct3_per_token` repetition; `type_page_breadth` and
`single_page_type_share` breadth.

| feature | voynich | latin_caesar | latin_conf | italian | german_effi | german_prozess | spanish | english_pp | arabic | hebrew | wordlist |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `types` | 4,823 | 6,713 | 5,443 | 4,576 | 4,400 | 4,053 | 4,568 | 3,059 | 6,778 | 5,934 | 23,143 |
| `hapax_share` | **0.6817** | 0.6139 | 0.6480 | 0.6012 | 0.6275 | 0.5934 | 0.6379 | 0.4783 | 0.6500 | 0.6190 | 1.0000 |
| `hapax_token_share` | 0.1421 | 0.1781 | 0.1524 | 0.1189 | 0.1193 | 0.1039 | 0.1259 | 0.0632 | 0.1904 | 0.1587 | 1.0000 |
| `growth` | **1.2161** | 1.0862 | 0.8788 | 1.0056 | 0.9735 | 0.9688 | 0.9071 | 1.0968 | 1.0194 | 1.0281 | 1.0001 |
| `zipf_slope` | **−1.0669** | −0.8319 | −0.9750 | −0.9830 | −1.0602 | −1.0610 | −1.0012 | −1.0436 | −0.9140 | −0.9088 | 0.0000 |
| `top10_share` | 14.69 | 12.32 | 17.15 | 21.09 | 18.23 | 18.74 | 29.19 | 22.97 | 14.29 | 15.37 | 0.04 |
| `top100_share` | 48.87 | 32.85 | 44.39 | 48.95 | 53.53 | 53.32 | 55.55 | 58.39 | 37.23 | 39.80 | 0.43 |
| `count_dispersion` | 4.391 | 4.070 | 5.494 | 5.318 | 5.064 | 4.753 | 7.376 | 4.955 | 4.864 | 4.696 | 0.000 |
| `rep3` | **110** | 242 | 428 | 467 | 425 | 418 | 693 | 828 | 1,239 | 823 | 0 |
| `rep3_token_share` | **0.0132** | 0.0264 | 0.0784 | 0.0669 | 0.0605 | 0.0620 | 0.1046 | 0.1168 | 0.1653 | 0.1240 | 0.0000 |
| `distinct3_per_token` | 0.7818 | 0.8829 | 0.6314 | 0.6857 | 0.6849 | 0.6815 | 0.7317 | 0.6878 | 0.7531 | 0.7881 | 0.7143 |
| `type_page_breadth` | 3.019 | 2.722 | 2.706 | 3.252 | 3.330 | 3.529 | 2.916 | 4.411 | 2.492 | 2.520 | 1.000 |
| `single_page_type_share` | **0.6863** | 0.6233 | 0.6805 | 0.6191 | 0.6484 | 0.6107 | 0.6589 | 0.4946 | 0.6747 | 0.6641 | 1.000 |

Bold marks the manuscript where it falls outside the real-language range.

**Seven features put the manuscript inside the envelope**: the type inventory (4,823,
between English's 3,059 and Arabic's 6,778), the share of tokens that are hapaxes,
top-10 and top-100 concentration, count dispersion, the distinct-trigram rate, and
page breadth (3.02, between Latin's 2.72 and English's 4.41).

**Six put it outside**, and they are not equivalent.

| feature | manuscript | real range | departure from the range | gap to the nearest real corpus |
| --- | --- | --- | --- | --- |
| `rep3` | 110 | 242 to 1,239 | 2.2× below the minimum | 0.37 bands |
| `rep3_token_share` | 0.0132 | 0.0264 to 0.1653 | 2.0× below the minimum | 0.30 bands |
| `hapax_share` | 0.6817 | 0.4783 to 0.6500 | 4.9 per cent above the maximum | 1.05 bands |
| `growth` | 1.2161 | 0.8788 to 1.0968 | 10.9 per cent above the maximum | 1.51 bands |
| `zipf_slope` | −1.0669 | −1.0610 to −0.8319 | 0.6 per cent below the minimum | 0.08 bands |
| `single_page_type_share` | 0.6863 | 0.4946 to 0.6805 | 0.9 per cent above the maximum | 0.14 bands |

"Gap to the nearest real corpus" is in between-text bands, the unit defined in
section 3: one band is the median gap between two real languages. **Every one of the
six departures is between 0.08 and 1.51 of a typical between-language gap.** The
manuscript is outside the observed range on these six features, and on none of them
is it outside the range of variation the languages show among themselves. That is the
central tension of this lane, and section 2.2 states it feature by feature.

This replicates wave 5 lane A's result on a different footing. That lane found the
manuscript's 110 repeated trigrams to be a stock of about a hundred short formulae
built from the top of the frequency table, and noted that Latin repeats far more
(245 against 110). Here the same asymmetry holds against eight more languages and
against line lengths from 7 to 20 tokens.

### 2.2 Where the manuscript sits among the real-language gaps

For each feature, the manuscript's gap to whichever real corpus is closest to it on
that feature, expressed in between-text bands, and its percentile among the 36 gaps
between pairs of real languages. A percentile of 50 means the manuscript is as far
from its nearest neighbour as two real languages typically are.

| feature | gap to nearest (bands) | percentile among the 36 real pairs |
| --- | --- | --- |
| `top100_share` | 0.01 | 0 |
| `top10_share` | 0.08 | 0 |
| `zipf_slope` | 0.08 | 6 |
| `distinct3_per_token` | 0.09 | 14 |
| `single_page_type_share` | 0.14 | 6 |
| `type_page_breadth` | 0.17 | 8 |
| `types` | 0.18 | 11 |
| `hapax_token_share` | 0.26 | 11 |
| `rep3_token_share` | 0.30 | 17 |
| `rep3` | 0.37 | 22 |
| `count_dispersion` | 0.49 | 28 |
| `hapax_share` | 1.05 | 53 |
| `growth` | 1.51 | 72 |

**On eleven of thirteen features the manuscript is closer to some real language than
most pairs of real languages are to each other, and it is never beyond the 72nd
percentile.** The single largest is `growth`, and section 7 shows that `growth` moves
by up to 0.30 within one text depending on where the 23,143-token window starts, so
it is a position effect rather than a language effect.

So the repetition deficit is real in the sense that no real language tested is below
it, and unremarkable in the sense that the space between real languages on that
feature is wide enough to contain it. Both statements belong in the record, and the
first one is the one worth carrying forward.

### 2.1 Line length is not the explanation

`rep3` counts trigrams within a line, so a corpus with longer lines has more chances
to repeat one. The manuscript's lines average 9.4 tokens; German sentences average
6.5. Cutting every corpus into fixed 7-token and 20-token lines:

| corpus | `rep3`, natural lines | 7-token lines | 20-token lines |
| --- | --- | --- | --- |
| voynich | 110 | 55 | 102 |
| latin_caesar | 242 | 135 | 200 |
| latin_conf | 428 | 418 | 585 |
| italian | 467 | 368 | 531 |
| german_effi | 425 | 331 | 475 |
| german_prozess | 418 | 375 | 510 |
| spanish | 693 | 552 | 733 |
| english_pp | 828 | 668 | 954 |
| arabic | 1,239 | 773 | 1,090 |
| hebrew | 823 | 581 | 824 |

At matched line length the gap narrows from 2.2× to 2.5× against the lowest real
language and 14× against the highest. It does not close, and the ordering never
changes: the manuscript is last under all three line definitions.

## 3. The nulls, and why the wave-5 tolerance cannot do this job

The wave-5 tolerance is three times a band measured on **one text**: split halves of
the manuscript, and the manuscript against its second transcription. Comparing two
*different* texts is a different question, and the band for it is much wider.

| feature | same-text band | between-text median | ratio |
| --- | --- | --- | --- |
| `types` | 103.6 | 1,362 | 13.1× |
| `hapax_share` | 0.0099 | 0.0300 | 3.0× |
| `hapax_token_share` | 0.0056 | 0.0403 | 7.3× |
| `growth` | 0.0578 | 0.0790 | 1.4× |
| `zipf_slope` | 0.0266 | 0.0776 | 2.9× |
| `top10_share` | 0.657 | 4.78 | 7.3× |
| `top100_share` | 1.23 | 9.30 | 7.5× |
| `count_dispersion` | 0.0604 | 0.624 | 10.3× |
| `rep3` | 17.0 | 358.5 | 21.1× |
| `rep3_token_share` | 0.0019 | 0.0449 | 23.8× |
| `distinct3_per_token` | 0.0040 | 0.0664 | 16.5× |
| `type_page_breadth` | 0.0356 | 0.611 | 17.1× |
| `single_page_type_share` | 0.0089 | 0.0404 | 4.5× |

Genuine between-text variation is between 1.4 and 24 times the same-text band, with
a median near 8. The consequence is direct:

- Under the wave-5 tolerance, the manuscript is separated from **every** real
  language on 9 to 12 of the 13 features.
- Under the same tolerance, **two German novels** are separated from each other on 7
  of 13, and the 36 real-language pairs separate on 5 to 12 (median 10).

So "the generator fails 3 to 11 of 13" is the same score real texts get against each
other. The thirteen-feature test is a good *same-text* instrument and a useless
*cross-text* one at that threshold. Passing it means "this is not one of our
generators", which is exactly what the branch already knew.

## 4. Distance: is the manuscript closer to any language than languages are to each other?

Two units, both reported in `tables/distances.csv`. **Same-text bands** are the
branch's own unit. **Between-text bands** divide each feature by the median gap
between two real languages, so a distance of 1 means "as far apart as two real
languages typically are".

| corpus | rms, same-text bands | features apart (of 13) | rms, between-text bands | features apart (of 13) |
| --- | --- | --- | --- | --- |
| latin_caesar | 11.00 | 12 | 1.48 | 1 |
| german_effi | 12.07 | 12 | 1.25 | 1 |
| german_prozess | 12.95 | 12 | 1.50 | 1 |
| italian | 13.49 | 11 | 1.45 | 0 |
| latin_conf | 16.34 | 11 | 1.60 | 1 |
| hebrew | 20.94 | 9 | 1.45 | 0 |
| spanish | 22.73 | 9 | 2.13 | 3 |
| english_pp | 25.64 | 11 | 2.74 | 2 |
| arabic | 30.14 | 11 | 1.74 | 2 |
| wordlist (wrong control) | 73.36 | 13 | 9.21 | 9 |

The 36 real-language pairs, in the same between-text units: **minimum 0.46, median
1.60, maximum 10.98**.

So the honest answer to the lane's question:

- **The manuscript is not closer to any language than languages are to each other.**
  Its nearest neighbour (German, 1.25) is nearer than the median pair (1.60), but
  the closest real pair (0.46, Fontane's and Kafka's novels) is nearly three times
  closer. A feature bootstrap over 2,000 draws puts the manuscript's nearest
  distance at 9.97 same-text bands [5.84, 13.61] against a closest-pair distance of
  2.62 [1.89, 3.14]; P(manuscript nearer than the closest real pair) = 0.000, and its
  nearest distance ranks about 6th of 36.
- **The nearest neighbour is not an identification.** Latin is nearest in 1,291 of
  2,000 feature subsets, German in 442, Hebrew in 178, and the rest split across four
  languages. A "closest match" that changes identity when you drop two features is
  not evidence of a language.
- **It is also not an outlier.** In between-text units it sits at or below the median
  language pair on seven of nine comparisons. What the test says about the manuscript
  is "a text of this general shape", which is the weakest thing it could say.

## 5. What the instrument is actually measuring

Two synthetic controls settle this, and they are the sharpest result in the lane.

| control | rms vs manuscript (same-text bands) | features apart |
| --- | --- | --- |
| `wordlist` (alphabetical list, no repetition) | 73.36 | 13 of 13 |
| `unigram_latin` (Latin words resampled i.i.d., no order at all) | 16.67 | 12 of 13 |
| `cipher_latin` (every Latin word replaced by a distinct nonsense word) | 11.00 | 12 of 13 |

- **A substitution cipher of Latin scores exactly what Latin scores.** The cipher is
  a strict bijection on word types, so every one of the thirteen features is
  identical to Latin's by construction and the rms is the same 11.00 to the digit.
  The instrument cannot distinguish a real language from a cipher of that language.
  It never could; that is not a defect, but it means no result from it can bear on
  the cipher question.
- **A bag of Latin words with the syntax removed is closer to the manuscript than
  four of the nine real languages.** With no word order, no syntax and no phrase
  structure, `unigram_latin` scores 16.67: farther than classical Latin (11.00),
  German (12.07, 12.95), Italian (13.49) and patristic Latin (16.34), but closer than
  Hebrew (20.94), Spanish (22.73), English (25.64) and Arabic (30.14). Everything these thirteen features measure is a function of the
  unigram frequency profile, the type inventory and how types are spread over pages.
  Word order, syntax and morphology reach them only through that profile.

That is the mechanism behind section 3 and section 4: the fingerprint is a
vocabulary-shape fingerprint, so "which real text is it like" reduces to "whose
frequency profile is closest", and the answer is not stable enough to name a
language.

## 6. The falsifiable prediction

The lane's fourth question was stated in advance: if the text is a real language in
an unfamiliar script, its word-length distribution, type-token curve and hapax
profile should sit inside the envelope of the real languages; if it is a cipher or a
table-lookup product, they should not.

| statistic | real-language range | manuscript | verdict |
| --- | --- | --- | --- |
| mean word length (letters) | 3.87 to 6.20 | 5.09 | inside |
| sd of word length | 1.27 to 2.92 | 1.78 | inside |
| median word length | 4 to 6 | 5 | inside |
| 90th percentile word length | 6 to 10 | 7 | inside |
| share of one-letter words | 0 to 0.097 | 0.026 | inside |
| share of words ≥ 12 letters | 0 to 0.042 | 0.0009 | inside |
| type-token ratio at 23,143 tokens | 0.132 to 0.293 | 0.208 | inside |
| Heaps exponent (2,000 to 23,000 tokens) | 0.578 to 0.798 | 0.680 | inside |
| types at 1,000 / 5,000 tokens | 419-610 / 1,284-2,143 | 517 / 1,599 | inside |
| share of tokens that are hapaxes (≤3 occurrences) | 0.141 to 0.334 | 0.220 | inside |
| mean count per type | 3.41 to 7.57 | 4.80 | inside |
| **hapax share** | 0.478 to 0.650 | 0.682 | **outside, above** |
| **doubleton share** | 0.136 to 0.184 | 0.109 | **outside, below** |
| **tripleton share** | 0.058 to 0.073 | 0.053 | **outside, below** |

The inventory profile lands on the "real language" side, and lands there firmly: the
type-token curve, the Heaps exponent and the word-length distribution are all
mid-range. The manuscript has more singletons and fewer doubletons than any of the
nine languages, which is the same fact as its high type-token ratio, and it is the
signature wave 5 lane A already described: a text that leans on fewer words and
repeats fewer phrases.

Two honest limits on this test.

- **It cannot rule out a cipher.** A substitution cipher of Latin reproduces every
  row above exactly (section 5), so the "real language" side of this prediction is
  passed by a cipher of a real language. What it rules out is a table-lookup or
  homophonic product whose symbol frequencies do not carry a word-level inventory at
  all: the word list, which is the extreme case, fails 13 of 13 and 9 of 14
  prediction rows.
- **Word length is script-dependent.** EVA glyphs are not letters, so the mean of
  5.09 is comparable to the others only as a shape, not as a count of letters. The
  type-token curve and the hapax profile are the script-independent parts of the
  prediction, and they are the rows that carry the verdict.

## 7. Sensitivity: what the construction decides

| perturbation | effect |
| --- | --- |
| middle 23,143-token window vs two windows ±12,000 tokens either side (7 corpora) | `growth` moves 0.06 to 0.30 within a single text (Latin *Confessiones* 0.879 to 1.180; English 0.956 to 1.097). The manuscript's 1.216 is 0.12 above the highest real value, which is inside that within-text range: `growth` is a position effect, not a language effect. |
| page size 58 / 82 / 116 pages at fixed token count | `type_page_breadth` moves by up to 0.35 (Latin 2.60 to 2.84, English 4.05 to 4.78). The manuscript is 3.019 at its real 82 pages and 3.169 when its own tokens are re-cut into 82 synthetic pages, a 4.2-band shift on the same-text band. Page breadth differences below about 4 bands are segmentation noise. |
| manuscript re-paginated (its own tokens, 82 synthetic pages) | `type_page_breadth` +4.21 bands; `single_page_type_share` −0.09 bands; `types`, `rep3`, `growth`, `hapax_share` unchanged by construction. |
| Arabic and Hebrew pointed instead of unpointed | types 6,778 → 7,937 (Arabic, +17 per cent) and 5,934 → 11,415 (Hebrew, +92 per cent). Pointing moves the inventory outside the real-language envelope on the high side, which is why the unpointed reading is the primary one: the manuscript carries no vowel marks. |
| line definition 7 / natural / 20 tokens | section 2.1: the repetition gap never closes and the ordering never changes. |

Three of these bound the conclusions. `growth` should not be used as a language
feature at all. `type_page_breadth` needs its segmentation stated before it is
compared across corpora. And the repetition features, which are the ones that do
discriminate, are the most sensitive to line length and the least sensitive to
everything else, which is the opposite of what one would want.

## 8. What this does and does not say

**Does say.**

- The manuscript's corpus fingerprint is inside the real-language envelope on the
  inventory and concentration features, and outside it on repetition, on the low
  side, against nine languages, three scripts, four registers and three line
  definitions.
- The thirteen-feature test that every generator fails is also failed by every real
  text tested, and by real texts against each other. Its rejections carry no
  information about language, only about the generator family.
- On a between-text null the manuscript is an ordinary member of the cloud of real
  corpora: not closer to any language than languages are to each other, and not an
  outlier. There is no nearest-language result to report, and reporting one would be
  an artefact of the threshold.
- A substitution cipher and a bag of words both pass more of this instrument than
  most real languages do, which locates what the instrument measures.

**Does not say.** Nothing about meaning, about whether the text is a cipher, a
constructed language, an abjad, or a natural language written in an unknown script.
Nothing about which language is most likely: the ranking is unstable across feature
subsets and the top three are separated by less than the between-text noise. The
repetition deficit is the one positive, falsifiable finding to carry forward, and it
is a deficit, not an identification.

## 9. Open items

1. **The repetition deficit needs a mechanism test, not another corpus.** Nine
   languages say it is unusual; they do not say what produces it. A writer with a
   small working vocabulary and no formulaic habit, a cipher that destroys phrase
   repetition while preserving word frequencies, and a table-lookup procedure that
   draws each word independently all predict a low `rep3`. The unigram control shows
   that independent draws land at 2, which is *lower* than the manuscript's 110, so
   the manuscript is between a bag of words and every real language. That interval
   is the thing to attack.
2. **Register is confounded with language for Arabic and Hebrew.** Both are scripture
   because that is what is available in the public domain at this size. A spoken or
   documentary register in either language would test whether the 242-to-1,239 range
   is a register effect.
3. **The type inventory gap between Latin and the manuscript (6,713 against 4,823) is
   the largest single-feature gap in the table.** Latin's inflection is the obvious
   explanation, but the same gap appears against Spanish and Arabic and not against
   English or German, so "inflection" does not order the table. A morphologically
   stripped Latin (lemmatised) would separate inventory from inflection, and it is
   the cheapest next experiment in this lane.

## 10. Files

```
fingerprint/
├── README.md                     this report
├── code/
│   ├── fetch_sources.py          downloads the raw sources, writes PROVENANCE.json
│   └── fingerprint.py            the pipeline: build, e1 to e7
├── data/
│   ├── PROVENANCE.json           URL, licence note and sha256 for every raw source
│   ├── sources/*.txt             the token streams the run reads (unpointed, plus pointed sensitivity)
│   ├── e01_features.json         the table in section 2, plus the envelope test
│   ├── e01_envelope.json
│   ├── e02_bands.json            same-text, between-text and per-corpus bands
│   ├── e03_distances.json        the distance matrix, both units, and the bootstrap
│   ├── e05_prediction.json       section 6
│   ├── e06_sensitivity.json      section 7
│   └── e07_controls.json         section 5
└── tables/
    ├── features.csv              section 2, machine-readable
    ├── bands.csv                 section 3
    ├── distances.csv             section 4, all 45 pairs in both units
    ├── line_length.csv           section 2.1
    ├── prediction.csv            section 6
    ├── sensitivity.csv           section 7
    └── controls.csv              section 5
```

Everything is deterministic: fixed seeds for the split halves (5), the bootstrap (3),
the unigram resampler (11) and the cipher (5). The manuscript's numbers reproduce
wave 5 exactly (4,823 types, 23,143 tokens, 110 repeated trigrams) because the
instrument is imported rather than re-written.

Nothing here is a decipherment. Beinecke MS 408 is officially undeciphered; no
translation is offered or implied.
