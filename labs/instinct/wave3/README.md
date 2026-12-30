# Voynich open lab, wave 3

This folder records the third analysis wave. It combines transcript-recovered findings with the supplied scripts and JSON outputs. It is a report of measurements and falsifications, not a decipherment.

## Findings

- A tested Timm-style copy-and-edit generator fails to reproduce the joint pattern of local similarity, sandhi, and repeated four-word sequences. An independent run of the supplied implementation confirmed the grid result. This does not certify that the implementation is identical to Timm's published procedure.
- Coverage rules out the f57v ring as a substitution key for the running text. Depending on the parse, about 45-46% of corpus glyph mass is outside its standard glyph set, and only about 9-11% of body word tokens are spellable from that set alone.
- The corrected comparison supports 8/8 measured laws across three independent transcription witnesses: ZL3b, RF1b-e, and the single underlying witness represented by IT2a and VT0e. The two latter files have identical cleaned word lists at all 5,196 shared loci.
- Six endings are repeatedly enriched at line ends: -am, -ry, -om, -ly, -an, and -ls. The verifier matched their line-final rates to three decimals. This pattern is distinct from the within-line sandhi system.
- The association between the -edy register and sandhi strength remains positive after controlling for page length. The independent verifier's conservative result is partial rho +0.311, p=0.010 on 67 pages. It weakens on the strictest large-page subset, so that is the appropriate strength to report.

## Corrections kept with the result

The first robustness summary called the repeated-4-gram result a 7/8 law and compared counts that did not use the same scope. The larger counts came from the f57v single-glyph band being treated as a text line. After excluding that line with the same rule across files, the running-text counts are 0-2 repeated 4-gram types. Full-scope counts are 19, 16, 18, and 16 for ZL3b, IT2a, RF1b-e, and VT0e. IT2a and VT0e are the same underlying transcription, not separate witnesses. The corrected conclusion is 8/8 robust categories across three independent witnesses, not a claim of literal zero repetition.

The previously unqualified 13.1% cross-line value is kept only with its Scope A definition: P/C/R loci, within folio, among line-to-line pairs whose preceding word ends in -y. Under that definition the verifier found 13.04-13.09% across the four files. Scope B uses all loci and includes folio boundaries: the -y to qo- rate is 3.88-4.00% of all transitions, and 38.79-39.17% conditional on the next word beginning with qo-. Both scope-specific within-to-cross comparisons are about a 2x drop, not 2.6x.

A page-level boundary-MI versus -edy correlation was withdrawn. Raw MI and shuffle-corrected MI give different signs and both track page length. The evidence does not establish a register-MI link. The register-sandhi relationship is the surviving length-controlled result.

The first sandhi summary reported a 30-fold probability range by mixing suffix definitions. Using a single ends-with definition, the corrected range is 0.047 to 0.394, or about 8.4-fold.

## Scope and limits

The file comparison covers IT2a, ZL3b, RF1b-e, and VT0e. IT2a and VT0e are two IVTFF encodings of the same cleaned witness, so the evidence is from three independent transcriptions. CD2a and FG2a use non-EVA alphabets, and GC2a uses a different alphabet, so their values are not compared without a mapping.

The scripts and JSON files are preserved from the supplied bundles. They were not executed during this packaging pass. Some scripts import helper modules or expect transcription files that are not included in these bundles, so the artifacts are not a standalone reproduction environment. The compressed input archives are intentionally not committed.

Nothing in this wave identifies the manuscript's language, meaning, or mechanism. It records which measured patterns survive independent checks and which earlier claims needed correction.

## Contents

- `reports/01-timm-copying-register-sandhi.md`: local similarity, the Timm-style generator test, sandhi, register continuity, and MI corrections.
- `reports/02-key-tests-and-transcription-robustness.md`: f57v coverage, f1r limits, and the corrected transcription sweep.
- `reports/03-line-final-endings.md`: the six-ending set and the failed line-final/sandhi unification.
- `reports/04-independent-certification.md`: verifier results and scope caveats.
- `code/`: supplied Python scripts, grouped by analysis.
- `data/`: supplied JSON outputs, grouped by analysis.

All transcript-recovered reports identify their source agent and send time in CET.
