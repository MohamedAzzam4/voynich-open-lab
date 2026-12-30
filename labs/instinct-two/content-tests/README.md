# Lane: content tests

Question this lane owns: does the manuscript's structure carry content, and can a test
tell content from production order?

## Experiments

- `EXP-40` bifolio symmetry decomposition. `origin/gemini-neon` showed conjugate
  bifolio halves are more similar than adjacent leaves, manuscript-wide (9 of 9 quires,
  pure Hand 1 pooled Z = +3.26, p = 0.0004). Split that similarity into high-frequency
  function words (top-50) and rare content words (document frequency <= 10). Function
  words only means scribal sitting drift; rare content words shared across a sheet means
  the source sheets were grouped by topic.
- `EXP-41` phrase-level parallel passages. The antigravity lab's single-word version
  collapsed under a length-matched null. Test 2- and 3-grams with a null matched on
  recipe length and unigram profile, and report the surviving pairs with their loci.
- `EXP-43` predictive bifolio test. Fit the pairing rule on 8 quires, predict the 9th.
  Report the prediction rank and p. An in-sample fit is a description; a prediction is
  a mechanism.

## Interface notes

- Page metadata (`$Q` quire, `$B` bifolio, `$H` hand, `$L` dialect) comes from
  `Corpus.pages[i].meta`; the parser keeps all of it.
- Bifolio pairing needs the physical collation, not folio arithmetic: use `$B` where
  present and say where it is missing.
- `stats.stratified_shuffle()` keeps a null inside length or dialect strata; use it
  rather than a global shuffle when a confounder is known.
