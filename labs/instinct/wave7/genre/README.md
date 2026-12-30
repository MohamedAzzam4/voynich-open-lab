# Wave 7 lane B: is the manuscript's low phrase repetition a genre effect?

One lane, one question. Wave 6 lane B compared the manuscript against eleven real
corpora and found exactly one departure that no real text shared: phrase repetition.
110 repeated trigram types against a real range of 242 to 1,239, and it stayed last
under three line definitions. Every one of those eleven corpora was **narrative
prose**: two German novels, an Italian novel, a Spanish novel, an English novel, an
epic, two scriptures, a confession, a commentary, and a word list. Narrative repeats
dialogue tags, names and formulaic openings. A herbal, a recipe collection, a
technical manual, a legal register or a dictionary does not.

This lane re-runs the same instrument, through the same code path, on fifteen
size-matched non-narrative corpora in four languages, and asks whether 110 is inside
the envelope of real non-narrative text.

## Bottom line in five sentences

1. **The anomaly does not survive the control, and should be withdrawn as an
   anomaly.** At natural lines 110 sits inside the non-narrative envelope of 107 to
   1,790, three repeated trigrams above the lowest real corpus in the set: Pliny's
   *Naturalis Historia* at 107, with Columella's agricultural manual at 129. At the
   line length matched to the manuscript's own 9.4 tokens it is 72 against a real
   minimum of 77, a gap of five, which is half the shift its own second transcription
   produces (11) and a two-hundredth of the median gap between two non-narrative
   corpora (597).
2. **Register moves this feature by more than the anomaly was worth.** Within a
   single language, rep3 spans 8.8x in Latin (107 to 940), 3.3x in German, 2.9x in
   English and 2.7x in Italian. The wave-6 anomaly was a 2.2x shortfall against
   narrative. Genre alone is enough to cover it, and genre is not a subtle effect
   here: it is the largest single source of variation in the feature.
3. **The two inventory features that also fell outside the wave-6 envelope behave
   differently.** Hapax share is now comfortably inside (Pliny 0.741 against the
   manuscript's 0.682), and so is tripleton share. Doubleton share is the one feature
   that stays outside, at 0.109 against a non-narrative minimum of 0.121, and it is
   the only result in this lane that a genre control does not dissolve.
4. **Measured against chance rather than against raw counts, the manuscript is inside
   the real range but in its bottom quarter.** Shuffling each corpus's own words
   within its own line lengths, the manuscript's 110 is 9.3x its chance level, where
   real texts run 3.8x to 145x. It has real phrase structure, about nine times what
   its vocabulary profile forces; it has less of it than most prose and more than a
   dictionary.
5. **What survives is a weaker and differently shaped claim.** Not "the manuscript
   repeats phrases less than any real language", which is false, but "it repeats them
   less than most real texts, at the level of a natural-history or technical register
   with a much larger vocabulary than its own". The size-matched run makes that
   concrete: at 5,864 tokens the manuscript gives 15 repeated trigrams and Columella
   18, and at 9-token lines both give 10.

Nothing here is a decipherment. Beinecke MS 408 is officially undeciphered and no
translation is offered or implied.

---

## 1. What was built

Fifteen new corpora, all cut to the manuscript's size and page structure before
scoring: 23,143 tokens, 82 pages of about 282 tokens, sampled from the **middle** of
each source. Construction is wave 6's, imported rather than re-written:
`wave6/fingerprint/code/fingerprint.py` supplies the tokenizer, the sentence splitter,
the 23,143-token cut, the pagination and the mid-text sampling, and
`wave5/discriminator/corpus_disc.features` is the instrument. The nine narrative
corpora are the wave-6 corpora, scored again through the same path; they reproduce
wave 6's table exactly (6,713 types and 242 trigrams for Caesar, 4,823 and 110 for the
manuscript, and so on).

| tag | language | register | source |
| --- | --- | --- | --- |
| `english_recipes` | English | recipe collection | Farmer, *The Boston Cooking-School Cook Book* (1896), PG #65061 |
| `english_recipes2` | English | recipe / household manual | Beeton, *The Book of Household Management* (1861), PG #10136 |
| `english_herbal` | English | herbal | Culpeper, *The Complete Herbal* (1653), PG #49513 |
| `english_law` | English | legal treatise | Blackstone, *Commentaries on the Laws of England*, Book I (1765), PG #30802 |
| `english_tech` | English | technical manual | Bourne, *A Catechism of the Steam Engine* (1850), PG #10998 |
| `english_index` | English | dictionary / index | Nuttall, *The Nuttall Encyclopaedia* (1900), PG #12342 |
| `english_med` | English | medical manual | Buchan, *Domestic Medicine* (1769), PG #74359 |
| `italian_recipes` | Italian | recipe collection | Artusi, *La scienza in cucina e l'arte di mangiar bene* (1891), PG #59047 |
| `german_recipes` | German | recipe collection | Heyl, *Volks-Kochbuch* (1905), PG #13921 |
| `german_pharm` | German | pharmacognosy manual | Tschirch, *Handbuch der Pharmakognosie*, Bd. 2 (1912), PG #71452 |
| `latin_recipes` | Latin | recipe collection | Apicius, *De Re Coquinaria* (The Latin Library) |
| `latin_law` | Latin | legal textbook | Gaius, *Institutiones* (The Latin Library) |
| `latin_agri` | Latin | agricultural manual | Columella, *De Re Rustica* (The Latin Library) |
| `latin_arch` | Latin | technical manual | Vitruvius, *De Architectura* (The Latin Library) |
| `latin_nat` | Latin | natural history | Pliny the Elder, *Naturalis Historia* 2-5 (The Latin Library) |

Why these. Latin and English each get a narrative baseline **and** four to six
non-narrative registers in the same language, so register can be separated from
language. Two recipe collections in English give a within-register spread. Latin is
the important arm: it contains the wave-4/5 control (Caesar), a patristic memoir
(Augustine), and five technical, legal, natural-historical and recipe texts read by
the same reader, so a difference between Caesar and Pliny cannot be a tokenizer or a
script difference.

The Latin Library texts are parsed with `wave4.latin_corpus`, the function that built
the Caesar control (paragraph = page, sentence = line, ASCII letters only), so the
Latin arm is internally consistent. The Gutenberg texts go through wave 6's
`sentences()`.

`latin_recipes` is the one corpus that cannot be scored at 23,143 tokens: the
digitised Apicius is 5,864 tokens. It is kept because it is the recipe register in the
language where the manuscript-shaped comparison matters most, and it is handled two
ways: reported at its own size with the caveat stated, and used as the size for the
matched run in section 7.

Reproduction: `python3 fetch_sources.py` then `python3 genre.py build e1 e2 e3 e4 e5
e6`. Raw downloads are not redistributed; `data/sources/*.txt` are the exact token
streams the run reads, one source line per line, and `data/PROVENANCE.json` carries
every URL and the sha256 of every raw file.

## 2. The full table: repetition under four line definitions

`rep3` is the count of trigram types occurring at least twice **within a line**;
`share` is the fraction of trigram positions that start one; `distinct3` is distinct
trigrams per token; `excess` is section 6. Lines are natural sentences, or fixed
windows of 7, 9 or 20 tokens. **9 tokens is the matched definition**: the
manuscript's own lines average 9.4.

| corpus | family | register | rep3 nat | rep3 7 | rep3 9 | rep3 20 | share nat | share 9 | distinct3 nat | mean line | excess nat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `voynich` | the object | Currier B prose | 110 | 55 | 72 | 102 | 0.0132 | 0.0085 | 0.7818 | 9.4 | 9.3x |
| `latin_caesar` | narrative | commentary | 242 | 135 | 157 | 200 | 0.0264 | 0.0197 | 0.8829 | 19.1 | 68.2x |
| `latin_conf` | narrative | confession | 428 | 418 | 472 | 585 | 0.0784 | 0.0708 | 0.6314 | 5.4 | 24.0x |
| `italian` | narrative | novel | 467 | 368 | 410 | 531 | 0.0669 | 0.0532 | 0.6857 | 6.6 | 14.8x |
| `german_effi` | narrative | novel | 425 | 331 | 377 | 475 | 0.0605 | 0.0479 | 0.6849 | 6.6 | 16.1x |
| `german_prozess` | narrative | novel | 418 | 375 | 408 | 510 | 0.0620 | 0.0557 | 0.6815 | 6.5 | 17.2x |
| `spanish` | narrative | novel | 693 | 552 | 600 | 733 | 0.1046 | 0.0882 | 0.7317 | 9.0 | 4.2x |
| `english_pp` | narrative | novel | 828 | 668 | 767 | 954 | 0.1168 | 0.1017 | 0.6878 | 7.2 | 11.3x |
| `arabic` | narrative | scripture | 1,239 | 773 | 887 | 1,090 | 0.1653 | 0.1259 | 0.7531 | 12.4 | 145.5x |
| `hebrew` | narrative | scripture | 823 | 525 | 596 | 757 | 0.1240 | 0.0996 | 0.7881 | 14.2 | 78.5x |
| `english_recipes` | non-narrative | recipe collection | 1,790 | 1,670 | 1,837 | 2,207 | 0.4309 | 0.3619 | 0.4607 | 5.8 | 27.1x |
| `english_recipes2` | non-narrative | recipe / household manual | 1,221 | 1,098 | 1,223 | 1,456 | 0.2116 | 0.1898 | 0.6230 | 6.7 | 7.9x |
| `english_herbal` | non-narrative | herbal | 1,323 | 1,106 | 1,246 | 1,507 | 0.2153 | 0.1911 | 0.6505 | 7.8 | 7.9x |
| `english_law` | non-narrative | legal treatise | 958 | 832 | 943 | 1,132 | 0.1627 | 0.1448 | 0.6509 | 6.6 | 5.9x |
| `english_tech` | non-narrative | technical manual | 1,536 | 1,253 | 1,410 | 1,693 | 0.2547 | 0.2293 | 0.6531 | 8.7 | 4.8x |
| `english_index` | non-narrative | dictionary / index | 623 | 493 | 575 | 701 | 0.0953 | 0.0828 | 0.6860 | 6.9 | 3.8x |
| `english_med` | non-narrative | medical manual | 1,513 | 1,253 | 1,413 | 1,670 | 0.2600 | 0.2254 | 0.6209 | 7.6 | 9.3x |
| `italian_recipes` | non-narrative | recipe collection | 1,242 | 1,014 | 1,172 | 1,384 | 0.2240 | 0.1934 | 0.6322 | 7.6 | 20.9x |
| `german_recipes` | non-narrative | recipe collection | 947 | 1,052 | 1,174 | 1,429 | 0.1992 | 0.1978 | 0.5436 | 4.7 | 18.6x |
| `german_pharm` | non-narrative | pharmacognosy manual | 288 | 304 | 346 | 448 | 0.0495 | 0.0451 | 0.5762 | 4.2 | 32.5x |
| `latin_recipes` † | non-narrative | recipe collection | 391 | 275 | 316 | 392 | 0.2255 | 0.1904 | 0.6975 | 10.7 | 50.5x |
| `latin_law` | non-narrative | legal textbook | 940 | 614 | 665 | 851 | 0.1151 | 0.1078 | 0.8205 | 14.6 | 80.5x |
| `latin_agri` | non-narrative | agricultural manual | 129 | 85 | 87 | 109 | 0.0143 | 0.0106 | 0.8688 | 15.7 | 23.9x |
| `latin_arch` | non-narrative | technical manual | 269 | 169 | 211 | 256 | 0.0325 | 0.0425 | 0.8541 | 13.2 | 18.3x |
| `latin_nat` | non-narrative | natural history | 107 | 59 | 77 | 90 | 0.0120 | 0.0094 | 0.8710 | 16.1 | 31.9x |

† `latin_recipes` is scored at its own 5,864 tokens, not at 23,143 (section 1). It is
in this table for completeness and should be read against section 7, not against the
other rows.

Two things in that table matter more than the rest.

**The lowest real value in the whole set is not narrative.** Pliny's *Naturalis
Historia* gives 107 repeated trigram types at natural lines, 59 at 7 tokens, 77 at 9
and 90 at 20, against the manuscript's 110, 55, 72 and 102. Columella's agricultural
manual gives 129, 85, 87 and 109. The manuscript is not the bottom of this
distribution at natural lines; it is second from the bottom, above Pliny. At 7 and 9
tokens it is bottom, by four and five trigrams.

**The non-narrative distribution is enormous and its bottom end is the technical
register.** English non-narrative spans 623 to 1,790; Latin spans 107 to 940. The
Latin minimum and the English minimum are both technical/informational prose with
large vocabularies (Pliny 9,657 types, Nuttall 5,297). Recipe collections sit at the
top of every language (1,790 English, 1,242 Italian, 947 German, 391 Apicius at a
fifth of the size), because a recipe repeats its own procedural formulae. Wave 6's
narrative set sat in the middle of that range and its minimum, Caesar at 242, was
never the minimum of real text; it was the minimum of real **narrative** text.

The pure word list is not the relevant list-like comparison. Wave 6's `wordlist`
control, an alphabetical list in which no word occurs twice, has rep3 = 0 by
construction, so it sits far below everything and tells you only that the manuscript
is not a word list. `english_index` (Nuttall's encyclopaedia, 23,143 tokens of
headword-plus-definition entries) is the list-like text a real corpus can actually
look like, and it gives 623, well above the manuscript. The manuscript is not close
to a list on this feature; it is close to Pliny.

## 3. The full 13-feature table

Every corpus, the instrument's thirteen features, natural lines, 23,143 tokens, 82
pages. `latin_recipes` is at 5,864 tokens.

| corpus | `types` | `hapax_share` | `hapax_token_share` | `growth` | `zipf_slope` | `top10_share` | `top100_share` | `count_dispersion` | `rep3` | `rep3_token_share` | `distinct3_per_token` | `type_page_breadth` | `single_page_type_share` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `voynich` | 4,823 | 0.6817 | 0.1421 | 1.2161 | −1.0669 | 14.69 | 48.87 | 4.391 | 110 | 0.0132 | 0.7818 | 3.019 | 0.6863 |
| `latin_caesar` | 6,713 | 0.6139 | 0.1781 | 1.0862 | −0.8319 | 12.32 | 32.85 | 4.070 | 242 | 0.0264 | 0.8829 | 2.722 | 0.6233 |
| `latin_conf` | 5,443 | 0.6480 | 0.1524 | 0.8788 | −0.9750 | 17.15 | 44.39 | 5.494 | 428 | 0.0784 | 0.6314 | 2.706 | 0.6805 |
| `italian` | 4,576 | 0.6012 | 0.1189 | 1.0056 | −0.9830 | 21.09 | 48.95 | 5.318 | 467 | 0.0669 | 0.6857 | 3.252 | 0.6191 |
| `german_effi` | 4,400 | 0.6275 | 0.1193 | 0.9735 | −1.0602 | 18.23 | 53.53 | 5.064 | 425 | 0.0605 | 0.6849 | 3.330 | 0.6484 |
| `german_prozess` | 4,053 | 0.5934 | 0.1039 | 0.9688 | −1.0610 | 18.74 | 53.32 | 4.753 | 418 | 0.0620 | 0.6815 | 3.530 | 0.6107 |
| `spanish` | 4,568 | 0.6379 | 0.1259 | 0.9071 | −1.0012 | 29.19 | 55.55 | 7.376 | 693 | 0.1046 | 0.7317 | 2.916 | 0.6589 |
| `english_pp` | 3,059 | 0.4783 | 0.0632 | 1.0968 | −1.0436 | 22.97 | 58.39 | 4.955 | 828 | 0.1168 | 0.6878 | 4.411 | 0.4946 |
| `arabic` | 6,778 | 0.6500 | 0.1904 | 1.0194 | −0.9140 | 14.29 | 37.23 | 4.865 | 1,239 | 0.1653 | 0.7531 | 2.492 | 0.6747 |
| `hebrew` | 5,934 | 0.6190 | 0.1587 | 1.0281 | −0.9088 | 15.37 | 39.80 | 4.696 | 823 | 0.1240 | 0.7881 | 2.520 | 0.6641 |
| `english_recipes` | 1,804 | 0.3553 | 0.0277 | 0.8489 | −1.1659 | 22.15 | 58.71 | 3.916 | 1,790 | 0.4309 | 0.4607 | 6.334 | 0.3897 |
| `english_recipes2` | 3,453 | 0.5334 | 0.0796 | 1.1235 | −0.9855 | 28.92 | 54.83 | 6.809 | 1,221 | 0.2116 | 0.6230 | 3.756 | 0.5618 |
| `english_herbal` | 2,779 | 0.4473 | 0.0537 | 1.1042 | −1.0242 | 28.79 | 56.81 | 5.948 | 1,323 | 0.2153 | 0.6505 | 4.567 | 0.4696 |
| `english_law` | 3,631 | 0.5296 | 0.0831 | 0.9920 | −1.0071 | 28.05 | 56.48 | 7.017 | 958 | 0.1627 | 0.6509 | 3.555 | 0.5682 |
| `english_tech` | 2,413 | 0.4331 | 0.0452 | 0.9461 | −1.0310 | 32.91 | 61.35 | 6.905 | 1,536 | 0.2547 | 0.6531 | 4.634 | 0.4671 |
| `english_index` | 5,297 | 0.6141 | 0.1406 | 0.9621 | −0.9273 | 30.46 | 51.29 | 8.894 | 623 | 0.0953 | 0.6860 | 2.604 | 0.6415 |
| `english_med` | 2,785 | 0.4413 | 0.0531 | 1.0279 | −0.9901 | 29.51 | 56.73 | 5.903 | 1,513 | 0.2600 | 0.6209 | 4.725 | 0.4596 |
| `italian_recipes` | 3,602 | 0.5344 | 0.0832 | 1.0796 | −0.9885 | 22.80 | 51.54 | 5.279 | 1,242 | 0.2240 | 0.6322 | 4.012 | 0.5533 |
| `german_recipes` | 3,056 | 0.5177 | 0.0684 | 1.1036 | −1.0676 | 22.67 | 56.76 | 4.904 | 947 | 0.1992 | 0.5436 | 4.270 | 0.5546 |
| `german_pharm` | 6,277 | 0.6239 | 0.1692 | 1.0198 | −0.8799 | 17.11 | 41.12 | 5.406 | 288 | 0.0495 | 0.5762 | 2.439 | 0.6618 |
| `latin_recipes` | 1,493 | 0.5908 | 0.1504 | 0.6648 | −0.9987 | 22.36 | 53.80 | 3.693 | 391 | 0.2255 | 0.6975 | 3.060 | 0.6082 |
| `latin_law` | 4,318 | 0.5095 | 0.0951 | 1.1157 | −0.9100 | 14.83 | 43.61 | 3.946 | 940 | 0.1151 | 0.8205 | 3.306 | 0.5695 |
| `latin_agri` | 8,330 | 0.6759 | 0.2433 | 1.0316 | −0.8132 | 13.11 | 32.25 | 5.006 | 129 | 0.0143 | 0.8688 | 2.200 | 0.6906 |
| `latin_arch` | 6,960 | 0.6522 | 0.1961 | 1.1195 | −0.8627 | 16.57 | 38.53 | 5.441 | 269 | 0.0325 | 0.8541 | 2.354 | 0.6823 |
| `latin_nat` | 9,657 | 0.7407 | 0.3091 | 1.0093 | −0.8154 | 11.67 | 27.62 | 4.987 | 107 | 0.0120 | 0.8710 | 1.944 | 0.7583 |

The nine narrative rows are wave 6's numbers, reproduced here to the digit through
the same code path.

## 4. The envelope tests

Is the manuscript inside the real range, once the real range includes
non-narrative text? Ranges are min-to-max over the corpora in each family.

| statistic | manuscript | narrative range | non-narrative range | all real | verdict |
| --- | --- | --- | --- | --- | --- |
| `rep3`, natural lines | 110 | 242 - 1,239 | **107 - 1,790** | 107 - 1,790 | **inside** |
| `rep3`, 7-token lines | 55 | 135 - 773 | **59 - 1,670** | 59 - 1,670 | outside, below by 4 |
| `rep3`, 9-token lines | 72 | 157 - 887 | **77 - 1,837** | 77 - 1,837 | outside, below by 5 |
| `rep3`, 20-token lines | 102 | 200 - 1,090 | **90 - 2,207** | 90 - 2,207 | **inside** |
| `rep3_token_share`, natural | 0.0132 | 0.0264 - 0.1653 | **0.0120 - 0.4309** | 0.0120 - 0.4309 | **inside** |
| `rep3_token_share`, 9-token | 0.0085 | 0.0197 - 0.1259 | **0.0094 - 0.3619** | 0.0094 - 0.3619 | outside, below by 0.0009 |
| `distinct3_per_token`, natural | 0.7818 | 0.6314 - 0.8829 | 0.4607 - 0.8710 | 0.4607 - 0.8829 | **inside** |
| `distinct3_per_token`, 9-token | 0.7742 | 0.7181 - 0.7692 | 0.5756 - 0.7738 | 0.5756 - 0.7738 | outside, above by 0.0004 |
| `hapax_share` | 0.6817 | 0.4783 - 0.6500 | **0.3553 - 0.7407** | 0.3553 - 0.7407 | **inside** |
| `doubleton_share` | 0.1091 | 0.1358 - 0.1844 | 0.1208 - 0.1768 | 0.1208 - 0.1844 | **outside, below** |
| `tripleton_share` | 0.0525 | 0.0584 - 0.0726 | 0.0461 - 0.0954 | 0.0461 - 0.0954 | **inside** |
| type-token ratio | 0.2084 | 0.1322 - 0.2929 | 0.0780 - 0.4173 | 0.0780 - 0.4173 | **inside** |

Wave 6's two surviving inventory departures were hapax share (0.682 against a
narrative maximum of 0.650) and doubleton share (0.109 against a narrative minimum of
0.136). Against non-narrative text, hapax share is **inside**: Pliny's *Naturalis
Historia* has a hapax share of 0.741, higher than the manuscript's, and Columella
0.676. Doubleton share is **outside**, below the non-narrative minimum by 0.0117, with
Pliny again the nearest corpus at 0.121.

So the scoreboard for this lane is: two anomalies withdrawn (rep3 and hapax share),
one anomaly narrowed to a single feature (doubleton share), and one feature that was
inside all along and stays inside.

## 5. How big is a gap?

Three independent noise scales, because a feature that is outside a range by a small
amount is only interesting if the amount is bigger than the measurement.

**(a) The manuscript's own second reading.** ZL3b against IT2a, same construction,
same instrument:

| statistic | ZL3b | IT2a | gap |
| --- | --- | --- | --- |
| `rep3`, natural lines | 110 | 93 | 17 |
| `rep3`, 9-token lines | 72 | 61 | 11 |
| `hapax_share` | 0.6817 | 0.6718 | 0.0099 |
| `doubleton_share` | 0.1091 | 0.1168 | 0.0077 |

The five-trigram shortfall at 9-token lines is less than half the shift a re-reading
of the same manuscript produces. The doubleton shortfall of 0.0117 is 65 per cent
erased by a re-reading.

**(b) The same text, three different 23,143-token windows.** rep3 at natural lines,
computed on the first, middle and last 23,143-token stretch of each text:

| corpus | window 1 | window 2 | window 3 | spread |
| --- | --- | --- | --- | --- |
| `latin_conf` | 373 | 428 | 154 | 274 |
| `english_recipes` | 1,249 | 1,790 | 985 | 805 |
| `italian_recipes` | 854 | 1,242 | 1,567 | 713 |
| `english_med` | 1,052 | 1,513 | 1,150 | 461 |
| `english_recipes2` | 854 | 1,221 | 1,305 | 451 |
| `arabic` | 1,598 | 1,239 | 1,150 | 448 |
| `latin_agri` | 103 | 129 | 313 | 210 |
| `english_tech` | 1,690 | 1,536 | 1,499 | 191 |
| `italian` | 311 | 467 | 487 | 176 |
| `english_index` | 708 | 623 | 797 | 174 |
| `latin_law` | 1,062 | 940 | 890 | 172 |
| `spanish` | 852 | 693 | 825 | 159 |
| `german_pharm` | 322 | 288 | 208 | 114 |
| `english_pp` | 743 | 828 | 854 | 111 |
| `german_recipes` | 1,012 | 947 | 901 | 111 |
| `english_law` | 874 | 958 | 964 | 90 |
| `english_herbal` | 1,242 | 1,323 | 1,283 | 81 |
| `latin_arch` | 312 | 269 | 235 | 77 |
| `german_prozess` | 483 | 418 | 455 | 65 |
| `german_effi` | 470 | 425 | 480 | 55 |
| `hebrew` | 792 | 823 | 811 | 31 |
| `latin_nat` | 123 | 107 | 132 | 25 |
| `latin_caesar` | 242 | 240 | 236 | 6 |
| `voynich` | 110 | 110 | 110 | 0 (it has only 23,143 tokens) |

The median real text's rep3 moves by 136 across three windows of itself, which is
larger than the manuscript's entire count. Two of the corpora that sit at the bottom
of the feature are unstable in exactly the way that matters here: Columella gives 103
in one window and 313 in another, so "Columella is at 129" is a statement about one
window of Columella, not about the work. Wave 6 compared single windows and read the
ordering as a property of the texts. On this feature it is partly a property of which
page you started on.

The manuscript cannot be tested this way at all, because it is exactly the comparison
size; its only available noise scale is (a).

**(c) The gap between two non-narrative corpora.** Median absolute gap over the 105
pairs of the fifteen new corpora, and the manuscript's gap to its nearest neighbour in
that set:

| statistic | manuscript | nearest | nearest value | gap | median gap between two non-narrative corpora | gap ÷ median gap |
| --- | --- | --- | --- | --- | --- | --- |
| `rep3`, natural | 110 | `latin_nat` | 107 | 3 | 589 | **0.005** |
| `rep3`, 7-token | 55 | `latin_nat` | 59 | 4 | 557 | **0.007** |
| `rep3`, 9-token | 72 | `latin_nat` | 77 | 5 | 597 | **0.008** |
| `rep3`, 20-token | 102 | `latin_agri` | 109 | 7 | 740 | **0.009** |
| `rep3_token_share`, natural | 0.0132 | `latin_agri` | 0.0143 | 0.0011 | 0.1164 | **0.009** |
| `rep3_token_share`, 9-token | 0.0085 | `latin_nat` | 0.0094 | 0.0009 | 0.1070 | **0.008** |
| `hapax_share` | 0.6817 | `latin_agri` | 0.6759 | 0.0059 | 0.0965 | 0.061 |
| `doubleton_share` | 0.1091 | `latin_nat` | 0.1208 | 0.0118 | 0.0099 | **1.190** |
| `tripleton_share` | 0.0525 | `latin_recipes` | 0.0576 | 0.0051 | 0.0133 | 0.386 |

On the repetition features the manuscript is one two-hundredth of a typical
between-corpus gap away from a real text. On doubleton share it is 1.19 typical gaps
away, which is the one place where a genre control leaves something standing.

## 6. What kind of repetition is it? The order-information null

Raw rep3 mixes two things: how much a text's vocabulary forces repetition (frequent
words make frequent trigrams) and how much formulaic structure it adds on top. The
instrument cannot separate them, and the correlation between log types and log rep3
across the 24 real corpora is −0.66: a large vocabulary mechanically lowers rep3. That
is why Pliny, with 9,657 types, sits at the bottom.

So each corpus is also scored against itself: its own tokens shuffled, then re-cut into
its own line lengths, 60 draws. That destroys word order and keeps everything else
(unigram profile, line-length sequence, size). Repetition above that level is
repetition the text put there on purpose.

| corpus | rep3 natural | shuffle null | excess | rep3 9-token | null | excess |
| --- | --- | --- | --- | --- | --- | --- |
| `english_index` | 623 | 166.0 | 3.8x | 575 | 183.5 | 3.1x |
| `spanish` | 693 | 164.8 | 4.2x | 600 | 163.5 | 3.7x |
| `english_tech` | 1,536 | 321.4 | 4.8x | 1,410 | 313.6 | 4.5x |
| `english_law` | 958 | 162.2 | 5.9x | 943 | 181.3 | 5.2x |
| `english_recipes2` | 1,221 | 155.5 | 7.9x | 1,223 | 172.0 | 7.1x |
| `english_herbal` | 1,323 | 167.7 | 7.9x | 1,246 | 176.9 | 7.0x |
| `english_med` | 1,513 | 162.4 | 9.3x | 1,413 | 172.5 | 8.2x |
| **`voynich`** | **110** | **11.8** | **9.3x** | **72** | **11.1** | **6.5x** |
| `english_pp` | 828 | 73.0 | 11.3x | 767 | 80.7 | 9.5x |
| `italian` | 467 | 31.6 | 14.8x | 410 | 36.9 | 11.1x |
| `german_effi` | 425 | 26.4 | 16.1x | 377 | 31.2 | 12.1x |
| `german_prozess` | 418 | 24.3 | 17.2x | 408 | 29.4 | 13.9x |
| `latin_arch` | 269 | 14.7 | 18.3x | 211 | 11.8 | 17.9x |
| `german_recipes` | 947 | 50.8 | 18.6x | 1,174 | 74.9 | 15.7x |
| `italian_recipes` | 1,242 | 59.4 | 20.9x | 1,172 | 64.0 | 18.3x |
| `latin_agri` | 129 | 5.4 | 23.9x | 87 | 4.5 | 19.1x |
| `latin_conf` | 428 | 17.9 | 24.0x | 472 | 23.6 | 20.0x |
| `english_recipes` | 1,790 | 66.0 | 27.1x | 1,837 | 87.9 | 20.9x |
| `latin_nat` | 107 | 3.4 | 31.9x | 77 | 2.6 | 29.2x |
| `german_pharm` | 288 | 8.9 | 32.5x | 346 | 15.2 | 22.8x |
| `latin_recipes` | 391 | 7.8 | 50.5x | 316 | 6.9 | 45.9x |
| `latin_caesar` | 242 | 3.5 | 68.2x | 157 | 2.6 | 60.0x |
| `hebrew` | 823 | 10.5 | 78.5x | 596 | 8.7 | 68.8x |
| `latin_law` | 940 | 11.7 | 80.5x | 665 | 8.8 | 75.1x |
| `arabic` | 1,239 | 8.5 | 145.5x | 887 | 6.9 | 127.9x |

Every corpus is far above its own shuffle null, including the manuscript, which sits
at 9.3x chance (6.5x at matched line length). So the manuscript is not a bag of words:
it has real phrase structure.

But the *amount* of structure is where the manuscript is unusual, and this is the
surviving version of the wave-6 finding. It is 9.3x, inside the real range of 3.8x to
145x, in the bottom third, between a dictionary (3.8x) and an English novel (11.3x).
Two of the three lowest excesses in the whole set are English non-narrative
(`english_index` 3.8x, `english_tech` 4.8x) and one is a Spanish novel (4.2x), so a low
excess is not a genre marker either; it is a property of a text that says something
different on every line.

Note what this measure does to the two Latin texts that matched the manuscript on the
raw count. Pliny's 107 repeated trigrams are 32x its chance level and Columella's 129
are 24x, because their vocabularies are twice the manuscript's. The manuscript reaches
a similar count with half the vocabulary, which means less repetition above chance.
That is the residual, and it is a statement about formulaic structure, not about the
raw feature wave 6 was using.

## 7. Size-matched at the shortest corpus

Apicius's 5,864 tokens are too few for the main table, so the whole set is also scored
at that size (21 pages instead of 82). This is the cleanest comparison in the lane:
one size, one construction, one page shape, and the manuscript and the Latin technical
texts land on top of each other.

| corpus | family | types | `rep3` natural | `rep3` 9-token | `hapax_share` |
| --- | --- | --- | --- | --- | --- |
| `voynich` | the object | 1,732 | **15** | **10** | 0.694 |
| `latin_caesar` | narrative | 2,432 | 38 | 21 | 0.688 |
| `latin_conf` | narrative | 1,677 | 93 | 103 | 0.641 |
| `italian` | narrative | 1,681 | 80 | 67 | 0.641 |
| `german_effi` | narrative | 1,801 | 40 | 33 | 0.683 |
| `german_prozess` | narrative | 1,700 | 37 | 33 | 0.649 |
| `spanish` | narrative | 1,714 | 107 | 100 | 0.674 |
| `english_pp` | narrative | 1,389 | 107 | 98 | 0.577 |
| `arabic` | narrative | 2,591 | 145 | 96 | 0.717 |
| `hebrew` | narrative | 2,206 | 158 | 106 | 0.662 |
| `english_recipes` | non-narrative | 907 | 460 | 457 | 0.464 |
| `english_recipes2` | non-narrative | 1,462 | 193 | 184 | 0.603 |
| `english_herbal` | non-narrative | 1,323 | 202 | 180 | 0.545 |
| `english_law` | non-narrative | 1,449 | 166 | 147 | 0.587 |
| `english_tech` | non-narrative | 1,158 | 257 | 217 | 0.506 |
| `english_index` | non-narrative | 2,027 | 90 | 73 | 0.710 |
| `english_med` | non-narrative | 1,324 | 215 | 210 | 0.552 |
| `italian_recipes` | non-narrative | 1,461 | 266 | 237 | 0.561 |
| `german_recipes` | non-narrative | 1,056 | 210 | 307 | 0.506 |
| `german_pharm` | non-narrative | 2,062 | 54 | 47 | 0.640 |
| `latin_recipes` | non-narrative | 1,493 | 391 | 316 | 0.591 |
| `latin_law` | non-narrative | 1,563 | 197 | 144 | 0.554 |
| `latin_agri` | non-narrative | 3,011 | 18 | **10** | 0.758 |
| `latin_arch` | non-narrative | 2,412 | 34 | 37 | 0.702 |
| `latin_nat` | non-narrative | 3,275 | 19 | 12 | 0.796 |

At 9-token lines the manuscript and Columella are identical (10 and 10) and Pliny is
two above. At natural lines the manuscript is three below the lowest corpus in the
set (Columella 18) and four below Pliny (19). Every narrative
corpus is at 37 or above at this size, so the manuscript stays below all of them here
too; what changes is that real non-narrative text joins it at the bottom. The full
table for all 26 corpora is in `tables/sensitivity.csv` and `data/e05_sensitivity.json`.

## 8. The withdrawal, stated plainly

Wave 6 lane B wrote:

> The one departure that no real language shares is phrase repetition: 110 repeated
> trigram types against a real-language range of 242 to 1,239 ... the manuscript is
> last under all three line definitions.

That claim was true of the corpora it tested and false as stated, because every corpus
it tested was narrative. Against non-narrative real text:

- 110 is **inside** the real range at natural lines and at 20 tokens per line, three
  above the lowest corpus in the set (Pliny, 107) and 19 below the next (Columella,
  129);
- at 7 and 9 tokens per line it is **outside by four and five**, which is less than
  half the shift its own second transcription produces and one two-hundredth of the
  median gap between two non-narrative corpora;
- the shortfall it described, 2.2x against narrative, is smaller than the spread
  register alone produces within a single language (8.8x in Latin, 3.3x in German,
  2.9x in English, 2.7x in Italian).

So the wave-6 anomaly is a genre artefact and is withdrawn as an anomaly. What
replaces it is the sentence in section 6: the manuscript's phrase repetition, measured
above its own chance level, is lower than most real texts and higher than a dictionary,
and no real text tested is far enough below it to make it a category difference.

The hapax-share departure goes the same way, on the same control (Pliny 0.741 against
the manuscript's 0.682). The doubleton-share departure survives the control and is now
the only one left; section 9 says how much weight it can carry.

## 9. Sensitivity and construction caveats

| issue | effect | how it is handled |
| --- | --- | --- |
| `latin_recipes` is 5,864 tokens, not 23,143 | its row in section 2 is not comparable to the others | flagged in the table; section 7 re-scores every corpus at that size |
| **line definition** | rep3 at 7 / 9 / 20 tokens moves the manuscript by 55 / 72 / 102 and moves real corpora by up to 400 | all four definitions reported; 9 tokens is the matched one |
| **which window of a text** | within-text spread of rep3 is up to 805, median 136 | three windows per corpus in section 5(b); the manuscript cannot be tested this way |
| **which transcription** | rep3 110 vs 93, doubleton 0.1091 vs 0.1168 | both readings scored |
| dictionary headwords on their own lines (`english_index`) | a one-word line has no trigram positions, so natural-line rep3 is depressed | 7/9/20-token definitions remove it; `english_index` is still the lowest excess, so the effect is not hiding anything |
| German abbreviation splits (`german_pharm`) | OCR breaks sentences at "resp.", "lit.", "aufl.", giving a mean line of 4.2 tokens | 9-token definition reported alongside; at 9 tokens its rep3 rises from 288 to 346 and its rank does not change |
| `growth` is a page-order artefact | wave 6 lane A showed it measures transcription order | not used in this lane's verdicts; reported in section 3 only |
| inventory size drives rep3 (r = −0.66 with log types) | the raw count partly measures vocabulary size | section 6's shuffle null normalizes for it, and section 7 matches size |

Two caveats on the corpus set. First, the non-narrative corpora are all post-1500
except the Latin ones, so a language-by-period confound remains for English, German and
Italian; the Latin arm is the one that holds period roughly constant (all classical or
patristic) while varying register from commentary to recipes. Second, "register" here
means what the book is, not what every page of it is: `german_pharm`'s middle window
contains embedded literature citations, and `english_recipes`'s contains ingredient
lists. Both are part of their registers, but they are not the same kind of text as the
prose around them.

## 10. What this does and does not say

**Does say.**

- The manuscript's phrase repetition is inside the envelope of real non-narrative text
  at natural lines and at 20 tokens per line, and five trigrams below it at the matched
  9-token definition, a difference smaller than its own transcription uncertainty.
- Real non-narrative Latin reaches the manuscript's number: Pliny's *Naturalis
  Historia* at 107, Columella's *De Re Rustica* at 129, and at 5,864 tokens the
  manuscript and Columella both give 10 at matched line length.
- Register is the largest single source of variation in this feature: 8.8x within
  Latin, 3.3x within German, 2.9x within English, 2.7x within Italian, against the
  2.2x that wave 6 called an anomaly.
- The manuscript's repetition is about nine times its own chance level, so it has real
  phrase structure, less than most prose and more than a dictionary.
- Hapax share is inside the non-narrative envelope; doubleton share is outside it, by
  1.19 median between-corpus gaps, and a re-reading of the manuscript closes 65 per
  cent of that gap.

**Does not say.** Nothing about meaning, language, cipher or provenance. It does not
show that the manuscript is a technical or natural-history text: the features here are
counts of repeated word trigrams, and a text can land on Pliny's number for reasons
that have nothing to do with Pliny. It does not establish the doubleton deficit as a
finding, only as the one departure a genre control failed to dissolve, at a size where
the manuscript's own re-reading moves the number by two thirds of the gap.

The one thing it does establish is negative and useful: **the repetition deficit is not
evidence of a non-linguistic production process**, which is how wave 6 was read, and
the stateful-cipher lane that wave 7 lane A is running should not be motivated by it.

## 11. Files

```
genre/
├── README.md                     this report
├── code/
│   ├── fetch_sources.py          downloads the raw sources, writes PROVENANCE.json
│   └── genre.py                  the pipeline: build, e1 to e6
├── data/
│   ├── PROVENANCE.json           URL, licence note and sha256 for every raw source
│   ├── streams.json              line and token counts per stream
│   ├── sources/*.txt             the token streams the run reads, one source line per line
│   ├── e01_features.json         section 3
│   ├── e02_lines.json            section 2
│   ├── e03_hapax.json            hapax, doubleton, tripleton, type-token ratio
│   ├── e03_envelope.json         section 4
│   ├── e04_shuffle.json          section 6
│   ├── e05_sensitivity.json      sections 5 and 7
│   └── e06_noise.json            section 5(c)
└── tables/
    ├── features.csv              section 3, machine-readable
    ├── repetition_lines.csv      section 2
    ├── envelope.csv              section 4
    ├── shuffle_null.csv          section 6
    ├── sensitivity.csv           sections 5 and 7
    └── noise.csv                 section 5(c)
```

Everything is deterministic: fixed seeds for the shuffle null (17). The manuscript's
numbers reproduce wave 5 and wave 6 exactly (4,823 types, 23,143 tokens, 110 repeated
trigrams) because the instrument is imported rather than re-written, and the local
re-implementations of rep3, its token share and the hapax statistics were checked
against `corpus_disc.features` on all 26 corpora with a worst absolute difference of 0
(`data/e03_hapax.json`, `check`).

Nothing here is a decipherment. Beinecke MS 408 is officially undeciphered; no
translation is offered or implied.
