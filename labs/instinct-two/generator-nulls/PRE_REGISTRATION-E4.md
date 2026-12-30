# Pre-registration — E4, repeat-preserving topic null (EXP-60)

Committed before the run. Written 30 December 2026, 08:52 CET.

## Why

E3's ExMI used a global shuffle as its null, which destroys the within-page repeat
structure at the same time as the page association. The N1 page-oracle result (EXP-44,
AUC 1.000) showed that i.i.d. resampling destroys far more than topic, so the shuffle
null cannot separate "page association" from "repeat structure". This round builds the
null that separates them.

## The null (frozen)

**Frequency-profile-preserving label swap.** For a pair of pages A and B, group each
page's word types by their within-page count. For every count class present in both
pages, randomly permute the word labels between A and B (all occurrences of a word move
together). This keeps every page's count profile exactly — so hapax share, adjacent
repeat rate, top-10 share and the within-page frequency spread are unchanged — and
destroys which word sits on which page. Applied over 30 random page pairs drawn with a
fixed seed list (1–5 for the five null corpora).

## Statistic (frozen)

`ExMI` exactly as in `e3.py` (`excess_topic_mi_fast`, 5,000 shuffles, seed 11).

## Decision rule (frozen)

- `D_real = ExMI(real) − ExMI(generator)`. `D_null = ExMI(real) − ExMI(null corpora)`.
- **Repeat structure explains the residue** if `ExMI(null) ≥ ExMI(real) − 0.02`: the real
  page association is no larger than what frequency-profile scrambling produces.
- **Page association survives** if `ExMI(real) − ExMI(null) ≥ +0.05` with the null
  spread (2 sd over the five null corpora) below that margin: the real text carries page
  association that repeat structure alone does not produce.
- Otherwise INCONCLUSIVE, with the numbers reported.
- This test says nothing about meaning by itself: a surviving association is content *or*
  an unmodelled arrangement mechanism. It only decides whether the E3 residue is an
  artefact of repeat structure.

## Seeds

Null corpora: derived from the real corpus with swap seeds 1–5. Generator corpora: the
E3 setting on seeds 41–43 (already measured: 0.1818, 0.2055, 0.2794).
