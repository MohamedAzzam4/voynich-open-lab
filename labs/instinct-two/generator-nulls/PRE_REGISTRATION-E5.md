# Pre-registration — E5, section-classifier cross-test (EXP-61)

Committed before the run. Written 30 December 2026, 08:52 CET.

## Why

E3's ExMI comparison could not be run cleanly because the generator misses the line-fill
gate. This route does not use that gate: a generator cannot manufacture section
separation it was never given, so a classifier trained only on synthetic pages and tested
on real pages, and the reverse, is evidence about content in the real text.

## Design (frozen)

- **Sections**: the four the brief names — herbal, balneological, recipes (pharmaceutical),
  zodiac (astronomical). Taken from the page comments in `ZL3b-n.txt`; pages whose section
  is not one of the four are excluded from both sides.
- **Features**: the 15 Protocol A page features from `auc.py` (identical function for both
  corpora).
- **Classifier**: multinomial logistic regression, one-vs-rest, L2 = 1.0, 600 steps,
  features standardized on the training corpus only.
- **Directions**: train on synthetic (seed 41), test on real; train on real, test on
  synthetic; and both trained on half of each corpus, tested on the other half as a
  within-corpus ceiling.
- **Baselines**: (a) the majority-section rate of the test set; (b) a label-permutation
  null, 200 draws, seed 11, which gives the accuracy a classifier reaches when the section
  labels carry no information.

## Decision rule (frozen)

- **Content reading supported** if synthetic→real accuracy exceeds the permutation null by
  ≥ 10 points and exceeds the majority baseline by ≥ 5 points, and the reverse direction
  agrees within 5 points.
- **No content reading** if synthetic→real sits inside the permutation null's 95 % band.
- Otherwise INCONCLUSIVE, with all four accuracies reported.
- If the section labels cannot be recovered from `ZL3b-n.txt` page comments for at least
  three of the four sections, the experiment is reported as not runnable and why.

## Seeds

Classifier fits are deterministic; the permutation null uses seed 11 with 200 draws.
Synthetic side: the E3 setting on seed 41, token counts matched to the real pages.
