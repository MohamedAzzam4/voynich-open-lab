# Voynich open lab, wave 2

This folder records the second analysis wave. It keeps the source reports and verifier notes, including transcript-recovered summaries where the original lane had no standalone file.

## Findings

- **Meaning tests:** no reliable plant-name mapping or parallel passage was found. The name-list tests stayed at or near their nulls; the repeated phrase is a short formula, not evidence of shared meaning. See [meaning-layer scope](reports/SCOPE_MEANING_LAYER.md), [labels lane closing summary](reports/LABELS_LANE_CLOSING_SUMMARY.md), and [independent meaning verification](verification/MEANING_VERIFY.md).
- **Morphology:** productive word formation in prose is supported. Jar inscriptions use uncommon endings as a class-level pattern, but the absolute rates are definition-sensitive and do not establish a vessel-specific meaning or a within-page object link. See [jar morphology results](reports/JAR_MORPHOLOGY_RESULTS.md) and [morphology and labels verification](verification/MORPH_LABELS_VERIFY.md).
- **Line ends:** the independent check supports enrichment of uncommon-ending vocabulary at line ends, including after frequency matching. This is lexical choice at line boundaries, not a suffix changing position. The verifier found the aggregate effect, but not on every page or hand.
- **Currier A/B:** the analysis favors a related system with distinct register profiles. B has a continuous page-level `-edy` distribution; A is near its low end and differs in other measured patterns. The evidence does not reduce every A/B difference to one simple parameter. See [A/B analysis](reports/CURRIER_AB_REGISTER_ANALYSIS.md) and [register continuum test](reports/REGISTER_CONTINUUM_TEST.md).
- **Generator:** R11 remains the packaged corpus at AUC 0.726 / 0.719. R15 had no clear paired advantage; R16 matched the `-edy` tail but lost on the 15-feature test. The generator is parked at R11. See [generator closing note](reports/CLOSING_NOTE_GENERATOR.md), [R15 verdict](verification/R15_VERIFY.md), and [R16 verdict](verification/R16_VERIFY.md).

## Contents

- `reports/`: meaning scope, register and A/B analyses, R14-R16 reports, morphology and labels summaries, and the generator closeout.
- `verification/`: R13-R16 and meaning/morphology verification summaries.
- `data/`: JSON name, recipe, and metric data shipped with this wave.

All transcript-recovered reports name the source send time in their headers. They summarize the recorded result and preserve later corrections rather than treating earlier claims as final.
