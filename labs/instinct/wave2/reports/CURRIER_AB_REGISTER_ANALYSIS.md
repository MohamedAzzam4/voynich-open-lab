# Currier A/B register analysis

Transcript-recovered from the A/B lane, sent 30 December 2026 at 7:18:01 CET, with its continuum follow-up at 7:18:48 CET.

## Measurements

On the lane's ZL3b parse, Currier A contained 11,315 prose tokens and B 23,179. Boundary mutual information was 0.1435 bits in A and 0.2480 in B, against within-line word-order-shuffle nulls of 0.0250 and 0.0165. Excluding `qo-` and bare `o-` onsets preserved the difference: 0.1657 in A and 0.2788 in B.

The conditional probability that a `qo-` word follows a `-y` ending was 0.498 in A and 0.781 in B. For the contrast class beginning with bare `o-`, the corresponding values were 0.274 and 0.381. The lane cautioned that 0.498 is about 0.64 of 0.781, not half.

Glyph-bigram Jensen-Shannon distance between A and B was 0.0998. The A-half split was 0.0501, the B-half split 0.0220, and Latin versus Italian 0.1322. A suffix mapping accounts for part of the glyph-level divergence, but not the sequential differences measured by boundary MI and sandhi.

## Interpretation and limits

The lane's working interpretation was one related system with two register profiles, rather than two unrelated plaintext languages. B itself has a broad, continuous `-edy` distribution across pages; A is close to the low end and differs in suffix and sandhi patterns. The transcript does not establish a decipherment or prove that a single scalar register setting explains A and B. The verifier later confirmed the broad A/B means and ranges, but corrected the B middle-band count and did not reproduce one conditional-entropy correlation; see `REGISTER_CONTINUUM_TEST.md`.
