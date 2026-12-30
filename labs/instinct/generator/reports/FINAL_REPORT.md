# Voynich generative round — final report (13 rounds)

## What this is

A language generator for the Voynich manuscript built from the constraint set two
independent labs agreed on, fitted against `ZL3b-n.txt` with the corrected parse
(`<->` is a word separator; `daiin` = 848 over all loci, 305 in Currier B prose). It
produces a synthetic Currier B corpus of the same size in the same IVTFF layout.

It is not a decryption and makes no claim about meaning. It is an existence result: the
manuscript's statistical profile, which no single simple process had reproduced, is
reproducible by one small generative mechanism. That raises the codebook hypothesis from
unlikely to viable, and says nothing about what the words mean.

## The final mechanism

1. Stem-licensed whole-word codebook: words are units from the manuscript's own
   inventory; a stem carries only the affix pairs the manuscript shows with it.
2. Boundary phonotactics: P(first two letters | final letter of previous word), applied
   as a lift on page weights. This is the engine of the boundary MI.
3. The -y -> qo- sandhi rule: inside a line qo- is licensed by a preceding -y; at a line
   start the licence is weak, which is the cross-line collapse. Bare o- gets a milder
   version of the same licence.
4. Margin fitting: each line has a width budget drawn from the manuscript's line widths
   and words are weighted by how well they fit what is left.
5. Per-page regime: every page resamples its concentration exponent around the global
   mean (log-normal, sd 0.27).
6. Per-page dominant words: each page draws three words weighted by sqrt(frequency) and
   multiplies their weight by 2.5, so which word dominates varies by page.
7. Per-page letter mix: each page draws per-letter multipliers (log-normal, sd 0.34) and
   words are reweighted by the product over their letters. This is what makes pages
   letter-level sub-dialects.
8. Rare-type inventory: the type inventory is supplied by the manuscript's own rare types,
   each used once, with 15 percent of that pool also open to the normal channel so the
   middle of the frequency distribution is populated.
9. Collocation channel: 13 percent of transitions draw from the previous word's own
   bigram distribution (sharpened).
10. Section-level trigram reuse: a per-section pool of generated trigrams restricted to
    frequent words (top 50); with probability 0.0017 a position emits one, so reuse
    recurs across pages, mostly twice.
11. Labels: a separate codebook with no qo- entries.

## Final metric table

Every number below is measured on the delivered file by re-parsing it. The real column is
one fixed parse (`REAL_PINNED.json`). H2 is given in both conventions: word-internal
(mine) and boundary-inclusive (the verifier's). Earlier rounds quoted a gap across the two
conventions; that was wrong and is not repeated here.

| metric | real (pinned) | R11 | R13 (seed 3) | R13 band (seeds 3,5,11) |
|---|---|---|---|---|
| types | 4810 | 4473 | 4386 | 4407.6667 ± 38.6810 |
| hapax share | 0.6809 | 0.7188 | 0.7068 | - |
| TTR | 0.208 | 0.197 | 0.1926 | - |
| q-initial share % | 18.01 | 17.07 | 17.12 | - |
| top-10 share % | 14.7 | 15.81 | 15.77 | 16.9367 ± 0.8443 |
| frequency spread | 2.8716 | 2.8419 | 2.8051 | - |
| mean word length | 5.09 | 5.064 | 5.07 | - |
| H1 | 3.8602 | 3.8587 | 3.8602 | - |
| H2 (my convention) | 1.9304 | 1.9467 | 1.9549 | 1.9327 ± 0.0157 |
| H2 (boundary-inclusive) | 1.9892 | 2.0163 | 2.0234 | 2.0061 ± 0.0122 |
| IoC | 0.0767 | 0.0767 | 0.0768 | - |
| MPD corpus | 0.7815 | 0.7847 | 0.7816 | 0.7841 ± 0.0025 |
| MPD per page | 0.5411 | 0.5193 | 0.5246 | - |
| boundary MI | 0.2489 | 0.2336 | 0.2251 | 0.2269 ± 0.0075 |
| -y before qo- % | 78.08 | 79.23 | 78.03 | - |
| -y before bare o- % | 38.04 | 36.84 | 36.73 | - |
| cross-line -y before qo- % | 45.28 | 45.34 | 46.79 | - |
| lag-1 repeat % | 0.925 | 0.875 | 0.769 | 0.9213 ± 0.1086 |
| line-fill corr | -0.2043 | -0.127 | -0.1201 | - |
| repeated 3-grams | 110 | 82 | 93 | 131.3333 ± 30.2692 |
| repeated 4-grams | 1 | 2 | 0 | - |
| daiin | 305 | 282 | 253 | 288.6667 ± 33.2298 |
| within-word glyph variety | 0.9174 | 0.9152 | 0.913 | 0.9155 ± 0.0023 |
| per-page letter TVD | 0.1202 | 0.1211 | 0.1186 | - |
| pooled-vs-page H1 gap | 0.0676 | 0.0731 | 0.0609 | - |
| per-page H2 mean (my convention) | 1.7437 | 1.7906 | 1.8099 | 1.7947 ± 0.0108 |
| per-page H2 sd | 0.1257 | 0.1197 | 0.1298 | - |
| per-page max word count | 11.2561 | 11.7229 | 11.2289 | 12.0201 ± 0.7289 |
| per-page top-3 share | 0.1064 | 0.1101 | 0.1045 | - |
| dominant-word concentration | 0.134 | 0.205 | 0.12 | 0.1527 ± 0.0251 |


## What was learned about the manuscript itself

1. The statistics split into a static and an arrangement layer. An i.i.d. draw from the
   manuscript's own word frequencies reproduces H1, H2, IoC, MPD, word length and word
   frequency, and fails every arrangement measure: boundary MI 0.0095 vs 0.2489, -y
   before qo- 44 vs 78 percent, lag-1 0.41 vs 0.93 percent, line-fill +0.01 vs -0.20. The
   word list behaves like a codebook; the arrangement carries the signal.
2. The sandhi rule is the self-compatibility loop. A word ending -y and starting qo-
   licenses itself, which produces the 0.9 percent adjacent-repeat rate on its own.
3. The type inventory is more productive than its own frequency profile: i.i.d.
   resampling of 23,120 tokens yields 3,517 distinct types, not 4,810. The text carries
   37 percent more types than a stationary process would, so the type count needs an
   inventory channel rather than reweighting.
4. Rare types are page-isolated, common types are not: of 3,267 real hapax types only
   17.9 percent have a Hamming-1 neighbour on the same page, against 72.4 percent for
   types with count >= 3.
5. Pages are letter-level sub-dialects: mean page-vs-corpus letter TVD 0.120 and
   pooled-vs-page H1 gap 0.0676, reproduced here (0.119 and 0.061-0.067) only by giving
   each page its own letter mix. This layer is independent of the word layer and was
   invisible to every word-level statistic.
6. Trigram reuse has a specific reach: 104 of 117 real repeated trigrams recur across
   pages, only 13 occur three or more times, their words average frequency-rank 19 and 54
   percent of their words are in the global top ten. Repeated 4-grams are essentially
   absent, with one exception.
7. The letter and word layers are separable; fitting one leaves the other untouched,
   which is why two independent mechanisms were needed.

## The exchange-rate law

When the type inventory is supplied by minting new words, H2 and the type count trade at
a measured rate of roughly +0.05 H2 per +300 types, and the rate holds even when minted
words use only existing character bigrams. The cost is not bigram inventory but bigram
frequency: new words reuse real bigrams in the wrong proportions. Supplying the inventory
from the manuscript's own rare types removes the trade-off, which is why the final
mechanism mints almost nothing.

## Honest ceiling

- Verifier AUC across rounds: 0.879 (round 1) to 0.726 (round 11, best); round 12
  regressed to 0.741-0.763. Round 13 was not scored when this report was written.
- Seed noise: single-round differences below about 0.01 in H2, 0.003 in glyph variety or
  0.03 in dominant-word concentration are not meaningful. The seed band is in the table.
- Remaining systematic gaps: boundary MI 0.227 +/- 0.008 vs 0.2489 (the dominant-word
  trim cost it); line-fill -0.12 vs -0.204; types 4,408 +/- 39 vs 4,810; per-page MPD
  0.525 vs 0.541; per-page max count 12.0 +/- 0.7 vs 11.26.
- Not claimed: that this is the manuscript's mechanism. A generator that reproduces a
  metric set is one member of the set of processes that do. The value is that the set is
  non-empty and small.

## Files

- `SYNTH13_B_ZL3b-n.txt`: 83 Currier B folios, IVTFF layout, generated words.
- `SYNTH11_B_ZL3b-n.txt`: the best verifier-scored corpus (AUC 0.726).
- `METRICS_R13.json`, `COMPARE_FINAL.json`, `REAL_PINNED.json`, `SEED_SPREAD_R13.json`.
- Code: `gen/corpus.py` (corrected parse and all metrics), `gen/gen2.py` (generator),
  `gen/final.py` (build), `gen/tune.py`, `gen/cd.py`, `gen/rs.py`, `gen/score4.py`.

## Integrity disclosures

- Folio identity, section, quire and the number of text lines per folio are copied from
  the manuscript; only the words are generated. Any test that separates on layout
  separates trivially.
- Minting: 544 types / 2.76 percent of tokens in the round-13 corpus appear in neither
  ZL3b nor IT2a. They come from the page-local one-edit variant channel, which holds
  per-page MPD.
- The corpus is Currier B only. Currier A has a different sandhi strength (49.7 vs 78.1
  percent) and was never fitted.
