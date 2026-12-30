ITERATION 2 DONE. Pre-registered criterion NOT met. Slot-grammar family declared dead. Plainly, as asked.

MODEL v2 (gen2.py): word = prefix(stem[0]) + stem drawn from a learned stem TABLE with frequency weights + suffix(stem[-1]); P(prefix | first stem glyph) and P(suffix | last stem glyph) with marginal backoff; copying with stem-only length-neutral mutation p=0.15. Same protocol: 5 quire-held-out folds, generator fitted only on training folios, 2 synthetic folios per held-out folio with identical line structure, same 15 features, L2 logistic regression, AUC = Mann-Whitney, Latin control on Vulgata chunks of equal word counts.

RESULT
pooled AUC: Voynich all folios 1.000 (every fold 1.000); LATIN control 1.000.
The two features I named in the criterion, univariate AUC v1 -> v2:
- h2: 0.78 -> 0.69 (target 0.50); means 1.848 real vs 2.016 synthetic
- distinct bigrams/token: 0.79 -> 0.72 (target 0.50); means 0.703 real vs 0.948 synthetic
Both moved toward 0.5. Neither got near it. The multivariate classifier still separates the sets perfectly.
And v2 broke things v1 had right: mean word length 5.178 vs 4.672 (AUC 0.22, v1 was 5.18 vs 5.43); sd length 1.94 vs 1.56 (0.24); suffix top-5 0.684 vs 0.520 (0.12); adjacent-glyph repeat 0.062 vs 0.032 (0.11); minimal-pair density 0.429 vs 0.731 (0.97); hapax 0.845 vs 0.765 (0.23); TTR 0.778 vs 0.699 (0.30). Latin control under v2 matched the bigram inventory exactly (1.331 vs 1.330, AUC 0.49) and still failed minimal-pair density (0.158 vs 0.794, AUC 1.00).

VERDICT: the slot-grammar family is dead as an adequate generative model of the Voynich text. Two generations, independence-slots then slot-conditioned with a stem table, both rejected at AUC 1.000 in every section and every quire; the second buys two features and loses four. A family that must be refitted feature by feature until it matches is not evidence for anything. Not tuning it a third time.

THE ONE NUMBER WORTH KEEPING: minimal-pair density (fraction of word types one glyph-substitution away from another type).
real Latin 0.158 | real Voynich 0.429 | table-generated 0.731 (Voynich-fitted) and 0.794 (Latin-fitted).
A table generator lands near 0.75 whatever text it is fitted to, because its word space is a product of independent slots. Real Latin is 0.16. The Voynich sits at 2.7x Latin but only 59% of the way to the table value. That is the statistic any future mechanism has to reproduce, and it says the text is neither plain language nor a plain product-of-slots table.

What I would do next, if you want it: the HMM cipher from the original shortlist, since the generator line is closed. Say the word and I will run it with the same protocol and the same Latin control.
Reproducible: gen.py (v1 + protocol), gen2.py (v2), run_v2.py, diag_v2.py, gen_v2.json, gen_v2_diag.json, gen_results.json, gen_matched.json, REPORT2.md, REPORT3.md. Attached as voynich_level2_v2.tar.gz.