# Lane: generator and nulls

Question this lane owns: can a small mechanism reproduce the manuscript's statistics,
and which statistics still separate it from the real text?

## What you inherit

- `origin/Instinct` `labs/instinct/generator/`: 13 rounds, `FINAL_REPORT.md`, the
  round-11 and round-13 synthetic corpora, 13 metric files. **The generator's code is
  not in the repository** (`gen/corpus.py`, `gen/gen2.py`, `gen/final.py` and four more
  are named in the report and absent). Rebuilding it from the report is part of this
  lane's work, and the rebuilt version is what makes `EXP-44` possible.
- `origin/gemini-neon` `labs/antigravity/scripts/run_round11_experiments.py` and
  `run_round12_experiments.py`: the plaintext-driven 5-axiom family, its 15- and
  18-feature AUC, and the two-class harmony matrix you are asked to merge in.

## What to produce

`results/EXP-44.json` in the envelope from `labs/instinct-two/README.md`, with the
pre-registered thresholds written **before** the first run: both AUC protocols, both
feature sets, the seed band, and the stopping rule.

Target: 15-feature AUC below 0.65 on both protocols, boundary MI at or above 0.24,
line-fill at or below -0.18, types within 3% of 4,810. A round that fails and says why
counts as a finished experiment.

## Interface notes

- Use `metrics.corpus_metrics()` for the scorecard so your synthetic corpus and the
  real text are measured by the same code path.
- Use `stats.held_out_group_auc()`; do not re-implement the classifier.
- Control plaintexts come from `corpora.words()`, never from a live fetch inside the
  experiment.
- Report `MPD_char` and `MPD_glyph` separately; the earlier labs compared one against
  the other's other.
