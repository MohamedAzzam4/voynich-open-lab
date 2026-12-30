# Independent certification batch

Transcript-recovered from verifier `agent-01MB2G5GA78ENZWNZ6YHJZEBGS`, sent 2026-12-30 07:37:25 and 07:41:16 CET. Follow-up scope and witness-identity checks were sent at 07:43:31 and 07:46:55 CET.

## Results reproduced independently

| Claim | Independent check | Boundary |
|---|---|---|
| Local self-similarity | The verifier found a Voynich nearest-of-five distance-one rate of 12.7% against a 7.9% shuffled null, close in direction to the original lane. | Reference languages need their own nulls; raw rates alone are misleading. |
| Timm-style generator falsification | The supplied implementation's grid reproduced its reference row. Near1 bottoms at 0.322 with only 619 types, is about 0.87 near the real vocabulary size, and sandhi contrast tops out at 0.059 versus 0.369 for the reference. | This certifies the supplied Timm-style implementation, not exact identity with Timm's published algorithm. |
| Repeated 4-grams | Full-scope counts are 19, 16, 18, and 16 for ZL3b, IT2a, RF1b-e, and VT0e. Running-text counts are 0-2 after excluding the f57v band line. | IT2a and VT0e are one underlying transcription. Do not state that running text has exactly zero repeats. |
| Register-sandhi relation | Partial rank correlation remains positive after controlling for page length, including +0.311, p=0.010 at the 67-page threshold. | The largest-page subset weakens and is not significant. The withdrawn boundary-MI relation is not a substitute. |
| f57v coverage | The verifier found 44.7% of corpus glyph mass outside the ring's standard glyph set and 11.0% of body words spellable from that set. | The first run's figures differed slightly. Coverage remains the decisive limitation. |
| Line-final endings | The six ending probabilities matched the original report to three decimals. | The proposed line-final/sandhi rank correlation was not supported. |
| Cross-line -y/qo | Scope A gives 13.04-13.09% among P/C/R same-folio line transitions whose preceding word ends in -y. Scope B gives 3.84-4.00% of all transitions, or 38.79-39.17% conditional on a qo-starting next word. | The two scopes use different denominators. Their within-to-cross reductions are about 1.95x and 1.86x, respectively. |
| Witness independence | The cleaned IT2a and VT0e word lists match at all 5,196 shared loci. | The sweep covers three independent transcriptions, not four. |

## Certification language

The generator result is a strong falsification of the tested copy-and-edit implementation. It is not a claim that every possible model inspired by Timm has been tested. The f57v and f1r results are bounded by the available transcriptions and key mappings. The measured properties are descriptive features of the transcribed text, not a decipherment.

The correction history is part of the result: length confounding removed the claimed register-boundary-MI association; matched scope corrected the 4-gram comparison; the f57v band is excluded from running-text counts; the cross-line rates now carry explicit denominators; and duplicate IVTFF encodings are treated as one witness.
