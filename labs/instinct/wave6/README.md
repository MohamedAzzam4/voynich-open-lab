# Wave 6

Two lanes, 30 December 2026, each with its own report, runnable script and raw JSON.

| Lane | Folder | Question |
| --- | --- | --- |
| A | [generator-failure/](generator-failure/README.md) | What is the corpus-level verdict actually detecting, and what production process would produce the real fingerprint? |
| B | [fingerprint/](fingerprint/README.md) | Which real text does the manuscript's fingerprint match? |

## What wave 6 changes

**The corpus-level verdict is mostly the frequency spectrum, and it does not identify a language.** Both lanes reached this from opposite directions and it is the main result of the wave.

Lane A: the 13 features are about three and a half facts. Principal components over the page-group gaps give 58 per cent inventory shape, 14 per cent concentration, 11 per cent repetition, 9 per cent growth, and hapax share and single-page type share are the same property to within half a point. One change takes a generator from failing 7 of 13 to failing 2 of 13, and that change is a lookup, not a mechanism: force the corpus's own count multiset and leave the arrangement rules alone. Nothing breaks except line filling, which weakens from -0.221 to -0.131, and that tension is the informative part, because the real corpus satisfies both a fixed inventory and a space-fitting habit.

Lane B: eleven size-matched real corpora, including two wrong controls. Every real language sits 11.0 to 30.1 bands from the manuscript, and every pair of real languages separates on 5 to 12 of the 13 features, two German novels on 7 of them. Against a null built from between-language distances the manuscript is an ordinary member of the cloud, at the 33rd percentile of 36 pairs, nearest neighbour unstable across feature subsets. A strict word-substitution cipher of Latin scores identically to Latin on all 13. So passing this test means "not one of our generators" and nothing more; it is not evidence that the text looks like a natural language, because no real text passes it either.

**One feature was measuring the page order.** `growth` reads 1.216 in transcription order and 1.001 under 20 random page orders, because the transcription groups sections. The null band is measured on the random-order basis and the gap on the transcription order, so every rejection resting on it is an artefact. It is also unstable as a language feature: it moves by up to 0.30 within one text depending on where the 23,143-token window starts.

**The repetition residual inverts.** Given exact counts, the generator produces 154 repeated trigrams against the manuscript's 110. The wave-5 excess was a symptom of the generator's flattened spectrum, not a separate repetition channel. The manuscript's repetition is nevertheless the one feature no real language shares, at 110 against a real range of 242 to 1,239, and it stays last under three different line definitions.

**What is left standing.** Of the candidate production processes, a writer with a topic is ruled out twice, a cipher with a state is ruled out, a deterministic table-lookup is ruled out, and a copyist with a source passes but cannot be distinguished from the original by this instrument. The two survivors are a copyist and a writer with a fixed lexicon, and no measurement here separates them.

Nothing in this wave identifies the manuscript's language, meaning or mechanism.
