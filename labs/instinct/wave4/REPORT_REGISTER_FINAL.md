# Register arc, final: per-unit lexicon wins, and a baseline correction

Date: 2026-12-30.

## Verdict (closed 11:14)

**Shipped corpus: `SYNTH_SECHAND_ZL3b-n.txt`** - the section x hand per-unit lexicon version, pooled manuscript-level line widths, per-unit register held across folios.

Head-to-head against `SYNTH_INTEG_FINAL_ZL3b-n.txt` (INTEG1 with pooled widths), verifier's paired quire-held-out protocol:

| corpus | B-side AUC | A-side AUC |
|---|---|---|
| SECHAND | **0.879** | **0.796** |
| INTEG_FINAL | 0.927 | 0.962 |

INTEG_FINAL lost on both registers and by far more than seed noise. Cause: the pooled-width change broke per-page H2, overshooting by about +0.16 bit, which alone gives a single-feature AUC of 0.810. The per-unit `repeat_mult` / `dom_boost` calibration it carried is therefore **untested on its own** - it may be worth keeping if applied without the width change. That is a documented future improvement, not outstanding work.

## Standing caveat, stated plainly

This corpus is the best **structural** description of the manuscript the generator produced: it reproduces the register occupancy (51/8/41 manuscript, 51/7/42 verifier, 53/9/38 generated) and the section-level register-sandhi correlation (+0.881 manuscript, +0.900 verifier, +0.815 generated). It is **not** the least detectable corpus. That remains the dedicated Currier B fit at **0.726** (0.719 on the six-feature set). Structural fidelity and indistinguishability are two different achievements, and the register arc bought the first at a cost to the second.

## Correction first## Correction first

My previous three reports compared mixed A+B corpora against `REAL_PINNED`, which is **Currier B prose only**. That made the per-unit-lexicon version look like it inflated the inventory (6449 types against 4810) and depressed TTR. Both numbers were against the wrong baseline. Measured against the real **A+B** corpus the same version gives 6449 types against 7070, TTR 0.189 against 0.202. The conclusion I reported - "the shared lexicon fixed the inventory problem" - was backwards. Corrected table below.

## Correct baseline (real A+B, all prose) vs the three versions

| metric | real A+B | section x hand lexicon | section lexicon | shared lexicon |
|---|---|---|---|---|
| tokens | 34963 | 34088 | 34866 | 33395 |
| types | 7070 | 6449 | 6500 | 4489 |
| ttr | 0.2022 | 0.1892 | 0.1864 | 0.1344 |
| mean_word_len | 4.9890 | 4.9900 | 4.9080 | 5.1650 |
| H1 | 3.8654 | 3.8588 | 3.8670 | 3.8681 |
| H2 | 2.0694 | 2.1049 | 2.0934 | 2.1010 |
| IoC | 0.0766 | 0.0772 | 0.0765 | 0.0770 |
| MPD_corpus | 0.7895 | 0.8000 | 0.8009 | 0.8149 |
| MPD_page | 0.4671 | 0.4504 | 0.4425 | 0.3980 |
| boundary_MI | 0.1947 | 0.1808 | 0.1782 | 0.2098 |
| y_before_qo_pct | 72.6700 | 72.9700 | 69.8800 | 77.4500 |
| y_before_o_pct | 35.4100 | 34.0700 | 32.5700 | 36.4300 |
| lag1_repeat_pct | 0.9370 | 0.7510 | 0.8260 | 0.9470 |
| page_H2_sd | 0.1513 | 0.1572 | 0.1627 | 0.1727 |
| page_max_count | 7.9950 | 8.7839 | 9.4150 | 7.5930 |
| page_dom_variety | 0.2520 | 0.2460 | 0.3250 | 0.2160 |
| page_letter_tvd | 0.1572 | 0.1558 | 0.1484 | 0.1356 |
| h1_gap | 0.1235 | 0.1095 | 0.1105 | 0.0862 |
| glyph_variety | 0.9161 | 0.9105 | 0.9125 | 0.9073 |
| q_share | 15.2000 | 14.1900 | 14.0900 | 16.8100 |
| hapax_share | 0.6812 | 0.6461 | 0.6454 | 0.2822 |

## Register structure

| version | occupancy low/mid/high | section rho | page rho | types |
|---|---|---|---|---|
| manuscript | 51/8/41 | +0.881 | +0.233 | 7070 |
| section x hand lexicon | 53/9/38 | +0.815 | +0.124 | 6449 |
| section lexicon | 25/45/30 | +0.745 | +0.340 | 6500 |
| shared lexicon, per-unit gain | 41/18/41 | +0.789 | +0.266 | 4489 |

## Why the per-unit lexicon is the right structure

Vocabulary overlap between the two registers: A has 3243 prose types, B has 4810, union 6953, and the overlap is **1100 types - 15.8% of the union** (2143 A-only, 3710 B-only).

That number needs a control before it means anything, because two halves of the *same* register do not share their whole vocabulary either. Splitting each register's folios in half twenty times and recomputing the same measure: within-A half-split overlap averages **22.7%**, within-B **24.1%**. So A-B overlap at 15.8% is about **0.68 of the within-register baseline** - lower, but not a different order of thing.

The correct reading is therefore narrower than the one I first wrote: **the registers select different vocabulary from one system.** They do not draw on separate lexicons. A per-unit lexicon is a working approximation that reproduces the manuscript's inventory and register structure, not a claim that A and B were built from disjoint word lists. The shared-lexicon version fails for a different and simpler reason - one pooled vocabulary cannot produce 7070 types at all (it yields 4489), whatever the register settings.

## Verifier confirmations (added 10:59)

The independent verifier reproduced the register structure: occupancy **51/7/42** against my 51/8/41, and section rho **+0.900** against my +0.881. It also ran the vocabulary control described above, which is where the correction to the wording comes from. The winner corpus is now in held-out classification; that score is still outstanding.

## What the winning version still misses

- Lag-1 word repetition 0.751 against 0.937. The per-unit models each see fewer tokens, so the sandhi/repetition loop has less material to close on. This is the one statistic that got worse as the model got structurally right.
- Glyph variety 0.9105 against 0.9161 and H1 gap 0.110 against 0.124, both slightly under, the same direction as every multi-model version.
- Boundary MI 0.181 against 0.195, page max count 8.78 against 8.00 (slightly over).

Everything else sits within the seed band: H1, H2, IoC, both MPDs, the sandhi conditional and its cross-line collapse, page letter TVD (0.1558 against 0.1572), dominant-word variety, q- share, hapax share, tokens, mean word length.

## Files

`SYNTH_SECHAND_ZL3b-n.txt` (winner), `METRICS_SECHAND.json`, `SYNTH_SECMODEL_ZL3b-n.txt`, `SYNTH_SHAREDREG_ZL3b-n.txt`, `METRICS_SHAREDREG2.json`, `AB_BASELINE.json` (all four columns above), `VOCAB_OVERLAP.json`, `VOCAB_OVERLAP_CONTROL.json` (half-split controls).

## Standing caveat for the repo

Any metric table for a mixed A+B corpus must use the A+B real column (`AB_BASELINE.json`), not `REAL_PINNED.json`, which is B-only. Three of my reports mixed them; this one fixes it.
