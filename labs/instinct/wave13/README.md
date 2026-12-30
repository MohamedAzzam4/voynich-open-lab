# Wave 13

Two lanes, 30 December 2026, each with its own report, runnable script and raw JSON.

| Lane | Folder | Question |
| --- | --- | --- |
| A | [pageprocess/](pageprocess/README.md) | What process lands the rare-word clustering at 2.66? |
| B | [wordterm/](wordterm/README.md) | Can the word-to-word term inside the line be generated rather than copied? |

## What wave 13 changes

**The page-level residual is a section-level process, and it is reproducible with one parameter.** Decomposed by scale, the branch's 2.66 is a section ratio of 1.44 times a page-within-section ratio of 1.77. Six mechanisms were built over wave 12's line machine with the line layer preserved exactly rather than refitted, and every page-scale mechanism fails the section statistic while overshooting the page one. Only a self-citation memory at the section scale is right at both: at rate 0.040 it gives section 1.44 against 1.44, page-within 1.80 against 1.77, page 2.59 against 2.56, within-page share 0.042 against 0.042, the whole distance profile, doubleton 0.120 against 0.109, and on IT2a it lands the doubleton share as well (0.1163 against 0.1168). Two rates were fitted; the page ratio is a free consequence of the nesting, not a fitted target.

**The page statistic cannot tell real sections from a random grouping of the same sizes.** Permuting the section labels leaves the page ratio at 2.27 against 2.58, while the section statistic drops to 1.10 against 1.44, six standard errors. Shuffling within a page leaves the page ratio at 2.659 and collapses the short-range excess from 4.40 to 2.42. So the page-scale excess is composition, not adjacency, and only the section scale carries label-specific information.

**Wave 12's "page-level process" was the wrong scale.** The missing middle between independent words at 1.26 and a page pool at 15.2 was the gap between the wrong scale and the strongest version of the right one. The type count and hapax share are untouched by any of it, so that residual stays with the word-to-word term.

**The phrase stock is carried, not generated, and it is local.** 110 types built from 70 of the most frequent words, median component rank 9, second-order rather than bigram (240 occurrences against 35.5 from the corpus's own first-order chain). Three accumulating mechanisms land on the count and reproduce 0 or 1 of the 110 types. The stock does not grow with position: against a within-section shuffle its growth curve is the null at every fifth. It is a regional repertoire: 65 per cent of successive occurrences share a quire, 10 per cent share a page, median gap 2,679 tokens, and only 3 of the 110 recur in both halves of the text. The component words are shared across halves; the combinations are re-coined.

**The phrase term is cheap; the boundary term is the expensive one.** Adding the phrase memory to the character machine takes repeated trigrams from 46 to 150 against the corpus's 110 with the line layer unchanged, at one parameter. But in-line MI stays at 0.186 against 0.261 and the sandhi gap at 0.339 against 0.401, because every mechanism arm sits at MI 0.010 to 0.013. So wave 12's "one failure with three faces" is two failures: a boundary form term, which the onset table reaches and a finer form table would finish, and a lexical stock term, which the onset table cannot reach.

**One number in wave 12 is corrected.** Its page printed 823 for the manuscript's repeated trigrams; 823 is the median of the real-corpus band, and the manuscript's value is 110. Natural-language corpora repeat trigrams about 7.5 times as often as this manuscript, which places it at z = -1.19 against that band, inside the range and at its edge.

Nothing in this wave identifies the manuscript's language, meaning or mechanism.
