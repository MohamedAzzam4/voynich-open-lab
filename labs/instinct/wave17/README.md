# Wave 17

| Lane | Folder | Question |
| --- | --- | --- |
| A | [register/](register/README.md) | Does any real corpus of section B's size show a 0.62 page-level types-per-token profile, which would separate B's register from B's grammar? |
| B | [distributional/](distributional/README.md) | What is the 1.68-bit distributional signal beyond form actually made of, and does any of it survive a null built the way waves 15 and 16 built theirs? |

## What wave 17 changes

**The page measure cannot separate B's register from B's grammar, and that is the answer.** At B's size the number is ordinary: B gives 0.734, and eleven of twenty-eight real corpora are at or below it (liturgy 0.547, technical manual 0.660, recipe book 0.676, herbal 0.701, Spanish novel 0.710, legal treatise 0.717, dictionary 0.717, German recipes 0.719, household manual 0.720, medical manual 0.721, devotional treatise 0.729). Ten registers produce it. The catalogue at 0.748 and the correspondence at 0.903 do not. Four corpora were added to the branch's set to cover the named registers it was missing, with URLs and sha256 committed.

**The reason is that the number is the unigram.** Across the twenty-eight corpora, page types per token is predicted by the expected types in an i.i.d. sample of the text's own unigram at R-squared 0.912, and B sits 0.014 above that prediction. Two opposite shapes reach the same number: B at head 1.42 and tail 0.68, the English recipe book at head 0.72 and tail 1.72.

**The shape is outside the real range, narrowly.** B's 1.42 head exceeds the real maximum of 1.31, Augustine; its 0.68 tail is inside the real range, whose lowest is 0.61. No real corpus pairs a head above 1.31 with a tail below 0.69.

**The character level points the other way, and this is the wave's sharpest disagreement.** B's next-glyph breadth is 1.63 bits at order four and 0.83 at order one, against 2.33 to 2.88 and 1.09 to 1.19 in every real corpus, outside at both orders and still outside after normalising by each corpus's own glyph entropy (0.43 against 0.56 to 0.69). The word measure says ordinary; the character measure says outside every real text. Neither alone identifies a cause.

**Wave 7's doubleton result is confirmed at B's size.** B's 0.103 is below every real corpus, whose minimum is 0.106. It is the one profile number with nothing below it.

**The 1.68 bits was mostly arithmetic, and it flattered every other corpus far more than the manuscript.** Wave 12 built the expected pair count by averaging five shuffles, so the expectation is a five-draw estimate of a small number and is exactly zero for any pair expected under about 0.2. Four of 330 attested pairs on ZL3b are in that state and carry 16.5 per cent of the published statistic. The expectation is available in closed form and checks against 200 shuffles at a per-pair correlation of 0.999 to 0.9994. With the exact expectation the same estimator reads 1.659 raw against a null of 0.529, so 1.13, not 1.68.

**The comparison set was inflated much worse.** The zero-expectation share of the published number runs 16.5 per cent on ZL3b, 0 on IT2a, and 48.5 to 80.3 per cent in all twenty-four real corpora. Arabic falls from 11.20 to 3.60, latin_law from 11.02 to 3.21, english_herbal from 4.26 to 2.11, english_index from 2.69 to 1.53. The branch was quoting one clean number against twenty-four inflated ones.

**What the 1.13 is made of, and what survives.** Nulls built the way waves 15 and 16 built theirs: section 0.089, page-within-section 0.037, the line's own word bag 0.376, and a fifth rung holding each line's first and last token 0.135. That leaves 0.628 at the line rung and 0.493 at the edge rung, on both transcriptions. So 0.49 bits survives, and it is still the lowest of twenty-six at every rung, but the margin is not what the branch has been quoting: at the edge rung the ratio to the lowest real corpus is 0.99 at z −1.42, at the line rung 0.98 at z −1.39, and the gap to the next lowest is 0.003 to 0.014 bits, inside the null's own standard error of 0.03. The published ratio was 0.62 with a 1.01-bit gap.

**What the surviving signal is.** A broad, weak lift with no strong collocations: median lift 1.95, ninetieth percentile 3.34, maximum 5.47, nothing above 8x, and 77 per cent of the sum from pairs above 2x. Its profile is the German pharmacopoeia's, a list-like register, not Caesar's, whose median lift is 4.66 and whose maximum is 14.28. It exists only at distance one, it is not the `-m` law, and 82 per cent of it sits on pairs of the seventy words wave 13 already carries as its phrase stock, at 88 per cent of the attested mass. The stock is where it is located, not what it means.

**Sentences withdrawn.** Wave 12 semantics sections 3 and 7's distance-one row, where 1.68 was stated as a property of the text; section 3's "english_index at 2.69, 1.6 times the manuscript's value"; section 8's verdict row 4, the generator comparison of 0.59 against 1.68, withdrawn until the generator arm is re-measured with the exact expectation, which this wave did not do; and the matching rows in STATE_OF_KNOWLEDGE. Wave 16's open item 4 comes off the list.

## What is open after wave 17

1. The rulegen arm re-measured with the exact expectation, which would restore or kill the last remaining generator comparison.
2. The 1.06 to 1.20 residual of the section-fitted character model.
3. The page's mean word length, a hint about quire-level register that dies under the quire null.
4. The phrase stock content, and the length-position ratio under a form table.
