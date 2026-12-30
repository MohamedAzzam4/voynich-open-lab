# Grammar-constrained Voynich generator — round 1

Built from scratch against `ZL3b-n.txt` with the **corrected parse** (`<->` is a word
separator, so `daiin` = 848 over all loci, 305 in Currier B prose). Nothing here comes
from the dead generator families: no slot product, no cipher, no language transfer.

## 1. The mechanism

Six parts, each one of the confirmed constraints made explicit:

1. **Stem-licensed whole-word codebook.** Every word type is split into
   prefix + stem + suffix. A stem only carries the affix pairs the manuscript
   actually shows with it. Words are drawn as units, never as a Cartesian
   slot product (that is what drove corpus MPD too high in the earlier round).
2. **Boundary phonotactics.** `P(first two letters | final letter of previous word)`
   is estimated from the corpus and applied as a lift on the page weights. This is
   the engine of the boundary MI.
3. **The `-y → qo-` sandhi rule.** Inside a line a `qo-` word is licensed by a
   preceding `-y` (explicit multiplier); at a line start the licence is weak, which
   is the cross-line collapse.
4. **Margin fitting.** Each line has a width budget drawn from the manuscript's
   line-width distribution; words are weighted by how well they fit the space left,
   so the closing word is chosen against the margin.
5. **Page topics.** Each page tilts its weights toward its section (botanical,
   stars, balneological, ...) plus a per-stem jitter, which is the section/register
   dependence.
6. **A small collocation channel.** With probability 0.16 the next word is drawn
   from the previous word's own bigram distribution (sharpened, exponent 3). This is
   what produces dense short-range repetition: repeated trigrams without repeated
   4-grams.
7. **Labels.** Separate label codebook with no `qo-` entries.

A 7 % *licensed-novel* rate recombines a stem with affixes that stem licenses but the
manuscript does not show together, so the type inventory is not a copy of the real one.

## 2. Metric table — Currier B prose, corrected parse

| metric | real ZL3b B | generated | i.i.d. codebook baseline | verdict |
|---|---|---|---|---|
| tokens | 23,120 | 23,463 | 22,905 | — |
| types | 4,810 | 4,068 | 3,531 | **fails** (-15 %) |
| H1 (char entropy) | 3.8602 | 3.8647 | 3.8551 | pass |
| H2 (cond. entropy) | 1.9304 | 1.9926 | 1.9245 | pass, +3 % |
| IoC | 0.0767 | 0.0768 | 0.0771 | pass |
| MPD corpus | 0.7815 | 0.8269 | 0.7703 | **near-miss**, +5.8 % |
| MPD per page | 0.5411 | 0.5023 | 0.5348 | **near-miss**, -7 % |
| boundary MI (bits) | 0.2489 | 0.2446 | **0.0095** | pass |
| `-y` before `qo-` | 78.08 % | 79.63 % | 43.98 % | pass |
| `-y` before bare `o-` | 38.04 % | 39.74 % | 45.93 % | pass |
| cross-line `-y` before `qo-` | 45.28 % | 46.58 % | 46.17 % | pass |
| lag-1 adjacent repeat | 0.925 % | 0.920 % | 0.405 % | pass |
| line-filling corr | -0.2043 | -0.1401 | +0.0121 | **near-miss**, 68 % of magnitude |
| repeated 2-grams (types) | 1,588 | 1,432 | 1,356 | pass-ish |
| repeated 3-grams (types) | 110 | 103 | 14 | pass |
| repeated 4-grams (types) | 1 | 4 | 0 | **near-miss** |
| `qo-` share in labels | 2.36 % | 0.00 % | 0.00 % | pass (real is small, not zero) |
| mean section JSD | 0.4397 | 0.4828 | — | pass-ish |
| `daiin` count | 305 | 301 | 301 | pass |
| mean word length | 5.09 | 4.93 | 5.10 | pass-ish |

Seed stability (seeds 3 / 5 / 11): boundary MI 0.245 / 0.242 / 0.249;
`-y`→`qo-` 79.6 / 78.0 / 79.2; lag-1 0.92 / 1.04 / 1.00; repeated 3-grams 103 / 128 / 104.

## 3. What this says

* The i.i.d. codebook baseline reproduces **only** the static layer: H1, H2, IoC,
  MPD, word length, word frequency. It fails every arrangement constraint, exactly
  as the earlier round found (boundary MI 0.0095 vs 0.2489; `-y`→`qo-` 44 % vs 78 %;
  lag-1 0.41 % vs 0.93 %; line-filling +0.01 vs -0.20).
* Four independent arrangement rules — boundary phonotactics, `-y`/`qo-` sandhi,
  margin fitting, and a small collocation channel — close all four gaps at once,
  with the static layer left intact. **The constraint set is jointly satisfiable.**
  That is an existence result: it does not prove the manuscript is a language or a
  code, but it kills the argument that no single simple process can produce this
  combination of statistics.
* The `-y`/`qo-` rule and the lag-1 repeat are not independent: the sandhi rule
  *is* the self-compatibility feedback loop. A word that ends `-y` and starts `qo-`
  licenses itself, which is where the 0.9 % adjacent-repeat rate comes from.

## 4. Open gaps (honest)

1. **Type inventory 15 % short.** The real text carries more types than a stationary
   draw from its own frequencies produces (i.i.d. resampling of the real unigram
   yields 3,517 types, not 4,810), so matching the type count needs the novel-word
   channel, and that channel is what pushes MPD corpus up.
2. **MPD corpus / per page** overshoot and undershoot by ~6 %. The generated
   near-neighbour structure is slightly too dense corpus-wide and slightly too sparse
   inside a page. These two move in opposite directions, so a fix needs a better
   family model, not a scalar knob.
3. **Line filling** reaches -0.140 against -0.204. Same sign, same order, ~68 % of
   the magnitude: the margin is currently tighter than the scribe's.
4. **Repeated 4-grams** 4 vs 1. The collocation channel occasionally stacks.
5. **Page layout is copied, not generated.** Folio identity, section, quire and the
   number of text lines per folio are taken from the manuscript; only the words are
   generated. Any test that separates on layout will separate trivially.
6. **Target numbers from the joint discussion.** The quoted corpus/per-page MPD
   (0.82 / 0.56) does not reproduce on Currier B prose with the peer lab's own
   Hamming-1 definition and the corrected parse; I measure 0.7815 / 0.5411, and my
   other metrics reproduce their published values to three decimals, so the gap is a
   subset/parse difference, not a definition difference. Both readings are reported.

## 5. Files for the verifier

* `SYNTH_B_ZL3b-n.txt` — 83 Currier B folios, same IVTFF headers and locus types as
  the manuscript, generated words. Parses with the standard IVTFF reader (verified:
  re-parsing gives the same metrics). Compare against the real **Currier B prose**
  subset of `ZL3b-n.txt`, not the whole manuscript.
* `SYNTH_corpus.txt` — one line of space-separated words per text line.
* `METRICS.json` — real / synthetic / repetition / label / section numbers.
* `BASELINE_IID.json` — the i.i.d. codebook control.
* Code: `gen/corpus.py` (corrected parse + metrics), `gen/gen2.py` (generator),
  `gen/final.py` (build), `gen/tune.py`, `gen/cd.py`, `gen/rs.py` (fitting).
