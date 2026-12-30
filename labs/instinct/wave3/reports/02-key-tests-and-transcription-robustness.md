# Key-like sequences and transcription robustness

Transcript-recovered from agent `agent-01MB2F7Y1WSCN3C3M2ABQVZ08H`, sent 2026-12-30 07:35:21, 07:38:47, 07:42:26, and 07:43:37 CET. The independent verifier's scope checks were sent at 07:43:31 and 07:46:55 CET.

## f57v coverage does not support a substitution key

The f57v ring was tested as a position-to-letter key. The decisive issue is coverage. In the original parse, the ring's standard glyph set omitted 46.3% of corpus glyph-token mass, including several common signs, and only 9.44% of body word tokens could be spelled using that set. The independent verifier's parse gave 44.7% missing glyph mass and 11.0% of body words spellable. Both estimates show that the ring's set does not cover the running text needed by a substitution key. The verifier also found one body occurrence of a glyph the first report had said never appeared, so that absence claim is not used here.

A position-ordered decode of the ring text scored -2.092 log10 per quadgram over 101 scoreable quadgrams. A shuffled order of the same glyphs had mean -2.481, and a coverage-matched random set had mean -2.558. The original order was near the upper tail of those nulls, but the best tested ordering of the same glyph set reached only -1.520, compared with -0.640 for real Latin on the same language model. The slight ordering result does not overcome the coverage failure. The ring could serve another role, but this test does not identify it.

The first run included the ring line in the material scored against its own proposed key. That run was discarded. The reported scores exclude that self-comparison.

## f1r is not testable from the available mapping

The right margin is described as a 24-row alphabet table, but no reachable machine-readable mapping supplies all 24 rows. Only three middle-column pairs are legible in the cited transcription. Those pairs have roughly compatible frequencies with their proposed Latin letters, but three observations have no useful statistical power. The partial decode covers 22 scoreable quadgrams, about 0.02% of positions, and falls at the 69th percentile of a three-glyph null. That is not a key test.

Several other key-like lists were compared by shared-glyph order. None has a supported common ordering, but the sample sizes are too small to rule out all possible relationships. The correct status of the 24-row f1r proposal is untestable until a fuller reading exists, not disproven by the three anchors.

## Transcription robustness

Four EVA files were compared: IT2a, ZL3b, RF1b-e, and VT0e. Their parsed token counts were 35,919, 36,950, 36,451, and 36,779. The verifier found that the cleaned word lists in IT2a and VT0e are identical at all 5,196 shared loci. They are two IVTFF encodings of one underlying transcription. The evidence therefore covers three independent witnesses: ZL3b, RF1b-e, and the IT2a/VT0e witness. CD2a and FG2a use non-EVA alphabets. GC2a uses a different alphabet and lacks comparable qo and ry strings without a mapping.

| Measured law | IT2a | ZL3b | RF1b-e | VT0e | Corrected reading |
|---|---:|---:|---:|---:|---|
| Boundary MI | 0.192 | 0.211 | 0.180 | 0.188 | Stable; within-line shuffled nulls 0.018-0.022 |
| Sandhi KL | 0.859 | 0.945 | 0.791 | 0.816 | Stable, about 19% spread |
| Within-line P(next qo- given prior -y) | 26.3% | 26.0% | 26.3% | 25.7% | Stable across files |
| Lag-1 self-repeat | 0.91% | 0.88% | 0.80% | 0.95% | Stable |
| Running-text repeated 4-grams | 2 | 1 | 0 | 2 | Stable after excluding the f57v band line |
| P(line-final given -am) | 73% | 72% | 72% | 72% | Stable |
| P(line-final given -ry) | 64% | 66% | 66% | 60% | Stable |
| P(line-final given -om) | 60% | 59% | 61% | 58% | Stable |
| P(line-final given -ly) | 41% | 40% | 41% | 38% | Stable |
| P(line-final given -an) | 39% | 38% | 39% | 37% | Stable |
| P(line-final given -ls) | 35% | 38% | 32% | 33% | Stable |
| Stems carrying at least 2 of 9 endings | 23.8% | 24.0% | 23.9% | 26.7% | Stable |
| Page share of e | 0.129 | 0.129 | 0.134 | 0.128 | Stable |
| Between-page SD of e share vs binomial SD | 0.041 vs 0.0096 | 0.042 vs 0.0096 | 0.041 vs 0.0098 | 0.043 vs 0.0098 | Stable, about 4.2x binomial |

The first summary called repeated four-grams a wobble because it compared different scopes. The larger full-scope counts included the f57v single-glyph band as if it were a text line. With that line excluded consistently, running text has 0-2 repeated four-gram types per file. The full-scope counts are 19, 16, 18, and 16 for ZL3b, IT2a, RF1b-e, and VT0e. The repeated sequences recur in the witnesses that contain them. This corrects the first verdict from 7/8 to 8/8 categories, but not to literal zero repetition.

## Cross-line measures use two different scopes

**Scope A** uses P/C/R loci within the same folio. Its denominator is the line-to-line transitions whose preceding word ends in -y. Under that definition, the share of those transitions followed by qo- is 13.04% in ZL3b, 13.09% in IT2a, 13.07% in RF1b-e, and 13.09% in VT0e. The within-to-cross drop is 1.95x.

**Scope B** includes all loci and folio boundaries. The -y to qo- transition is 3.88%, 4.00%, 3.84%, and 4.00% of all line transitions. Conditional on the next word beginning with qo-, the preceding word ends in -y in 39.02%, 39.17%, 38.79%, and 39.17% of cases. The within-to-cross drop is 1.86x. Both scope-specific comparisons support a roughly 2x reduction at line breaks. The scopes must not be merged into one percentage.

The first 13.1% value was not reproducible under the initial check because its denominator was unstated. The later verifier run reproduced it under Scope A; it is reported here only with that definition. The four files encode three independent underlying transcriptions, so the exact agreement of IT2a and VT0e is one witness, not two.

These measures describe transcription-level patterns. They do not establish that the patterns encode meaning or a particular linguistic mechanism.
