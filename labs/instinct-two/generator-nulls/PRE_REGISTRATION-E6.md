# Pre-registration — E6, cross-quire section classification with the generator as control (EXP-62)

Committed before the run. Written 30 December 2026, 08:56 CET.

## Question

E5 found that real pages separate by section at 0.878 within-corpus while the generator's
pages separate at 0.512. E5's transfer design could not use that. This test does: does the
real text's section structure survive a *held-out quire* split, by more than a
structure-free corpus achieves on the same split?

## Design (frozen)

- **Pages**: the 82 Currier B prose pages in the three recoverable sections (herbal 32,
  astronomical 31, balneological 19). Same set for both corpora.
- **Features**: the 15 Protocol A page features (`auc.feats_a`), standardized on the
  training folds only.
- **Classifier**: one-vs-rest logistic, L2 = 1.0, 600 steps, as in E5.
- **Split**: 5-fold **grouped by quire** (`folio number // 8`), so no page's quire is in
  both train and test. Predictions are pooled out-of-fold and accuracy is computed once on
  the pooled set.
- **Control**: the identical pipeline applied to the generator's pages (E3 setting, seed
  41, same folios and section labels). This is the no-section-structure control: the
  generator has no section channel, so its cross-quire accuracy is what 15 word-level
  features achieve without section structure.
- **Permutation null**: section labels shuffled across the 82 real pages, full cross-quire
  pipeline rerun, 200 draws, seed 11.
- **Confidence interval**: 1,000 bootstrap resamples of the 82 pages, recomputing the
  pooled out-of-fold accuracy from stored per-page predictions (accuracy CI), and the gap
  real − control (gap CI).

## Decision rule (frozen)

- **CONTENT READING SUPPORTED** if all three hold: (i) real cross-quire accuracy exceeds
  the permutation null's 95th percentile; (ii) the gap real − control is ≥ +0.15; (iii) the
  95 % bootstrap CI of the gap excludes 0.
- **NOT SUPPORTED** if the gap's CI includes 0, or the real accuracy is inside the
  permutation null's 95 % band.
- Otherwise INCONCLUSIVE, with every number reported.
- The control's own accuracy is reported even if it is high, and if the control reaches
  the real accuracy the verdict is NOT SUPPORTED regardless of the permutation null.

## What would make this test wrong

If the generator's pages inherit section structure through a channel I have not accounted
for — the page-level dominant-word draw and the per-page H2 fit both sample per page, and
neither knows the section — the control is not structure-free. The report states which
channels could leak and their measured contribution from the round-3 ablations.
