# Wave 5

Two lanes, 30 December 2026, each with its own report, runnable script and raw JSON.

| Lane | Folder | Question |
| --- | --- | --- |
| A | [reuse/](reuse/README.md) | What is the repeated-phrase excess, and can a generator close it? |
| B | [discriminator/](discriminator/README.md) | Does the per-page test measure what the branch has been reading into it? |

## What wave 5 changes

**The branch's discriminator has been read against an uncalibrated floor.** A second transcription of the same manuscript, IT2a, scores 0.737 on the per-page test. The tuned R11 generator scores 0.597 and the untuned rule generator 0.675. The 0.493 floor the branch quotes is a split-half of the real corpus, and it sits 0.24 AUC below the transcription floor, which is the floor the question actually needed. A test that scores a second transcription of the same text below a generator is not measuring forgery.

**A corpus-level test does separate them.** Thirteen corpus-level features, with the null taken from a real corpus pair (the second transcription, and 40 split-halves of the real corpus at full size): the transcription control passes 0 of 13, every generator fails between 3 and 11 of 13. It also sees the defect the per-page test structurally cannot, the held-out rule generator running 18.1 per cent short of the type inventory while sitting only 0.054 above the per-page floor. Rounds re-scored in metric space: no verdict flips, all twelve stay rejected, but the ranking changes, and R3 turns out closer on the type count than R11.

**The repeated trigrams are a stock of formulae, not copying, and closing the gap makes the text easier to tell apart.** The 110 repeated trigram types are about a hundred short formulae built from the top of the frequency table (mean component rank 19.4 against 581), 91 per cent of them recurring across pages rather than within them. There is no phrase stock at all at four words (one type) or five (zero). Latin repeats far more heavily: 175-236 trigram types and 19-29 four-grams against Voynich's 110 and 1. And injecting the phrase stock into the generator raises its per-page AUC from 0.668 to 0.735, so the residual is not what that test sees.

## Housekeeping

`labs/instinct/generator/metrics/REAL_PINNED.json` carried the pre-correction minimal-pair values; it now carries 0.8196 and 0.6156, with the old file kept beside it as `REAL_PINNED.precorrection.json` and the diff in `discriminator/REAL_PINNED.diff`. Its `daiin` field is not wrong: 305 is the Currier B prose count. No script reads the file. Eight shipped metric files embed the same stale values, which are run records and were left alone.

Two runnability faults in wave 4 are fixed or worked around here: `wave4/generator/code/run_experiments.py` resolved its root one level too high and could not find the transcriptions, and the Latin control's source files were described as present but were not in the repository.

Nothing in this wave identifies the manuscript's language, meaning or mechanism.
