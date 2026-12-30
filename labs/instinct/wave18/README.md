# Wave 18

| Lane | Folder | Question |
| --- | --- | --- |
| A | [rulegen/](rulegen/README.md) | With the exact expectation, does the rule-built generator sit closer to the manuscript or further from it, and is the comparison still informative? |
| B | — | Rewrite [STATE_OF_KNOWLEDGE.md](../STATE_OF_KNOWLEDGE.md) after the withdrawals of waves 15 to 17, with [CHANGES.md](../CHANGES.md) recording every sentence removed or changed. |

## What wave 18 changes

**The generator comparison survives as a ratio and dies as an inference.** With the exact expectation the generator reads 0.395 bits and the manuscript 1.130, so the ratio survives at 2.86 while the gap falls from 1.085 to 0.735 bits. The comparison is not informative about the manuscript: every real corpus sits 2.00 to 8.49 times above its own form generator, median 5.85, and the manuscript is at rank 2 of 25 inside that range, at the bottom only because its total is the smallest.

**Wave 12's 0.59 was itself an excess read as a floor.** The generator is 8.0 standard errors above its own null of 0.575. Its five-shuffle expectation was zero for none of its 194 attested pairs, so the arithmetic artefact wave 17 found in the manuscript, four pairs carrying 16.5 per cent, is not what moved the generator: its raw value falls 0.069 and its null rises 0.130.

**The ratio holds at every rung.** Manuscript 1.135 / 1.039 / 1.003 / 0.626 / 0.497 against generator 0.387 / 0.379 / 0.357 / 0.258 / 0.194 across the iid, section, page, line and edge rungs, a ratio of 2.43 to 2.93 throughout, so the gap narrows in proportion rather than closing.

**The column that decides it is retention, and it points the opposite way to the way the comparison was quoted.** A real corpus's form generator keeps 11.8 to 50.0 per cent of its excess, median 17.1. The manuscript's keeps 35.0 per cent, more than 23 of the 24 real corpora. On this measure form explains more of the manuscript than of almost any real text in the set.

**The arm's own width is comparable to the effect.** Eight generator seeds on ZL3b give 0.330 to 0.519 at the iid rung, mean 0.436 and sd 0.061, so the ratio runs 2.18 to 3.42 from seed choice alone. Wave 12's number was one draw.

**The one difference that survives is in kind, not size.** The generator's excess sits more on form-related pairs than unrelated, 0.484 against 0.395; the manuscript's is the other way round, 0.890 against 1.130.

**A limit that cuts against the reading.** The generator fitted to the manuscript is the best-fitting generator in the set, because it is built from the manuscript's own measured laws. That is the main reason the arm cannot carry an inference in either direction: it compares a model fitted to its target with models fitted to other texts.

**Sentences withdrawn.** Wave 12 semantics sections 3, 7 and 8's verdict row 4, in all four of their forms: the generator is not at the shuffle floor, both numbers move, the gap halves, and the inference that the low generator value is evidence of something beyond form in the manuscript goes with them. Wave 17's own limit that it did not re-derive the generator arm is closed.

**The front document is rewritten.** STATE_OF_KNOWLEDGE.md goes from 9,240 words to 14,658, carrying four waves of results and a correction ledger: nineteen new withdrawal rows for waves 14 to 17, fifteen disagreements with the other lab rather than ten, and three method rules. Its distributional section now reads the ladder 1.13 / 1.04 / 1.00 / 0.63 / 0.49 and the sentence calling the distributional residue the one non-form signal that survived a null is gone.

## What is open after wave 18

1. The 1.06 to 1.20 residual of the section-fitted character model.
2. The page's mean word length, a hint about quire-level register that dies under the quire null.
3. The phrase stock content.
4. The length-position ratio under a form table, 1.664 against 1.234.
5. The character-level and word-level disagreement about section B, which is stated rather than resolved.
