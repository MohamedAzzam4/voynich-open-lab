# Wave 23

| Lane | Folder | Question |
| --- | --- | --- |
| A | [boundaryfit/](boundaryfit/README.md) | Does a boundary term fitted at section B's own size close the in-line mutual information, and what does fitting it there cost on the rest of the fifteen? |
| B | — | Fold wave 22 into [STATE_OF_KNOWLEDGE.md](../STATE_OF_KNOWLEDGE.md) and [CHANGES.md](../CHANGES.md). |

## What wave 23 changes

**The in-line boundary mutual information closes at B's own size, and the closing is a smoothing effect rather than a structural fact about the text.** The profile now stands at fourteen of fifteen, one above wave 22's ceiling of thirteen. The cost is the type count.

**The population quantity is above the floor, so the previous word's end carries more than the band asks for.** B's own in-line value at B's size is 0.3161 raw and 0.2911 permutation-corrected, and the floor of 0.2716 is 93 per cent of the corrected value.

**Two glyphs of context beat one at B's size, which reverses wave 14's corpus-size finding.** A table fitted on B's own 5,514 in-line pairs, five-fold held out by line, carries 0.2310 bits at one glyph and 0.2470 at two.

**What binds is the context distribution, not the sample size.** Fitting on the whole 23,143-token stream and generating at B's size reads 0.1956 to 0.2108, worse than the table fitted on B itself. Section B's boundary structure is stronger than the rest of the corpus, and a corpus-wide table dilutes it.

**Wave 14's smoothing family was leaving information on the table.** A Dirichlet table toward the marginal, with its concentration picked by the same five-fold line-held-out cross-entropy, reaches 2.8176 bits per pair against the best Jelinek-Mercer 2.8312 and asserts 0.2633 where that weight asserts 0.2499, generating 0.2719 / 0.2537 / 0.2619. So the branch's estimator family, not only its weight, was costing information.

**The closure sits at a setting the branch's own criterion does not pick, and that is the lane's central judgement.** At weight 0.90, the held-out-likelihood optimum, the arm reads 0.2334 / 0.2626 / 0.2612 and the measurement fails. At 0.95 it reads 0.2748 / 0.2873 / 0.2737, all three above the floor, at a cost of 0.0053 bits per pair of held-out cross-entropy. Two defensible estimators on the same data differ by 0.027, which is larger than the 0.02 gap, so a reader who insists on the likelihood optimum must record the measurement as failing at 0.252. A later wave should overrule this if it can.

**On the fifteen the weight-0.95 arm holds fourteen, fourteen and thirteen.** Both the in-line mutual information and the top-ten mass close, at 0.279 and 0.240 against a ceiling of 0.249 where the unbound arm reads 0.264. The type count is what it costs, 1,606 to 1,655 against a band ceiling of 1,571. The nine-glyph cap buys the types back at 1,520 to 1,577 and opens the doubleton at 0.121 against 0.116. No arm holds all fifteen.

**Seven sentences withdrawn.** Wave 22's ceiling of thirteen becomes fourteen. Its claim that at B's size the finer table reads below the coarser one is scoped to the one-glyph table it imported. Its 62 per cent figure is withdrawn as a statement about the fit, since a table fitted on B and weighted at 0.95 reads 88 per cent of B's 0.3161. Its attribution of the top-ten mass to the length mechanism alone is widened, because the boundary term fixes it too. Wave 14's "mutual information on generated text is a property of the model" stands, with its warning scoped: the trap is weight 1.00, not 0.95, and a different prior gets more information at a better likelihood. Waves 4 to 14 lose nothing, and wave 14's corpus-size numbers stand.

## What is open after wave 23

1. Whether a single arm holds all fifteen: the boundary term closes two measurements and costs the type count, and the cap buys the types back and opens the doubleton.
2. A generator that draws length and prefix jointly.
3. The level shift of 0.12 to 0.15 with no covariate.
4. Section B's head concentration, described and unexplained.
5. The estimator's sample-size behaviour, now partly answered for the boundary table.
