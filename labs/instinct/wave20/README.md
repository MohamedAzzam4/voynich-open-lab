# Wave 20

| Lane | Folder | Question |
| --- | --- | --- |
| A | [transcription/](transcription/README.md) | Is the character level a transcription measurement? EVA writes `ch`, `sh` and `ct` as single glyphs, which could shrink the form space and tighten bigram structure. |
| B | [wordlength/](wordlength/README.md) | Is the page's mean word length a page-scale process or the quire blocks, and is the length-position ratio a cost of the form table? |

## What wave 20 changes

**The character level is not a transcription measurement.** The merge is a matched operation rather than a confound: it moves the manuscript and the real corpora by the same amount, so it explains none of the manuscript's position. Merging a real corpus's commonest pairs at its own mass-matched degree raises breadth by 0.041 to 0.121 bits, mean 0.088; the manuscript's sections rise by 0.086. Novel share falls 0.060 on both sides.

**The calibration is matched, not chosen.** EVA's six rules absorb 9.42 per cent of section B's symbol positions, and the number of merges that absorbs the same share of a real corpus runs 3 to 7, mean 5.1 over 28. So six is the matched setting, and the per-corpus mass-matched value is run as well.

**Merging the manuscript's own digraphs raises its breadth rather than lowering it.** ZL:B 1.608 to 1.699, S 1.839 to 1.944, H 1.878 to 1.983, T 1.818 to 1.914, C 1.527 to 1.560, IT2a B 1.604 to 1.692, at 8.7 to 10.1 per cent of positions absorbed.

**The gap does not move.** ZL:B against the real mean is 0.931 bits before and 0.935 after; against the real minimum 0.724 before and 0.695 after. Order one goes 0.821 to 0.835 against a real range of 1.112 to 1.212.

**Which pairs does not matter, how much is absorbed does.** Rarest pairs absorb 0.02 per cent and move breadth 0.000; count-weighted random pairs absorb 2.5 to 5.4 per cent and move it −0.007 to +0.063; the six commonest absorb 9 to 14 per cent and move it +0.06 to +0.13. The slope is 0.80 bits per unit of absorbed share across the 28 and 0.96 in the manuscript's sections, so the manuscript behaves like a real text under the operation.

**No merge count reaches the manuscript's pair of numbers.** Breadth rises monotonically, so no real text comes down to 1.6; the lowest value anywhere in the lane is 2.332. Novel share does fall but plateaus: english_pp reads 0.559 at no merges, 0.504 at six, 0.455 at ten and 0.367 at twenty-eight merges, where 26.9 per cent of positions are absorbed. The one corpus that reaches the band, english_prayer at 0.323 with ten merges, sits at breadth 2.626.

**The mirror test.** Swept with its own commonest pairs, ZL:B needs twelve to sixteen merges, absorbing 39 to 44 per cent of positions, to reach the breadth the lowest real corpus has with none, and its novel share is then 0.098, below its own 0.174 and below every real corpus.

**Two corrections the lane had to make to wave 19 first.** The branch does not measure glyphs: the character model trains on EVA letter strings, so the digraphs are already split, and section B's inventory is 21 letters rather than 27 glyphs. The convention is in the measurement in the splitting direction. And the branch's merge map is `cth`, `ckh`, `cph`, `cfh`, `ch`, `sh`, which does not include `ct`; both readings run and differ by three to six thousandths of a bit.

**A fact the estimator control adds.** Held-out breadth rises with sample size in every real corpus, by 0.146 to 0.331 bits per decade of symbol positions, and is flat in section B at 0.015. A merge removes about 10 per cent of positions, worth roughly −0.02 bits, against the +0.09 it produces. Section B's flatness is what a bounded grammar predicts, reported as a hint from one corpus and four cut points.

**The quire-scale word-length signal closes as a bound, not a result.** The within-quire design is positive at 0.505 against a null of 0.320, but it is quire M alone, and M is all of section B, so "quires differ in register" and "B drifts inside itself" cannot be separated on this corpus. The wider 207-page design goes positive at 0.488 against 0.341 and collapses to 0.020 on labelled pages. Power is the reason: nine quires need a within-quire correlation of about 0.35 to see it at 80 per cent, sixteen need about 0.26, and what is measured is 0.09 to 0.17. The 95 per cent upper bound on any within-quire serial process in mean word length is 0.16. What the quire null was buying is real and is a level fact: 0.397 of the page variance sits between quires against 0.099 expected, F 6.01.

**The word-length specificity is a power limit, not a fact.** On the wider design characters per line carries the same excess as mean word length, so wave 16's "the page-scale signal that survives within section is in mean word length, not in width" was the 82-page corpus's limit.

**The length-position ratio is a fact about the text, and the drop is a cost of the prefix.** 1.2344 is F2's own value and 1.20 is S4's; the six form-table arms run 1.202 to 1.251, so the file is right about F2 and wave 14's prose quoted the family's floor as if it were every arm. The corpus's own ratio is 1.664 on ZL3b and 1.524 on IT2a, which is a third of the gap. Against the same character model with no form term, the prefix costs 0.39 and 0.47; the same table imposed by substitution at the same in-line mutual information costs 0.05 and 0.05. The oracle arm that conditions the corpus's own vocabulary on the imposed onset collapses to 1.056, which is why the ratio is a joint fact about length and onset rather than something the table can carry.

## What is open after wave 20

1. Whether a coherent generator holds both the length-position ratio and the onset condition; wave 13's word-table machine is the place to test it.
2. The estimator's sample-size behaviour, now partly measured, and section B's flat breadth as a hint from one corpus.
3. Section B's head concentration as a fact about the five sections rather than about text.
4. The branch's two largest standing facts, the novel-form share and the narrow letter-level breadth, which now stand without a transcription explanation.
