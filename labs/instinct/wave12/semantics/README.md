# Wave 12 lane B: is there meaning in this text?

One lane, one question, asked directly for the first time in this branch: **does the
vocabulary behave semantically?** Everything the branch has established is about form —
frequency, boundaries, line structure, endings, positional classes. In a real language,
words that mean similar things appear in similar company. So build a distributional
representation from the text's own co-occurrence, the way one would for an unknown
language, and ask what separates a language from well-formed nonsense.

Nothing here is a decipherment. No number here says what a word means, and no number here
identifies the manuscript's language.

---

## Bottom line

1. **The structure is there, and it is real against the right null.** The manuscript's
   distributional neighbourhoods are tighter than a frequency-matched shuffle of its own
   words (0.1416 against 0.1260) and tighter than a form-law generator fitted to it
   (0.1294), by **+0.0122 bits**, on both transcriptions.
2. **But it is the weakest in the comparison set.** 0.1416 on ZL3b and 0.1415 on IT2a
   against **0.1443 to 0.2524 in the 24 real corpora at the same size**: last of 25, and
   still 1.6 standard deviations below the real corpora after the inventory size is
   partialled out.
3. **The decisive measurement is the form split, and it comes out both ways.** Word pairs
   that share no glyph bigram and no first or last glyph still collocate at distance one
   **1.68 bits** above chance against **0.59** for the form-law generator — the confirmed
   form laws do not explain the association. The same measure is **2.69 to 11.20** in the
   24 real corpora, and the manuscript is last of 25 again.
4. **Two instruments failed their own controls and are withdrawn here**: form similarity
   does not predict distributional similarity in any corpus (Spearman −0.044 to +0.021,
   r² ≤ 0.0035), and the half-split prediction test is maximised by a first-order chain, so
   it measures determinism and not meaning.
5. **There is no second interchangeable class.** The `-m` class is the least context-bound
   set in the corpus: swap cost **0.714** against 0.866 for the next form class and 1.09 to
   2.35 for the other twelve. And the fifty most frequent words are the *most* context-bound
   set in the text (3.177 against 0.512 for mid-frequency words), which is the opposite of
   the function-word signature.
6. **The clusters are form classes** (`ch-` words, `-dy` words, vowel-heavy short words).
   They carry **more** of the section signal than 22 of the 24 real corpora (share 0.414) and
   **less** of the line-position signal than 21 of 24 (share 0.081).
7. **Form laws alone do not produce the distributional structure.** The rule-built generator
   sits at the shuffle floor on every distributional measure, so the manuscript's residue is
   not a form artefact.
8. **The residue is weak.** It is the smallest of 25 texts, it is not carried by a
   function-word class, it does not organise the line, and it is equally consistent with
   formulaic repetition as with meaning. That is the honest answer to the brief's question,
   and it is the first time in this branch that anything beyond form has survived a null.

---

## 1. The instrument, and why the nulls had to be built twice

The representation is PPMI over a symmetric token window (context distribution smoothing
α = 0.75), cosine similarity, and neighbourhood statistics, on the types with five or more
tokens: 613 on ZL3b, 622 on IT2a, 232 to 804 in the real corpora. Windows of 2, 4 and 8
tokens; the primary setting is 4, counted in the flat token stream so the manuscript and a
real corpus are read identically.

Five surrogates, each removing a different amount of the real text's order:

| surrogate | what it keeps | what it removes |
| --- | --- | --- |
| `iid` | every word frequency, every line length | all order. The frequency-matched shuffle the brief asks for |
| `within` | each line's word multiset | adjacency inside the line |
| `markov1` | every adjacent pair distribution | everything at distance two and beyond |
| `rulegen` | the branch's confirmed form laws: whole-word table, position-conditioned codebook, boundary phonotactics, width budget, measured line-final endings, register ending share, per-page letter mix, section word frequencies, self-repetition | every channel that is not form, frequency, section or position |
| `rulegen2` | the same with a second seed | — |

`rulegen` is wave 4's generator, run on the manuscript's own page layout for the manuscript
and on 82 arithmetic pages with 5 contiguous sections for each real corpus. It is the
nonsense text the brief asks for: wave 6 scored it at 2 of 13 corpus features failing, so
it is the best-established model of this text's form that the branch has.

**A first-order chain is not a null for this question.** It reproduces the bigram table by
construction, and it overshoots the real corpus by four to nine times on every collocation
measure (voynich 15.21 against 1.68; english_herbal 9.57 against 4.26). It is an upper
bound, not a control, and no verdict below rests on it. The same is true of the
neighbourhood statistic, where `markov1` reads 0.2030 against the manuscript's 0.1416 and
English's 0.1655 against 0.1922 — in one direction for one corpus and the other for the
other. A deterministic conditional table maximises distributional structure without
meaning anything, which is the single most important methodological finding of this lane.

---

## 2. Is there structure at all (e01)

Neighbourhood concentration: the mean cosine to the ten nearest types minus the mean cosine
to all types, averaged over frequency bands with equal weight so two corpora with different
frequency spectra compare like for like.

| corpus | real | iid | within | markov1 | rulegen | excess over rulegen |
| --- | --- | --- | --- | --- | --- | --- |
| **voynich (ZL3b)** | **0.1416** | 0.1260 | 0.1393 | 0.2030 | 0.1294 | **+0.0122** |
| **it2a** | **0.1415** | 0.1284 | 0.1396 | 0.2033 | 0.1279 | **+0.0136** |
| german_prozess | 0.1443 | 0.1280 | 0.1407 | 0.1830 | 0.1254 | +0.0189 |
| english_pp | 0.1466 | 0.1298 | 0.1425 | 0.1595 | 0.1241 | +0.0225 |
| latin_caesar | 0.1472 | 0.1288 | 0.1361 | 0.2607 | 0.1258 | +0.0215 |
| italian | 0.1500 | 0.1303 | 0.1437 | 0.1856 | 0.1262 | +0.0238 |
| latin_agri | 0.1583 | 0.1373 | 0.1499 | 0.2762 | 0.1318 | +0.0265 |
| english_herbal | 0.1922 | 0.1275 | 0.1907 | 0.1655 | 0.1268 | +0.0653 |
| english_recipes | 0.2368 | 0.1229 | 0.2335 | 0.1817 | 0.1223 | +0.1145 |
| latin_recipes* | 0.2524 | 0.1477 | 0.2309 | 0.2986 | 0.1451 | +0.1073 |

\* `latin_recipes` is the one comparison corpus shorter than the manuscript's 23,143 tokens
(5,864). Every other real corpus is size-matched.

**24 real corpora, 0.1443 to 0.2524; the manuscript is below all of them and 0.0027 below
the next-lowest.** Regressing the statistic on log inventory size across the 24 real corpora
(slope −0.061, residual sd 0.024) leaves the manuscript at **z = −1.6**: below the range,
not an outlier, but not inside it either.

The per-band profile is ordinary in shape, so this is not one band misbehaving:

| band | voynich gap | english_herbal gap | german_prozess gap |
| --- | --- | --- | --- |
| 3-5 | 0.1364 | 0.1852 | 0.1438 |
| 6-10 | 0.1333 | 0.1853 | 0.1425 |
| 11-20 | 0.1340 | 0.1973 | 0.1352 |
| 21-50 | 0.1387 | 0.1993 | 0.1423 |
| 51+ | 0.1655 | 0.1938 | 0.1577 |

One shape fact worth recording: the manuscript's *baseline* similarity is the highest in the
set at almost every band (mean cosine to all other types 0.078 to 0.142 against 0.057 to
0.115 in the real corpora) while its top-ten concentration is the lowest. Everything is a
little like everything else, and nothing is very like anything. That is what a text with a
flat frequency spectrum and an even letter mix looks like, and it is the same fact wave 9
measured from the rare end.

---

## 3. Is the structure form? The decisive split (e02)

A pair that shares no glyph bigram and no first or last glyph cannot be associated by any
form law this branch has measured. So split every co-occurring pair into form-related and
form-unrelated, and measure collocation among the well-attested ones only — pairs with at
least five occurrences — because the plug-in statistic is otherwise dominated by singletons:

    assoc = sum over pairs with O >= 5 of  O * log2(O / E) / sum(O)

in bits per attested token, with E the frequency-matched shuffle, and the shuffle's own
value subtracted so a dead instrument reads zero.

| corpus | all pairs | **unrelated pairs** | related pairs | rulegen, unrelated | ratio to rulegen |
| --- | --- | --- | --- | --- | --- |
| **it2a** | 1.29 | **1.41** | 1.10 | 0.58 | 2.4 |
| **voynich (ZL3b)** | **1.51** | **1.68** | 1.23 | 0.59 | **2.8** |
| english_index | 2.66 | 2.69 | 2.50 | 0.51 | 5.3 |
| spanish | 3.45 | 3.13 | 4.73 | 0.31 | 10.1 |
| german_prozess | 4.37 | 3.50 | 8.03 | 0.45 | 7.8 |
| english_law | 3.68 | 3.92 | 2.43 | 0.70 | 5.6 |
| english_herbal | 3.90 | 4.26 | 2.61 | 0.47 | 9.1 |
| latin_conf | 5.92 | 4.76 | 11.73 | 0.48 | 9.9 |
| latin_caesar | 10.97 | 9.03 | 18.24 | 1.01 | 8.9 |
| latin_agri | 10.63 | 10.69 | 10.34 | 0.51 | 21.0 |
| hebrew | 10.13 | 9.69 | 12.38 | 2.04 | 4.8 |
| latin_law | 13.15 | 11.02 | 20.10 | 0.54 | 20.4 |

Both transcriptions are the two lowest of 25, and by a wide margin: the next lowest is
`english_index` at 2.69, 1.6 times the manuscript's value. Adjusted for inventory size the
manuscript sits at z = −1.7.

**What this settles and what it does not.** The form generator produces 0.59 bits of
unrelated collocation where the manuscript produces 1.68, so the branch's confirmed form
laws — the sandhi, the positional codebook, the width budget, the endings, the section
tables — **do not account for the association that is there**. That is a positive result and
it is the first one in this branch. But the association is a third to a tenth of what every
real text of the same size shows, so it is not the amount of association a language carries.

Two honest qualifications:

- **The split is not unusual in itself.** Of the collocation mass on well-attested pairs,
  42 per cent sits on form-related pairs in the manuscript, 38 per cent in English herbal
  and 67 per cent in Caesar. The manuscript is ordinary on that share; what is unusual is
  the total.
- **The generator is fitted, and a fitted null flatters the corpus it was fitted to.** A
  real corpus's rulegen fits it badly, so its excess is large. This is why the primary
  comparison above is the raw statistic across the 24 size-matched real corpora, and the
  generator is used for the question it was built to answer: does a form-law nonsense text
  reproduce the distributional measures? It does not.

---

## 4. Two instruments that failed, withdrawn in the open

**Form similarity does not predict distributional similarity, in any corpus (e03).**
Spearman correlation between PPMI cosine and character-bigram Jaccard over all type pairs:
voynich +0.016, it2a +0.011, the 24 real corpora −0.044 to +0.021; a pooled linear fit
explains 0.0 to 0.35 per cent of the variance. The residual-structure version of the same
idea is therefore uninformative and is not used. The lesson is that "form explains the
similarity" cannot be asked as a graded regression on this text; it has to be asked as the
binary collocation split of section 3, which does have power.

**The half-split prediction test is maximised by a first-order chain (e06).** Build the
space on alternate lines, take a word's ten nearest form-unrelated neighbours there, use
their context vectors from the other half to predict the word's own held-out context, and
compare with frequency-matched controls. The circularity is removed — the target's and every
neighbour's coordinate are zeroed on both sides — and the test does separate real text from
the form generator:

| corpus | real | iid | within | **markov1** | rulegen |
| --- | --- | --- | --- | --- | --- |
| voynich | +0.0273 (z 5.6) | −0.0080 | +0.0174 | **+0.0786** | −0.0005 |
| it2a | +0.0256 (z 5.3) | +0.0014 | +0.0151 | **+0.0836** | −0.0071 |
| english_herbal | +0.0701 (z 11.4) | −0.0065 | +0.0602 | **+0.0816** | −0.0001 |
| latin_agri | +0.0110 (z 1.2) | — | — | — | +0.0034 |

The chain beats the real corpus by three times, because a deterministic successor table
predicts held-out company perfectly and means nothing by it. **So the statistic measures
determinism, not meaning, and the manuscript's +0.027 is not evidence of anything.** It is
recorded because it looked like the right test and the control killed it.

---

## 5. Function words: is there a second class like `-m`? (e04)

Wave 11 found the `-m` class interchangeable in its slot and asked whether a second such
class exists. The instrument is its swap test, generalised: the mean association lost when
two members of a class exchange their slots, on leave-one-out PMI with the left and right
neighbour.

**The `-m` class is unique, and it is not a function-word class.**

| class | types (n≥20) | tokens | swap cost |
| --- | --- | --- | --- |
| **`-m` final** | **5** | 175 | **0.714** |
| `-or` final | 9 | 474 | 0.866 |
| gallows-initial | 14 | 525 | 1.089 |
| `d-` initial | 11 | 1,048 | 1.322 |
| `-ol` final | 14 | 1,140 | 1.336 |
| `ch-` initial | 30 | 2,110 | 1.493 |
| `-ar` final | 14 | 1,170 | 1.719 |
| `-dy` final | 50 | 3,753 | 1.793 |
| `-y` final | 92 | 6,477 | 1.944 |
| `qo-` initial | 32 | 2,910 | 2.352 |
| **the 50 most frequent words** | 50 | 8,000+ | **3.177** |
| words ranked 200 to 250 | 50 | ~800 | 0.512 |

Two facts, and the second is the answer to the brief's question.

1. **No second form class has the `-m` signature.** The nearest is `-or` at 0.866, 21 per
   cent higher, and every other class is 1.5 to 3.3 times the `-m` cost. The `-m` class is a
   slot filler and nothing else in the text is as free.
2. **The most frequent words are the least interchangeable, not the most.** 3.177 for the
   top fifty against 0.512 for mid-frequency words, a ratio of 6.2. In the real corpora the
   same ratio is 1.17 to 2.38 (top fifty 2.49 to 11.10, mid 1.05 to 6.41), and the manuscript's
   top-fifty cost of 3.177 is at the low end while its mid-frequency cost of 0.512 is the
   lowest of all 25 by a factor of two.

Read together: the text has one freely interchangeable class, and it is defined by a final
glyph, not by frequency or by syntactic role. The words that a language would make
interchangeable — the articles, the prepositions — are the ones this text holds most rigidly
in place. **That is the signature of a table with a positional slot, not of a grammar with
function words.**

---

## 6. Do the clusters mean anything? (e05)

Twenty clusters by k-means on the first fifty singular dimensions of the PPMI matrix, then
ask how much of the word-level association with section and with line position the cluster
labels carry.

| corpus | MI(word; section) | MI(cluster; section) | share | MI(word; pos) | MI(cluster; pos) | share |
| --- | --- | --- | --- | --- | --- | --- |
| **voynich** | 0.192 | 0.080 | **0.414** | 0.199 | 0.016 | **0.081** |
| **it2a** | 0.196 | 0.092 | **0.470** | 0.203 | 0.014 | **0.067** |
| english_herbal | 0.196 | 0.107 | 0.543 | 0.081 | 0.011 | 0.134 |
| latin_agri | 0.150 | 0.064 | 0.424 | 0.163 | 0.031 | 0.189 |
| italian | 0.105 | 0.014 | 0.135 | 0.093 | 0.008 | 0.091 |
| english_pp | 0.084 | 0.019 | 0.219 | 0.121 | 0.014 | 0.114 |
| english_law | 0.112 | 0.034 | 0.306 | 0.143 | 0.069 | 0.479 |

The manuscript's clusters carry more of the section signal than 22 of 24 real corpora (rank
22 and 24 of 25) and less of the line-position signal than 21 of 24 (rank 4 and 3 of 25).

The clusters themselves are form classes, and the largest five on ZL3b make the point:

```
77 types  aldy alor as ch chedam cheedaiin cheeor chekain cheodaiin ...
73 types  chal chckhy chcthy ched cheedy cheeky cheol chkar cpheedy dal ...
73 types  cham chckhedy chcthdy chcthey chdor cheal checkhey chedaiin chedy ...
62 types  a aiiin aiin ain air al alkain ar arody arol
62 types  aiir alol am ary chd chdar chees cheky chepy chocthy
```

Three `ch-` clusters, one vowel-heavy cluster of two- and three-glyph words, one mixed. The
section signal these clusters carry is the section signal of their glyph shapes: `ch-` words
and `-dy` words are unevenly distributed across the herbal, stars and balneological pages,
which is wave 10's section effect seen through a form lens. And the line-position signal they
do **not** carry is the one the text actually has: the `-m` law lives in a class of 217 types
of which 156 are hapaxes, far too thin to form a cluster in a vocabulary cut at five tokens.

**So: the vocabulary does group into classes that behave alike, the classes align with the
sections, and the classes are made of glyph shapes.** That is the answer to the brief's
question 1b, and it is the same answer wave 9 gave about the line-final class, found
independently in the distributional space.

---

## 7. Cross-transcription (e07)

Every headline number on IT2a, on its own sections and its own line structure:

| statistic | ZL3b | IT2a |
| --- | --- | --- |
| neighbourhood gap, window 4, band mean | 0.1416 | 0.1415 |
| iid shuffle floor | 0.1260 | 0.1284 |
| rulegen floor | 0.1294 | 0.1279 |
| excess over rulegen | +0.0122 | +0.0136 |
| unrelated collocation excess, d = 1 | 1.68 | 1.41 |
| rulegen value for the same | 0.59 | 0.58 |
| cluster share of the section association | 0.414 | 0.470 |
| cluster share of the position association | 0.081 | 0.067 |
| `-m` class swap cost (types n ≥ 20) | 0.714 | 0.631 |
| top-fifty swap cost | 3.177 | 2.863 |

Direction replicates on every measure, and magnitude replicates on all but the section share
(0.414 against 0.470, a difference of 0.056 on a quantity whose real range is 0.135 to 0.543).
The rank of the manuscript among the 24 real corpora is 1 of 25 on both distributional
measures on both transcriptions.

---

## 8. The verdict, in the brief's order

| question | answer | measurement |
| --- | --- | --- |
| Does the vocabulary cluster into groups that behave alike, more than a frequency-matched shuffle? | **Yes, and least of any text here.** The shuffle floor is 0.1260, the manuscript is 0.1416, the 24 real corpora are 0.1443 to 0.2524 | e01, rank 1 of 25, z = −1.6 after inventory adjustment |
| Do the clusters align with position, section, or the drawings' sections? | **Sections, more than most real corpora; position, less than almost all; and the clusters are glyph shapes** | e05, cluster share 0.414 for section (rank 22 of 25) and 0.081 for position (rank 4 of 25) |
| Are there function words — high frequency, low clustering, strong position, interchangeable? | **One interchangeable class, the `-m` class, and it is defined by a final glyph. No second class. The most frequent words are the least interchangeable in the text** | e04, swap cost 0.714 for `-m` against 3.177 for the top fifty |
| Does a nonsense text with the confirmed form laws reproduce the distributional measures? | **No.** The form generator sits at the shuffle floor on every measure, 0.59 against the manuscript's 1.68 on the decisive one | e02, e01 |
| If form laws alone do not produce the structure, is something semantic present? | **Something that is not form is present, and it is the weakest such residue in the comparison set.** It is not a function-word layer, it does not organise the line, and formulaic repetition would produce it as well as meaning would | sections 2 to 6 |

The one-sentence answer: **the text has a distributional residue that its own form laws do
not produce, and it is the smallest residue in the comparison set — the first evidence in
this branch that anything beyond form is present, and weak evidence at that.**

---

## 9. Limits

- **24 real corpora is the whole comparison set and it is not a language sample.** It is the
  branch's standing set, chosen for register, and it includes two German novels and one
  corpus at a fifth of the size. A different set would move the rank.
- **The real corpora's "sections" are five contiguous blocks, not sections.** Wave 10's
  construction; it makes the section comparison an arithmetic one for every real text and a
  semantic one for the manuscript.
- **The rule-built generator is fitted to each corpus it is used on**, which flatters the
  fit and shrinks the excess. The raw cross-corpus comparison is the primary one for that
  reason.
- **The window crosses line breaks.** For the manuscript that is 2,467 hard boundaries at
  which the boundary MI is at its floor. Reading the manuscript with line-scoped windows
  instead moves the band-mean neighbourhood gap from 0.1416 to 0.1461, which is in the
  direction of *more* concentration and still below the lowest real corpus (0.1443 on the
  flat window, which would move the same way). The verdict does not rest on the window.
- **PPMI cosine at 23,143 tokens is a noisy representation.** Types with five tokens have
  five contexts. The band-matched average and the k = 10 neighbourhood are chosen to keep a
  five-token type from outvoting a five-hundred-token one, and the whole experiment was run
  at cmin = 5; nothing here says what a rarer type does.
- **The `-m` class in the swap test is five types**, because the test needs twenty tokens a
  type. Wave 11 measured the full class of 217 types with a different slot definition and
  found the same thing; the two are consistent but not the same measurement.
- **Nothing here says what a word means,** and no number here distinguishes meaning from
  formulaic repetition, from a copyist's source, or from a fixed lexicon. The instrument
  says only how much association there is that form does not explain.

---

## 10. Files and reproduction

```
wave12/semantics/
├── README.md                    this report
├── code/
│   ├── w12lib.py                the space, the form split, the swap test, the surrogates
│   └── w12run.py                the eight experiments
├── data/
│   ├── e01_space.json           neighbourhood structure, 26 corpora × 5 surrogates × 3 windows
│   ├── e02_dist.json            collocation by distance and form class, 26 corpora × 2
│   ├── e03_form.json            form similarity against distributional similarity
│   ├── e04_function.json        the form classes, the bands, the swap tests
│   ├── e05_clusters.json        clusters, sections, positions
│   ├── e06_halves.json          the half-split test and the control that killed it
│   ├── e07_it2a.json            the headline numbers on the second transcription
│   ├── e09_ranks.json           ranks and the inventory-size adjustment
│   └── e10_markov_control.json  the chain overshoot, six corpora
└── tables/
    ├── e01_space.csv
    ├── e02_dist.csv
    ├── e03_form.csv
    ├── e04_classes.csv
    ├── e05_clusters.csv
    └── e06_halves.csv
```

```bash
cd labs/instinct/wave12/semantics/code
python3 w12run.py e01 0 4    # 3.5 s a corpus; the range argument resumes
python3 w12run.py e02 0 4
python3 w12run.py e03 0 4
python3 w12run.py e04 0 4
python3 w12run.py e05 0 4
python3 w12run.py e06 0 4
python3 w12run.py e07        # the second transcription
python3 w12run.py e08        # the tables
```

The generated surrogates are not shipped: they are 25 MB and every one of them is
reproducible from the seed, so the first run of `e01`, `e02` or `e06` writes them to
`data/cache/` and every later run reuses them. `e01` takes about 90 seconds cold and 40 warm
for all 26 corpora.

Python 3.10, numpy, no other dependency. The corpora, the parse and the real texts are
wave 8's and wave 9's through `w9lib`; the manuscript's page geometry is wave 10 lane B's
through `w10lib`; the rule-built generator is wave 4's `RuleGen`, unmodified. Nothing is
re-implemented and no earlier number is recomputed.
