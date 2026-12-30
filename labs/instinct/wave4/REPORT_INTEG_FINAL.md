# INTEG1 with pooled manuscript-level line widths

Date: 2026-12-30. Corpus `SYNTH_INTEG_FINAL_ZL3b-n.txt` (INTEG1 regenerated without per-unit widths; named FINAL because `SYNTH_INTEG2` was already used for an earlier variant). Metrics `METRICS_INTEG_FINAL.json`.

The per-unit calibration is unchanged: `repeat_mult` and `dom_boost` solved per scribal unit from a two-point probe against that register's lag-1 and page-max targets. Only the width source changed, from per-unit to the pooled manuscript distribution.

## B-only, A-only and pooled, kept separate

| metric | B real | B gen | A real | A gen | pooled real | pooled gen |
|---|---|---|---|---|---|---|
| tokens | 23120 | 20008 | 11294 | 12961 | 34963 | 33738 |
| types | 4810 | 3963 | 3243 | 4598 | 7070 | 5820 |
| ttr | 0.2080 | 0.1981 | 0.2871 | 0.3548 | 0.2022 | 0.1725 |
| H2 | 1.9304 | 2.0848 | 2.1284 | 2.3010 | 2.0694 | 2.1817 |
| lag1_repeat_pct | 0.9250 | 1.1010 | 0.9760 | 1.0870 | 0.9370 | 1.0940 |
| page_max_count | 11.2561 | 11.0610 | 5.8947 | 6.0531 | 7.9950 | 8.0644 |
| page_dom_variety | 0.1340 | 0.3290 | 0.4120 | 0.2210 | 0.2520 | 0.2570 |
| MPD_page | 0.5411 | 0.4647 | 0.4252 | 0.3150 | 0.4671 | 0.3769 |
| boundary_MI | 0.2489 | 0.2281 | 0.1450 | 0.1949 | 0.1947 | 0.2086 |
| y_before_qo_pct | 78.0800 | 74.4400 | 49.6600 | 71.2000 | 72.6700 | 73.7000 |
| glyph_variety | 0.9174 | 0.9094 | 0.9145 | 0.9027 | 0.9161 | 0.9065 |
| q_share | 18.0100 | 16.8700 | 9.8800 | 9.6100 | 15.2000 | 13.9800 |
| page_H2_sd | 0.1257 | 0.1499 | 0.1643 | 0.1414 | 0.1513 | 0.1611 |
| h1_gap | 0.0676 | 0.0734 | 0.1226 | 0.0914 | 0.1235 | 0.0882 |
| hapax_share | 0.6809 | 0.4249 | 0.6901 | 0.6712 | 0.6812 | 0.4421 |
| IoC | 0.0767 | 0.0752 | 0.0816 | 0.0763 | 0.0766 | 0.0754 |
| MPD_corpus | 0.7815 | 0.7843 | 0.7638 | 0.7595 | 0.7895 | 0.8170 |
| mean_word_len | 5.0900 | 5.0970 | 4.7900 | 5.0080 | 4.9890 | 5.0600 |
| H1 | 3.8602 | 3.8867 | 3.8304 | 3.8817 | 3.8654 | 3.8875 |

## How it compares with SECHAND

| metric | SECHAND | INTEG_FINAL | real |
|---|---|---|---|
| pooled lag-1 | 0.751 | 1.094 | 0.937 |
| B lag-1 | 0.751 | 1.101 | 0.925 |
| pooled page max count | 8.78 | 8.06 | 8.00 |
| B page max count | 8.78 | 11.06 | 11.26 |
| pooled page dom variety | 0.246 | 0.257 | 0.252 |
| B page dom variety | 0.246 | 0.329 | 0.134 |
| pooled page MPD | 0.450 | 0.377 | 0.467 |
| pooled types | 6449 | 5820 | 7070 |
| pooled H2 | 2.105 | 2.182 | 2.069 |
| pooled hapax share | 0.646 | 0.442 | 0.681 |

Pooled widths helped page max count (8.78 -> 8.06 against a real 8.00) and pulled lag-1 from under target to over it (0.751 -> 1.094 against 0.937). It did not help page dominant-word variety on the B side, which went to 0.329 against a real 0.134 - the `dom_boost` calibration raised concentration per page but also rotated which word dominates, and the real corpus does the opposite.

On the profile alone SECHAND is still the better corpus. This one is being sent because it is the fair version of INTEG1 and because the verifier's B-side AUC is the number that decides, not my metric table.

## Files

`SYNTH_INTEG_FINAL_ZL3b-n.txt`, `METRICS_INTEG_FINAL.json`.
