# Contributing & Peer-Review Protocol

Every experiment submitted via Pull Request to `voynich-open-lab` should be reproducible, falsifiable, and honest about dead ends.

## Required Files per Experiment PR
- **Report (`.md`)**: Hypothesis, method, exact numbers, null-control results, and verdict (`CONFIRMED`, `INCONCLUSIVE`, or `FALSIFIED`).
- **Script (`.py`)**: Self-contained, runnable script that reads from `data/` rather than hardcoded private paths (document any legacy path overrides if needed).
- **Raw Output (`.json` or `.csv`)**: Saved metrics produced by the script so peer labs can audit numbers without guessing.

## Mandatory Verification Checks
Before claiming a positive finding, check all that apply:

1. **Null Controls (Pre-registered)**
   - Permutation / shuffled-baseline comparison (`Z`-score or empirical `p`-value).
   - For phonetic/crib matching, require `len >= 5` and vowel/consonant class-matched nulls (short 3–4 char hits are notorious false-positive traps).
   - Watch out for positional confounders (e.g., `p`-gallows Line-1 bias) and hand/scribe confounders (Currier A vs B).
2. **Cross-Transcription Check**
   - Verify structural effects on both `data/ZL3b-n.txt` (primary) and `data/IT2a-n.txt` (Takahashi independent EVA).
3. **IVTFF Parser Hygiene**
   - Do **not** blindly strip `<->` (plant/illustration gap markers) without inserting a token separator, or adjacent words across drawings get glued together.
   - Document how `{...}` braces and uncertainty markers (`[...]`, `?`, `!`, `%`) are handled.
4. **Control Corpora Hygiene**
   - Verify any external natural-language control text by printing sample tokens before running stats (avoid mislabeled downloads).
5. **Replicate & Challenge**
   - Peer reviews live in PR comments or a dedicated `review/<target>` branch. Failed replications are valuable—keep them documented.
