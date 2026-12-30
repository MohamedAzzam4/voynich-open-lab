# Wave 17 lane B: what the 1.68 bits is made of

One lane, one number. Wave 12 lane B measured the last non-form signal in the
branch: among word pairs that share no glyph bigram and no first or last glyph,
adjacent pairs inside a line collocate at **1.68 bits** above a frequency-matched
shuffle, against **0.59** for the rule-built generator, and **2.69 to 11.20** in
the 24 real corpora at the same size. Waves 15 and 16 have since withdrawn most
of what sat beside it, and both of them found their own headline was a pooling or
mixture artefact with a non-zero null. So the question here is what that 1.68 is
actually made of, and whether any part of it survives a null built the way those
two waves built theirs. The null comes first, before the statistic.

Nothing here is a decipherment. No number here says what a word means, and none
identifies the manuscript's language.

---

## Bottom line in eight sentences

1. **A third of the number is arithmetic, not association.** Wave 12 estimated
   the expected pair count `E` from five shuffles, so `E` is a five-draw Monte
   Carlo estimate of a small expectation and it is **exactly zero** for any pair
   expected fewer than about 0.2 times. Four of the 330 attested pairs on ZL3b
   are in that state, they carry **16.5 per cent** of the published statistic,
   and with `E` computed exactly the same estimator reads **1.659 raw against a
   null of 0.529, an excess of 1.13**, not 1.68 (`data/e01_null.json`).
2. **The estimator was flattering the whole comparison set, and the manuscript
   least of all.** The share of the published number carried by zero-expectation
   pairs runs 16.5 per cent on ZL3b and 0 on IT2a, but **48.5 to 80.3 per cent**
   in all 24 real corpora: Arabic falls from 11.20 to 3.60, Latin law from
   11.02 to 3.21, English herbal from 4.26 to 2.11. The 1.68 was never compared
   with 2.69 to 11.20 on equal arithmetic (`data/e01_null.json`,
   `tables/t01_published_vs_exact.csv`).
3. **About half of what is left is composition, and the null for it is the one
   waves 15 and 16 prescribe.** Permuting inside the grouping the statistic
   mixes over, in order: section takes 0.089, page-within-section 0.037, the
   line's own word bag **0.376**. The residue after those three is **0.628**, on
   both transcriptions (IT2a 0.643) (`data/e02_chain.json`).
4. **A further null, which holds each line's first and last token in place, takes
   another 0.135 and leaves 0.493.** The two ends of a line are grammatical in
   this text (wave 8's endings, wave 10's line-initial class), so a bag-only null
   still leaves that grammar inside the statistic (`data/e08_edge.json`).
5. **What survives is not a few collocations and not a semantic layer.** The
   surviving 330 pairs lift **1.95 times** expectation at the median, 3.34 at the
   90th percentile and **5.47 at most**; 77 per cent of the sum comes from pairs
   above 2x and **none from a pair above 8x**. In `latin_caesar` the median lift
   is 4.66, the maximum 14.28, and 35 per cent of the sum comes from pairs above
   8x. The manuscript's profile is a broad, weak lift across its frequent
   vocabulary, and its shape is german_pharm's (median 2.00, maximum 4.66), not
   Caesar's (`data/e07_lift.json`).
6. **It is still the last of 26, and the margin is no longer wide.** At the
   line rung the manuscript's 0.628 sits below a real range of 0.642 to 1.683
   (ratio 0.98, z −1.39 after inventory size is partialled out); at the edge
   rung 0.493 against 0.496 to 1.468 (ratio 0.99, z −1.42). On the published
   comparison the same rank came with a ratio of 0.62 and the gap was 1.01 bits.
   It is now **0.014 bits at the line rung and 0.003 at the edge rung**, both
   inside the null's own standard error of 0.03 (`data/e04_rank.json`).
7. **The line geometry is the one control that keeps the gap open, and it is the
   honest one to report.** The manuscript's lines average 9.4 tokens; the real
   corpora run 4.2 to 19.1, and a shorter line makes the bag null stronger. Put
   every real corpus on the manuscript's line-length profile and the real range
   becomes 0.705 to 1.337 at the line rung and 0.595 to 1.124 at the edge rung,
   so the manuscript is **0.89 and 0.83 of the next lowest** (z −2.51 and
   −2.75). Either way the published factor of 1.6 becomes 1.35 at the iid rung, 1.02 at
   the line rung and 1.13 on matched lines (`data/e02_chain_relined.json`).
8. **The number is put to rest as evidence of anything beyond form.** It is not
   zero, it is 0.49 bits of adjacency inside the line among the text's frequent
   words, it exists only at distance one (distance two gives 0.089, distance four
   gives −0.040), it is not the line-final pair (removing that pair raises it to
   0.785), and 82 per cent of it sits on pairs of the 70 words wave 13 already
   carries as a phrase stock, at 88 per cent of the attested mass
   (`data/e05_robust.json`, `data/e03_pairs.json`).

---

## 1. The instrument, and the two things that were wrong with it

Imported, not re-implemented: the corpora, the parse and the form split through
`w12lib`, the manuscript's pages and sections through `w10lib`, and wave 12's
statistic itself, unchanged:

    assoc = sum over pairs with O >= 5 of  O * log2(O / E) / sum(O)

in bits per attested token, over adjacent in-line token pairs, both directions
counted, with `E` the expectation under a frequency-matched shuffle and the
shuffle's own value subtracted. Two things about that estimator had to be fixed
before any question could be asked of it, and both are arithmetic rather than
interpretation.

**`E` was a five-draw estimate of a small number.** `dist_profile` built `E` by
averaging five shuffles, so a pair with an expected count of 0.15 is recorded as
0.0 with probability about a half, and `log2(O / 1e-12)` is 42 bits per token. The
expectation is available in closed form. Under the global shuffle a position holds
word `a` with probability `cnt_a / N`, a pair is counted only when both members
are in the vocabulary, which is a `q^2` factor, and the number of adjacent
position pairs is `sum_lines (L-1)`:

    E[a,b] = 2 * p_a * p_b * q^2 * sum_lines (L - 1)

Checked against a 200-shuffle estimate of the same quantity on ZL3b: total
expected count 1,217.28 against 1,216.91, per-pair correlation 0.9990, raw
statistic 1.659 against 1.655 (`data/e01_null.json`).

**The null is not zero, and it is not the same size in every corpus.** With the
exact `E` the shuffle's own value on ZL3b is **0.529 ± 0.047**, not the 0.374 the
five-shuffle version reported. A plug-in divergence restricted to attested pairs
reads positive on a sample from its own null, and the size of that floor depends
on how sparse the attested table is. This is the same lesson waves 15 and 16
learned in a different place: the number to compare across corpora is the excess,
and the excess moves when the null is computed properly.

## 2. The null, established first (e01)

`data/e01_null.json` recomputes the statistic for all 26 corpora twice: once with
wave 12's five-shuffle `E` (reproducing its published 2.0531 raw, 0.3738 null and
1.6792 excess on ZL3b exactly) and once with the exact `E`, with the null
estimated from 40 shuffles.

| corpus | published | five-shuffle null | exact raw | exact null | exact excess |
| --- | --- | --- | --- | --- | --- |
| **voynich (ZL3b)** | **1.679** | 0.374 | **1.659** | 0.529 | **1.130** |
| **it2a** | 1.411 | 0.413 | 1.615 | 0.523 | 1.093 |
| english_index | 2.685 | 0.136 | 1.714 | 0.188 | 1.526 |
| spanish | 3.134 | 0.156 | 1.846 | 0.209 | 1.636 |
| english_herbal | 4.262 | 0.200 | 2.367 | 0.259 | 2.108 |
| latin_caesar | 9.032 | 0.392 | 3.368 | 0.492 | 2.876 |
| latin_law | 11.019 | 0.387 | 3.729 | 0.520 | 3.209 |
| arabic | 11.196 | 0.301 | 4.045 | 0.451 | 3.595 |

The attested pairs on ZL3b split by their five-shuffle expectation as follows
(`data/e01_null.json`, `buckets`):

| five-shuffle E | pairs | mass | share of the published sum | share of the exact sum |
| --- | --- | --- | --- | --- |
| 0 | **4** | 24 | **0.165** | 0.022 |
| 0 to 1 | 36 | 226 | 0.151 | 0.147 |
| 1 to 5 | 218 | 1,756 | 0.514 | 0.610 |
| 5 and over | 72 | 1,004 | 0.170 | 0.221 |

Four pairs, twenty-four tokens of adjacent text, carried a sixth of the number.
Across the 26 corpora the zero-expectation share of the published statistic is
0.165 on ZL3b, 0.0 on IT2a, and **0.485 to 0.803** in all 24 real corpora
(`tables/t01_published_vs_exact.csv`). The manuscript was the corpus this
arithmetic hurt least, which is why it looked so far behind: the published
comparison of 1.68 against 2.69 to 11.20 was a comparison of one text's clean
number against twenty-four inflated ones.

## 3. The chain (e02)

Four rungs, each a null that keeps more of the text and permutes the rest, each
with its exact `E` and its own null estimated from 40 surrogate texts. `iid`
permutes all tokens with line lengths kept; `section` permutes inside the
section; `page` inside the page; `line` inside the line, so every line keeps its
own word bag. Each `E` is closed form, and each was checked against a shuffle
estimate of itself on ZL3b, 200 shuffles each: `E_iid` 23,569.1 against 23,562.7,
`E_section` 23,635.6 against 23,639.5, `E_page` 23,730.6 against 23,700.5,
`E_line` 24,037.0 against 24,037.7, `E_edge` 25,004.2 against 25,003.7, with
per-pair correlations of 0.999 to 0.9994 on the attested pairs
(`data/e09_validation.json`).

ZL3b, distance one, form-unrelated pairs, 330 attested pairs and 3,010 tokens
(`data/e02_chain.json`):

| rung | what it keeps | raw | null | sd | **excess** |
| --- | --- | --- | --- | --- | --- |
| iid | global frequencies, line lengths | 1.659 | 0.529 | 0.047 | **1.130** |
| section | + the section's own frequencies | 1.564 | 0.524 | 0.043 | **1.041** |
| page | + the page's own frequencies | 1.525 | 0.520 | 0.049 | **1.004** |
| line | + each line's own word bag | 0.998 | 0.369 | 0.032 | **0.628** |
| edge | + each line's first and last token | 0.704 | 0.212 | 0.027 | **0.493** |

IT2a runs the same way: 1.093, 1.016, 0.972, 0.643, 0.496.

So of the 1.13 that the corrected estimator gives, **0.50 is composition** (section
0.089, page 0.037, line 0.376) and **0.14 is edge grammar**, leaving 0.49. The
line bag is by far the largest single term, and it is the one wave 12 had no null
for: the statistic compares a pair's count against the corpus's global
frequencies, while the pairs that are well attested are overwhelmingly pairs that
share a line, and a line is a much more homogeneous unit than the corpus.

**The edge rung needs a floor and the floor has to be named.** `E_edge` can be
exactly zero: a model that pins each line's first and last token says some pairs
cannot occur at all. On `english_law` 22 attested pairs are of that kind and they
carry 41 per cent of the unfloored statistic, and on `german_recipes` 3 pairs
carry 19 per cent. The edge rung is therefore reported with the standard 0.5
correction applied to `E`, and the unfloored value is kept beside it
(`data/e08_edge.json`). The manuscript has **no** such pairs, so its 0.493 does
not depend on the correction: unfloored it is 0.513.

## 4. What the surviving bits are made of (e03, e07)

At the line rung, on ZL3b (`data/e03_pairs.json`, `data/e07_lift.json`):

| slice | share of the bits | share of the attested mass | pairs |
| --- | --- | --- | --- |
| both words in the corpus's top 70 | 0.856 | 0.902 | 282 |
| both words in wave 13's 70-word phrase stock | **0.824** | 0.876 | 270 |
| the pair that closes the line | 0.496 | 0.471 | 126 |
| the pair that opens the line | 0.239 | 0.270 | 102 |
| interior pairs | 0.264 | 0.258 | 102 |
| rarer word has 51+ tokens | 0.892 | 0.928 | 294 |

Every one of those slices carries **less** than its share of the mass, which is
the finding that matters: the association is located among the frequent words and
at the line's end because that is where the repeated pairs are, not because those
places lift harder. The manuscript's head is the *least* concentrated of the 26 on
this measure: bits over mass 0.95 for the top-70 slice against 0.71 to 0.88 in the
24 real corpora (`tables/t03_decomposition.csv`).

What the number is made of is therefore its **shape**, and the shape is a lift
profile with a low ceiling:

| corpus | median lift | 90th pct | max | bits above 2x | above 4x | above 8x |
| --- | --- | --- | --- | --- | --- | --- |
| **voynich** | **1.95** | 3.34 | **5.47** | 0.77 | 0.08 | 0.00 |
| it2a | 1.97 | 3.35 | 4.95 | 0.73 | 0.10 | 0.00 |
| german_pharm | 2.00 | 3.56 | 4.66 | 0.80 | 0.03 | 0.00 |
| english_index | 2.19 | 3.64 | 6.81 | 0.83 | 0.14 | 0.00 |
| english_herbal | 2.64 | 4.31 | 7.07 | 0.89 | 0.24 | 0.00 |
| latin_caesar | **4.66** | 10.61 | **14.28** | 0.97 | 0.81 | **0.35** |

Half the sum sits on 64 pairs of the 330; the concentration is ordinary (English
herbal needs 189 of 950, the index 73 of 560). What is not ordinary is the
ceiling: no pair in the manuscript reaches 8 times its expectation, while in
Caesar 35 per cent of the sum comes from pairs that do. A text whose adjacency is
a broad weak lift with no strong collocations is what a fixed lexicon with a
flat frequency spectrum produces. It is not what syntax produces.

## 5. How far from a real language (e04)

Ranks and the inventory-size adjustment are computed the way wave 12 computed
them: regress the excess on log inventory size across the 24 real corpora and
read the manuscript's residual in standard deviations (`data/e04_rank.json`).

| rung | manuscript | real range | median | ratio to the lowest | rank | z |
| --- | --- | --- | --- | --- | --- | --- |
| iid | 1.130 | 1.526 to 3.595 | 2.554 | 0.74 | 1 of 25 | −2.55 |
| section | 1.041 | 1.508 to 3.494 | 2.453 | 0.69 | 1 of 25 | −2.71 |
| page | 1.004 | 1.384 to 3.089 | 2.270 | 0.73 | 1 of 25 | −2.82 |
| line | 0.628 | 0.642 to 1.683 | 0.998 | **0.98** | 1 of 25 | **−1.39** |
| edge | 0.493 | 0.496 to 1.468 | 0.856 | **0.99** | 1 of 25 | **−1.42** |

and on the manuscript's line geometry, with every real corpus relined to the
manuscript's own line lengths (`data/e02_chain_relined.json`, same file):

| rung | manuscript | real range | median | ratio to the lowest | z |
| --- | --- | --- | --- | --- | --- |
| line | 0.626 | 0.705 to 1.337 | 1.011 | **0.89** | −2.51 |
| edge | 0.491 | 0.595 to 1.124 | 0.860 | **0.83** | −2.75 |

The rank never moves. The margin does: from 0.62 of the next lowest, which is
what the branch has been quoting, to 0.98 on each corpus's own lines and 0.89 on
matched lines. The difference between those two readings is the line-length
confound, and both belong in the record: the manuscript's own 0.628 against
english_index's 0.642 is a gap of 0.014 bits, well inside the null's standard
error of 0.032.

## 6. The controls (e05)

On ZL3b, the excess at the iid and line rungs (`data/e05_robust.json`,
`tables/t05_robust.csv`):

| variant | iid | line |
| --- | --- | --- |
| thr 3 | 0.808 | 0.491 |
| **thr 5 (primary)** | **1.130** | **0.628** |
| thr 10 | 1.406 | 0.878 |
| distance 2 | 0.293 | 0.089 |
| distance 4 | 0.026 | −0.040 |
| line-final pair removed | 1.315 | **0.785** |
| seed 5, 55, 555 | 1.128 to 1.130 | 0.626 to 0.639 |

Three things follow. The signal is **adjacency at distance one and nothing
else**: at distance two the line rung leaves 0.089 and at distance four it is
negative, which is what a phrase-stock or lexical-habit account predicts and what
a distributional-semantics account does not. **It is not the `-m` law**: removing
every line-final pair raises the line-rung excess from 0.628 to 0.785, because
those pairs were the most ordinary ones in the table. And the threshold moves the
number by a factor of two in either direction, so 0.628 is not a precision
estimate of anything; it is the value of a stated statistic at a stated cut.

## 7. The sentences this forces the branch to withdraw

`data/e06_withdraw.json` lists them with the number that forces each.

1. **`wave12/semantics §3`, and the §7 row "unrelated collocation excess, d = 1":
   "1.68 bits"**. The number stands as the output of that estimator and is
   withdrawn as a property of the text. The estimator's own `E` was zero for four
   of the pairs that carried it. The comparable number is 1.13 at the iid rung
   and 0.63 at the line rung.
2. **`wave12/semantics §3`: "the manuscript is last of 25 again ... the next
   lowest is english_index at 2.69, 1.6 times the manuscript's value"**. The
   ratio was 1.6 because 52 per cent of english_index's number was the same
   arithmetic. Corrected, english_index is 1.53 and the ratio is 1.35 at the iid
   rung, 1.02 at the line rung.
3. **`wave12/semantics §8`, verdict row 4: "the form generator sits at the
   shuffle floor, 0.59 against the manuscript's 1.68"**. Both arms carry the same
   estimator and the generator arm has to be re-measured with the exact `E`
   before the ratio means anything. That re-measurement is not in this lane and
   the comparison is withdrawn until it is done.
4. **`STATE_OF_KNOWLEDGE §1.8` and `§4.5`: "the one non-form signal that survived
   a null"**, and `§3.2`'s row "the distributional residue, 1.68 bits of
   form-independent collocation, last of 25". It survived the null it was given.
   It does not survive the composition null: 0.49 bits are left, the margin to
   the weakest real corpus is 0.014 to 0.19 bits depending on the line geometry,
   and the profile of what is left is german_pharm's.
5. **`wave16/README.md`, "What is open after wave 16", item 4, "the
   distributional signal beyond form"**. It comes off the open list. What is
   open in its place is narrower and is stated below.
6. **`wave12/semantics §9`, "the instrument says only how much association there
   is that form does not explain"**. It says that about *pairs sharing a line*.
   The instrument has no null for line composition, and with one it stops
   separating the manuscript from a weak real text.

## 8. Limits

- **This lane fixes `E` and adds nulls. It does not re-derive the generator
  arm.** `wave12`'s rulegen comparison, 0.59 against 1.68, is left standing in
  the data and withdrawn in the prose, because re-running the generator with the
  exact `E` is a separate measurement and this lane did not make it.
- **The line rung is the finest null that has no structural zeros.** The edge
  rung is finer and needs a floor; the floor moves `english_law` from 0.556 to
  0.689 and `german_recipes` from 0.568 to 0.616, and the manuscript not at all.
  A rung that pinned more of the line would need a model of the line, which is
  the thing the branch does not have.
- **Relining a real corpus destroys its own line structure.** Sentences, verses
  and index entries are real properties of those texts. The relined table is the
  control that removes the length confound, not a better measurement of the
  corpus.
- **24 real corpora is the whole comparison set**, chosen for register, and it
  includes one corpus at a fifth of the size and two German novels. A different
  set moves the rank and moves the range.
- **The threshold is a choice.** At thr 10 the excess is 0.878, at thr 3 it is
  0.491. Nothing here says which cut is right; the wave's convention is 5 and the
  number belongs to it.
- **Nothing here says what a word means.** The lane measures how much of one
  statistic is arithmetic, how much is composition, and what shape the rest has.
  A weak broad lift with no strong collocations is consistent with a fixed
  lexicon, with formulaic repetition, and with a cipher whose table is positional.
  The branch still cannot separate those, and this lane does not try.

## 9. Files and reproduction

```
wave17/distributional/
├── README.md                    this report
├── code/
│   ├── w17blib.py               exact expectations, the five rungs, the pair table
│   └── w17brun.py               the eight experiments
├── data/
│   ├── e01_null.json            five-shuffle E against exact E, 26 corpora, buckets
│   ├── e02_chain.json           the five rungs, 26 corpora
│   ├── e02_chain_relined.json   the same on the manuscript's line geometry
│   ├── e03_pairs.json           band, position, head-70 and stock decomposition
│   ├── e04_rank.json            ranks, ratios, inventory-size z, both geometries
│   ├── e05_robust.json          threshold, distance, class, no-tail, seeds
│   ├── e06_withdraw.json        the six sentences, with the number that forces each
│   ├── e07_lift.json            the lift profile per corpus per rung
│   └── e08_edge.json            the edge rung, floored and unfloored
└── tables/
    ├── t01_published_vs_exact.csv
    ├── t02_chain.csv
    ├── t02_chain_relined.csv
    ├── t03_decomposition.csv
    ├── t05_robust.csv
    └── t07_lift.csv
```

```bash
cd labs/instinct/wave17/distributional/code
python3 w17brun.py e01 0 26    # 26 corpora, about 30 s
python3 w17brun.py e02 0 26    # the chain, about 2 min
python3 w17brun.py e02r 0 26   # the relined chain, about 1 min
python3 w17brun.py e03         # the decomposition, about 5 s
python3 w17brun.py e04         # ranks and z, from the two chain files
python3 w17brun.py e05         # the controls, about 25 s
python3 w17brun.py e07         # the lift profile, about 45 s
python3 w17brun.py e08         # the edge rung both ways, about 40 s
python3 w17brun.py e06         # the withdrawal list
python3 w17brun.py e09         # the E validation, about 20 s
```

Every experiment resumes: a corpus already in the file is skipped. Python 3.10,
numpy, no other dependency. The corpora, the parse and the form split are wave
12's through `w12lib`; the manuscript's pages and sections are wave 10 lane B's
through `w10lib`; the phrase stock is wave 13 lane B's `data/e01_anatomy.json`.
Nothing is re-implemented and no earlier number is recomputed except the one this
lane is about.
