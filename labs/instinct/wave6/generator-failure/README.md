# Wave 6 lane A: what the corpus-level test is detecting

One lane. The instrument is wave 5 lane B's, used unchanged: thirteen corpus-level
features, the real-corpus-pair bands, the three-band tolerance. The question is what the
generator's failure on it actually consists of, and what kind of production process would
pass.

Bottom line in five sentences:

1. **The thirteen features are about three and a half facts, not thirteen.** Principal
   components over the per-page-group gaps give 58 per cent on one axis (inventory shape),
   14 on a second (concentration), 11 on a third (repetition) and 9 on a fourth (growth).
   And in the real corpus `hapax_share` 0.6817 and `single_page_type_share` 0.6863 are the
   same fact: a type used once is a type confined to one page, to within half a point. The
   instrument counts that fact three times.
2. **One change closes almost all of it, and it is not a mechanism: force the corpus's own
   count multiset.** In sample the baseline fails 7 of 13; with the exact counts it fails
   2, and both survivors are defective features (below). Latin moves the same way, 9 to 4.
   Nothing in the arrangement laws breaks: boundary MI 0.2399 against real 0.2609, the
   sandhi 75.8/38.7 against 78.1/38.0, lag-1 1.058 against 0.919.
3. **`growth` is not a property of the corpus.** Real growth is 1.216 in transcription
   order and 1.001 under twenty random page orders (range 0.920 to 1.080), because the
   transcription groups sections. The null band is measured by splitting pages at random,
   so the gap and the band are measured on different bases. Every generator rejection on
   `growth` is an artefact of page order, and every quota scheme moves the number
   mechanically.
4. **The repeated-trigram deficit inverts once the spectrum is right.** With the exact
   counts the generator produces 154 repeated trigrams against the real 110, inside
   tolerance. The real text repeats *less* than a degree-preserving process, so "110
   against 27" was a symptom of the frequency spectrum, not a separate repetition channel.
   Wave 5 lane A's residual was measured against a generator that under-uses its own
   frequent words.
5. **Three of the four candidate production processes are ruled out on numbers and the
   fourth is unfalsifiable.** A writer with a topic is ruled out because the corpus shows
   no between-page overdispersion at all (dispersion index at or below 1.0 on both
   Voynich and Latin), and forcing page-level reuse makes the text *more* distinguishable
   (per-page AUC 0.849 and 0.968). A state cipher is ruled out in the wrong direction
   (types +11.7 per cent, 11 of 13). A table-lookup procedure is ruled out (9 of 13). A
   copyist with a source passes by construction, and it has to: a real second
   transcription of the same text also passes, 0 of 13. The instrument cannot separate a
   copy from its source, so it cannot tell "copyist" from "writer with a lexicon".

Nothing here is a decipherment. No feature in this lane says what a word means.

---

## 1. Which features fail, and by how many bands

Gaps as a multiple of the real-corpus-pair band, ranked. The instrument's tolerance is
three bands; `X` marks a feature past it. Source: the instrument's own shipped run
(`wave5/discriminator/data/c01_voynich.json`), re-read by `e01_map.json`.

| feature | R11 (tuned) | G1 in sample | G1 quire-held-out | IT2a (real vs real) |
|---|---|---|---|---|
| `hapax_share` | **+7.4 X** | **+17.7 X** | **−41.4 X** | −2.0 |
| `single_page_type_share` | **+7.4 X** | **+23.4 X** | **−43.3 X** | −2.0 |
| `growth` | **−8.1 X** | **−8.2 X** | **−4.0 X** | −0.1 |
| `rep3` | −6.1 | **−18.7 X** | **−18.1 X** | −3.7 |
| `type_page_breadth` | **+4.4 X** | +1.8 | **+22.0 X** | −0.1 |
| `types` | **−3.6 X** | −0.1 | **−8.4 X** | −0.0 |
| `count_dispersion` | +0.1 | **−5.2 X** | **−11.6 X** | −0.9 |
| `hapax_token_share` | −0.1 | **+3.3 X** | **−10.9 X** | −0.0 |
| `rep3_token_share` | −2.8 | **−9.0 X** | **−8.7 X** | −1.6 |
| `zipf_slope` | +0.0 | −2.2 | +0.7 | +0.6 |
| `top10_share` | +1.8 | −2.4 | −2.2 | −0.1 |
| `top100_share` | +0.3 | −1.9 | −2.5 | −1.0 |
| `distinct3_per_token` | −0.9 | −1.0 | −0.9 | −0.5 |

Reading it: the tuned round fails hardest on `growth` and the hapax pair; the untuned rule
generator fails hardest on the same two, one of them in the opposite direction. The two
generators' failures are not the same failure — that is the in-sample/held-out inversion
wave 5 already described.

### 1.1 How many independent facts is that

Correlation of the sixteen page-group gaps, pooled over the five generator corpora (80
observations), then PCA:

| component | variance | what loads on it |
|---|---|---|
| PC1 | 0.58 | `hapax_token_share` −0.36, `zipf_slope` −0.35, `types` −0.35, `top100_share` +0.33, `single_page_type_share` −0.31 |
| PC2 | 0.14 | `count_dispersion` +0.59, `top10_share` +0.39, `hapax_share` +0.36, `type_page_breadth` −0.33 |
| PC3 | 0.11 | `rep3` +0.60, `rep3_token_share` +0.60, `distinct3_per_token` −0.33 |
| PC4 | 0.09 | `growth` +0.72, `distinct3_per_token` −0.55 |

So a verdict of "9 of 13" is closer to three defects than nine: an inventory-shape axis, a
concentration axis and a repetition axis. `growth` is its own axis, which is the tell that
it is measuring something else (section 3).

The sharpest version of the point: in the real corpus `hapax_share` is 0.6817 and
`single_page_type_share` is 0.6863. Being used once and being confined to one page are the
same property of this manuscript. `hapax_token_share` is the token-side view of the same
property. Three features, one fact.

---

## 2. The minimal changes

The generator here is wave 4's arrangement machinery re-implemented with the word-choice
policy as a plug (`code/w6lib.py`), so a policy can be swapped while line widths, the
stopping hazard, the boundary phonotactics, the position codebook, the register ending and
the per-page letter mix stay the same object. In its baseline policy it reproduces the
wave-4 numbers it should: types 4,812 against 4,818, boundary MI 0.238 against 0.245,
sandhi 79.7/40.6 against 77.2/37.6, lag-1 0.984 against 1.053, 7 of 13 separated against
G1's 7.

Five variants. Every parameter is measured on the corpus; none is a knob.

| variant | separated | `types` | `hapax_share` | `single_page` | `breadth` | `growth` | `rep3` | `top10` | per-page AUC |
|---|---|---|---|---|---|---|---|---|---|
| real | — | 4,823 | 0.6817 | 0.6863 | 3.019 | 1.216 | 110 | 14.69 | — |
| B0 baseline (wave-4 rules) | **7** | 4,812 | 0.8439 | 0.8483 | 2.956 | 0.381 | 32 | 14.52 | 0.590 |
| **M1 exact count multiset** | **2** | 4,796 | 0.6758 | 0.7058 | 2.826 | 4.069 | 154 | 14.69 | 0.707 |
| M1b counts + page-local rare band | 6 | 4,802 | 0.6781 | 0.7457 | 2.665 | 7.229 | 182 | 14.69 | 0.776 |
| M2 phrase stock only | 9 | 3,402 | 0.363 | 0.385 | 4.245 | 1.197 | 37 | 15.14 | 0.801 |
| M2x counts + locality + stock | 6 | 4,803 | 0.678 | 0.744 | 2.683 | 7.386 | 181 | 14.69 | 0.762 |
| M3 section vocabulary (α_sec 5,000, measured) | 7 | 4,816 | 0.841 | 0.848 | 3.025 | 0.289 | 29 | 13.95 | 0.565 |
| M3b section vocabulary (α_sec 0) | 9 | 4,818 | 0.842 | 0.848 | 2.993 | 0.999 | 18 | 13.63 | 0.729 |

**M1, the exact count multiset.** The corpus's own type counts are spent as quotas: each
type appears exactly as often as it does in the real text, and the arrangement machinery
places the tokens. This is a lookup, not a mechanism, and that is the point of the
experiment: it takes the verdict from 7 of 13 to 2 of 13, and the two survivors are
`growth` (+49.4 bands, section 3) and `type_page_breadth` (−5.4 bands). Everything the
instrument was rejecting in the inventory and concentration families closes at once:
`hapax_share` −1.2 per cent, `top10_share` +0.0, `zipf_slope` +0.0, `hapax_token_share`
−0.4, `top100_share` +0.0, `count_dispersion` −0.2, `rep3` +9.6 bands (inside tolerance).
Three seeds give 3, 3, 2 separated.

What it costs on the arrangement laws — the question the brief asks:

| law | real | B0 baseline | M1 |
|---|---|---|---|
| boundary MI (bits) | 0.2609 | 0.2384 | 0.2399 |
| `-y` before `qo-` | 78.10 | 79.7 | 75.8 |
| `-y` before bare `o-` | 38.04 | 40.6 | 38.7 |
| lag-1 repeat % | 0.919 | 0.984 | 1.058 |
| line-fill correlation | −0.221 | −0.167 | −0.131 |
| H1 / H2 | 3.860 / 1.931 | 3.839 / 1.905 | 3.860 / 1.930 |

**No confirmed law breaks.** Boundary MI stays inside 8 per cent, the sandhi conditional
moves 2.3 points, H1 and H2 land on the real values. The one law that weakens is line
filling (−0.131 against −0.221), because quotas remove the generator's freedom to fit the
last word into the space left. That is the informative cost: the frequency spectrum and
the line-fill rule are in tension, and the corpus satisfies both, so the real production
process had both a fixed inventory and a space-fitting habit.

**M1b, adding page locality to the rare band** (each type with count ≤ 3 gets one or two
pages, drawn from the corpus's own measured pages-per-type distribution for its band).
It closes `hapax_share` to −0.7 per cent but makes `single_page_type_share` worse (+13.2
against M1's +4.3) and `breadth` worse (−9.9 against −5.4), and it takes the verdict from
2 to 6. Locality imposed independently of the counts over-concentrates: the corpus's
single-page types are its hapaxes, and once the counts are right the page spread follows
from the arrangement rather than needing its own constraint. Reported because it is the
obvious next move and it does not work.

**M2, a phrase stock** built from the corpus's own repeated trigrams (110 types, 240
occurrences, inserted at the measured rate). It destroys the inventory — types fall 29.5
per cent, because a stock built from the top of the frequency table spends tokens on words
that already have enough — and it does **not** close the repetition family: 37 repeated
trigrams against the real 110, still −15.9 bands. The reason is mechanical and worth
recording: the stock is emitted word by word and is broken whenever a line ends or the next
word does not fit the remaining width, so most injected phrases never survive as complete
trigrams. A stock channel would have to be placed at line-construction time, not queued
into it. The finding that matters is the cost, not the failure: even a working stock spends
tokens the inventory needs.

**M3, section vocabulary.** Held-out log-likelihood on the corpus (each page against its
own section's table from the other pages) is *maximised at the largest smoothing tested*,
α_sec 5,000, which is the global table: the section layer does not predict held-out pages
at all. Forcing pure per-section tables (α_sec 0) makes the verdict worse, 9 of 13. So the
section-vocabulary change is refuted by measurement, not just unhelpful. That is worth
recording: the branch's section conditioning is a real descriptive difference and not a
predictive one, and the generator's growth failure cannot be blamed on it.

---

## 3. `growth` is measuring the page order

`growth` is types in the second half of the token stream over types in the first half. Real
1.216, baseline generator 0.381, M1 4.069. All three numbers are about the ordering.

| corpus | transcription order | mean of 20 random page orders |
|---|---|---|
| real ZL3b | 1.216 | **1.001** (0.920 to 1.080) |
| M1b generated | 0.315 | 1.055 |

The real corpus's excess is the section layout: the transcription runs the herbal pages
first and the astronomical, balneological and pharmaceutical pages later, and the later
sections bring their own vocabulary. Randomise the page order and the excess disappears.
The instrument's null band for `growth` is 0.058, measured by splitting pages at random —
that is, under the random-order basis — while the gap it is compared with is measured in
transcription order. The two are not the same quantity.

Two consequences. Every generator rejection on `growth` (R11 −8.1 bands, G1 −8.2 in
sample, G1 −4.0 held out) is an artefact of the comparison, not a defect of the generator.
And any quota-based generator moves `growth` mechanically (M1 back-loads rare types, M1b
front-loads them), so the feature cannot be closed by a production process at all.

The fix is cheap and belongs in the instrument: measure `growth` under a fixed random page
order for both real and candidate, or drop it. Under the random-order basis the real corpus
is 1.001 and the generator is 1.055, inside any tolerance.

---

## 4. The repetition residual inverts

Wave 5 lane A's headline was that real text repeats short phrases far more than the
generator does (110 repeated trigrams against 27), and wave 4 called that the largest
unexplained residual. With the counts fixed it goes the other way:

| corpus | `rep3` | `rep3_token_share` |
|---|---|---|
| real ZL3b | 110 | 0.01317 |
| IT2a (real second reading) | 93 | 0.0113 |
| B0 baseline | 32 | 0.00353 |
| M1 exact counts | **154** | 0.01782 |
| M1b counts + locality | 182 | 0.02178 |

A degree-preserving process over the real frequency table produces *more* repeated trigrams
than the real text, not fewer. The 110 is what the real spectrum implies; the generator's
27 was a consequence of its own flattened spectrum, and lane A's phrase-stock finding was
a correct measurement of a gap that was not a separate channel. The tolerance for `rep3` is
51 (three times the 17-trigram transcription gap), so 154 sits inside it, but the direction
is the finding: the manuscript repeats less than its own word frequencies predict, which is
a small *avoidance* of repetition, not a stock of formulae.

This does not withdraw lane A's split (91 per cent of the excess is cross-page, mean
component rank 19.4, no phrase stock at four or five words). It reinterprets it: those are
the properties of the repetition a degree-preserving process generates anyway.

---

## 5. Candidate production processes

Four candidates, each a concrete corpus generator on the same arrangement machinery, scored
on the same thirteen features. Full table in `tables/e03_models.csv`.

| model | separated | `types` | `rep3` | per-page AUC | verdict |
|---|---|---|---|---|---|
| A0 baseline (stationary table) | 7 | 4,812 | 32 | 0.590 | the thing to beat |
| P1 writer with a topic and a lexicon | 9 | 3,424 | — | 0.781 | **ruled out** |
| P1b topic + within-page reuse (boost 1) | 7 | 3,216 | — | 0.849 | **ruled out** |
| P1b topic + within-page reuse (boost 2) | 9 | 3,066 | — | 0.968 | **ruled out** |
| P2 copyist with a source (counts + 2 % copy noise) | 5 | 4,733 | — | 0.685 | passes by construction |
| P2b copyist, the source itself | 2 | 4,796 | 154 | 0.707 | **unfalsifiable** |
| P3 cipher with a state (homophonic ×2) | 11 | 5,386 | — | 0.942 | **ruled out** |
| P4 table-lookup procedure (deterministic cycle) | 9 | 4,812 | 32 | 0.952 | **ruled out** |

**P1, a writer with a topic and a lexicon.** A per-page Dirichlet perturbation of the global
table, with the concentration measured from the corpus's own between-page dispersion index.
The measurement comes back at or below 1.0 on Voynich and on Latin: the pages are no more
dispersed than a stationary draw from one table. So the model has no effect to add, and
with the effect forced in (within-page reuse boosts 1 and 2) it gets steadily *worse*, per
page AUC 0.849 and 0.968. Ruled out twice: the phenomenon it models is not in the data, and
adding it moves away from the real text. The corpus's concentration is a property of the
global spectrum, not of page topics.

**P2, a copyist with a source.** Exact source counts plus a copy-noise layer. At 2 per cent
noise it fails 5 of 13, at 5 per cent 6 of 13; the source itself fails 2. This is the only
candidate that passes the inventory family, and it passes because a copy has its source's
inventory. It is also unfalsifiable by this instrument: IT2a, a real copy of the same
source, passes 0 of 13, so a copy and its original are indistinguishable here. The honest
statement is that the instrument cannot separate "the writer used a fixed lexicon" from
"the writer copied a source", and both predict exactly the multiset M1 imposes.

**P3, a cipher with a state.** Each plaintext type is written as one of two ciphertext forms
chosen by the previous symbol. This is the mechanism that would produce boundary
dependencies without a lexicon, and it does: the boundary statistics survive. But it
inflates the inventory (types +11.7 per cent, 5,386 against 4,823) and fails 11 of 13,
because a homophonic expansion turns every type into two, most of them rare. Ruled out on
the direction of the hapax and type-count failures, which are the two features the real
corpus needs *lower*, not higher.

**P4, a table-lookup procedure.** The writer reads the word table off in a fixed order, one
entry per token, wrapping around, with the arrangement unchanged. It reproduces the count
multiset exactly (by construction) and fails 9 of 13: the order is arbitrary, so the
concentration and repetition features collapse. Ruled out as a *complete* description, and
it sharpens what M1 shows: having the right counts is necessary and not sufficient, because
the placement has to be conditioned on the context as well.

**The Latin control.** The same change on Caesar: baseline 9 of 13, exact counts 4 of 13,
topic writer 11 of 13. The inventory fix is not Voynich-specific, which is what makes it a
statement about the generator family rather than about the manuscript. Latin's remainder
after the fix (`inventory`, `repetition`) is a different remainder from Voynich's
(`breadth`, `growth`), and Latin has 245 repeated trigrams against the generator's 3.7, so
Latin's repetition residual does not invert. The Voynich inversion is Voynich's.

---

## 6. What this changes in the branch's record

1. **Wave 5's "every generator fails 3 to 11 of 13" stands, but the count is not the
   evidence.** One measured change takes 7 to 2. What the instrument is mostly detecting is
   the frequency spectrum, and the spectrum is a lookup away.
2. **`growth` should come out of the verdict set, or be re-measured under a random page
   order.** As shipped it compares a transcription-order gap against a random-order band.
3. **`hapax_share`, `single_page_type_share` and `hapax_token_share` are one fact in this
   corpus** (0.6817, 0.6863, and the token-side view of the same set). Counting them
   separately inflates every "N of 13".
4. **The repeated-trigram residual is not a separate channel.** It inverts once the
   spectrum is right; wave 4's "largest unexplained residual" was the spectrum seen from
   another angle.
5. **Nothing here rescues a generator.** The rule generator still fails, on `breadth` and
   on the arrangement cost of the fix, and the fix is a lookup rather than a production
   process. What changed is which failure is being reported.

---

## 7. Limits

- One manuscript, 82 pages, one section mix. The bands are wave 5's, unchanged.
- The generator here is a re-implementation of wave 4's rules, validated against the
  published numbers (section 2) but not byte-identical to it. Variant-to-baseline
  comparisons are within this implementation; the cross-check against wave 4's shipped
  figures is the validation table.
- M1 and M1b are lookups: they impose the corpus's own measured counts and page spread.
  They answer "how much of the verdict is the spectrum" and not "what process made the
  spectrum". That question is section 5's, and it is still open.
- The copy-noise rate has no measured value; 2 and 5 per cent are scans, and the aligned
  token-agreement figure between the two transcriptions (0.007) is unusable because the
  segmentations differ. The copyist's status rests on IT2a passing 0 of 13, not on the scan.
- `growth`'s random-order distribution is measured on this corpus's section layout only.
- Nothing here is a decipherment.

---

## 8. Reproducing

```bash
cd labs/instinct/wave6/generator-failure/code
python3 w6run.py map      # feature map and dimensionality, from the shipped run, ~7 s
python3 w6run.py fix      # the minimal changes, ~40 s
python3 w6run.py models   # the four candidate processes and the Latin control, ~45 s
```

Requires Python 3.10 and numpy. The parse, every metric and the instrument are imported
from `wave4/generator/code` and `wave5/discriminator`; nothing is re-implemented except the
arrangement machinery, which is re-expressed so the word policy can be swapped.

Files:

- `code/w6lib.py` — the arrangement generator with pluggable word policies, the measured
  parameters, the arrangement laws.
- `code/w6run.py` — the three experiments.
- `data/e01_map.json` — the ranked feature map, the correlation matrix and the PCA.
- `data/e02_fix.json` — the baseline and six variants, every feature, every law, page AUC.
- `data/e03_models.json` — the four candidate processes, the Latin control, the measured
  concentrations.
- `tables/e01_feature_map.csv`, `tables/e02_fix_features.csv`,
  `tables/e02_fix_arrangement.csv`, `tables/e03_models.csv` — the same numbers flat.
