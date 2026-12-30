# Wave 19 lane B: what is actually in the phrase stock

One lane, one question. Wave 13 carries a phrase stock of **110 repeated trigram types
built from 70 words** (`wave13/wordterm §3`). Wave 15 found that three frequency-based
mechanisms reproduce **0 or 1 of the 110 types** (`wave13/wordterm §5`). Wave 17 found that
**82 per cent** of the surviving 0.49 bits of distributional adjacency sits on pairs of those
70 words (`wave17/distributional §4`). None of the three said what the 70 words are.

This lane says what they are, structurally: which glyph classes, where in the line, whether
the set is closed, whether it behaves like function words, whether it is the same set on both
transcriptions, and — the control that decides whether any of it is a property of the text or
of the extraction — whether the same procedure run on a real corpus of the same size returns a
set with the same internal structure.

**This is not a decipherment. No number here says what a word means.** The question is what
kind of object the stock is, not what it says.

## Bottom line in nine sentences

1. **The stock's 70 words are the frequency head of the corpus.** 56 of them are the corpus's
   top 70 words; the set covers 40.7 per cent of all tokens; its median rank is 35.5 and its
   most frequent member is rank 1. The other 14 are mid-frequency members of the same stem
   families (34 families for 70 words).
2. **Its glyph shape is the shape of frequent words, not a shape of its own.** Short
   (4.13 glyphs against 5.64 for the vocabulary), 49 per cent of types ending in `-y`, no
   gallows (0.3 per cent of its tokens). The corpus's own top 70 words have the same profile to
   within 0.01 on every measure, so the shape is a consequence of the rank, not a selection on
   form.
3. **It sits in the middle of the line.** 86.7 per cent of its tokens are interior against
   78.7 per cent for the corpus, and the 110 types are **depleted** at the line's first slot
   (7.5 per cent against 13.4). It is not a set of formulaic openings: 20 of 24 real corpora's
   stocks are *enriched* at line starts, and this one is the most depleted.
4. **It is not a closed class and it is not a set of function words.** It is 70 forms over 34
   stem families, an open morphological set; and after frequency is regressed out of right-
   neighbour entropy its words sit 0.043 bits *below* what their frequency predicts, inside the
   real range of −0.075 to +0.162. But the set is saturated: 61 of the 70 words are in place by
   the half point and **all 70 occur in both halves**, which is more than any real corpus's
   stock (0.61 to 0.91) and exactly what a top-70 frequency list does in 23 of 26 corpora.
5. **It is the same set on both transcriptions.** 61 of the 70 words (87 per cent) and 77 of
   the 93 IT2a types (83 per cent) are identical strings across two independent transcriptions,
   and every word of each stock is inside the other's vocabulary.
6. **The same procedure on 24 real corpora returns the same kind of object, with three numbers
   outside their range.** Real stocks are also made of frequent words, also modal continuations,
   also quire-local, also re-coined across halves. The manuscript is outside on the head
   concentration (median component rank **35.5** against a real 155 to 673.5), on the size of
   the stock (**110 types from 70 words** against 107 to 1,790 types from 182 to 1,010 words),
   and on the fixity of the third word (**0.38** of its pair's continuations against 0.48 to
   0.75). Relining every real corpus to the manuscript's own line lengths leaves all three
   outside.
7. **It is not what frequency alone produces.** An i.i.d. corpus from the manuscript's own
   unigram and line lengths yields **7 to 18** repeated trigram types from 15 to 28 words,
   against 110 from 70, with 0.20 to 0.34 of the real stock's words and at most 1 of its types.
8. **Measured properly, the text's second-order structure is the weakest of the 26 corpora.**
   The association between a trigram's outer words given its middle is **0.0045 bits per
   trigram** over the whole corpus, against an i.i.d. floor of 0.0003 and a real range of 0.0071
   to 0.399. The stock's own 240 slots carry 0.571 bits per trigram, inside the real range, but
   that is the selection that defines them.
9. **So the answer to the brief is: the stock is the frequency head of the corpus recombined,
   and there is no content in it beyond that.** Not a form artefact — a form-class slot grammar
   predicts 3.7 of its 240 occurrences and its words are indistinguishable in shape from the
   top 70 — but not content either: it is the top of the unigram, combined at second order,
   with the combinations looser than in any real corpus in the set.

## 1. The instrument

Imported, not re-implemented. The corpus, the trigram machinery, the chain expectation, the
locality statistic and the stock structure come from wave 13 lane B (`w13lib`); the parse and
the form functions from wave 10 (`w10lib`); the relining control from wave 17 lane B
(`w17blib`); the 23 real corpora from wave 10's loader and the Latin control from wave 5's
`corpus_disc`, built exactly as wave 9 builds it so that a comparison with wave 17 is a
comparison of the same corpus.

The reproduction check is wave 13's own numbers, and they come back to the digit
(`data/e01_anatomy.json`, `tables/t01_stock.csv`):

| | wave 13 | this lane |
|---|---:|---:|
| repeated trigram types | 110 | **110** |
| occurrences / excess | 240 / 130 | **240 / 130** |
| distinct words in the stock | 70 | **70** |
| observed against the corpus's own chain | 240 / 35.5 | **240 / 35.5** |

Every corpus is at the branch's 23,143 tokens: the manuscript on Currier B prose (2,467 lines,
4,823 types) on both transcriptions, and the 24 real corpora. Pages and quires are the
manuscript's own for the manuscript; for a real corpus they are 82 and 9 contiguous equal-token
blocks, because the manuscript's quires run from 46 to 1,084 tokens and no real corpus can be
cut into blocks of the same unequal sizes. The manuscript is measured on both its own quires and
the arithmetic blocks, and the arithmetic blocks are what the cross-corpus table quotes.

## 2. What the 70 words are

`data/e01_anatomy.json`, `tables/t01_stock.csv`, `tables/t09_topk.csv`.

| | value |
|---|---:|
| distinct words in the stock | 70 |
| of them in the corpus's top 70 by frequency | **56 (80%)** |
| median / mean / maximum frequency rank | **35.5 / 55.2 / 313** |
| share of the stock's words that are top-10 words | 14.3% |
| token mass of the stock's 70 words | **40.7%** of 23,143 |
| token mass of the corpus's top 70 words | 43.0% |
| stock mass / top-70 mass | **0.946** |
| component slots (330) that are top-10 words | 54.8% |
| median rank of a component slot | 9 |

Two different medians, and the difference matters. Occurrence-weighted, the median component
rank is **9** and 54.8 per cent of the 330 slots are top-10 words, which is what wave 13 quotes
(`wave13/wordterm §3`). Over the 70 distinct words it is **35.5**, because 14 of the 70 sit
outside the top 70 (ranks 71 to 313) and the 14 top-70 words they displace are the ones that
never appear in a repeated trigram. The set is the head plus a thin second tier of the same
families.

The 14 words in the stock and outside the top 70: `sar`, `chody`, `aiiin`, `otam`, `olchedy`,
`sheckhy`, `lkar`, `checthy`, `keey`, `lkedy`, `qotchdy`, `olshey`, `shee`, `lr`. The 14 in the
top 70 and outside the stock: `okar`, `cheol`, `qokey`, `qotaiin`, `sheol`, `keedy`, `kaiin`,
`oty`, `raiin`, `shol`, `qoty`, `sain`, `am`, `shckhy`. Both lists are in the data file.

**Families.** Stripping one ending from this lane's stated inventory (`-eedy`, `-edy`, `-aiin`,
`-ain`, `-ey`, `-dy`, `-ol`, `-or`, `-ar`, `-al`, `-am`, `-an`, `-y`, `-n`, `-r`, `-l`, `-s`,
`-m`, `-o`, longest match first, on the EVA string) leaves **34 stems for 70 words**. By type:
`qok` 7, `ot` 7, `ch` 5, `d` 5, `ok` 5, `qot` 4, `o` 3, `s` 3, `sh` 3. By token: `qok` 1,522,
`ch` 1,023, `d` 842, `o` 761, `sh` 704, `ot` 681, `ok` 604. The stock is not 70 unrelated
words; it is a handful of productive stems crossed with the branch's own endings.

**Glyph classes** (`data/e01_anatomy.json`, `glyphs`). By type: initial `o` 0.271, `q` 0.200,
`ch` 0.143, `sh` 0.086, `a` 0.071, `l` 0.071, `d` 0.071, `s` 0.043; final `-y` 0.486, `-n`
0.186, `-r` 0.143, `-l` 0.129; onset classes `o` 0.271, `qo-` 0.200, `ch-` 0.143, `sh-` 0.086,
gallows **0.014**. By token: final `-y` 0.470, `-n` 0.221, `-l` 0.157, `-r` 0.128, `-m` 0.004;
gallows 0.003. Mean length 4.13 glyphs against 5.64 for the corpus's types.

That is a shape, and it is not the stock's. The corpus's own top 70 words, measured the same
way (`tables/t09_topk.csv`, `voynich` row), give first-glyph entropy ratio 0.873 against the
stock's 0.862, last-glyph 0.842 against 0.837, mean length 4.40 against 4.41, line-initial
0.0649 against 0.0653, line-final 0.0688 against 0.0676. Every difference is under 0.01. **The
glyph profile is a property of being frequent in this corpus, not of being in the stock.**

## 3. Where in the line it sits

`data/e04_position.json`, `tables/t05_position.csv`, `data/e01_anatomy.json` (`placement`).

| | stock | corpus |
|---|---:|---:|
| share of the stock's tokens line-initial | **0.0653** | 0.1065 |
| share interior | **0.8671** | 0.7869 |
| share line-final | **0.0676** | 0.1065 |
| share of the 240 occurrences at the line's first trigram slot | **0.075** | 0.134 |
| share at the line's last trigram slot | **0.096** | 0.134 |

The stock is the middle-of-line vocabulary. It is depleted at both ends, and its occurrences
avoid the first slot of a line. Against the 24 real corpora this is the one positional measure
where the manuscript is at the extreme end: **20 of 24** real stocks are *enriched* at the
line's first slot, from Hebrew's 0.107 against 0.082 to `german_effi`'s 0.266 against 0.176, and
the largest enrichment is `latin_nat`'s 0.197 against 0.069; 17 of 24 are enriched at the last.
The manuscript's 0.075 against 0.134 is the most depleted of the 26 by a wide margin: its ratio
is 0.56 and the lowest real one is 0.91 (`latin_conf`). Whatever the stock is, it is not a set of openings, and it is not the
line-final class either: the `-m` words, which are 0.808 line-final (`wave8/line-endings §1`),
supply 0.4 per cent of the stock's tokens.

The line-end comparison carries a caveat the branch should keep: in a real corpus a "line" is a
sentence or a record, so a line end is a syntactic boundary; in the manuscript it is a physical
line end. The within-corpus comparison (stock against the corpus's own positional profile) does
not depend on that, and it is the one quoted first.

## 4. Is it a closed class?

`data/e03_closed.json`, `tables/t04_closed.csv`.

Two different questions, two different answers.

**Membership.** No. 70 forms over 34 stems, and the set is not stable in the way a closed
class is stable: it is defined by a procedure, not listed. What is true is that the set is
*saturated*:

| | ZL3b | real range |
|---|---:|---:|
| stock words in place by the half point | **61 of 70 (0.871)** | 0.548 to 0.851 |
| stock words present in both halves | **70 of 70 (1.000)** | 0.611 to 0.909 |
| stock words / types saturation ratio | **1.58** | 0.76 to 1.47 |
| trigram types present in both halves | 0.291 | 0.142 to 0.549 |

Every one of the 70 words is used on both sides of the text, and no stock word is local to a
part of it. But the same is true of a frequency list: the corpus's own **top 70** words are also
100 per cent shared across halves, in 22 of 26 corpora. The saturation is a property of being
frequent, not evidence of a closed lexical class.

**The combinations.** They are *not* shared: only 0.291 of the 110 types occur in both halves,
against a real range of 0.142 to 0.549. Wave 13 read this as "the combinations are re-coined"
(`wave13/wordterm §4`); the control says re-coining is what repeated trigrams do everywhere, and
the manuscript is inside the range, below the median.

## 5. Does it behave like function words?

`data/e04_position.json` (`neighbours`), `tables/t05_position.csv`.

A function word has many interchangeable neighbours. The measure is the entropy in bits of a
word's right neighbours, and the control that matters is frequency: a frequent word has more
neighbours whatever else is true of it. Regressing that entropy on log count over every word
used five times or more (slope 1.27 bits per log count, residual sd 0.54 bits) and reading the
stock's residual:

| | value |
|---|---:|
| stock words' median residual | **−0.043 bits** |
| real range of the same median | −0.075 to +0.162 bits |
| stock words' median percentile among the corpus's words | 0.94 |

The stock's words are ordinary once frequency is taken out. The uncorrected version of this
measure reads **+0.029 bits above their frequency band's median at the 94th percentile**, which
looks like function-word behaviour and is not: it is the frequency gradient inside each band.
The corrected number is the one to quote, and it says the stock's words are, if anything,
slightly *less* promiscuous than their frequency predicts.

## 6. The control: the same procedure on 24 real corpora

`data/e02_control.json`, `tables/t03_control.csv`, `tables/t03_relined.csv`,
`data/e06_iid.json`, `tables/t07_iid.csv`.

The procedure is unchanged: trigram slots inside lines, the types occurring at least twice.
Three normalisations, because the manuscript's stock is smaller than a real corpus's: the
corpus's own stock, the 110 most repeated types, and the types up to 240 occurrences. The
occurrence-matched cut is degenerate for real corpora (a handful of types carry 240
occurrences), so it is in the data and not in the argument.

Full stock, every corpus at 23,143 tokens (`tables/t03_control.csv`, `norm=full`):

| corpus | types | words | median rank | head overlap | mass ratio | chain | third-word share | page | quire |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **ZL3b** | **110** | **70** | **35.5** | **0.80** | **0.946** | **6.76** | **0.382** | 4.24 | 1.85 |
| IT2a | 93 | 64 | 32.5 | 0.81 | 0.945 | 7.18 | 0.402 | 4.58 | 1.91 |
| latin_nat | 107 | 182 | 209.5 | 0.47 | 0.752 | 2.89 | 0.677 | 8.49 | 2.78 |
| latin_agri | 129 | 197 | 227.0 | 0.48 | 0.790 | 3.18 | 0.677 | 5.45 | 2.04 |
| latin_caesar | 242 | 313 | 285.0 | 0.52 | 0.791 | 2.99 | 0.654 | 3.23 | 1.56 |
| english_index | 623 | 434 | 325.0 | 0.62 | 0.908 | 3.08 | 0.562 | 5.26 | 1.63 |
| english_recipes | 1790 | 663 | 346.0 | 0.82 | 0.975 | 3.10 | 0.578 | 3.53 | 1.64 |
| arabic | 1239 | 1010 | 673.5 | 0.64 | 0.930 | 2.91 | 0.746 | 6.21 | 2.05 |
| *real range* | 107 to 1790 | 182 to 1010 | 155 to 673.5 | 0.44 to 0.82 | 0.75 to 0.975 | 2.45 to 4.76 | 0.484 to 0.746 | 1.90 to 16.9 | 1.39 to 4.10 |

Read measure by measure.

**Inside the real range:** head overlap 0.80 (real 0.44 to 0.82, and `english_recipes` is at
0.82); mass ratio 0.946 (0.75 to 0.975); modal continuation 0.818 (0.658 to 0.930); page
locality 4.24 (1.90 to 16.9); quire locality 1.85 (1.39 to 4.10); neighbour residual −0.043
(−0.075 to +0.162); second-order association inside the stock's own slots 0.571 bits per
trigram (0.183 to 0.776).

**Outside the real range:** median component rank **35.5** against 155 to 673.5; stock size
**110 types / 70 words** against 107 to 1,790 / 182 to 1,010; third-word fixity **0.382**
against 0.484 to 0.746; chain ratio **6.76** against 2.45 to 4.76.

Two of those need care.

The **median rank** is the head concentration, and it is not a vocabulary-size artefact:
`latin_nat` has 9,657 types and the manuscript 4,823, but `english_herbal` has 2,779 and still
lands at 340.5. Normalised by vocabulary size the manuscript is at 0.7 per cent of the table
against 2.2 to 12 per cent.

The **chain ratio** (observed occurrences over the corpus's own first-order chain expectation)
is the number wave 13 published as 240 against 35.5, and the i.i.d. control shows it is inflated
when the stock is sparse: i.i.d. corpora read 17 to 33 on it (`data/e06_iid.json`). It is
therefore reported here with its control and not as a headline. The properly nulled version of
the same question is §9, and it points the other way.

**Matched stock size** (`norm=top110`): every corpus cut to its 110 most repeated types. The
manuscript is unchanged (it has exactly 110); the real corpora then read head overlap 0.419 to
0.738 (median 0.530), median rank 67 to 260 (median 100.75), chain ratio 2.13 to 4.21. The
manuscript at 0.80, 35.5 and 6.76 is still outside on all three.

**Matched line geometry** (`tables/t03_relined.csv`): every real corpus relined to the
manuscript's own 2,467 line lengths, so that the within-line trigram slot count is the same.
Real types 83 to 1,891, words 141 to 848, median rank 138 to 591.5, chain 2.52 to 4.36, third-
word share 0.468 to 0.771. Nothing changes: the manuscript is still outside on the same three
measures, and `latin_nat` at 83 types shows that a small stock is not by itself the manuscript's
shape.

**The unigram-only control** (`data/e06_iid.json`, `tables/t07_iid.csv`): tokens drawn i.i.d.
from the manuscript's own unigram with its line lengths, five seeds. 7 to 18 repeated trigram
types from 15 to 28 words, 14 to 36 occurrences, median component rank 10 to 22, modal
continuation 1.00 in every seed, and 0.20 to 0.34 of the real stock's words present with at most
1 of its 110 types. **Frequency alone does not produce the stock**; it produces a smaller,
entirely formulaic shadow of it. This is also the cleanest statement of what the stock is not:
the real stock's third-word share is 0.382, the i.i.d. one is 1.00.

## 7. The second transcription

`data/e05_it2a.json`, `tables/t06_it2a.csv`.

| | ZL3b | IT2a |
|---|---:|---:|
| repeated trigram types | 110 | 93 |
| distinct words | 70 | 64 |
| median component rank (distinct words) | 35.5 | 32.5 |
| head overlap | 0.80 | 0.81 |
| mass ratio | 0.946 | 0.945 |
| line-initial / interior / line-final | .065/.867/.068 | .059/.871/.071 |

61 of the 70 ZL3b words (87 per cent) are in the IT2a stock and 61 of the 64 IT2a words (95 per
cent) are in the ZL3b stock; every word of each set is inside the other transcription's
vocabulary; and **77 of the 93 IT2a types (83 per cent) are identical strings** to ZL3b types.
The words that differ are spelling variants of each other (`aiiin` / `raiin`, `lkar` / `sal`,
`y` / `raiin`), which is what two transcribers disagreeing about a word boundary looks like. On
this measure the stock is a property of the manuscript and not of the transcription.

## 8. The 82 per cent, taken apart

`data/e07_decomp.json`, `tables/t08_decomp.csv`.

Wave 17's decomposition file already carries both slices for the manuscript, and reading them
side by side settles what the sentence means:

| slice, ZL3b | share of the bits | share of the attested mass | pairs |
|---|---:|---:|---:|
| both words in the corpus's top 70 (iid rung) | **0.828** | 0.902 | 282 |
| both words in wave 13's 70-word stock (iid rung) | **0.826** | 0.876 | 270 |
| both words in the corpus's top 70 (line rung) | 0.856 | — | — |
| both words in the stock (line rung) | 0.824 | — | — |

The two slices differ by **0.002 bits at the iid rung and 0.032 at the line rung**, because the
stock's word set is 80 per cent the top-70 list. The sentence "82 per cent of it sits on pairs
of the 70 words wave 13 already carries as its phrase stock" is arithmetically true and carries
no information beyond "82 per cent of it sits on the corpus's 70 most frequent words". For
comparison, the same head-70 slice in the real corpora carries 0.32 to 0.60 of the bits
(`tables/t08_decomp.csv`), so the manuscript's concentration on its head is real and strong; it
is the attribution to the *stock* that adds nothing.

## 9. The second-order question, measured properly

`data/e02_control.json` (`second_order`), `tables/t03_control.csv` (`so_excess`).

Wave 13's evidence that the stock is second-order information is the count against the
first-order chain: 240 observed against 35.5 expected. §6 shows that ratio is inflated for
sparse stocks. The statistic that answers the question without that confound is the association
between a trigram's outer words once its middle word is known:

    I(w1; w3 | w2) = sum p(w1,w2,w3) log2 [ p(w1,w2,w3) p(w2) / (p(w1,w2) p(w2,w3)) ]

in bits per trigram, over every trigram slot in the corpus, with a null that permutes the first
and third words **inside each middle word's own group**. That null keeps P(w1|w2) and P(w3|w2)
exactly and destroys only the outer-word association, which is the thing being measured. The
plug-in estimate is biased by sparsity, so the excess over the null is the number, exactly as
wave 17 insisted for its own estimator.

The estimator reads **0.0003 ± 0.0003 bits** on i.i.d. corpora from the manuscript's own
unigram (three seeds), so it is unbiased at this size. The corpus values:

| corpus | excess, bits per trigram | inside the stock's own slots |
|---|---:|---:|
| **ZL3b** | **0.0045** | 0.571 |
| IT2a | 0.0037 | 0.612 |
| latin_agri | 0.0071 | 0.315 |
| latin_nat | 0.0092 | 0.183 |
| latin_caesar | 0.0189 | 0.293 |
| english_index | 0.0511 | 0.407 |
| english_recipes | 0.3987 | 0.776 |
| *24 real corpora* | 0.0071 to 0.399, median 0.084 | 0.183 to 0.776 |

The manuscript has the **least** second-order structure of the 26, 1.6 times the next lowest and
15 times the i.i.d. floor. Inside the 240 slots of its own stock it carries 0.571 bits per
trigram, which is ordinary; but those slots are 1.3 per cent of the corpus's 18,224, and the
selection that picks them is what makes them look strong. The stock is where the text's
second-order structure sits because it is the only place it has any.

## 10. What this forces the branch to change

`data/e08_withdraw.json` records the numbers behind each.

1. **`wave17/distributional §4` and `STATE_OF_KNOWLEDGE §1.8`: "82 per cent of it sits on pairs
   of the 70 words wave 13 already carries as its phrase stock" and "the stock is where the
   signal is located".** Narrowed: the stock's words are 56 of the top 70 and the two slices
   differ by 0.002 bits at the iid rung. The finding stands as a statement about the frequency
   head. What it cannot support is the implication that the stock, as opposed to the top of the
   frequency table, is where the signal is.
2. **`wave13/wordterm §5` and `STATE_OF_KNOWLEDGE §4.3`: "So the stock is information a process
   must hold, not something a process can derive" and "the stock is second-order information
   and must be carried".** Narrowed twice. The control shows a frequency-only generator
   reproduces 0 or 1 of the 110 types in *every* corpus, so that measurement does not separate
   this text from a real one; and the properly nulled second-order excess is the lowest of 26,
   so the stock is not evidence of strong second-order structure, it is the only place a weak
   one shows.
3. **`wave13/wordterm §3`: "The stock is not a form-class slot effect; it is word identities."**
   Confirmed, with the qualification that the word identities are the frequency head and their
   glyph profile is indistinguishable from the top 70's to within 0.01 on every measure
   (`tables/t09_topk.csv`). The sentence is right and its implication, that the stock selects on
   something other than frequency, is not.
4. **`wave13/wordterm §4`: "The stock is regional, not global ... 0.654 against 0.355" and "the
   combinations are re-coined".** Narrowed: the quire ratio is 1.85 against a real range of 1.39
   to 4.10, and the split-half share 0.291 against 0.142 to 0.549. Both are ordinary for
   repeated trigrams, and both are in the same direction in real corpora.
5. **`STATE_OF_KNOWLEDGE §3.2`, the row "The phrase stock's content ... any process starting
   from frequencies".** The row's answer is now: the process the stock needs is a frequency
   table, and what it additionally needs is the identity of 110 combinations, which is what
   every corpus's repeated material needs. What is left unexplained is not the stock's content
   but its smallness and its head-boundedness: 110 types and 70 words where a real corpus at
   this size has 107 to 1,790 types from 182 to 1,010 words, with a third-word fixity lower than
   any of them.
6. **Nothing in waves 4 to 18 claimed the stock was a form artefact, a label set, a name list or
   a set of formulaic openings, and this lane finds it is none of those.** The one sentence that
   needs adding is the positive one: the stock is the frequency head of the corpus, recombined,
   and the recombination is looser than in any real corpus in the set.

## 11. Judgement calls

- **Equal-token blocks for real corpora.** The manuscript's quires run 46 to 1,084 tokens, so a
  cross-corpus quire statistic has to use arithmetic blocks. The manuscript is measured both
  ways (own quires 0.654 against a 0.355 null, wave 13's construction; 9 arithmetic blocks 0.292
  against 0.131), and the cross-corpus table quotes the arithmetic one.
- **Three normalisations of the stock size.** Full, 110 types, 240 occurrences. The full stock
  is the primary comparison because the stock's size is itself a measurement; the 110-type cut
  removes the size difference; the 240-occurrence cut is degenerate on real corpora and is
  reported only in the data.
- **The stem inventory in §2 is this lane's**, stated in full so it can be changed. It is the
  branch's own endings, longest match first, on the EVA string. A different inventory moves the
  family count and not the finding.
- **The second-order statistic in §9 is this lane's**, with its null and its i.i.d. validation
  stated. It is not a statistic the branch has used before and it should not be quoted without
  the null.
- **The line-end comparison across corpora** compares a physical line end with a sentence end
  (§3). The within-corpus comparison is the one that carries the claim.

## 12. Limits

- **Currier B prose only**, 2,467 lines and 23,143 tokens, as the whole branch is. Currier A is
  not measured (`STATE_OF_KNOWLEDGE §4.10`).
- **110 types and 240 occurrences.** Every share in §4 and §7 is a share of a small count.
- **The real corpora are 24, in two registers, at one size.** A range over 24 is not a
  distribution, and "outside the real range" is a statement about this set.
- **The i.i.d. control is one model of "frequency alone"**, the unigram with the real line
  lengths. A different frequency-only model would produce a different shadow.
- **Nothing here is a decipherment.** No number here says what a word means.

## 13. Files and reproduction

```
wave19/phrasestock/
├── README.md                 this report
├── code/
│   ├── w19blib.py            the stock's anatomy, the cross-corpus profile, the
│   │                         closed-class tests, the position and neighbour measures,
│   │                         the second-order statistic, the i.i.d. control
│   ├── w19brun.py            the experiments
│   └── run.sh                the whole lane, in order
├── data/
│   ├── e01_anatomy.json      the stock on ZL3b: words, ranks, glyphs, position, shape
│   ├── e02_control.json      the 24 real corpora, three normalisations, every measure
│   ├── e02_relined.json      the same on the manuscript's line lengths
│   ├── e03_closed.json       saturation and half-split, every corpus
│   ├── e04_position.json     position profiles, placement, neighbour diversity
│   ├── e05_it2a.json         the second transcription
│   ├── e06_iid.json          the unigram-only control, five seeds
│   ├── e07_decomp.json       wave 17's head-70 and stock slices side by side
│   ├── e08_withdraw.json     the ranges behind §10
│   └── e09_topk.json         the stock against the corpus's own top-K words
└── tables/
    ├── t01_stock.csv         the 70 words with rank, count, glyphs, family, position
    ├── t02_types.csv         the 110 types with count and chain expectation
    ├── t03_control.csv       every corpus, every normalisation, every measure
    ├── t03_relined.csv       the same, relined
    ├── t04_closed.csv        saturation and half-split
    ├── t05_position.csv      position, placement, neighbour diversity
    ├── t06_it2a.csv          the two transcriptions side by side
    ├── t07_iid.csv           the unigram-only control
    ├── t08_decomp.csv        the head-70 / stock decomposition
    └── t09_topk.csv          stock against top-K, per corpus
```

```bash
cd labs/instinct/wave19/phrasestock/code
sh run.sh                      # the whole lane, ~4 minutes
```

Python 3.10, numpy and scipy. The corpus, the trigram machinery, the chain expectation, the
locality statistic and the stock structure are imported from `wave13/wordterm/code/w13lib.py`;
the parse and the form functions from `wave10/linebreak/code/w10lib.py`; the relining control
from `wave17/distributional/code/w17blib.py`; the real corpora from wave 10's loader and the
Latin control from `wave5/discriminator/corpus_disc.py`. Nothing is re-implemented except the
measurements this lane adds.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi) and to the
Beinecke Rare Book and Manuscript Library, Yale University, which holds MS 408. Page images are
not redistributed here.
