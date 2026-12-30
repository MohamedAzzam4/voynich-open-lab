# Wave 12

Two lanes, 30 December 2026, each with its own report, runnable script and raw JSON.

| Lane | Folder | Question |
| --- | --- | --- |
| A | [joint/](joint/README.md) | Can a model that generates the words as well as the breaks reproduce the corpus? |
| B | [semantics/](semantics/README.md) | Is there any meaning in the text, beyond form? |

## What wave 12 changes

**The line layer is reproducible, and the -m law needs no look-ahead.** Wave 11 concluded that no memoryless procedure works and that the -m law and the width distribution pull against each other. Both conclusions were artefacts of break-only generators. Lane A's three-state machine reproduces the whole line layer from four structural choices and two fitted numbers: line-final -m 0.178 against 0.181, -am 0.791 against 0.803, line-initial gallows 0.243 against 0.241, class coverage 0.523 against 0.518, single--m 0.828 against 0.869, token sd 2.71 against 2.68, and it holds at 0.074 on a page-held-out vocabulary. The law itself costs one parameter: a single position-free vocabulary with four form weights reaches P(final|-m) 0.765 with no break rule at all. And with every line forced to nine words the width collapses while the law is unchanged, so there is no tension once the form sits inside the vocabulary rather than at the boundary. The categorical positional split fails outright, because the corpus keeps 106 of its 552 -m tokens in the interior, so the split has to be a rate.

**Two residuals remain, and they are the two deficits wave 9 named, now seen from the generative side.** First, a word-to-word term inside the line: in-line MI 0.011 against 0.261, the sandhi gap -0.002 against 0.401, and repeated trigrams 26 against 110 are one failure with three faces, and an 8x8 onset table conditioned on the previous word's final glyph closes 70 per cent of the MI and 88 per cent of the sandhi but leaves the trigrams. (An earlier draft of this page printed 823 for the corpus; 823 is the median of the real-corpus band, not the manuscript's value. Wave 13 corrects it.) Second, a page-level process in the vocabulary: the corpus concentrates rare words within a page at 2.66 times chance, independent-word models give 1.26 and a page pool gives 15.2, and nothing in the ladder lands in between. Nothing in this lane closes either.

**One null in the branch is corrected.** The page-scale clustering ratio sits inside the exchangeable null (2.64 against 2.66), because shuffling within a page leaves every word on its own page. That statistic measures page composition, not order, and the models fail it for that reason rather than for a defect of their own.

**A small non-form signal survives, for the first time in this branch.** Lane B built a distributional space from the text's own co-occurrence and split the collocation mass into pairs that can and cannot be linked by any measured form law. Pairs sharing no glyph bigram and no first or last glyph still collocate at 1.68 bits per attested token on ZL3b and 1.41 on IT2a, against 0.59 for the rule-built generator fitted to the same corpus. So the form laws do not produce the structure that is there. But the manuscript is last of 25 on every distributional measure: neighbourhood concentration 0.1416 against a real range of 0.1443 to 0.2524, unrelated collocation 1.68 against 2.69 to 11.20. Everything in it is a little like everything else and nothing is very like anything. The clusters the vocabulary does form are glyph shapes, not meanings, and the fifty most frequent words are the most rigidly placed in the text, a ratio of 6.2 against 1.17 to 2.38 in real corpora, which is a table with a positional slot rather than a grammar with function words.

**Two instruments failed their own controls and are withdrawn in the report**: form similarity does not predict distributional similarity in any corpus, and the half-split prediction test is maximised by a deterministic successor table, so it measures determinism rather than meaning.

Nothing in this wave identifies the manuscript's language, meaning or mechanism.
