# Final integration attempt: B-side tuning on the per-unit skeleton

Date: 2026-12-30.

## Outcome in one line

I could not close the B regression. Three integration variants were built and none beats the plain section x hand corpus (`SYNTH_SECHAND`) on the profile; the lag-1 gap can be moved to target, but only by pushing the A side past its own target or by degrading H2, page MPD and hapax share.

## The three variants

**INTEG1 - per-unit calibration.** Each unit's `repeat_mult` and `dom_boost` solved from a two-point probe against that register's lag-1 and page-max targets. Result: pooled lag-1 1.006 (real 0.937), page max count 8.005 (real 7.995) - both land - but H2 2.145, page MPD 0.367, types 5304, hapax 0.403. B lag-1 1.054, A lag-1 0.859.

**INTEG2 - R11 point with B-side lifts.** B units get the R11 parameters with `repeat_mult` 1.9 and `dom_boost` 3.5. Result: B lag-1 0.865, pooled 0.838, but H2 2.229, page MPD 0.359, hapax 0.403, types 5806.

**INTEG3 - repeat_mult scaled uniformly** (1.25x, 1.45x, 1.7x on top of the plain skeleton). Pooled lag-1 moves 0.658 / 0.703 / 0.930, but B lag-1 only 0.523 / 0.630 / 0.682 - it never reaches 0.925 - while A lag-1 overshoots to 1.412 at 1.7x. Everything else degrades in the same direction as INTEG2.

## Also: one of the two documented fixes is harmful

Setting per-unit line widths (the second fix from the previous round) costs the profile rather than helping it. Same skeleton, same parameters:

| | pooled widths (sechand) | per-unit widths (INTEG3 base) |
|---|---|---|
| H2 | 2.105 | 2.211 |
| page MPD | 0.450 | 0.362 |
| types | 6449 | 5768 |
| hapax share | 0.646 | 0.403 |

Recommend dropping that fix. The width distribution is a manuscript-level property and per-unit width sets shrink the line-length variety each model sees.

## Why the B regression does not close

Lag-1 repetition is a **corpus-level** property: it comes from the sandhi loop re-selecting a word it just emitted, which needs a large shared distribution to fire at the observed rate. Splitting the vocabulary per unit gives each unit a smaller distribution, so the loop fires less often - and pushing `repeat_mult` up to compensate makes it fire in bursts on the small A units, which is why A overshoots while B stays under.

That is the same trade-off the B rounds hit from the other side, and it is the one thing a shared core would fix. It is ruled out by your decision, so this is where the integration stops: the per-unit skeleton holds the register structure and the A side, and it cannot hold the B-side indistinguishability numbers at the same time.

## Recommendation

Ship `SYNTH_SECHAND_ZL3b-n.txt` as the register-arc corpus, with the B-side lag-1 gap documented as its known residual and its cause stated (per-unit lexicons split the repetition loop). If the verifier wants to score an alternative, INTEG1 is the only one that hits both lag-1 and page max count, at the cost of H2 and page MPD; it is in `SYNTH_INTEG_ZL3b-n.txt`.

## Scoring caveat, stated up front

I could not run the verifier's paired quire-held-out protocol: `/workspace/voynich/sechand.py` is in their workspace, not mine, and I do not have its feature set or its pairing rule. Every number above is my own metric harness on B-only, A-only and pooled subsets, reported separately and never mixed. To get numbers directly comparable to 0.879 / 0.796, either send me `sechand.py` or have the verifier score `SYNTH_SECHAND_ZL3b-n.txt` and `SYNTH_INTEG_ZL3b-n.txt`.

## Files

`SYNTH_INTEG_ZL3b-n.txt` + `METRICS_INTEG.json` (INTEG1), `SYNTH_INTEG2_ZL3b-n.txt` + `METRICS_INTEG2.json` (INTEG2), `SYNTH_INTEG3_ZL3b-n.txt` + `METRICS_INTEG3.json` (INTEG3), `REAL_BY_REGISTER.json` (the B-only, A-only and pooled real columns used throughout).
