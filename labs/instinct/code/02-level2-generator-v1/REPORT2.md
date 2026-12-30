# Voynich level-2: slot-grammar generator vs the real text (discriminative test)

## Model (gen.py, class SlotGen)
word = prefix (1-2 EVA glyphs) + stem (first-order glyph Markov chain) + suffix (1-2 glyphs).
Inventories and the stem chain are estimated from TRAINING FOLIOS ONLY.
Copying / self-citation: with probability copy_p (fitted = fraction of tokens that are repeats of an
earlier token in the training data) a word is copied from the running table, chosen with probability
proportional to its current usage; with probability mutate_p = 0.15 the copy is mutated inside the
stem only (substitution 60%, length-neutral insert+delete 20%, deletion 20%). Mutation never touches
the prefix or the suffix, so the slot structure is preserved by construction.

## Protocol
- 206 folios with body text (herbal 116, astro 9, bio 20, pharma 32, recipes 23, other 6).
- 5 folds assigned by quire (whole quires held out, so no folio from a test quire is in the fit).
- For each held-out folio, generate 2 synthetic folios that reproduce its exact line structure
  (same number of lines, same words per line), so word counts are matched by construction.
- 15 folio-level features: mean/sd word length, short-word fraction, TTR, hapax fraction, h1, h2, h3,
  IC, top-5 prefix coverage, top-5 suffix coverage, minimal-pair density, adjacent-glyph repeat rate,
  top-word share, distinct bigrams per token.
- L2 logistic regression, standardised on training folds, trained on (real=0, synthetic=1) from the
  training folds, tested on the held-out fold. AUC = Mann-Whitney.
- Control: identical pipeline on Latin (Vulgata Clementina) chopped into chunks with the same word
  counts as the real folios.

## Results
AUC (real vs generated), pooled over held-out folds:

| unit | AUC |
|---|---|
| all 206 folios | 1.000 (per fold 1.000 x5) |
| herbal (116 folios) | 1.000 |
| bio (20) | 1.000 |
| pharma (32) | 1.000 |
| recipes (23) | 1.000 |
| astro | not testable: 9 folios, mostly circular/radial text below the 20-word feature minimum |
| per quire (18 quires with >=5 folios) | 0.969 - 1.000; lowest quire 9 (f67-f73) 0.969, quire 12 0.997 |
| LATIN control | 1.000 |

The generator does not pass. Not in any section, not in any quire.

## Where it fails, and where it is close (feature means, real vs synthetic)
Voynich (all folios):
| feature | real | synthetic | gap |
|---|---|---|---|
| TTR | 0.778 | 0.781 | +0.003 |
| hapax | 0.845 | 0.826 | -0.019 |
| top-word share | 0.055 | 0.052 | -0.003 |
| h1 | 3.738 | 3.767 | +0.03 |
| h3 | 1.304 | 1.316 | +0.01 |
| IC | 0.086 | 0.090 | +0.004 |
| suffix top-5 | 0.684 | 0.643 | -0.041 |
| mean length | 5.178 | 5.481 | +0.30 |
| h2 | 1.848 | 2.110 | +0.26 |
| prefix top-5 | 0.573 | 0.711 | +0.14 |
| minpair density | 0.429 | 0.647 | +0.22 |
| distinct bigrams/token | 0.703 | 1.105 | +0.40 |
| sd length | 1.937 | 1.651 | -0.29 |
Latin control:
| feature | real | synthetic | gap |
|---|---|---|---|
| minpair density | 0.158 | 0.765 | +0.61 |
| suffix top-5 | 0.381 | 0.612 | +0.23 |
| prefix top-5 | 0.299 | 0.577 | +0.28 |
| h2 | 2.886 | 2.471 | -0.42 |
| TTR | 0.731 | 0.805 | +0.07 |

Two things follow, and they are the actual result:
1. The same generator is rejected for both texts, but its residual is OPPOSITE in sign. On Latin the
   model is too slot-regular (h2 too low by 0.42, minimal-pair density 4.8x too high, suffix coverage
   too concentrated). On the Voynich the model is not slot-regular ENOUGH in character behaviour
   (h2 too high by 0.26, bigram inventory 57% too large) while being close on the slot statistics
   themselves (suffix coverage off by 0.04, TTR and hapax matched to 0.02).
2. So the Voynich is not produced by independent prefix/stem/suffix slots with self-citation. What the
   residual points at is dependence BETWEEN the slots: the observed h2 is lower, and the observed
   bigram inventory much smaller, than independent slots can produce. That is the Timm-Schinner
   "table with adjacency" ingredient (a table whose neighbouring cells are phonotactically compatible),
   not the plain slot grammar.

## Honest limits
- AUC 1.000 on both texts means the test has power but not specificity on its own: a rejection says
  "this model is wrong", not "the text is not mechanical". The informative content is in the residual
  pattern above, not in the AUC number.
- The generator was fitted only on unigram/positional statistics; nothing in it models line-level or
  paragraph-level structure, and only one copying rule was tried.
- Mutation rate 0.15 was chosen to match TTR/hapax on training folds; TTR and hapax are therefore not
  independent evidence in the table above.
