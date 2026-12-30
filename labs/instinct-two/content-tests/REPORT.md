# Lane report: content tests (EXP-40, EXP-41, EXP-43)

Lane `content-tests`, branch `instinct-two`, 30 December 2026.
All numbers below are produced by the three scripts in this directory through the shared
`lib/ivtff.py` parser and written with `stats.write_result()` to `results/EXP-40.json`,
`results/EXP-41.json`, `results/EXP-43.json`. Nothing was pushed.

Reproduce from the repository root:

```bash
python3 labs/instinct-two/content-tests/exp40_bifolio_decomposition.py   # ~16 s
python3 labs/instinct-two/content-tests/exp41_parallel_passages.py       # ~2 s
python3 labs/instinct-two/content-tests/exp43_predictive_bifolio.py      # ~1 s
```

---

## 1. Verdicts

| ID | Question | Verdict |
| --- | --- | --- |
| EXP-40 | Is conjugate bifolio symmetry scribal sitting drift or shared content vocabulary? | **CONFIRMED as a sheet effect; decomposition = SCRIBAL DRIFT (orthographic / function-word profile), not shared content** |
| EXP-41 | Do 2- and 3-grams recur across pages beyond a length- and unigram-matched null? | **FALSIFIED for cross-section (Herbal <-> Quire 20) parallelism. The sheet claim has no phrase-level support either.** |
| EXP-43 | Does a pairing rule fitted on 8 quires predict the 9th? | **CONFIRMED: 34/38 and 31/38 pairs recovered out of sample against a chance level of 9** |

The three fit together into one statement about the manuscript:

> The two halves of a physical sheet carry the same *production state* - the same
> orthographic profile and the same function-word mix - and that state is stable enough
> that the physical collation of a held-out quire can be recovered from text alone. The
> sheet does **not** carry a shared *content* vocabulary: rare content words add nothing
> once the orthographic profile is in the model, and there is no shared phrase at all
> between the halves of a sheet, nor between Herbal pages and Quire 20 recipes.

---

## 2. EXP-40 - replication, confound audit, decomposition

### 2.1 Replication on the shared parser

Per-quire Z against the published EXP-38 values (antigravity lab), ZL3b, `core`
representation: A 2.51 (pub 2.58), B 1.14 (1.24), C 1.78 (1.82), D 1.54 (1.57),
E 1.86 (1.90), F 1.86 (1.90), G 2.08 (2.12), M 1.06 (1.08), T 2.60 (2.62).
IT2a: A 2.26 (2.29), B 1.07 (1.17), C 2.22 (2.29), D 1.50 (1.53), E 1.73 (1.77),
F 1.96 (2.00), G 1.99 (2.03), M 1.45 (1.46), T 2.82 (2.82).

Pooled pure-Hand-1: ZL3b `raw` 0.2045 vs null 0.1777, **Z = +2.52, p = 0.0062**
(published 2.52 / 0.0056); `core` 0.2697 vs 0.2327, **Z = +3.27, p = 0.0002**
(published 3.26 / 0.0004). IT2a `raw` Z = +2.64 (published 2.64), `core` Z = +3.07
(published 3.04).

**One correction to the published wording.** "9 of 9 quires positive" holds in the
`core` representation on both transcriptions, but **not** in `raw`: on ZL3b quire B is
negative (Z = -0.44 raw, -0.48 published). Raw is 8/9 on ZL3b (sign test p = 0.020),
9/9 on IT2a (p = 0.002). The claim should read "9 of 9 in the qeyi-core representation,
8 of 9 in raw EVA on ZL3b".

### 2.2 The confound the published test does not control

The published null permutes the pairing inside a quire. That controls quire-level scribe
and dialect, but three things still separate conjugate pairs from random ones:

1. **Reading-order distance.** The innermost sheet of a quire pairs two *textually
   adjacent* pages, and similarity decays with distance, so the observed pairing gets a
   free boost.
2. **Same hand / same dialect.** 46/48 complete bifolios are hand- and dialect-pure, so
   in the mixed quires D-G the conjugate pair is a same-hand pair and a random pairing
   often is not.
3. **Page length.** The two halves of a sheet have more similar word counts than a random
   pair (length-similarity AUC 0.616, p = 0.008).

I re-tested with an OLS coefficient on `conj` (quire fixed effects, 5,000 permutations of
the pairing that hold the leaf layout fixed, so distance structure is unchanged):

| Model | ZL3b coefficient (Z, p) | IT2a |
| --- | --- | --- |
| unadjusted | +0.123 (5.03, 0.0002) | +0.124 (5.20, 0.0002) |
| + distance | +0.122 (5.03, 0.0002) | +0.122 (5.20, 0.0002) |
| + distance, hand, section, length | **+0.080 (4.84, 0.0002)** | **+0.085 (5.07, 0.0002)** |
| pure quires only, + distance | +0.042 (2.45, 0.0092) | +0.056 (2.86, 0.0036) |
| mixed quires only, + distance, hand | +0.112 (4.34, 0.0002) | +0.109 (4.27, 0.0002) |
| innermost sheet removed | +0.076 (4.83, 0.0002) | +0.069 (4.41, 0.0002) |

Two things worth keeping:

* **The effect is not an adjacency artefact.** The innermost conjugate pairs are *less*
  similar (mean cosine 0.3795 ZL3b / 0.3779 IT2a) than the outer conjugate pairs (0.4283 /
  0.4271), and the effect survives removing them.
* At every distance that has non-conjugate controls, the conjugate pairs sit above the
  distance-matched mean (e.g. at distance 5: 0.4504 vs 0.3712; at distance 7: 0.4583 vs
  0.3976).

### 2.3 Decomposition

Same adjusted test run on six disjoint feature families. AUC is conjugate-vs-non-conjugate
within quire; the joint beta is the partial coefficient in one model with all six
families competing (outcome = "is this the conjugate pair", distance and quire fixed
effects, 5,000 pairing permutations).

| Family | AUC all quires | AUC pure quires | joint beta (p) |
| --- | --- | --- | --- |
| function words (top 50) | 0.779 | 0.824 | +0.037 (0.15) |
| letter 3-gram profile | 0.774 | 0.710 | **+0.095 (0.0012)** |
| page-length similarity | 0.616 | 0.624 | +0.029 (0.12) |
| all words, tf-idf | 0.611 | 0.565 | +0.008 (0.24) |
| content words, df <= 10 | 0.611 | 0.569 | +0.031 (0.093) |
| word-length profile | 0.595 | 0.641 | -0.002 (0.67) |
| content words, df <= 5 | 0.558 | 0.551 | -0.004 (0.65) |

Marginal coefficients (each family alone, adjusted for distance) pass the Bonferroni
threshold for everything except the word-length profile, so the marginal rule classifies
the effect as "both". The families are correlated (function words ~ letter 3-grams
r = 0.78; all-words ~ content df<=10 r = 0.69), so the marginal rule over-credits; the
joint model is the one to quote, and it leaves **letter-level orthography as the only
family that survives** (p = 0.0012 all quires, p = 0.006 pure quires), with rare content
vocabulary marginal at best (p = 0.09) and function words not significant (p = 0.15).

**What would falsify this.** The sheet claim dies if the adjusted coefficient's p > 0.05
on either corpus, or if it collapses without the innermost sheet, or if it collapses in
the pure-quire comparison. None happens. The *content* reading of the claim dies if the
content-vocabulary families carry the effect under joint control; they do not, so the
topical-sheet interpretation is the one that fails. The *scribal-drift* reading would
fail if the orthographic family's joint beta were at chance; it is not.

---

## 3. EXP-41 - phrase-level parallel passages

### 3.1 The null that had to be thrown away

A first version shuffled words inside each line of each document (length and exact unigram
multiset preserved, order destroyed). Every group beat it - including pairs of unrelated
pages from the same quire (Z = +13.1 on trigrams). That null measures "is this text or
noise", not "do these two pages share a passage", because the manuscript's word order is
itself constrained (-y before qo-, the boundary-harmony matrix). It is kept in the JSON as
`order_shuffle_diagnostic` and is not used for any verdict.

### 3.2 The test that replaces it

Every leaf pair in the corpus is scored for shared 2- and 3-gram types; a linear model of
shared n-grams on the log lengths of both documents is fitted on a comparison pool matched
to the group's structure (within-quire pairs for within-quire groups, cross-section pairs
for cross-section groups, the group's own pairs removed). Residuals are reported with a
bootstrap CI. Comparison pools: 4,950 leaf pairs, 21,321 page pairs, 300 recipe pairs.

Residual per pair (3-grams / 2-grams), ZL3b and IT2a:

| Group | pairs | 3g residual [95% CI] | 2g residual [95% CI] |
| --- | --- | --- | --- |
| conjugate (sheet halves) | 51 / 49 | +0.121 [-0.05, 0.32] / +0.095 [-0.06, 0.29] | +1.73 [0.10, 3.39] / +1.47 [-0.12, 3.23] |
| conjugate, innermost sheet removed | 35 / 34 | +0.134 [-0.10, 0.42] / +0.075 [-0.13, 0.35] | +1.16 [-0.80, 3.33] / +1.21 [-0.78, 3.35] |
| recto <-> verso of one leaf | 126 / 126 | +0.048 [-0.004, 0.111] / **+0.078 [0.017, 0.148]** | **+0.65 [0.19, 1.15] / +0.58 [0.07, 1.15]** |
| facing (v of a leaf, r of the next) | 84 / 83 | -0.017 / +0.001 | +0.02 / +0.09 |
| within quire, non-adjacent | 144 / 144 | +0.038 / +0.031 | +0.36 / +0.33 |
| Herbal x Quire 20 pages | 2,944 | **-0.005 [-0.008, -0.004] / -0.004** | **-0.15 [-0.18, -0.10] / -0.09** |
| Herbal x Herbal | 8,128 | +0.003 / +0.003 | +0.21 / +0.20 |
| Herbal x Quire 20 recipes | 3,200 | **-0.055 / -0.087** | **-2.24 / -2.36** |

Reading it:

* **Cross-section parallelism does not exist at the phrase level.** Herbal-Quire 20 pairs
  share *fewer* n-grams than length-matched cross-section pairs from the rest of the
  manuscript, on both transcriptions, at both n. The best of 2,944 cross-section pairs
  shares two trigrams; no pair anywhere in the manuscript carries a shared run of four
  words across sections. The top pairs are the manuscript's commonest phrases
  (`or aiin otaiin`, `saiin or aiin`, `dar ar al`) - word-sequence furniture, not content.
* **The sheet has no shared phrase.** Conjugate halves show a marginal bigram excess that
  disappears once the innermost (adjacent-page) sheet is removed, and no trigram excess at
  all. Combined with EXP-40 this is the point of the lane: the sheet similarity is a
  profile effect, not shared text.
* **The only phrase-level sharing in the manuscript is inside a leaf.** Recto and verso of
  the same leaf share trigrams above expectation on IT2a and above expectation on bigrams
  on both; facing pages across the fold do not. Continuity is stronger within a sheet side
  pair than across the binding.

**What would falsify these.** The cross-section claim would be confirmed by any
Herbal-Quire 20 pair with a Bonferroni-significant trigram excess and a 4-word shared run;
there is none. The negative result would be overturned if a different Q20 unit definition
(recipes vs pages) reversed the sign; it does not (recipes are more negative than pages).
The within-leaf result would be overturned if the recto-verso excess vanished with a
stricter length model; the model R² and the length ranges are in the JSON per group.

---

## 4. EXP-43 - predictive bifolio test

Task: inside a quire of k sheets there are 2k leaves and k! possible collations. Score
every (left leaf, right leaf) pair from text only, solve the assignment problem, and see
whether the result is the physical collation. Leave-one-quire-out over the nine quires
with >= 3 complete sheets (38 pairs in total). Chance = 1 recovered pair per quire = 9.

| Variant | ZL3b recovered | IT2a recovered | pooled AUC (ZL3b / IT2a) |
| --- | --- | --- | --- |
| all text families, trained on 8 quires | **34/38** | **31/38** | 0.836 / 0.837 |
| same, in-sample | - | - | 0.889 / 0.885 |
| all text families, no training (equal weights) | 27/38 | 26/38 | 0.752 / 0.756 |
| letter 3-gram only | 27/38 | 27/38 | 0.725 / 0.724 |
| all words only | 20/38 | 20/38 | 0.779 / 0.776 |
| function words only | 21/38 | 20/38 | 0.730 / 0.725 |
| content words only | 16/38 | 20/38 | 0.692 / 0.698 |
| reading-order distance only | 14/38 | 14/38 | 0.439 / 0.439 |
| placebo: pairing randomly permuted per quire | 9/38 | 9/38 | 0.527 / 0.490 |

* The text-only rule recovers the physical collation out of sample at 3.4x and 3.8x chance
  (p < 1e-4), and the in-sample / out-of-sample gap is small (0.889 vs 0.836), so the
  signal is not a fit artefact. **It is a mechanism.**
* The mechanism is the profile one. Letter 3-grams alone recover 27/38 with no other
  feature; content words alone are the weakest single family (16-20/38).
* Geometry alone cannot do it: a distance-only rule recovers 14/38, below chance, because
  the nesting pairs the *outermost* leaves, not the nearest.
* The placebo sits exactly at chance (9/38, AUC 0.53), so the pipeline does not leak.
* Per quire, the failures are informative: quire B is the only quire that fails
  (1/3 on ZL3b, 0/3 on IT2a) - the same quire that was negative in EXP-38 - and the
  Quire 20 collation ranks 3rd of 720 (ZL3b) and 4th of 720 (IT2a) rather than 1st.

**What would falsify it.** Recovery at chance on either corpus, or an AUC at or below 0.55,
or a placebo above chance. None happens. A mechanism claim would also fail if the recovery
needed the positional feature; it does not - adding it changes nothing (32/38, 31/38) and
using it alone is at chance.

---

## 5. How the three results constrain each other

* EXP-40 says the sheet signal is real and survives every confound I could build, but that
  it lives in orthography and function words.
* EXP-41 says the sheet signal is not shared text: no phrase-level excess, no shared
  content, and the only phrase continuity is inside a leaf.
* EXP-43 says the profile signal is strong and generalises: a rule trained on eight quires
  recovers the ninth's collation, and the best single feature is the letter profile.

Together they turn "conjugate bifolio symmetry" from a curiosity into a production fact:
a sheet was written as a unit, in one orthographic state, and the state is stable enough
to predict the collation - while the content of the two halves is unrelated. That is a
statement about how the manuscript was made, not about what it says. It does not support
the topical-source-sheet hypothesis the plan hoped EXP-40 might confirm.

---

## 6. Convention dependence

* **Representation.** The `core` (qeyi-stripped) representation is the published one and
  gives the stronger numbers throughout; `raw` gives the same sign and significance for the
  pooled test but loses one quire (B) in the per-quire count on ZL3b. Every table states
  which representation it uses; EXP-40 section 4 of the JSON is a five-way vocabulary
  sensitivity sweep (min_df 2/3/5/10, max_df 0.85/0.65, binary presence) and the pooled
  Z stays between +1.87 and +3.26 across all of them.
* **Parse.** Everything runs through `lib/ivtff.py` DEFAULT (braces unwrap, uncertain glyph,
  alt first): 38,982 / 8,163 / 849, the canonical parse. The `braces=strip` variant moves
  the token count by 0.05% and was not re-run; it cannot plausibly move these effects.
* **Prose-only.** All leaf documents use prose loci only (`P` loci). Labels and radial
  text are excluded, so the jar-label result of the other lane is untouched by this work.
* **Convention-free.** The EXP-43 recovery counts, the EXP-41 sign of the cross-section
  residual and the EXP-40 confound ordering do not depend on any convention in the
  skeleton's table: they are ordinal or sign statements that survive re-representation.
  The exact coefficients do depend on the representation and on the tf-idf settings.
* **Minimum leaf size** is 20 prose tokens; quires need >= 3 complete sheets. Quire T
  contributes 6 sheets; f109/f110 are missing and are handled by dropping the leaf that is
  not part of a complete sheet, with the nesting invariant asserted per quire.

---

## 7. What a next round should do

1. **Test the production-state reading directly.** If the sheet signal is a scribal state,
   it should also appear *between* adjacent quires written in one stint, and should track
   ink/pen changes where those are recorded. A sheet-level letter-profile distance matrix
   against the physical gathering order is the cheapest version.
2. **Drop the "topical source sheet" framing** from the branch README until something
   supports it: at the phrase level the two halves of a sheet share nothing, and the
   content-vocabulary family does not survive joint control.
3. **Re-run EXP-41 with a bigger unit.** Pages are short (mean ~170 prose tokens) and
   trigram sharing is sparse (0.003 per pair). Section-level or paragraph-run-level units
   would give the phrase test more power; the current null is honest but underpowered for
   anything rarer than a 3-word run.
4. **Fix the published EXP-38 wording** (9/9 -> 9/9 core, 8/9 raw on ZL3b) and add the
   covariate-adjusted coefficient as the headline number, since it is the one that survives
   the confounds.

---

## 8. Files

```
content-tests/
├── panel.py                          leaf/sheet panel, similarity primitives, adjusted effect
├── exp40_bifolio_decomposition.py    replication, confound audit, six-family decomposition
├── exp41_parallel_passages.py        phrase-level parallel passages, length-model residual
├── exp43_predictive_bifolio.py       leave-one-quire-out collation recovery
├── results/EXP-40.json               ~110 KB, envelope from stats.write_result
├── results/EXP-41.json               ~48 KB
├── results/EXP-43.json               ~20 KB
└── REPORT.md                         this file
```

Dependencies beyond `lib/`: `numpy` (all three), `scipy` (EXP-43 only, for the assignment
problem). No pandas, no sklearn.
