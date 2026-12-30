LEVEL 2 — generator test done. Result is a clean negative, with the residual pattern being the real finding. No overclaiming.

MODEL (gen.py, SlotGen): word = prefix(1-2 EVA glyphs) + stem(first-order glyph Markov chain) + suffix(1-2 glyphs); inventories and chain fitted on TRAINING FOLIOS ONLY. Self-citation: with probability copy_p (fitted = fraction of repeat tokens in training, 0.76) copy a word from a running table chosen proportional to its current usage; with p=0.15 mutate the copy inside the stem only (substitution 60%, length-neutral insert+delete 20%, deletion 20%). Mutation never touches prefix or suffix, so slot structure is preserved by construction.

PROTOCOL: 206 folios with body text (herbal 116, astro 9, bio 20, pharma 32, recipes 23, other 6). 5 folds by QUIRE (whole quires held out). For each held-out folio the generator emits 2 synthetic folios with its exact line structure (same lines, same words per line) so word counts are matched. 15 folio features (mean/sd length, short-word fraction, TTR, hapax, h1/h2/h3, IC, top-5 prefix coverage, top-5 suffix coverage, minimal-pair density, adjacent-glyph repeat, top-word share, distinct bigrams/token). L2 logistic regression standardised on training folds, tested on the held-out fold, AUC = Mann-Whitney. Control: identical pipeline on Vulgata Clementina chopped to the same word counts.

AUC (real vs generated), pooled over held-out folds:
- all 206 folios: 1.000 (each of 5 folds 1.000)
- herbal 1.000 | bio 1.000 | pharma 1.000 | recipes 1.000
- astro: not testable (9 folios, mostly circular/radial text below the 20-word feature floor)
- per quire, 18 quires with >=5 folios: 0.969 to 1.000. Lowest is quire 9 (f67-f73, the astronomical quire) at 0.969; quire 12 at 0.997; every other quire 1.000.
- LATIN control: 1.000
So the slot generator is rejected everywhere. It does not pass as Voynich in any section or quire.

WHERE IT FAILS (feature means, real vs synthetic), Voynich:
TTR 0.778/0.781 | hapax 0.845/0.826 | top-word share 0.055/0.052 | h1 3.738/3.767 | h3 1.304/1.316 | IC 0.086/0.090 | suffix top-5 0.684/0.643 | mean length 5.18/5.48 — all close.
h2 1.848/2.110 (+0.26 too high in the generator) | distinct bigrams/token 0.703/1.105 (+57%) | prefix top-5 0.573/0.711 | minimal-pair density 0.429/0.647 | sd length 1.94/1.65 — all off.
Latin control, same table: minimal-pair density 0.158/0.765 (4.8x too high in the generator), suffix top-5 0.381/0.612, prefix top-5 0.299/0.577, h2 2.886/2.471 (0.42 too LOW in the generator), TTR 0.731/0.805.

THE RESULT, in one sentence: the same generator is rejected for both texts but its residual has OPPOSITE SIGN — on Latin it is too slot-regular (h2 too low by 0.42, minimal-pair density 4.8x too high), on the Voynich it is not slot-regular ENOUGH at the character level (h2 too high by 0.26, bigram inventory 57% too large) while being nearly exact on the slot statistics themselves (suffix coverage off by 0.04, TTR and hapax matched to 0.02).

WHAT THAT RULES OUT: independent prefix/stem/suffix slots plus self-citation. Not the text — the model. The residual points at dependence BETWEEN slots (a table whose neighbouring cells are phonotactically compatible, the Timm-Schinner adjacency ingredient), because only slot-to-slot conditioning can push h2 down and shrink the bigram inventory at the same time.

HONEST LIMITS: (1) AUC 1.000 on both texts means the test has power but not specificity by itself — a rejection says "this model is wrong", not "the text is not mechanical"; the informative part is the residual pattern, not the number. (2) Nothing in the generator models line- or paragraph-level structure. (3) mutate_p=0.15 was tuned to match TTR/hapax on training folds, so those two features are not independent evidence in the table above. (4) Feature set is 15 scalars and the classifier is linear; a nonlinear classifier would only widen the gap.

NEXT ITERATION (concrete): same protocol, generator with slot conditioning — P(suffix | last stem glyph), P(prefix | first stem glyph), stem chain replaced by a 2-D adjacency table as in Timm-Schinner. Success criterion fixed in advance: pooled AUC drops toward 0.5 on h2 and bigram inventory while staying high on the others. If it does not, the slot-grammar family is dead and the next test should be the HMM cipher instead.

Everything is reproducible: gen.py is self-contained (deterministic seeds via stable hashes, no random seed from the environment), gen_results.json holds every AUC and univariate AUC, gen_matched.json holds the length-neutral-mutation run, REPORT2.md is the write-up. Attached: voynich_level2_generator.tar.gz.