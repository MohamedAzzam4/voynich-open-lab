# Wave 14

| Lane | Folder | Question |
| --- | --- | --- |
| A | [boundary/](boundary/README.md) | Can a finer form table close the in-line mutual information and the sandhi? |

Plus the two consolidated documents at [../STATE_OF_KNOWLEDGE.md](../STATE_OF_KNOWLEDGE.md) and [../SUMMARY_AR.md](../SUMMARY_AR.md).

## What wave 14 changes

**The boundary form term closes, and the extra context is not what closes it.** Output at the actual first glyph with one glyph of context gives a generated in-line MI of 0.211 against the corpus's 0.261, and five-fold cross-validated the table carries 0.228 bits about lines it was not estimated on against a bias-corrected corpus value of 0.250, which is 91 per cent. Two and three glyphs of context raise the cross-validated information only to 0.240 and 0.244 and lower the generated MI, because the extra context is information about the second glyph and the character model loses it inside the word.

**The ceiling is 0.250 and the remaining gap is smoothing, not structure.** The corpus's 0.261 contains 0.011 bits of plug-in bias, so 0.250 is the target at that resolution, and no table conditioned on the previous word's end can exceed it. The whole previous word reaches 0.283 at 4,153 cells and five pairs per cell, which is a lexicon rather than a form table. Wave 12's 70 per cent was limited by its alphabet, not its context: the MI from the final glyph to the 8-class onset is 0.229, and the class left unconstrained is the 15-glyph tail carrying 14 per cent of onsets.

**The line-scope is the line, not the collocation rule.** Pairing real line-final words with real line-initial words at random gives a cross-line gap of -0.000 against the corpus's 0.054, so the line-scope is the absence of the term across the break. On the real token stream, breaks from position and form carry the cross gap at 0.337 and adding the pair count takes it to 0.304, a tenth of the way to 0.054. The rule's own break-rate gradient stands; its role in the sandhi does not, and wave 10's sentence saying otherwise is withdrawn.

**Two numbers withdrawn in the open.** Wave 13's "0.546 on two-glyph contexts and 1.49 on three-glyph contexts" is the diagonal of a grid in which the context and the output both widen; widening only the context gives 0.342 and 0.494. And wave 10's claim that the collocation rule is why the sandhi looks line-scoped is not supported by the sandhi gap.

**What is left, in the shortest honest list**: the type inventory and hapax share (5,746 against 4,823, hapax 0.735 against 0.682, every arm of the character machine 19 per cent over); the content of the phrase stock (0 or 1 of 110 types); the line-length serial correlation within a page (r 0.344 against a shuffle null of 0.222, every joint model at -0.02 to 0.00); the word-length distribution as line character width (cv 0.277 against 0.330); the length-position ratio under a form table (1.664 against 1.20, a cost of the mechanism); and the distributional signal beyond form (1.68 bits against 2.69 to 11.20).

Nothing in this wave identifies the manuscript's language, meaning or mechanism.
