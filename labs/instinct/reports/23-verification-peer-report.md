# Verification of the peer lab's report

## 0. Correction of my own earlier verdict: I was wrong about daiin

The peer lab is right and I was wrong. My parser deleted IVTFF inline tags with a blanket regex, which deleted `<->` as well. The IVTFF 2.0 specification (voynich.nu/extra/sp_transcr.html and the IVTFF format document) says `<->` marks a drawing intrusion and "implies a certain word space"; the four allowed word separators are comma, period, `<->` and `<~>`. ZL3b contains 758 `<->` and 6 `<~>`, so my parse glued 758 word pairs.

Corrected parse of ZL3b (sha256 bf5b6d4a...):
- 38,982 tokens, 8,163 types, daiin 849 (848 if an apostrophe is treated as a word break)
- peer's table: 38,835 tokens, 8,104 types, daiin 848

The daiin count reproduces exactly. My token and type counts differ from theirs by 0.4% (brace and alternate-reading details), not in substance.

So: the original agent's 848 was correct; my 798 was an artefact. My earlier verdict "neither 848 nor 739 is a token count" is withdrawn. The 739 figure is still reproducible only with a parse that treats neither commas nor `<->` as separators (my old buggy parse gives 738), so it remains a parsing artefact.

What changes downstream, recomputed on the corrected parse:
- scale: 38.9k tokens, 8.1k types, daiin 848. Claim CONFIRMED.
- H1 3.880, H2 (space) 2.277, IoC (digraph-merged) 0.0813, IoC raw EVA 0.0766, Zipf -1.02/-1.11. Essentially unchanged.
- corpus MPD 0.815 (was 0.768), per-page 0.557 (was 0.527). Latin at matched tokens 0.408, so the ~2x ratio holds; generators 0.94 corpus-wide / 0.76-0.84 per-page, so "clearly below the generator" holds. Note the other lab's real-Voynich MPD (0.770/0.516) matches my buggy parse, so both labs' MPD figures were computed with the same `<->` bug and are about 0.045 low.
- substitution: best of 3 restarts on the corrected corpus 3.943 bits/sym vs Latin 2.777, gap 1.17 bits (was 1.05). Conclusion unchanged.
- labels: Lc 40 types, 3 in prose (7.5%); Lf 210 tokens/197 types, 104 in prose (52.8%); Fisher p = 4.1e-8. Unchanged.
- sections: unchanged in substance.

## 1. Target 1: within-line vs cross-line `prev=-y` before `qo-` vs `o-`

Currier B, ZL3b, my parse:
- within-line: qo- N=3,784, previous word ends in -y 78.01%; bare o- N=5,032, 37.70%
- cross-line (mid-paragraph continuation): qo- N=297, 44.78%; bare o- N=258, 38.76%

Peer: 78.12 / 38.08 within, 44.72 / 36.22 cross. CONFIRMED. The gap collapses from +40.3 points to +6.0 points across the line break, a 6.7x collapse (peer: 4.7x).

## 2. Target 2: boundary mutual information

I(last character of word i; first character of word i+1), Currier B paragraph text, n=20,676:
- real: 0.2484 bits (peer 0.2479)
- i.i.d. draws from the Currier B word distribution: 0.0096 bits (peer 0.0084)

CONFIRMED, essentially exact. The i.i.d. table cannot produce the boundary harmony.

## 3. Target 3: self-repeat of qo-...y vs qo-...n/r/l

Currier B, words with freq >= 40 starting with qo-:
- qo-...y: 9 words, 1,239 occurrences, 56 adjacent self-repeats = 4.52%
- qo-...n/r/l: 10 words, 1,192 occurrences, 12 = 1.01%
- ratio 4.49x (peer: 3.76% / 0.90%, 4.17x)

Individual counts match closely (qokeedy 18, qokedy 15 vs their 16, qokeey 12). CONFIRMED.

## 4. Target 4: shared-anchor A-to-B alignments

Herbal A (95 pages, 8,023 tokens) vs herbal B (32 pages, 3,476 tokens), top 45 shared anchors, cosine similarity over left/right neighbour vectors, four variants (window 1/2, min freq 5/10, 45/100 anchors):
- chol -> chedy: rank #1 in three of four variants (cosine 0.41-0.56). CONFIRMED.
- dol -> dal: dal ranks 25th, 27th, 54th and 60th for dol, cosine 0.11-0.14. dol's top match is chedy or qokedy. NOT REPRODUCED.
- qokchy -> qokedy: rank #1 in two variants. CONFIRMED.
- core words matching themselves (daiin #1, ol #1): not reproduced (daiin's top match is kar or chckhy, ol's is aiin).
- cthy -> chckhy: rank #2 at best. PARTIAL.

Verdict: PARTIALLY CONFIRMED. The -ol -> -edy half of the suffix shift is robust; the dol -> dal mapping and the "core words match themselves at rank 1" part are not reproducible under any variant I tried.

## 5. Target 5: jar-label prose-LM perplexity

Character bigram LM (add-0.1, word boundary markers), trained on Currier B prose and on all prose, evaluated on the 40 Lc labels and on length-matched prose:
- Lc labels: 7.17-7.97
- length-matched prose: 3.43-3.70
- ratio 2.1-2.2x (peer: 9.10 vs 4.10, ratio 2.22)

The ratio is CONFIRMED; the absolute values differ because of LM details (they report 9.10/4.10, I get 7.2-8.0/3.4-3.7).

Also confirmed: exactly 35 of the 40 Lc loci carry no uncertainty marker (?, [, {) in ZL3b, matching their "35/40 certain". 37 of 40 never occur in prose (92.5%, peer "90%").

## 6. Impossible or overstated numbers

- "Identical to 2 decimal places" across transcriptions: REFUTED as stated. On IT2a-n.txt (version 2a of 02/02/2023, 342,104 bytes; 37,886 tokens, 8,078 types, daiin 864) with the ZL3b Currier B page map: within-line 77.92% vs 37.78%, cross-line 44.59% vs 37.45%, boundary MI 0.2345 bits. Against ZL3b (78.01/37.70, 44.78/38.76, 0.2484) the agreement is 0.1 to 1.4 points, which is normal cross-transcription variation. Their exact 44.72% in both files is a coincidence or a transcription error in the report; the underlying replication is real but not to two decimals.
- Their Currier B MPD figures (corpus 0.788, per page 0.548) do not match mine (0.820, 0.616). Given the `<->` bug and the type-count sensitivity of the statistic, treat their MPD values as definition-dependent.
- Their anchor-space similarities (chol 0.651, dol 0.722) and rank-1 self-matches do not reproduce in my implementation; the method is under-specified (45 anchors, context window, similarity measure), so this is a "cannot verify as stated", not a refutation of the direction.
- Numbers that do reproduce to the digit, which is a point in their favour: lag-1 repeat 0.92% (exact), IoC raw EVA 0.0766 vs their 0.0768, qo- share 14.8% prose -> 0.8% labels, o- share 20.6% -> 53.9% (zodiac 67.7%), 33.5% of distinct o- labels have an exact q+label prose twin (their 33.2% of 443), and sum p^2 = 0.0042 for Currier B, which is exactly the i.i.d. lag-1 rate they quote (0.51%).
