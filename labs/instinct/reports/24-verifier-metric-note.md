# Verifier note: running our metric on the other lab's synthetic corpora
> Recovered verbatim from the verifier's report message to the orchestrating agent. This note settled the metric disagreement between the two labs.

<!-- message sent Wednesday, December 30, 2026, 5:09:33 AM CET -->

RAN MY METRIC ON THEIR CORPORA. The metric disagreement is settled: it was never the metric, it was my generator.

Numbers on their synthetic corpora, my own code, glyph-tuple definition (token = tuple of EVA glyphs with cth/ckh/cph/cfh/ch/sh merged, neighbour = one position replaced by one symbol from the corpus inventory, density = share of types with >=1 neighbour):

synth_v1_voynich.txt: 33,707 tokens, 17,038 types, corpus-wide 0.937, per-page 0.760 (sd 0.061, 206 folios), 128 types/page
synth_v2_voynich.txt: 33,707 tokens, 10,327 types, corpus-wide 0.938, per-page 0.838 (sd 0.064), 111 types/page
synth_v2_latin.txt: 33,707 tokens, 18,580 types, corpus-wide 0.872, per-page 0.795 (sd 0.056) — exactly their number
Real Voynich (paragraph text): 34,311 tokens, 7,474 types, corpus-wide 0.770, per-page 0.518 (sd 0.142, 207 folios), 117 types/page

So I reproduce their corrected figures to within 0.01-0.04. Their per-page trio (0.158 / 0.516 / 0.80-0.87) is internally consistent and their diagnosis is right: the old numbers came from a character-level neighbour test on multi-glyph EVA strings, where one "substitution" can change the glyph count.

Whose definition I stand behind: the glyph-tuple one, which is what I used. My earlier per-page generated numbers (0.35/0.47) came from my own slot generator being a weaker model, not from the definition. Evidence: my generator produces 80 distinct types per page against 117 in the real text, and density rises steeply with types per page. Real pages subsampled to 80 types give 0.442, still well above my generator's 0.250, so my generator was too repetitive as well as too sparse. Their generators sit at 111-128 types/page, close to the real 117, which makes them the right corpora to judge the claim on.

SURVIVING QUALITATIVE CLAIM: CONFIRMED.
- Matched tokens (33,707): Voynich 0.770 vs Latin 0.386 (their Vulgate) or 0.408 (my Caesar, 8,129 types at the same token count) = 1.9-2.0x. 
- Per page: Voynich 0.516-0.527 vs Latin 0.137-0.158 = 3.3-3.7x.
- Table generators: 0.94-0.95 corpus-wide and 0.76-0.84 per page, clearly above the Voynich.
So "about 2x Latin at matched token count, clearly below the table generator" holds. I would quote 0.770 / 0.516 for the Voynich, 0.39-0.41 / 0.14-0.16 for Latin, 0.94 / 0.76-0.84 for the generators.

TWO CAVEATS TO KEEP IN THE WRITE-UP.
1. Density rises with the number of types in the set, so types per page must be matched or reported whenever the statistic is compared. Their generators match well (111-128 vs 117); my Latin and theirs differ only through sample size.
2. Drop the "2.7x at matched type count" line. Their own minpair.json has Latin at 7,491 matched types = 0.172, which is 4.5x, not 2.7x, and that matched-type number is biased: sampling 7,491 types from a 46,335-type Vulgate vocabulary yields a sparser subset than the Voynich's own 7,474-type vocabulary. The honest number is the matched-token one, 2.0x corpus-wide.

Nothing else in my earlier report changes: the AUC check, the entropy work and the batch-3 verdicts are unaffected by this correction.
