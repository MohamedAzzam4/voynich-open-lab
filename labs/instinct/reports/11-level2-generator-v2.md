# Voynich level-2, iteration 2: conditioned slots + stem table. Family declared dead.

## Model v2 (gen2.py, SlotGen2)
word = prefix(stem[0]) + stem(drawn from a learned stem TABLE with its frequency weights)
     + suffix(stem[-1])
P(prefix | first stem glyph) and P(suffix | last stem glyph), backoff to the marginal.
Copying with stem-only mutation (p=0.15, length-neutral), as in v1.
Same protocol as v1: 5 quire-held-out folds, generator fitted only on training folios, two synthetic
folios per held-out folio with identical line structure, 15 folio features, L2 logistic regression,
AUC = Mann-Whitney. Latin control: identical pipeline on Vulgata chunks of the same word counts.

## Pre-registered success criterion
"pooled AUC drops toward 0.5 on h2 and bigram inventory while staying high elsewhere"

## Result: CRITERION NOT MET
pooled AUC, real vs generated:
- Voynich all folios: 1.000 (every fold 1.000)
- LATIN control: 1.000
Per-feature univariate AUC (Voynich, v1 -> v2):
- h2:            0.78 -> 0.69   (target 0.50)  means 1.848 real vs 2.016 synthetic
- bigrams/token: 0.79 -> 0.72   (target 0.50)  means 0.703 real vs 0.948 synthetic
Both moved toward 0.5 and neither got near it, and the multivariate classifier still separates the
two sets perfectly. Worse, v2 broke things v1 had right:
- mean word length 5.178 vs 4.672 (AUC 0.22; v1 was 5.18 vs 5.43)
- sd of word length 1.937 vs 1.563 (AUC 0.24)
- suffix top-5 coverage 0.684 vs 0.520 (AUC 0.12)
- adjacent-glyph repeat 0.062 vs 0.032 (AUC 0.11)
- minimal-pair density 0.429 vs 0.731 (AUC 0.97)
- hapax 0.845 vs 0.765 (AUC 0.23); TTR 0.778 vs 0.699 (AUC 0.30)
Latin control under v2: bigram inventory matched exactly (1.331 vs 1.330, AUC 0.49) but minimal-pair
density 0.158 vs 0.794 (AUC 1.00).

## Verdict
The slot-grammar family is dead as an adequate generative model of the Voynich text. Two generations
(independence slots, then slot-conditioned with a stem table) are both rejected at AUC 1.000 in every
section and every quire, and the second generation buys two features at the price of four.
Do not tune it a third time. A family that has to be refitted feature by feature until it matches is
not evidence for anything.

## The one number worth keeping
Minimal-pair density (fraction of word types that become another type by one glyph substitution):
  real Latin 0.158 | real Voynich 0.429 | table-generated (v2) 0.731 Voynich / 0.794 Latin
A table generator lands at ~0.75 whatever text it is fitted to, because its word space is a product of
independent slots. Real Latin is at 0.16. The Voynich sits between them, at 2.7x Latin but only 59% of
the way to the table value. That single statistic says the text is neither plain language nor a plain
product-of-slots table, and it is the number any future mechanism has to reproduce.

## Files
gen.py (v1 SlotGen + protocol), gen2.py (v2), run_v2.py, diag_v2.py, gen_v2.json, gen_v2_diag.json,
gen_results.json, gen_matched.json, REPORT.md, REPORT2.md, REPORT3.md
