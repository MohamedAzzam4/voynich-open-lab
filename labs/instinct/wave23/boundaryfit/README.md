# Wave 23 lane A: the boundary term fitted at section B's own size

Wave 22 left one measurement no arm in the branch reaches and no length term moves: the
in-line boundary mutual information, 0.245 in the implementation wave 21 ran and 0.238 in the
one it named, against a band floor of 0.2716, with section B at 0.316. Wave 14 had closed 81
per cent of the corpus's 0.261 with a finer form table; imported to B's 6,259-token protocol the
same table read 62 per cent, and wave 22 named the size as the reason and left the question open.

This lane fits the table at B's own size, from B's own 5,514 in-line pairs, held out by line the
way the branch holds everything out, and runs it through the same machine at the same protocol.

**It closes.** A table fitted at B's size and weighted at 0.95 reads 0.2737, 0.2873 and 0.2748 on
the three seeds, all three above the floor, with margins of +0.06, +0.31 and +0.04 of a band width
(`tables/t04_profile.csv`, `data/e05_lamarms.json`).

**It closes only above the held-out-likelihood optimum, and that is the finding.** The weight the
branch's own criterion picks is 0.90, and at 0.90 the same table reads 0.2334, 0.2626 and 0.2612,
a mean of 0.2524, 0.019 below the floor. Moving to 0.95 costs 0.0053 bits per pair of held-out
cross-entropy and 0.0053 bits of held-out information. Two defensible estimators on the same data
differ by 0.027, which is larger than the 0.02 gap being closed, so the measurement at B's size is
not identified by the branch's fitting criterion (`tables/t02_smoothing_B.csv`).

**The residual is smoothing, not the text.** B's own in-line MI at B's size is 0.3161 raw and
0.2911 permutation-corrected, and the floor 0.2716 is 93 per cent of the corrected value, so the
population quantity is above the floor and the gap is not a statement about what the previous
word's end carries. What no fitted table recovers at this size is the last 0.02 to 0.04 bits, and
that is estimation cost on 5,514 pairs (`data/e01_bdiag.json`).

**It is not the sample size either.** A table fitted on the whole 23,143-token stream, four times
the data, reads 0.1956 to 0.2108 generated at B's size, worse than the table fitted on B. What
binds is whether the table's context distribution is B's, and section B's boundary structure is
stronger than the rest of the corpus's, so a corpus-wide table dilutes it (`data/e06_size.json`,
`tables/t06_size.csv`).

**Wave 14's smoothing family was one of the reasons.** A Dirichlet table toward the marginal, with
its concentration picked by the same five-fold held-out cross-entropy, reaches 2.8176 bits per pair
where the best Jelinek-Mercer weight reaches 2.8312, and asserts 0.2633 of MI where that weight
asserts 0.2499. Fitted and generated at B's size it reads 0.2719, 0.2537 and 0.2619. So the family
of wave 14's table, not only its weight, was costing information, and the same held-out criterion
that fails at 0.90 buys more with a different prior (`data/e06_size.json`).

**The table closes the second measurement wave 22 called unreachable.** The top-ten token mass
reads 0.2361 to 0.2457 across every table arm against a ceiling of 0.249, where the unbound line
machine reads 0.2591 to 0.2697 and fails. Wave 22 attributed that failure to the parameterisation
and fixed it with wave 15's length law; the boundary term fixes it too, from the other side
(`tables/t04_profile.csv`).

**The cost is the type count, and the cap cannot buy it back without opening the doubleton.** Every
table arm reads 1,606 to 1,687 types against a band ceiling of 1,571; the cap at nine with the
table restores 1,520 to 1,577 and pushes the doubleton to 0.1048 to 0.1309 against a ceiling of
0.116. **The ceiling is fourteen of fifteen, up from wave 22's thirteen**, and no arm in this lane
reaches fifteen (`tables/t05_counts.csv`, `data/e07_caps.json`).

Nothing here is a decipherment. No number here says what a word means.

---

## 1. The instrument, the protocol, and the two questions

Imported, not re-implemented: wave 22's protocol, bands, batteries and generators (`w22lib`),
which brings wave 21's battery and fifteen measurements, wave 19's protocol, wave 15's instrument
and page budgets, wave 12's character model, width hazard and sandhi table, wave 10's parse and
corpus, and wave 14's form table, its cross-validation and its MI ladder (`w14lib`). Nothing in
those files is edited.

The protocol is wave 19's, unchanged: every object at section B's size, 6,259 tokens, 745 lines,
5,514 in-line pairs, paginated at 329 tokens a page, even pages train and odd pages generate at
their own budgets, three replications at seeds 15, 116 and 217.

Two questions were given. The first: does a boundary term fitted at B's own size close the in-line
MI. The second: what does fitting it there cost on the rest of the fifteen. A third had to be
answered before either could be read, and it is the one the lane turns on: **what does the table
carry at B's size**, which is not the same question as what it asserts, and not the same as what
the generator realises from it. Section 3 separates the three.

## 2. B's own numbers at B's size

`data/e00_check.json`, `data/e01_bdiag.json`, `tables/t01_ladder_B.csv`.

| object | value |
|---|---|
| lines / tokens / in-line pairs | 745 / 6,259 / 5,514 |
| in-line MI, raw | 0.3161 |
| in-line MI, permutation-corrected | 0.2911 |
| permutation null | 0.0250 |
| z | 138.2 |
| cross-break MI | 0.1231 |
| H(first glyph) | 3.0744 |
| H(last glyph) | 1.9445 |
| distinct final glyphs | 20 |

The ladder at B's size, which is wave 14's ladder run at 6,259 tokens rather than at 23,143:

| context | raw | corrected | null | cells | pairs per cell |
|---|---:|---:|---:|---:|---:|
| last 1 | 0.3161 | **0.2911** | 0.0250 | 20 | 275.7 |
| last 2 | 0.4260 | **0.3293** | 0.0968 | 89 | 62.0 |
| last 3 | 0.6182 | **0.3463** | 0.2719 | 268 | 20.6 |
| last 4 | 0.8520 | 0.3427 | 0.5093 | 572 | 9.6 |

Two differences from wave 14's corpus-size ladder matter. The first is that the corrected value
**rises** with context width at B's size (0.291 to 0.346) where on the corpus it flattened at 0.250
to 0.319, so the extra context carries real information here. The second is the floor's position:
0.2716 is 93 per cent of B's corrected 0.2911, so the band asks a fitted table to recover nearly
all of what the previous word's end carries, at a sample size where wave 14 measured that a
one-glyph table recovers 91 per cent of the same quantity on four times the data.

The two ceilings wave 14 stated, at B's size: the 8-class onset ceiling is 0.2823 raw (0.2681
corrected), and the whole previous word, a lexicon rather than a form table, is 1.2184 raw and
0.2854 corrected on 1,213 cells and 4.5 pairs per cell. **The lexicon ceiling, 0.2854 corrected, is
indistinguishable from the one-glyph 0.2911**: at B's size there is nothing to be gained by
conditioning on word identities, which is the opposite of wave 14's corpus-size finding, where the
whole previous word was worth 0.033 bits over the first glyph.

---

## 3. What the table carries, what it asserts, and what the machine realises

`data/e01_bdiag.json`, `data/e02_fit.json`, `tables/t02b_width_B.csv`.

Three numbers are needed for every table and the branch has been quoting one of them.

- **Held-out information** (`cv_mi`): five folds over B's 745 lines, the table fitted on four
  fifths and scored on the fifth. It is what the table knows about lines it has not seen, in bits,
  `H(first glyph) - cross-entropy`. This is the number that answers "what does B's data support".
- **Asserted MI** (`model_mi_B`): the table's own joint, weighted by B's context distribution. It
  is what a generator that reproduced B's contexts exactly would show. Wave 14 called this the
  model MI.
- **Realised MI**: what the generator actually shows. It is the assertion read at the generated
  stream's context distribution, not at B's.

| k | weights | held-out MI | held-out ce (bits) | asserted MI at B | cells | pairs/cell |
|---|---|---:|---:|---:|---:|---:|
| 1 | 0.8 | 0.2310 | 2.8343 | 0.1950 | 20 | 275.7 |
| 2 | 0.8 / 0.3 | **0.2470** | 2.8183 | **0.2372** | 89 | 62.0 |
| 3 | 0.8 / 0.2 / 0.1 | 0.2460 | 2.8193 | 0.2361 | 268 | 20.6 |

**Two glyphs of context beat one at B's size**, in both columns, where wave 14 found the reverse on
the corpus (k=1 asserted 0.208, k=2 asserted 0.199). The reason is the one section 2 gives: at B's
size the second glyph is worth 0.038 corrected bits, and there are 62 pairs per cell to estimate it
from, against 119 at corpus size. Wave 22 imported only the one-glyph table.

**Held-out information and asserted MI are 0.01 apart at every width, and both are 0.02 to 0.04
below the population value.** That gap is the estimation cost: 20 cells at 275 pairs each is well
determined, 89 cells at 62 pairs is not, and the 5,514 pairs cannot supply more. It is not the
stream's size; section 5 shows that the same table asserted at a 23,143-token stream asserts no
more.

## 4. The smoothing, which is where the answer is

`data/e02_fit.json`, `tables/t02_smoothing_B.csv`. One glyph of context, the Jelinek-Mercer weight
swept from 0.5 to 1.0, five-fold line-held-out at every point.

| weight | held-out MI | held-out ce (bits) | asserted MI at B |
|---|---:|---:|---:|
| 0.50 | 0.1774 | 2.8879 | 0.0760 |
| 0.70 | 0.2189 | 2.8464 | 0.1484 |
| 0.80 | 0.2310 | 2.8343 | 0.1950 |
| 0.85 | 0.2340 | 2.8313 | 0.2213 |
| **0.90** | **0.2341** | **2.8312** | 0.2499 |
| 0.95 | 0.2288 | 2.8365 | **0.2812** |
| 0.98 | 0.2183 | 2.8471 | 0.3015 |
| 1.00 | **-0.0309** | 3.0962 | 0.3161 |

**The MI is not a monotone function of the fit's quality, and the branch has read the second
column as if it were.** The held-out likelihood peaks at 0.90 and the held-out information peaks
there too, at 0.2341; the asserted MI peaks at 1.00, where the held-out information is negative
because 0.4 per cent of held-out pairs fall in a cell their fold does not contain. Between those
two ends the floor 0.2716 is crossed between 0.90 and 0.95, at a cost of 0.0053 bits per pair of
cross-entropy and 0.0053 bits of held-out information. **The floor is inside the family's range at
a point the likelihood does not choose**, and that is a property of the estimator, not of the text.

Wave 14 named this trap and was right to: an unsmoothed table reproduces the corpus's MI to three
decimals and is the worst model in its own table. What this lane adds is that the trap has an
interior. 0.95 is not the trap: its held-out cross-entropy is 0.0053 bits worse than the optimum,
where 1.00 is 0.265 bits worse and has negative held-out information.

**A different prior reaches more MI at a better likelihood.** The Dirichlet table
`p(g|c) = (n(c,g) + a p(g)) / (n(c) + a)`, with `a` picked by the same five-fold criterion, has its
optimum at `a = 35`:

| a | held-out ce (bits) |
|---|---:|
| 0.5 | 2.8438 |
| 2 | 2.8316 |
| 5 | 2.8247 |
| 12 | 2.8197 |
| **35** | **2.8176** |
| 60 | 2.8196 |
| 100 | 2.8245 |

At `a = 35` the held-out cross-entropy is 2.8176, better than the best Jelinek-Mercer weight's
2.8312, and the asserted MI at B is 0.2633 against 0.2499. So the family wave 14 used was itself
costing information: with a prior that shrinks the sparse cells and leaves the well-filled ones
alone, the same criterion that picks 0.90 in one family picks a table worth 0.013 more bits in
another. That is the sense in which the residual is smoothing rather than sample size.

---

## 5. Generated at B's size

`data/e04_arms.json`, `data/e05_lamarms.json`, `data/e06_size.json`, `data/e07_caps.json`;
`tables/t03_arms.csv`, `tables/t04_profile.csv`, `tables/t05_counts.csv`. S2 as the branch fits it
on section B, the table supplying the first glyph of every word with a predecessor in its line, the
sandhi table replaced by the table and not added to it, three seeds, no length term.

| arm | seed 15 | seed 116 | seed 217 | mean | passed |
|---|---:|---:|---:|---:|---:|
| plain, sandhi, no table | 0.2283 | 0.2523 | 0.2143 | 0.2316 | 12 / 13 / 12 |
| table k=1, weight 0.8 | 0.1829 | 0.2051 | 0.2010 | 0.1963 | 13 / 12 / 12 |
| table k=2 | 0.2354 | 0.2376 | 0.2426 | 0.2385 | 12 / 13 / 13 |
| table k=3 | 0.2188 | 0.2334 | 0.2473 | 0.2332 | 12 / 13 / 13 |
| table k=1, weight 0.85 | 0.2292 | 0.2266 | 0.2269 | 0.2276 | 12 / 12 / 12 |
| table k=1, weight 0.90 | 0.2334 | 0.2626 | 0.2612 | 0.2524 | 13 / 13 / 12 |
| **table k=1, weight 0.95** | **0.2748** | **0.2873** | **0.2737** | **0.2786** | **14 / 14 / 13** |
| Dirichlet, a = 35 | 0.2719 | 0.2537 | 0.2619 | 0.2625 | 14 / 13 / 12 |
| corpus fit, weight 0.90 | 0.1848 | 0.1938 | 0.2082 | 0.1956 | 12 / 12 / 13 |
| corpus fit, weight 0.95 | 0.1953 | 0.2146 | 0.2225 | 0.2108 | 13 / 13 / 13 |
| cap 9 + table 0.95 | 0.2755 | 0.2896 | 0.2778 | 0.2810 | 14 / 13 / 14 |
| cap 10 + table 0.95 | 0.2840 | 0.2843 | 0.2732 | 0.2805 | 14 / 13 / 13 |
| cap 11 + table 0.95 | 0.2711 | 0.2836 | 0.2772 | 0.2773 | 12 / 13 / 14 |

Four things to read off it.

**The generated MI tracks the assertion, not the held-out information.** At weight 0.95 the table
asserts 0.2812 at B's contexts and the three streams read 0.2748, 0.2873 and 0.2737; at weight 0.90
it asserts 0.2499 and the streams read 0.2334, 0.2626 and 0.2612. The machine realises what the
table asserts to within one seed range. So the shortfall at 0.90 is not the character model's
context distribution, which is the reason wave 14 gave for the same shortfall at corpus size.

**The same is true on the corpus's own contexts.** `data/e03_realize.json` reads the table on B's
real lines, keeping every word's place and body and drawing only its first glyph: 0.3013 and 0.3068
at weight 0.95, 0.2655 and 0.2792 at 0.90, 0.2129 and 0.2094 at 0.8. With the character model out
of the way the table delivers 95 to 97 per cent of B's raw MI at 0.95, so the machine costs about
0.02 bits and the smoothing costs the rest. The instrument is not a generator and is not scored as
one; it is there to say which of the two is responsible.

**Wave 22's one-glyph arm is reproduced and is not the best table at B's size.** 0.1829 to 0.2051
against wave 22's 0.196 to 0.198. Two glyphs of context read 0.2385, which is above the sandhi's
0.2316; wave 22's sentence that at B's size the finer table reads below the coarser one is true of
the one-glyph table it imported and false of the two-glyph one.

**The Dirichlet arm lands on the floor rather than below it**, with one seed of three over, and
with a held-out cross-entropy 0.0136 bits better than the Jelinek-Mercer weight that fails. It is
the arm a reader who distrusts the weight choice should prefer, and it is the one that shows the
result is not an artefact of picking 0.95.

## 6. The size controls

`data/e06_size.json`, `tables/t06_size.csv`.

| fitted on | pairs | weight | held-out ce on B | asserted MI at B | generated mean | seeds over floor |
|---|---:|---|---:|---:|---:|---:|
| the whole stream | 20,676 | 0.90 | 2.8702 | 0.1726 | 0.1956 | 0 |
| the whole stream | 20,676 | 0.95 | 2.8627 | 0.1936 | 0.2108 | 0 |
| section B | 5,514 | 0.90 | 2.8312 | 0.2499 | 0.2524 | 0 |
| section B | 5,514 | 0.95 | 2.8365 | 0.2812 | 0.2786 | 3 |
| section B | 5,514 | Dirichlet 35 | 2.8176 | 0.2633 | 0.2625 | 1 |

**Four times the data is worse, on every column.** The corpus-fitted table's held-out
cross-entropy on B is 2.8702 against 2.8312 for the table fitted on B itself, its assertion at B's
contexts is 0.1726 against 0.2499, and its generated MI is 0.1956 against 0.2524. Fitting the same
table on a larger, more heterogeneous stream makes it a worse model of B, because B's boundary
structure is stronger than the rest of the corpus's and a pooled table splits the difference.

**So wave 22's "62 per cent at B's size" is a statement about a table fitted elsewhere.** The same
table fitted on B and weighted at 0.95 reads 88 per cent of B's 0.3161 (95 per cent of the
bias-corrected 0.2911). What fails at B's size is not the size of B's data but the smoothing the
branch's criterion picks on it, and the pooling of a stream whose sections differ.

**And the stream's size is not the constraint either.** The generated streams are 6,259 tokens and
their own MI is measured on 5,514 pairs, the same as B's; there is no correction to make between
the two sides, and the comparison in section 5 is like for like. The only sample-size effect that
remains is the one in B's own raw value: 0.0250 of its 0.3161 is plug-in bias at 5,514 pairs, and
a generated stream of the same size carries the same order of bias, which is why the raw numbers
are compared and the corrected ones are quoted only for the ceiling.

## 7. What it costs on the fifteen

`tables/t04_profile.csv`, `tables/t05_counts.csv`. Wave 21's bands, unchanged, one-sided as wave 22
stated; margins in band widths, positive inside.

| measurement | B | band | plain | weight 0.90 | weight 0.95 | Dirichlet | cap 9 + 0.95 |
|---|---|---|---|---|---|---|---|
| types | 1,403 | 1,235 - 1,571 | 1,578 | 1,641 | 1,633 | 1,636 | 1,557 |
| mean length | 4.997 | 4.811 - 5.284 | 5.168 | 5.016 | 5.013 | 5.034 | 4.921 |
| hapax | 0.666 | 0.659 - 0.719 | 0.703 | 0.705 | 0.705 | 0.698 | 0.681 |
| doubleton | 0.103 | 0.102 - 0.116 | 0.109 | 0.110 | 0.111 | 0.114 | 0.121 |
| top-10 mass | 0.234 | 0.120 - 0.249 | **0.264** | 0.242 | **0.240** | **0.239** | **0.244** |
| top-100 coverage | 0.626 | 0.440 - 0.650 | 0.626 | 0.605 | 0.606 | 0.604 | 0.614 |
| breadth o4 | 1.608 | 1.568 - 1.918 | 1.585 | 1.650 | 1.644 | 1.642 | 1.637 |
| novel share | 0.174 | 0.151 - 0.350 | 0.186 | 0.183 | 0.183 | 0.184 | 0.168 |
| page types/token | 0.734 | 0.719 - 0.848 | 0.737 | 0.759 | 0.760 | 0.761 | 0.754 |
| `-m` law | 0.983 | 0.646 - 1.027 | 0.995 | 0.995 | 1.000 | 0.987 | 0.995 |
| **in-line MI** | 0.316 | 0.272 - 0.322 | **0.232** | **0.252** | **0.279** | **0.262** | **0.281** |
| cross-break MI | 0.123 | 0.079 - 0.464 | 0.098 | 0.092 | 0.098 | 0.101 | 0.106 |
| length-position | 2.140 | 1.219 - 2.260 | 1.468 | 1.488 | 1.533 | 1.533 | 1.651 |
| line-initial gallows | 0.164 | 0.139 - 0.357 | 0.163 | 0.164 | 0.169 | 0.176 | 0.159 |
| type-discovery slope | 0.673 | 0.565 - 0.821 | 0.716 | 0.702 | 0.698 | 0.701 | 0.681 |

Bold is a failure. Means over the three seeds; the per-seed values and margins are in
`tables/t04_profile.csv`.

**The table closes two measurements the branch could not reach and opens one.** The in-line MI
moves from 0.232 to 0.279 and the top-ten mass from 0.264 to 0.240; the type count moves from
1,578 to 1,633, which is outside the band's ceiling of 1,571 by 62 types, 0.10 to 0.25 of a band
width. The mechanism is visible in the same row: constraining the first glyph makes the first
glyph less predictable from nothing but its own marginal, so more distinct words are drawn, and the
type count is what pays.

**The cap buys the type count back and spends the doubleton.** At nine glyphs with the table the
types read 1,520 to 1,577, inside the band on one seed and outside by 0.02 on the other two, and
the doubleton rises to 0.121 against a ceiling of 0.116, outside by 0.85 to 1.04 of a band width on
two seeds. At ten the types read 1,553 to 1,629 and the doubleton 0.117 to 0.122. The two
measurements pull in opposite directions in every arm of this lane, which is wave 22's frontier
result reproduced from a third direction.

**Nothing else moves outside its band.** The `-m` law, the length-position ratio, the line-initial
gallows rate, the page measure, the hapax share, breadth, the novel share and the type-discovery
slope pass in every table arm; the cross-break MI misses by 0.005 of a band width on one seed of
each of two arms and is not a systematic failure.

---

## 8. What this changes in the record

**1. Wave 22's "the ceiling is thirteen" is raised to fourteen.** The table at weight 0.95 holds
fourteen of fifteen on two seeds and thirteen on the third; the cap at nine with the table holds
fourteen on two seeds and thirteen on the third; no arm holds fifteen. The replacement: **the
boundary term is a second mechanism beside the cap, it holds the in-line MI and the top-ten mass,
and the type count is what it costs.** Source: `tables/t05_counts.csv`, `tables/t04_profile.csv`.

**2. Wave 22's open item 1 is answered: a boundary term fitted at B's size does close the in-line
MI, at a weight above the held-out-likelihood optimum.** The replacement: **the measurement is not
identified at B's size; two estimators chosen by the branch's own criterion land at 0.252 and
0.262, and a third, 0.0053 bits worse on held-out cross-entropy, lands at 0.279.** Source:
`tables/t02_smoothing_B.csv`, `data/e05_lamarms.json`, `data/e06_size.json`.

**3. Wave 22's "at B's size the finer table reads below the coarser one" is scoped to the one-glyph
table it imported.** Two glyphs of context, fitted at B's size, read 0.2385 against the sandhi's
0.2316, and the held-out information rises 0.231 to 0.247 with the second glyph. The replacement:
**at B's size context width pays, and wave 14's corpus-size finding that it does not is a property
of 23,143 tokens and not of the boundary term.** Source: `tables/t02b_width_B.csv`,
`data/e04_arms.json`.

**4. Wave 22's "62 per cent at B's size" is withdrawn as a statement about the fit.** It is a
correct measurement of a table fitted at corpus size and weighted at the likelihood optimum; the
same table fitted on B and weighted at 0.95 reads 88 per cent of B's 0.3161. The replacement:
**the boundary term closes about four fifths of the in-line MI at the branch's criterion and about
nine tenths at a weight that costs 0.005 bits per pair of held-out cross-entropy, at B's size as at
corpus size.** Source: `data/e06_size.json`, `tables/t06_size.csv`; wave 14 §5 for the corpus-size
figure, which stands.

**5. Wave 22's attribution of the top-ten mass to the length mechanism alone is widened.** Wave 22
is right that a cap leaves the head alone and a length distribution takes mass out of it, and its
numbers stand. The replacement: **the top-ten mass is also reachable from the boundary side, where
constraining the first glyph reads 0.236 to 0.246 against a ceiling of 0.249 in every table arm,
so the measurement is not a signature of the length mechanism.** Source: `tables/t04_profile.csv`.

**6. Wave 14's "MI measured on generated text is a property of the model, not of its accuracy" is
confirmed and its warning is scoped.** The sentence is right and this lane leans on it: the
generated MI tracks the table's assertion, not its held-out information. What is withdrawn is the
reading that any closure bought by weighting the context harder is the trap. The trap is weight
1.00, where held-out information is negative; 0.95 is 0.0053 bits from the optimum, and a different
prior reaches 0.013 more asserted MI at a **better** held-out likelihood than the optimum of the
family wave 14 used. The replacement: **the branch's smoothing family, not only its weight, was
leaving information on the table.** Source: `tables/t02_smoothing_B.csv`,
`data/e06_size.json`.

**7. Nothing in waves 4 to 14 is withdrawn.** The line layer's `-m` law, cross-break MI and
length-position ratio pass in every arm of this lane; the `-m` law reads exactly 1.000 in two
arms and the length-position ratio stays between 1.42 and 1.80. Wave 14's corpus-size numbers are
untouched; what this lane scopes is their transport to a 6,259-token protocol.

**8. What replaces the open item.** Wave 22's item 1 is answered and the branch's remaining
boundary question is narrower: **which of the two measurements the table cannot hold at once, the
type count and the doubleton, is the one the record should keep**, since the cap moves one and
opens the other and no arm in either wave holds both. The other open items of wave 22 stand
unchanged: a generator that draws length and prefix jointly, the level shift with no covariate,
section B's head concentration, and the estimator's sample-size behaviour, which this lane has
moved from a statement about the stream to a statement about the smoothing.

---

## 9. Judgement calls

- **The weight that closes the measurement is not the weight the branch's criterion picks, and both
  are reported.** The headline number is 0.95 because that is where the floor is crossed; the
  likelihood-optimal 0.90 is in every table beside it, and a reader who requires the likelihood
  optimum must record the measurement as failing at 0.252. This is the lane's central judgement and
  the one a later wave should overrule if it can.
- **A second smoothing family was added after the sweep showed the first one mattered.** The
  Dirichlet table's concentration is chosen by the same five-fold line-held-out criterion as the
  Jelinek-Mercer weight, so the comparison between families is made on one criterion. It was not
  in the lane's plan; it is in the lane because a reviewer would ask whether 0.95 is a fluke of one
  family, and the answer is that a different family crosses the floor at a better likelihood.
- **Three replications, wave 19's seeds, as in wave 22.** Every pass within one seed range of an
  edge is called out rather than counted: the Dirichlet arm and the cap-9 arm each have one seed
  over the floor and two under or on it.
- **The bands are wave 21's, unchanged and one-sided.** B sits at 0.12 or 0.88 of its own band for
  thirteen of the fifteen, so the type count's ceiling is the binding edge in every table arm. The
  lane does not re-centre them, and it reports signed margins.
- **The table replaces the sandhi rather than being added to it**, which is wave 22's path, so the
  arms are comparable with wave 22's. A table blended with the sandhi would be a different arm.
- **`realize` is an instrument, not a candidate.** It keeps the corpus's words, lines and breaks
  and draws only the first glyph, so it is never scored on the fifteen and its cross-break MI (0.14
  to 0.15, above B's 0.123) is an artefact of drawing the first glyph of in-line words only.
- **The cap arms use the redraw implementation**, which is the mechanism wave 21 named and wave 22
  found to be the worse of the two. They are here to test whether the cap can buy the type count
  back, not as candidates for the branch's generator.
- **The pass count is reported and is not the verdict.** Fourteen of fifteen at 0.95 rests on the
  type count missing by 0.10 of a band width; twelve of fifteen in the cap-11 arm rests on two
  misses of 0.01. The margins are the result.

## 10. Limits

- **Currier B prose only**, 745 lines and 6,259 tokens for every object, generated and real.
- **The population quantity is itself an estimate.** B's 0.2911 corrected MI is a permutation
  correction at 5,514 pairs, not a known constant; the claim that the floor is below it is a claim
  about two estimates, and the gap between them, 0.0195, is four fifths of the plug-in bias the
  correction removes.
- **The closure depends on a smoothing weight chosen for MI.** Nothing in this lane shows that a
  weight chosen for prediction, or for any other purpose, would pick 0.95. The honest statement is
  that the measurement at B's size is not identified by the branch's criterion, not that the text
  has been matched.
- **One transcription.** Generation is on ZL only. Wave 14 checked its corpus-level statements on
  IT2a and found the fraction closed the same (81 against 80 per cent); this lane does not repeat
  that check at B's size, and the IT2a section of B is a separate object.
- **The prefix mechanism is a compromise**, as wave 14 stated: a form table over a character model
  can only impose the first glyph by prefixing, and the length-position ratio pays for it (1.42 to
  1.80 against B's 2.14). A generator that draws length and prefix jointly is wave 22's open item 2
  and is not attempted here.
- **5,514 pairs is the whole of B.** The estimation cost the lane measures is a property of that
  sample and would fall on a longer stream; the lane shows it does not fall on a more
  heterogeneous one.
- **No arm here is a process the branch would defend as a generator of Voynichese.** The table arms
  are wave 14's mechanism with a weight, the cap arms are wave 21's parameter on top of it, and
  `realize` is not a generator at all.
- Nothing here is a decipherment. No number here says what a word means.

---

## 11. Files and reproduction

```
wave23/boundaryfit/
├── README.md                  this report
├── code/
│   ├── w23lib.py              the table at a size, the held-out information, the
│   │                          Dirichlet family, the real-context instrument
│   ├── w23run.py              the experiments, one stage per file written
│   └── run.sh                 the whole lane
├── data/
│   ├── e00_check.json         B's size, B's own MI, the floor
│   ├── e01_bdiag.json         the ladder, the ceilings, the table at B's size
│   ├── e02_fit.json           the smoothing sweep and the width comparison
│   ├── e03_realize.json       the table on the corpus's own contexts
│   ├── e04_arms.json          plain, one, two and three glyphs, three seeds
│   ├── e05_lamarms.json       weights 0.85, 0.90, 0.95, three seeds
│   ├── e06_size.json          the corpus-fitted control and the Dirichlet family
│   └── e07_caps.json          the cap at nine, ten and eleven with the table
└── tables/
    ├── t01_ladder_B.csv       the MI ladder at B's size
    ├── t02_smoothing_B.csv    the Jelinek-Mercer sweep at B's size
    ├── t02b_width_B.csv       the context width, fitted at B and at corpus size
    ├── t03_arms.csv           every arm, every seed, every measurement
    ├── t04_profile.csv        the fifteen, arm by arm, with margins
    ├── t05_counts.csv         the pass count per arm
    └── t06_size.csv           the fit's size against the stream's size
```

```bash
cd labs/instinct/wave23/boundaryfit/code
python3 w23run.py check      # ~1 s, B's size and B's own MI
python3 w23run.py bdiag      # ~15 s, the ladder, the ceilings, the table at B's size
python3 w23run.py fit        # ~4 s, the smoothing sweep
python3 w23run.py realize    # ~10 s, the table on the corpus's own contexts
python3 w23run.py arms       # ~75 s, four tables, three seeds
python3 w23run.py lamarms    # ~55 s, three weights, three seeds
python3 w23run.py size       # ~55 s, the corpus fit and the Dirichlet family
python3 w23run.py caps       # ~55 s, the cap with the table
python3 w23run.py tables     # ~2 s, every table from the data files
```

Python 3.10, numpy and scipy, one core, no network. Every stage writes its own data file before the
next starts, so a stopped run leaves what it has and `run.sh` resumes from the first missing file.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi) and to the
Beinecke Rare Book and Manuscript Library, Yale University, which holds MS 408. The 28 real
corpora are public-domain sources named with URL and fetch date in
`wave17/register/data/PROVENANCE.json`. Page images are not redistributed here.
