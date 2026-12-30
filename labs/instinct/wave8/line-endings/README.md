# Wave 8 lane A: the six line-final endings

One lane, one question, and it turned into a different question than the one on the
record. The failure wave 7 reported is real and is the largest in the machinery. But it is
not where wave 7 put it: it cannot be fixed from the last word's draw at all, and the
premise wave 7's fix rests on is false on both transcriptions.

Bottom line in six sentences.

1. **The law is sharper and narrower than "six endings".** On the branch's own corpus
   (Currier B, prose lines) a word ending in the glyph `m` is line-final 81 per cent of the
   time (446 of 552), against 0.5 per cent of interior tokens ending in `m`. That single
   glyph is the law. The six-ending set is a hand-picked list that omits three endings with
   a *higher* line-final rate than one it includes (`-im` 0.692, `-sy` 0.471, `-lo` 0.429
   against `-an` 0.286).
2. **It is a line effect and nothing else.** It is 34x enriched at the last slot over the
   interior, is unchanged before a comma (ratio 1.1), is *weaker* on the last line of a
   paragraph (0.079 against 0.158 mid-paragraph), appears only at distance 0 from the line
   end (0.152 against 0.014 at distance 1), and collapses to the baseline when the words are
   kept in order and the line breaks are moved (0.150). It is not a phrase boundary, not a
   section boundary, and not an artefact of words split across the line break (10 of 2,467
   lines are continuations).
3. **The failure is a contrast failure, wrong on both sides.** The model puts half as many
   `-am` tokens at line ends as the corpus (7.8 per cent of line ends against 15.2) and 2.4
   times as many in the interior (1.07 per cent against 0.445). Every ending is compressed
   the same way, by a factor of 2.6 to 10.
4. **Wave 7's premise is refuted.** It assumed the last word is not conditioned on the
   previous word, so it freed that draw. Measured against a permutation null for the bias of
   a mutual information estimate, the last pair carries 0.259 bits of excess association on
   ZL3b and the interior pairs carry 0.252; on IT2a it is 0.259 against 0.235. The last
   word is conditioned on the previous word as strongly as an interior word is, in both
   transcriptions. Freeing it removes a real association, which is exactly why it cost
   boundary MI.
5. **No last-slot mechanism can close the law, because the interior caps it.** Drawing the
   last word from the *measured joint* P(word | line-final, previous letter, remaining
   space) - the thing the machinery factorises into three separately measured terms - takes
   the line-final side to 340 of the real 376 tokens and 103 of the real 141 types, and
   still leaves the rate at 0.626. The interior leak alone holds the ceiling at 0.63.
6. **The real tension is with the gallows law, not with boundary MI or line filling.** The
   leak is produced by the group stage of the two-stage draw, which is blind to how much
   weight a group carries. Making that stage weight-aware takes `-am` to 0.601 and collapses
   the gallows contrast from 25.8 to 8.8 per cent and boundary MI to 0.168. The stage that
   produces the branch's gallows law is the stage that over-produces rare types in the
   interior.

Nothing here is a decipherment, and no number here says what a word means.

---

## 1. The law, measured properly

The branch's quantity is P(line-final | the token ends with this ending). It mixes two
different rates, so a model that is wrong on one side cannot be told from a model that is
wrong on the other. Splitting it:

| ending | tokens | line-final | P(lf \| e) | share of line ends | share of interior | contrast |
|---|---|---|---|---|---|---|
| -am | 468 | 376 | **0.803** | 0.1524 | 0.00445 | **34.3** |
| -om | 47 | 41 | **0.872** | 0.0166 | 0.00029 | **57.3** |
| -ry | 118 | 80 | 0.678 | 0.0324 | 0.00184 | 17.6 |
| -ly | 216 | 116 | 0.537 | 0.0470 | 0.00484 | 9.7 |
| -ls | 51 | 24 | 0.471 | 0.0097 | 0.00131 | 7.4 |
| -an | 42 | 12 | 0.286 | 0.0049 | 0.00145 | 3.4 |

Currier B prose, ZL3b, 2,467 lines, 23,143 tokens, baseline P(line-final) 0.1066. The
contrast is the line-final share over the interior share: how much more often the ending
appears at the end of a line than in the middle.

**Which sections and hands.** The law is a Currier B law. On Currier A the same corpus
gives `-am` 0.557, `-om` 0.446, `-ly` 0.219 (baseline 0.1374, higher than B's). Across the
whole manuscript, `-am` is 0.730. Inside B it varies by section: `-am` 0.98 on the
balneological pages, 0.82 on the star pages, 0.69 on the herbal pages, and `-ly` 0.69 there
against 0.23 on the herbal pages. By hand, `-am` runs 0.76 on hand 2, 0.79 on hand 3, 0.88
on hands X and Y; no hand reverses the law. Per page (16 pages with at least 10 `-am`
tokens) the rate runs min 0.60, median 0.89, max 1.00.

**Cross-transcription.** IT2a reproduces every one of the six rates to within 0.01: `-am`
0.800, `-om` 0.879, `-ry` 0.674, `-ly` 0.529, `-ls` 0.467, `-an` 0.283. The contrasts are
33.0, 60.1, 17.1, 9.3, 7.2, 3.3 against ZL3b's 34.3, 57.3, 17.6, 9.7, 7.4, 3.4. The per-page
spread matches too (median 0.90 against 0.89). The law replicates.

**The six are not the top six.** Ranked over every 2-glyph ending with at least 20 tokens,
`-im` is third at 0.692 (n=26), `-sy` is sixth at 0.471 (n=34) and `-lo` eighth at 0.429
(n=35); none is in the branch's set, while `-an` at 0.286 is. IT2a gives the same order
(`-im` 0.730, `-lo` 0.536, `-sy` 0.450). The set should be read as a chosen illustration,
not as a natural class. The crisp form of the law is one glyph: **`-m`, 0.808 on ZL3b and
0.808 on IT2a**, with 446 line-final against 106 interior tokens on ZL3b and 467 against
111 on IT2a.

**Positional.** P(ends `-am`) by distance from the line end: 0.1524, 0.0135, 0.0057,
0.0046, 0.0034 for distances 0 to 4. There is no gradient: the effect is a step at exactly
the last slot, and the interior values rise slightly with position (0.0012 at slot 0 to
0.0073 at slot 4). A rule that spreads over the last two or three words does not fit.

**Three controls that rule out a linguistic boundary.**

| control | -am | -om | -ry | -ly | -ls | -an |
|---|---|---|---|---|---|---|
| before a comma / interior (ratio) | 1.11 | 2.34 | 0.32 | 0.36 | 4.09 | 1.80 |
| line-final / interior (ratio) | **34.6** | **63.3** | **16.7** | **9.2** | **9.3** | **3.6** |
| P(-am) on a paragraph's last line | 0.079 | 0.010 | 0.059 | 0.040 | 0.010 | 0.000 |
| P(-am) mid-paragraph | 0.158 | 0.017 | 0.032 | 0.047 | 0.009 | 0.005 |

The comma row is the decisive one. If `-am` marked a phrase end, it would be enriched
before a comma; it is not enriched at all (8 of 1,630 against 84 of 19,046). IT2a carries
no comma tokens, so this control is ZL3b only, and that is stated as a limit. The paragraph
row goes the other way: the last line of a paragraph ends in `-am` *less* often than a
mid-paragraph line. So the effect belongs to the physical line, and to nothing that
coincides with it.

**Nulls.** Every null collapses the law to the baseline: global shuffle 0.107, shuffle
within lines 0.085, unigram draw 0.106, and a null that keeps the words in their order and
re-cuts the lines at random widths drawn from the corpus's own width distribution 0.150.
That last one matters: the word sequence alone does not carry the law, and neither does the
width distribution alone. It is where the words actually sit relative to the breaks.

---

## 2. The failure, decomposed

Three seeds, mean. `base` is wave 7's baseline, reproduced to the digit (types 4,812, rep3
32, boundary MI 0.2384, sandhi 79.67/40.64, lag-1 0.984, line fill -0.167, H1/H2
3.839/1.905).

| model | -am | -om | -ry | -ly | -ls | -an | MI | fill | within | cross | gallows | sep/13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **real ZL3b** | **0.803** | **0.872** | **0.678** | **0.537** | **0.471** | **0.286** | 0.261 | -0.221 | 1.72 | 1.07 | 24.1 | - |
| base | 0.478 | 0.190 | 0.254 | 0.351 | 0.254 | 0.097 | 0.242 | -0.170 | 1.68 | 1.02 | 25.8 | 7 |
| lf_free | 0.537 | 0.433 | 0.459 | 0.386 | 0.280 | 0.091 | 0.206 | -0.148 | 1.65 | 0.96 | 25.1 | 8 |
| no_lenmask | 0.539 | 0.149 | 0.265 | 0.437 | 0.283 | 0.099 | 0.247 | -0.146 | 1.68 | 1.05 | 25.2 | 7 |
| free_nomask | 0.571 | 0.566 | 0.481 | 0.448 | 0.356 | 0.139 | 0.203 | -0.141 | 1.67 | 1.00 | 25.8 | 7 |
| pool_len | 0.630 | 0.524 | 0.484 | 0.425 | 0.331 | 0.241 | 0.203 | -0.143 | 1.66 | 1.00 | 24.5 | 7 |
| joint | 0.626 | 0.594 | 0.535 | 0.460 | 0.300 | 0.331 | 0.236 | -0.122 | 1.68 | 1.03 | 24.9 | 7 |
| stock | 0.572 | 0.456 | 0.462 | 0.433 | 0.349 | 0.291 | 0.230 | -0.155 | 1.67 | 1.03 | 25.1 | 7 |
| stockclass | **0.885** | 0.776 | 0.578 | 0.521 | 0.385 | 0.313 | 0.233 | **-0.058** | 1.68 | 1.00 | 24.2 | 9 |
| fix | 0.601 | 0.381 | 0.421 | 0.466 | 0.381 | 0.188 | **0.168** | -0.159 | 1.46 | 0.98 | **8.8** | 10 |
| preplan | 0.669 | 0.000 | 0.565 | 0.010 | 0.007 | 0.019 | 0.196 | **+0.098** | 1.61 | 0.96 | 25.4 | 10 |
| abbrev | 0.635 | 0.535 | 0.522 | 0.493 | 0.390 | 0.268 | 0.203 | -0.123 | 1.68 | 1.00 | 25.3 | 8 |
| copy | 0.106 | 0.085 | 0.094 | 0.112 | 0.148 | 0.111 | 0.213 | -0.053 | 1.63 | 1.60 | 9.2 | 7 |

Two of wave 7's own numbers are confirmed and two are corrected. `lf_free` reproduces its
0.54/0.48/0.52 exactly at seed 1 and its MI and fill cost; the three-seed means above are
lower for `-om` and `-ry` (0.433 and 0.459) because those two endings carry a seed spread of
0.034 and 0.040, which is the largest in the grid and a reason not to quote them to two
decimals. `no_lenmask` does **not** improve line filling to
-0.180 as wave 7 reported; it moves it from -0.170 to -0.146, i.e. the wrong way, and it
barely moves `-om` (0.149). The direction of that row in the wave 7 table is a
transcription error or a different run.

**The boundary association at the last pair.** Raw MI is 0.315 for the final pair against
0.265 for interior pairs, which looks like the last word is *more* conditioned. Most of that
gap is the bias of an MI estimate on a seventh of the data, so the bias is measured by
permutation (shuffle the second glyphs across pairs, keep the marginals and N, 300
replicates):

| corpus | interior excess MI | final excess MI | difference |
|---|---|---|---|
| ZL3b | 0.2524 (perm sd 0.0009) | 0.2589 (perm sd 0.0047) | **+0.0065** |
| IT2a | 0.2351 (perm sd 0.0009) | 0.2585 (perm sd 0.0045) | **+0.0234** |

The last word carries the boundary association at 1.03x the interior strength on ZL3b and
1.10x on IT2a. Wave 4's "the line-final vocabulary is depleted of `-y` carriers" is about
which words sit there; it is not a statement that the last word is unconditioned, and wave
7 read it as one.

**Line filling is 40 times weaker than a planned line.** The real regression of the last
word's length on the width already used has slope -0.027 (r = -0.221): each extra glyph of
space used shortens the last word by 0.027 glyphs. The total line width has sd 15.14 and the
rest-of-line width sd 15.44, a ratio of 0.98. A line planned to a width would have a ratio
near zero. The manuscript's lines are not planned to a width; the last word absorbs 2.7 per
cent of the variation. IT2a gives slope -0.0260, ratio 0.981. This number is what decides
the candidate procedures in section 4.

---

## 3. Where the ending tokens come from

The type-level decomposition is the diagnosis. `-am`, ZL3b:

| | interior tokens | of which hapax types | line-final tokens | line-final types |
|---|---|---|---|---|
| real | 92 | 21 | 376 | 141 |
| base | 220 | 119 | 196 | 37 |
| joint | 193 | 58 | 340 | 103 |
| stock | 166 | 68 | 220 | 92 |
| stockclass | 21 | 21 | 157 | 91 |

The base model's interior `-am` tokens are 54 per cent hapax types: the rare band places
each rare type once, 90 per cent of slots are interior, and the type has no way to know it
is a line-final type. And its line-final `-am` tokens come from 37 types against the real
141, because the same band has already consumed the rare types by the time a line end comes
round.

The length-conditional view says the same thing from the other side. P(`-am` | line-final,
last-word length) is 0.184, 0.139, 0.209, 0.155, 0.131, 0.107, 0.136 at lengths 2 to 8. The
base model gets 0.169 and 0.198 at lengths 4 and 5 - the two lengths where its 37 types
live - and 0.022, 0.077, 0.036, 0.018, 0.017 elsewhere. Its `-am` pool cannot cover the
length range, so the length mask and the ending profile fight each other even though the
corpus satisfies both.

**The line-final sub-lexicon is large and measurable.** Types by the share of their uses
that are line-final:

| cut | types | share of types | tokens | share of line-final slots |
|---|---|---|---|---|
| >= 0.5 | 803 | 16.6% | 1,516 | **51.8%** |
| >= 0.9 | 671 | 13.9% | 801 | 32.4% |
| = 1.0 (never interior) | 670 | 13.9% | 790 | 32.0% |

IT2a: 771 types at the 0.5 cut, 16.0 per cent, 51.7 per cent of line-final slots; 628
types never interior, 30.7 per cent of slots. So a sixth of the vocabulary is a line-final
sub-lexicon that supplies half the line ends, and 146 of the 376 line-final `-am` tokens
come from types used three times or fewer. That is the structure the machinery has no
representation of: position is a property of the draw, not of the type.

---

## 4. Four candidate procedures, run

All on the same machinery, three seeds, only the last-slot rule changed.

**A pre-planned line** (draw the last word first from the line-final pool at the length the
last-word table gives for the width, then compose the interior to fill the gap). `-am`
0.669 but `-om` 0.000, `-ly` 0.010, `-ls` 0.007: the planned last word is drawn at the
length of the *whole* line's remaining space, so only the longest endings survive, and the
short ones vanish. Line filling flips sign to +0.098 and the line count rises from 2,467 to
2,876. Refuted, and refuted twice: the corpus's own filling is 2.7 per cent, so a procedure
that fills to the margin is 40 times too strong, and the ending profile it produces is a
length artefact.

**An abbreviation that expands to fill** (last word = stem from the ordinary pool plus a
final segment from the measured line-final segment stock, sized to the space). `-am` 0.635,
`-om` 0.535, `-ry` 0.522, MI 0.203. It moves the endings because the segment stock is the
line-final stock, which is circular, and the mechanism it claims is refuted directly by the
corpus: of 468 `-am` tokens, 190 (0.406) have a stem that is an existing type, against
0.500 for words taken at random. `-m` is not added to a stem; the `-am` forms are their own
lexical set. Refuted.

**A final word chosen from a length-restricted pool** (line-final pool by exact fit, no
boundary term). `-am` 0.630, `-om` 0.524, `-ry` 0.484, MI 0.203, filling -0.143. Closer on
the endings, and it pays the boundary MI, for the reason in section 2: the last word is
conditioned on the previous word in the corpus, so removing the term removes signal.
Refuted as stated, and this is the procedure wave 7's `lf_free` approximates.

**A copyist matching a source line** (the source's line breaks inherited, the words
generated). Every ending collapses to the baseline: `-am` 0.106, `-om` 0.085, `-ry` 0.094,
contrast 0.97. The cross-line sandhi gap jumps to 37.1 points and the gallows contrast
falls to 9.2. Inheriting the breaks is not enough and actively breaks two other laws.
Refuted.

**What survives: a type-level position class.** `stockclass` gives the class to the types -
a type the corpus uses mostly line-finally is not available in the interior, and the rare
band is routed by the same class - and keeps the boundary term and the length mask at the
last slot. `-am` 0.885, `-om` 0.776, `-ry` 0.578, `-ly` 0.521, `-ls` 0.385, `-an` 0.313,
and the `-am` contrast is 34.3 against the real 34.6. It closes the law. It pays: types
4,597 against 4,823, line filling -0.058 against -0.170, repeated trigrams 11 against 32.
The class is categorical where the corpus is probabilistic (the corpus does use 92 interior
`-am` tokens), so it over-corrects on both sides: 21 interior `-am` against the real 92.

---

## 5. What produces both at once, and what the tension actually is

The question in the brief presumes the two constraints are in tension: the corpus enriches
six endings at line ends *while* fitting the last word to the space. The first half is
right and the second is 40 times too strong. The corpus compensates 2.7 per cent of the
variation in the space already used; there is no margin to fill. So there is nothing for the
endings to be in tension with on that side, and the two mechanisms that would produce a real
fit (a planned line, an expanding abbreviation) are refuted on their own numbers.

What produces the endings is a **type-level position class**: a sixth of the vocabulary is a
line-final sub-lexicon that supplies half the line ends, and it is available at the last
slot together with the same boundary conditioning every other slot has. A single joint
choice at the last slot - word, length and ending decided together - reproduces the
line-final side of the law (340 of 376 tokens, 103 of 141 types) and still cannot reach the
rate, because the interior over-produces the same forms.

And the real tension is elsewhere, and it is now measured. The interior leak comes from the
group stage of the two-stage draw: the group is chosen by the boundary table and then a word
inside it, and the group stage is blind to how much weight a group carries, so a group that
holds one rare type gets a full boundary share. Making that stage weight-aware is the
obvious repair and it fails: `-am` rises to 0.601 while boundary MI falls to 0.168 and the
gallows contrast from 25.8 to 8.8 per cent. The stage that puts gallows at line starts is
the stage that stuffs rare types into the interior. **The six-ending law and the gallows law
are two faces of one implementation decision**, and that is a sharper statement of the
tension than wave 7's, which located it in the last word's draw.

---

## 6. What this lane changes in the branch's record

1. **The six-ending law is a Currier B law about one glyph.** `-m` is line-final 81 per
   cent of the time; the six-ending set is an arbitrary selection that omits `-im`, `-sy`
   and `-lo`. Stated as six endings without the section, the law is overstated: Currier A
   gives `-am` 0.557.
2. **The failure is a contrast failure and it is not closable from the last word.** The
   interior leak alone caps `-am` at 0.63 even with a perfect last-slot draw. Wave 7's two
   fixes both worked on the wrong end of the line.
3. **Wave 7's premise is refuted.** The last word is conditioned on the previous word at
   1.03x (ZL3b) and 1.10x (IT2a) the interior strength, measured against a permutation null.
   Freeing that draw removes real association, which is why it cost MI.
4. **Wave 7's `no_lenmask` row is corrected.** It does not improve line filling to -0.180;
   it moves it to -0.146, and it leaves `-om` at 0.149.
5. **Line filling is 2.7 per cent, not a constraint.** Any mechanism that fills the line to
   the margin is 40 times too strong, and the two that do (planned line, expanding
   abbreviation) fail on their own numbers.
6. **The tension is between the endings and the gallows law**, through the group stage of
   the two-stage draw. That is a property of the machinery, not of the manuscript, and it is
   the next thing to attack.

---

## 7. Limits

- **The real corpus is Currier B prose lines**, as the whole branch's is. Every model number
  is against that target. Currier A, the label loci and the whole-manuscript parse are
  measured for the law (section 1) and are not modelled.
- **The comma control is ZL3b only.** IT2a carries no comma tokens, so the phrase-boundary
  control cannot be replicated across transcriptions.
- **The position class is a measured table**, like `p_lf` and `p_ml` and the hazard and
  width tables the machinery already uses. `stockclass` closing the law is therefore a fit
  and not a prediction; what it establishes is that the law is reachable by a type-level
  class and not by any last-slot rule, and what it costs when the class is categorical.
- **The permutation null for MI is exact for the marginals and N of the observed pairs**, and
  it is the bias of the estimator, not a confidence interval on the difference. The
  difference between the two excesses (+0.0065 on ZL3b) is within the seed-to-seed
  variation of the final-pair estimate (perm sd 0.0047), so the honest statement is "the same
  strength", not "slightly stronger".
- **`preplan` changes the line count** (2,467 to 2,876), so its per-line statistics are
  compared on a different number of lines. It is refuted on the filling sign and on the
  disappearing endings, which do not depend on that.
- Nothing here is a decipherment.

---

## 8. Files and reproduction

```
wave8/line-endings/
├── README.md                    this report
├── code/
│   ├── w8lib.py                 the measurements, the five procedures, the laws
│   └── w8run.py                 the experiments
├── data/
│   ├── cache_setup.json         the instrument's bands and groups, cached
│   ├── e01_law.json             section 1: the law on both transcriptions
│   ├── e02_diag.json            section 3: the type-level and length-conditional diagnosis
│   ├── e03_grid.json            sections 2 and 4: every model against every law
│   └── e04_nulls.json           section 1: the nulls
└── tables/
    ├── endings_by_transcription.csv
    ├── endings_by_section.csv
    ├── endings_by_hand.csv
    ├── bigram_rank_ZL3b.csv
    ├── bigram_rank_IT2a.csv
    └── grid.csv
```

```bash
cd labs/instinct/wave8/line-endings/code
python3 w8run.py cache     # the instrument's bands, ~7 s
python3 w8run.py law       # section 1, ~5 s
python3 w8run.py diag      # section 3, ~9 s
python3 w8run.py proc A    # grid, first half, ~47 s
python3 w8run.py proc B    # grid, second half, ~41 s
python3 w8run.py nulls     # section 1's nulls, ~5 s
```

Python 3.10 and numpy. The parse, the metrics, the thirteen features, the bands and the
arrangement machinery are imported from `wave4/generator/code`, `wave5/discriminator`,
`wave6/generator-failure/code` and `wave7/stateful/code`; nothing is re-implemented except
the generation loop, which is validated against wave 7's baseline to the digit in section 2.
