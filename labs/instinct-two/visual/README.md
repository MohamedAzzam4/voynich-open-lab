# Lane: visual

Question this lane owns: what do the pages themselves show, and which visual claims
survive a second look?

## What you inherit

- `origin/gemini-neon` `EXP-39`: red versus hollow marginal stars in Quire 20 (all
  seven within-page features null, called decorative), comet-tail stars (null), and
  page-level red density (rank 13 of 720 bifolio bijections, p = 0.033). The
  within-page half **cannot be re-run from the repository**: the script reads the
  59 MB Beinecke PDF from a hardcoded Windows path. That is `EXP-47`.
- `EXP-35B` on `f49v`: a 26-glyph period-7 column in original ink beside a later
  European numeral column, Lag-7 = 36.84% against 7.76% (p = 0.0001), with line-text
  coupling failing Bonferroni. Re-check it on the images.
- The 40 `Lc` jar labels and the 210 `Lf` root labels (`labs/instinct/data/*.csv`), and
  the two labs' disagreement about how isolated the jar labels are. That is `EXP-48`.

## Interface notes

- The PDF is not in the repository and must not be committed. Put a fetch script and a
  sha256 in `corpora/corpora.lock.json` through the coordinator, and cache the PDF
  under `labs/instinct-two/corpora/cache/` (gitignored).
- Text numbers you quote come from `lib.metrics`; do not compute your own sandhi or
  MPD for a visual report.
- Every visual claim needs the crop committed under `exhibits/` and named in the report,
  so a reader can check the pixels rather than the prose.
