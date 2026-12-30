# Voynich generator: closing note

Status: closed. The generator is parked at round 11 (`SYNTH11_B_ZL3b-n.txt`, params in `METRICS_R11.json`, code in `gen/`). It is the best-scoring corpus of the series under the held-out classifier: **AUC 0.726 on the 15-feature set, 0.719 on the 6-feature set** (0.5 = indistinguishable from real Currier B prose, 1.0 = trivially separable).

## What it is

A stem-constrained whole-word codebook generator, not a slot product. Real stems seed a vocabulary of whole words; each line is emitted word by word from a page-level distribution with four structural rules layered on:

1. **Boundary lift** (MI 0.234 bits) - the letter that ends a word biases the letter that starts the next.
2. **Intra-line sandhi** - `qo-` is licensed by a preceding `-y` (78.9% vs 37.8% after a bare `o-`); at a line start the licence weakens, which reproduces the cross-line collapse to 45.3%.
3. **Line filling** - each line gets a width budget drawn from the manuscript's own line-width distribution.
4. **Page sub-dialects** - a per-page letter mix (`letter_sd`), a per-page register draw (`regime_sd`), and page-dominant words.

Layout (folio ids, sections, quires, line counts) is copied from the manuscript. No word content is copied.

## Final table

| metric | real (Currier B prose, pinned parse) | SYNTH11 |
|---|---|---|
| tokens | 23120 | 22707 |
| types | 4810 | 4473 |
| hapax share | 0.6809 | 0.7188 |
| q- share % | 18.01 | 17.07 |
| top-10 share % | 14.70 | 15.81 |
| mean word length | 5.0900 | 5.0640 |
| H1 | 3.8602 | 3.8587 |
| H2 (word-internal) | 1.9304 | 1.9467 |
| H2 (boundary-inclusive) | 1.9892 | 2.0163 |
| IoC | 0.0767 | 0.0767 |
| MPD corpus | 0.7815 | 0.7847 |
| MPD page | 0.5411 | 0.5193 |
| boundary MI (bits) | 0.2489 | 0.2336 |
| -y before qo- % | 78.08 | 79.23 |
| -y before bare o- % | 38.04 | 36.84 |
| cross-line -y to qo- % | 45.28 | 45.34 |
| lag-1 repeat % | 0.9250 | 0.8750 |
| line-fill correlation | -0.2043 | -0.1270 |
| rep3 pairs | 110 | 82 |
| daiin count | 305 | 282 |
| page H2 mean | 1.7437 | 1.7906 |
| page H2 sd | 0.1257 | 0.1197 |
| page max count | 11.26 | 11.72 |
| page dominant-word variety | 0.1340 | 0.2050 |
| page letter TVD | 0.1202 | 0.1211 |
| H1 gap | 0.0676 | 0.0731 |
| glyph variety | 0.9174 | 0.9152 |

Minting rate: 549 types / 624 tokens (2.75%) absent from both ZL3b and IT2a, drawn from the manuscript's own rare-type pool plus stem recombination.

## What reproduces, and what does not

Reproduced: the entropy profile at both scales (H1, H2, and the word-internal to boundary-inclusive gap), IoC, corpus and page repetition structure, the sandhi conditional and its cross-line collapse, lag-1 word repetition, page-level letter dialects, and the register continuum (one continuous `-edy` distribution, no binary switch).

Not reproduced: line-fill correlation is too weak (-0.13 vs -0.20); page dominant-word variety runs high (0.205 vs 0.134) - real pages concentrate harder on a few words than the generator does; glyph variety sits just under target; and the page-level statistics do not separate pages as sharply as the real corpus does. That last one is the number the held-out classifier actually picks up.

## Why we stopped

Rounds 12-16 each fixed one target and cost another. R15 closed within-word glyph variety exactly (0.9173 vs 0.9174). R16 added a per-page draw on the `-edy` family alone and matched the register tail precisely (page share sd 0.0859 vs 0.0858, 15 pages above 0.25 vs 14) - and scored **worse**, 0.752. The verifier's read is that every extra per-page draw flattens the statistics that separate one page from another, which is exactly what the classifier is looking at. The generator was improving on my metric table while becoming easier to tell apart.

The obvious next step, if this line is ever reopened: condition the `-edy` (and other family) draws on the existing per-page variation instead of drawing them independently, so a page's register follows from its letter mix rather than being layered on top of it. That is a modelling change, not a tuning change, and it is where the returns stopped being worth further rounds.

## Rounds

`REPORT_ROUND*.md` in this directory holds each round's table and rationale; `FINAL_REPORT.md` covers the earlier packaging of SYNTH13 and should be read as superseded by this note on the choice of corpus.
