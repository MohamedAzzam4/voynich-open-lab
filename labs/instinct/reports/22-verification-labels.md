# Label-to-image lane: independent verification

Parsed from ZL3b-n.txt directly. Label locus subtypes in IVTFF: Lc = container/jar, Lf = fragment, Ls = star, Lt = tube, Ln = nymph, Lz = zodiac, La/Lp/Lx = small classes.

Locus counts: Lc 40 (folios f88, f89, f99, f102), Lf 207 tokens / 196 types (f88-f102), Ls 86/85 (f67-f68), Lt 50/48 (f75-f84), Ln 61/57 (f75-f84), Lz 350/283 (f70-f73).

## Claim 1: jars are a distinct vocabulary

Share of distinct label types that also occur in running text (paragraph loci), and in any non-label locus:

| class | types | in paragraph | in any text | their number |
|---|---|---|---|---|
| Lc jar | 40 | 3 (7.5%) | 3 (7.5%) | 7.5% |
| Lf fragment | 196 | 101 (51.5%) | 103 (52.6%) | 52.3% |
| Ls star | 85 | 48 (56.5%) | 49 (57.6%) | 57.6% |
| Lt tube | 48 | 29 (60.4%) | 29 (60.4%) | 59.3% |
| Ln nymph | 57 | 45 (78.9%) | 46 (80.7%) | 80.3% |
| Lz zodiac | 283 | 142 (50.2%) | 152 (53.7%) | 53.2% |

Fisher exact, jar 3/40 vs fragment 101/196: p = 5.8e-8 (they report 4.5e-8). CONFIRMED.

Robustness against the folio confound: label class x folio inside pharma is strongly associated (chi2 38.0, dof 14, p=0.0005, Cramer V 0.39), because jars occur on only four folios. But shuffling the c/f labels inside each folio (2,000 permutations, counts per folio held fixed) gives observed overlap difference 0.461 against a null of 0.107 +/- 0.077, p < 0.0005. Per folio: f88r 33% vs 62%, f89 0-20% vs 45-58%, f99 0% vs 55-58%. So the jar vocabulary difference is not a folio effect.

## Claim 2: class-level alignment absent

NOT VERIFIABLE from ZL3b. The transcription carries only the page-level illustration code ($I), not per-item classes, so the pharma item-class permutation test (p=0.075) cannot be recomputed without the image catalogue. What the transcription does show is consistent with the claim's second half: label families are folio-clustered (above), so a pooled chi-square would be dominated by register.

## Claim 3: f99r and f99v jar strings

Transcription gives, exactly as claimed:
- f99r: okaradag, oparal, tsholdy, yteoldy
- f99v: okaramy, okoldody, darolaly, oralas
All 40 jar loci carry distinct strings, zero exact repeats. CONFIRMED at string level. Note the pairs share stems (okara-, oral-/opar-), so "not the same word" is true for exact strings only; they look like related forms.

## Claim 4: repeated fragment labels

196 types, 8 repeated types, 11 repeat events: okol x4, otoldy x3, okaiin x2, otaly x2, oky x2, chor x2, okeody x2, otoky x2.

Seven of the eight occur in running text, with frequencies okaiin 201, chor 196, oky 77, okol 61, okeody 24, otaly 9, otoldy 5. otoky does not occur in paragraph text at all (2 label occurrences and 1 other). So the count of 8 repeats is right, but "all high-frequency prose words" overstates: one of eight is not a prose word, and two more occur only 5-9 times.
