# Wave 16

| Lane | Folder | Question |
| --- | --- | --- |
| A | [repetition/](repetition/README.md) | What makes section B repeat itself more than the character machine predicts? |
| B | [pagewidth/](pagewidth/README.md) | Is the page-mean character width correlation a page-scale property, an artefact of the section mixture, or a measurement artefact? |

## What wave 16 changes

**Section B is not the section the character machine cannot follow. It is the section the pooled model is furthest from.** A model fitted on B's own even pages and generating B's odd pages gives 944 types against the real 848, a ratio of 1.11. The same model fitted on every other page of the manuscript gives 1,287, a ratio of 1.52. Fitted on itself every section lands in one band: B 1.11, S 1.14, H 1.06, T 1.20. Wave 15's 1.50 was the distance between B's character statistics and the five-section mixture, not a word-level repetition in B.

**The controls hold.** A model trained on 3,323 tokens of *other* sections, B's own training size, still gives 1.49 for B, so it is not data volume. B's model applied to S's odd pages gives 0.78 of S's types, so the two grammars differ in both directions. Imposing B's own length distribution moves the pooled 1.518 to 1.397, so wave 15's length tail is present and is a tenth of the effect. The text fact behind the ordering is grammar breadth: the mean entropy of a section's own next-glyph distribution is 1.61 bits per glyph in B against 1.81 in T, 1.84 in S and 1.87 in H.

**B's repetition is real and is now measured in its own right.** At a fixed 100 tokens per page all 19 of B's pages give 0.727 types per token, range 0.663 to 0.779, against S 0.840, H 0.807, T 0.817 and C 0.820, with no overlap except two S pages, and IT2a repeats it. The shape is head concentration, not a thin vocabulary: against an i.i.d. resample of the corpus unigram at B's 6,259 tokens, B has 1,403 types (z −16.8) but a *higher* hapax share, 0.666 against 0.608 (z +7.4), and 145 doubletons against 301 (z −10.0). Heavy head, thin middle, full tail. The tilt is 1.42 times the corpus's token mass in ranks 1 to 10 and 0.68 times beyond rank 400, while the other four sections sit between 0.81 and 1.24 in every band. It sits in the body of the line, top-100 coverage 0.648 against S's 0.494, not at the edges, and it is not phrase copying: B's repeated bigrams have a median distance of 906 tokens and 0.16 per cent fall inside one line.

**The page-mean character width correlation of 0.260 is the section mixture entirely, and its null was never zero.** Wave 15 compared it against a global shuffle at −0.011, which assumes the 82 pages are exchangeable. They are not: 70 of the 81 adjacent pairs sit inside one section and 41 per cent of the variance of page-mean character width is between sections, whose means run 36.1 in C to 52.5 in S. Permuting page means inside their own section gives a null of 0.225 ± 0.071, and the corpus's 0.260 is half a standard deviation above it, p 0.31. Section-centred the correlation is −0.021 on ZL and −0.024 on IT2a, so any within-section page-scale width process above 0.17 is excluded at 95 per cent.

**The characters-versus-words asymmetry was the same mixture.** The between-section share is 0.408 in characters and 0.291 in words, so one mixture predicts 0.225 for one measure and 0.098 for the other; the corpus gives 0.260 and 0.112. Lines per page is the clearest case, 0.773 against a global null of −0.014 and a section null of 0.778.

**Wave 14's cv item closes as arithmetic, and the models were never wrong about it.** Words per line and line mean word length correlate at −0.313; break that pairing and the character cv moves from 0.277 to 0.3237. Every generator arm in waves 12 and 14 sits at 0.313 to 0.335. The word-length distribution is right; the line-fill covariance is what was missing.

**Currier A is the control that stops this being a story about B, and it goes the other way.** There the width correlation is 0.554 against a section null of 0.336, and A's labels are too coarse to make a mixture. It is the page's line count: characters per line and lines per page correlate at −0.63 within H and −0.58 within P, and removing each section's own regression on line count leaves 0.064. On A the width is a layout property of the page.

**Two attributions withdrawn.** Wave 15 section 7's "types per token 0.224 against the model's 0.341, hapax 0.666 against 0.724" keeps both pairs of numbers and loses the attribution, because 0.341 and 0.724 are the pooled model's predictions for B and the same model fitted on B gives 0.266 in sample and 0.321 held out. Wave 13's remaining attribution of the type count to a word-to-word term goes entirely: wave 15 withdrew the length-tail half, and a section-fitted model reproduces the count at 1.11. Wave 13's doubleton and page-clustering results are untouched.

## What is open after wave 16

1. Whether any real corpus of B's size shows a 0.62 page-level types-per-token profile, which would separate "B's register" from "B's grammar".
2. The 1.06 to 1.20 residual of the section-fitted model, unexplained.
3. The page's mean word length, 0.369 against a null of 0.134 at z 2.5 on ZL, which dies under the quire null at z 1.2 and so is a hint about quire-level register, not a result.
4. Everything wave 14 left open except the two items this wave closed: the phrase stock content, the length-position ratio under a form table, and the distributional signal beyond form.
