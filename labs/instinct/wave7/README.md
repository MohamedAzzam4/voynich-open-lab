# Wave 7

Two lanes, 30 December 2026, each with its own report, runnable script and raw JSON.

| Lane | Folder | Question |
| --- | --- | --- |
| A | [stateful/](stateful/README.md) | Can a stateful production or cipher model satisfy every confirmed law at once? |
| B | [genre/](genre/README.md) | Is the low phrase repetition a genre effect rather than an anomaly? |

## What wave 7 changes

**The repetition anomaly is withdrawn.** Wave 6 found the manuscript's phrase repetition outside the range of every real corpus it had, 110 repeated trigram types against 242 to 1,239. Every one of those corpora was narrative prose, and narrative repeats dialogue tags, names and formulaic openings. Against 15 size-matched non-narrative corpora the envelope runs 107 to 1,790, and the manuscript sits inside it: Pliny's Naturalis Historia is 107, Columella's agricultural manual is 129. At 20-token lines it is inside; at the matched 9-token definition it is 72 against a minimum of 77, a margin of four to five trigrams against a within-text window-to-window spread of up to 805. The hapax-share departure is withdrawn on the same evidence. The surviving claim is narrower and more useful: the manuscript repeats phrases at the level of a technical or natural-history register with a large vocabulary.

**The line-scoped state has a working model, and it contains no cipher.** Wave 4's arrangement machinery, with the boundary state surviving the line break at p = 0.10, reproduces the whole profile: within-line lift 1.66 against 1.72, cross-line 1.13 against 1.07, boundary MI 0.242 against 0.261, gallows at line starts 23.6 per cent against 6.0 interior, H2 1.923 against 1.931. The plain baseline gets the cross-line residual wrong in sign, which is wave 4's "a full reset over-corrects" reproduced on a model. Nothing in this model is a cipher.

**Every line-local cipher fails the inventory family, and the state cannot touch the letters that carry the laws.** Types go from 4,823 to 5,956 at two states and 8,773 at eight, because with 2,467 lines a word used twice almost surely falls in two states. Relabelling the onset collapses the gallows contrast from 4.2:1 to 1.07:1; relabelling the interior destroys the one entropy fact the corpus has, H2 rising to natural-language level; relabelling the final glyph destroys the six line-final endings. A state cipher also undershoots the manuscript's repetition by 7 to 50 times, as the genre result predicted it should.

**What survives as a cipher** is only a homophonic word-level cipher with a few extra forms for frequent types and a line-local choice rule. Nothing here excludes it, and nothing here can see it: the sandhi comes free from the arrangement machinery and the repetition is now a genre effect. It is reported as unfalsifiable by these instruments, the way wave 6 reports the copyist.

**One law failure is now on the record.** The baseline machinery gives the six line-final endings at -am 0.47 and -om 0.15 against 0.80 and 0.87, the largest unreported failure in the branch. Freeing the last word's draw from the boundary condition lifts them to 0.54/0.48/0.52 and costs boundary MI and line filling; removing the last-word length mask instead improves line filling and barely moves the endings.

Nothing in this wave identifies the manuscript's language, meaning or mechanism.
