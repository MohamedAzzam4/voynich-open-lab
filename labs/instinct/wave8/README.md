# Wave 8

Two lanes, 30 December 2026, each with its own report, runnable script and raw JSON.

| Lane | Folder | Question |
| --- | --- | --- |
| A | [line-endings/](line-endings/README.md) | Why does the branch's own machinery fail the six line-final endings, and what produces them? |
| B | [homophonic/](homophonic/README.md) | Can the one surviving cipher hypothesis be falsified? |

## What wave 8 changes

**The last cipher hypothesis is closed.** Wave 7 left a homophonic word-level cipher with a line-local choice rule standing as unfalsifiable. Lane B found both halves of the answer. Left free, it is not science: a homophonic cipher of a German novel, tuned over a grid of vocabulary size, form count and choice rule, lands 1.01 between-text bands from the manuscript, inside the range of real corpus pairs (0.23 to 3.23), so any corpus can be declared consistent with any other. Pinned to the line-local rule it actually specifies, it is excluded on both transcriptions at every line definition: among the top 20 types, zero of 190 pairs is line-disjoint, and the largest line-disjoint count for the top type is 23 tokens against its own 493. The sharpest measurement is the near-neighbour test. If the extra forms were spelling variants they would appear as frequent types at small edit distance that never share a line; there are 634 such pairs among the top 100 and 63 are line-disjoint against 67.2 expected by chance, a ratio of 0.94. A line cipher of a real novel gives 2.37.

**The line-final law is narrower, sharper and a Currier B law.** It is not six hand-picked endings. A word ending in the glyph `m` is line-final 81 per cent of the time, 446 of 552 on ZL3b and 467 of 578 on IT2a, against 0.5 per cent of interior tokens. The six-ending list omits three endings with a higher rate than one it includes (-im 0.692, -sy 0.471, -lo 0.429 against -an 0.286). On Currier A the law weakens a lot, so stating it as six endings without the section overstates it. It replicates across transcriptions to within 0.01 on all six, and it is a line effect and nothing else: before a comma the enrichment is 1.1x against 34.6x at the line end.

**A sixth of the vocabulary is a line-final sub-lexicon.** 803 types, 16.6 per cent of the vocabulary, are used mostly line-finally and fill 51.8 per cent of line-final slots; 670 types never appear interiorly and fill 32 per cent. IT2a gives 771 types, 16.0 per cent, 51.7 per cent of slots. Routing the generator's rare band by each type's measured line-final share closes the law almost completely (-am 0.885, -om 0.776, the -am contrast 34.3 against the real 34.6) at a cost in type count and line filling, because the class is categorical where the corpus is probabilistic.

**The lines are not planned to a width.** The last word compensates 2.7 per cent of the variation in the space already used (slope -0.027, r -0.221), and total-width spread is 0.98 of rest-width spread. There is nothing for the endings to be in tension with on the filling side, which is why both filling procedures die. The real tension is with the gallows law: the stage that puts gallows at line starts is the stage that stuffs rare types into the interior.

**Two corrections to wave 7, kept in the open.** Its premise that the last word is not conditioned on the previous word is refuted on both transcriptions: the last pair carries 0.259 bits of excess association against 0.252 for interior pairs, so freeing that draw removed real association and is why it cost boundary MI. And its no-length-mask row does not improve line filling; it moves it the wrong way.

**One deficit survives both lanes.** The doubleton share, 0.109 against a real minimum of 0.121, is not explained by the homophonic cipher (which relocates it rather than removing it) and is not addressed by the line-final work. It is the only number in the repository that no account yet covers.

Nothing in this wave identifies the manuscript's language, meaning or mechanism.

All three forward-test claims survive independent recomputation; Hebrew entropy gap is 1.5 to 1.8 bits depending on convention; the repeat-fraction argument holds at EVA-glyph level only and reverses under collapsed units, so the Hebrew verdict rests on entropy.
