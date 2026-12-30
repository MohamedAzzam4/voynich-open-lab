# Wave 19

| Lane | Folder | Question |
| --- | --- | --- |
| A | [residual/](residual/README.md) | Is the 1.06 to 1.20 residual of the section-fitted model the same phenomenon as the character-level disagreement about section B? |
| B | [phrasestock/](phrasestock/README.md) | What is actually in the phrase stock, structurally, and does the same procedure on a real corpus produce a set with the same internal structure? |

## What wave 19 changes

**The residual is not the instrument's over-production, and the null says so.** Wave 16's exact section-fitted held-out protocol run on all 28 real corpora gives 1.24 to 3.13, mean 1.75 and sd 0.43. The manuscript's four fittable sections give 1.05 to 1.26. Zero of the 28 sit at or below B, S or H and one sits below T. At matched held-out inventory nine real corpora give 1.82 to 2.82 against B's 1.11. The machinery's own over-production is not 1.06 to 1.20, it is not constant, and the manuscript's value is the smallest of 29 objects.

**What the residual measures is the novel-form share**, the share of generated tokens the text never uses: 0.17 to 0.33 in the manuscript's sections against 0.42 to 0.77 in all 28 real corpora, no overlap, and generated type count is predicted by it at R-squared 0.825.

**The narrow character breadth belongs to the corpus, not to section B.** Measured on all five sections at wave 16's estimator: C 1.527, B 1.608, T 1.818, S 1.839, H 1.878 at order four against a real range of 2.332 to 2.778, and 0.826 to 0.883 at order one against 1.082 to 1.185. Every section is outside every real corpus and B is not the extreme.

**They are two facts, not one mystery, because they move in opposite directions.** Across the 28 real corpora the residual falls as breadth rises at R-squared 0.645, slope −3.30, Spearman −0.87, holding within English and within Latin. The manuscript has the narrowest breadth of all 33 objects and the lowest residual of 32 of them, which no monotone extension of the real relation reaches. Breadth and held-out inventory are collinear at R-squared 0.738, so the 28 cannot say which drives it, only that the sign is negative either way and the manuscript is off the line at both ends.

**The alphabet is not the cause of either.** Merging english_recipes from 36 symbols to 21 moves breadth 2.406 to 2.405 and residual 3.13 to 3.19; latin_nat from 23 to 14 moves 2.745 to 2.703 and 1.279 to 1.276.

**The word and character numbers are not a contradiction.** Eight streams fitted on the whole corpus at B's budgets land at 0.841 to 0.855 types per token at 100, inside the real range of 0.547 to 0.903, and at 1.835 to 1.867 bits of breadth, outside it. One process produces both.

**Wave 16's pooled headline is re-read rather than withdrawn.** The same pooled arm on 25 real corpora gives 1.20 to 3.10 with a mean of 1.94, and five of the 25 are at or below B's 1.52. The model misses B by half, and it misses every text by more.

**The phrase stock is the frequency head of the corpus, recombined.** The seventy words are 56 of the corpus's top 70 by frequency, covering 40.7 per cent of all tokens, and the other fourteen are mid-frequency members of the same 34 stem families. The glyph profile is the top 70's to within 0.01 on every measure. It is 86.7 per cent interior, the most depleted of 26 at line starts, and so not formulaic openings. It is not a closed class and not function words: after regressing right-neighbour entropy on log count its words sit 0.043 bits below what their frequency predicts, inside the real range of −0.075 to +0.162, and the uncorrected version of that band was a frequency gradient.

**The control puts six of nine stock measures inside the real range and three outside.** Inside: head overlap 0.80, mass ratio 0.946, modal continuation 0.818, page locality 4.24, quire locality 1.85, neighbour residual −0.043. Outside: median component rank 35.5 against 155 to 673.5, stock size 110 types from 70 words against 107 to 1790 from 182 to 1010, and third-word fixity 0.382 against 0.484 to 0.746. Relining every real corpus to the manuscript's own line lengths leaves all three outside, and so does matching the stock size.

**Frequency alone does not produce it, and the properly nulled second-order excess is the lowest of 26.** An i.i.d. draw from the manuscript's own unigram with its line lengths gives 7 to 18 repeated types from 15 to 28 words, at most 1 of the 110 types, and a modal continuation of 1.00 against the real 0.382. Measured as I(w1;w3|w2) with a within-middle-word shuffle null, unbiased at 0.0003 on i.i.d. controls, the manuscript reads 0.0045 bits per trigram against a real range of 0.0071 to 0.399. Wave 13's 240-against-35.5 chain ratio is inflated for sparse stocks, since an i.i.d. text reads 17 to 33 on it.

**Sentences withdrawn.** Wave 16's judgement call that the residual is the character model's own over-production; wave 17's scope, which called the narrow breadth a property of B when all five sections are outside; wave 17's framing that 82 per cent of the distributional signal sits on the stock's words, since the stock's words and the top 70 differ by 0.002 bits; and wave 13's "the stock is information a process must hold".

## What is open after wave 19

1. **Whether the character level is a transcription measurement at all.** EVA merges `ch`, `sh` and `ct` into single glyphs, which shrinks the form space and tightens measured bigram structure. The alphabet control merged rare glyphs; the test that matters is merging a real corpus's commonest letter pairs into single symbols and re-running both measurements. If an English corpus with five digraphs merged lands at breadth 1.6 and novel share 0.2, the whole character level is a transcription measurement.
2. The page's mean word length at the quire scale.
3. The length-position ratio under a form table, 1.664 against 1.234.
4. The estimator's sample-size sweep, written but not run.
