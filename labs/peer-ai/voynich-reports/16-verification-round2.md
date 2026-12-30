# Independent verification, batch 2 and 3

Same protocol: my own code, primary data only, no swarm code read or re-run.

Data: ZL3b-n.txt (sha256 bf5b6d4a..., version 3b of 13/05/2025), Caesar I-VII from thelatinlibrary.com, Dante from Project Gutenberg #1000. Paragraph text means IVTFF locus type P unless stated.

## Batch 2A: generator line

### Minimal-pair density (MPD = share of types with another type at Hamming distance 1, same length, one glyph swapped)

Corpus-wide, all types, digraph-merged glyph units:
- Voynich 0.768 (8,544 types, alphabet 31)
- Voynich, raw EVA letters 0.736
- Latin Caesar 0.427 (9,959 types, alphabet 23); size-matched random 8,544 Latin types 0.385
- Italian Dante 0.609; size-matched 0.531

Per page (pages with 40+ paragraph tokens, MPD computed inside each page, then averaged):
- Voynich 0.527 (200 pages)
- Latin, page-sized chunks 0.129 to 0.147
- v1 independent slots 0.351
- v2 slot-conditioned 0.465

Corpus-wide generated text:
- v1 independent slots 0.845
- v2 slot-conditioned 0.805

Reading: Voynich > Latin is robust (1.8x corpus-wide, 3.6x per page). Generator inflation is not robust: corpus-wide the generator is +0.04 to +0.08 above real text, per page it is 0.06 to 0.18 BELOW real text. The claimed trio (Latin 0.158, Voynich 0.429, generated 0.73-0.79) matches no single consistent unit: 0.158 is a per-page Latin number, 0.73-0.79 is a corpus-wide generated number, 0.429 is between. If the comparison mixed units, the statistic does not support the conclusion.

### AUC plausibility

My own 15-feature page classifier (H1, H2 with space, type-token ratio, length mean/sd/entropy, MPD, hapax share, top-10 share, bigram inventory, y density, q-initial share, glyph variety, adjacent repeats, frequency spread), generated pages matched to real page token counts, 5 folds held out by quire:

- real vs v1 slots: pooled AUC 0.9999
- real vs my slot-conditioned v2: pooled AUC 0.928
- sanity control (two random halves of the same page): AUC 0.42, so my quick feature set has some small-sample sensitivity

Single-feature AUC real vs v1: H2 0.999, type-token 0.979, hapax 0.976, top-10 0.971, MPD 0.811.

Reading: AUC 1.000 for an independent-slot generator is believable, and H2 alone nearly does it. A slot-CONDITIONED generator is not automatically separable at 1.000 in my implementation (0.93), so the v2 rejection at 1.000 depends on their exact model and feature set.

## Batch 2B: HMM stateful substitution

### Conditional entropy

Mine (order-1 conditional, space as symbol): Voynich 2.295, Latin 3.305, Italian 3.126. Theirs 2.32 / 3.20 / 3.01. Consistent.

### Entropy-bound argument, tested on held-out Latin (plaintext H2 = 3.304)

- periodic 3-state substitution (state = position mod 3): H2 = 3.886, i.e. UP by 0.58, not equal
- state = f(current plaintext letter), invertible per state: H2 = 3.304, exactly equal
- autokey, state = f(previous plaintext letter): 3.619
- autokey, state = f(two previous plaintext letters): 3.951
- random switching (state independent of plaintext): 3.977
- state = f(word length): 3.862

Reading: the direction is right in every case I tested, no invertible stateful substitution lowers H2. But the stated equality is exact only for the case where the state is a deterministic function of the current plaintext symbol. For position-based states the correct relation is >= and in practice it rises. For plaintext-history-dependent states the general guarantee is entropy-rate preservation, not H2 equality. The conclusion (2.3 bits cannot be a stateful substitution of a 3.2-bit language) survives; the equation as stated is too strong.

### Recovery of the periodic control

Voynich-sized slice (174,000 characters) of Latin, encrypted with a random periodic 3-state substitution, attacked with my own coordinate-descent annealing (no knowledge of the key, period assumed):

- letter accuracy per state: 21/23, 21/23, 23/23
- decode cost 2.732 bits/sym, BETTER than the true plaintext's 2.778 under the same model
- word hit rate 6.6% against a 9,959-type Caesar dictionary, versus 79.1% for the true plaintext

Reading: most of the key falls out, so recoverability is largely real, but "symbol accuracy 1.000, 100% word hit" is not reproduced by my method, and the important finding is that a wrong key can score better than the truth. Fit quality does not identify the key. That cuts both ways for the Voynich: their exclusion of the family is fine, but no Voynich decode at a near-Latin fit would prove correctness either.

### Dictionary hit rates

Voynich best decode 3.7% word hits; gibberish with Voynich letter frequencies and word lengths 3.8%; gibberish with Latin letter frequencies 4.4%. Confirms the null-rate claim.

### Many-to-one

Allowing 20 Voynich symbols to map onto 23 Latin letters with duplicates improves the fit from 3.82 to 3.07 bits/sym (+0.75 of fake fit) while collapsing to 6 distinct letters. Consistent with their 0.09-0.79 range.

## Batch 3

### 1. Section dependence: CONFIRMED, with the significance overstated

Sections from the IVTFF $I illustration code: H 129 pages, S 25, B 19, P 17, Z 12, C 11, A 8, T 7. 30 pages carry no Currier annotation (all astro and zodiac pages).

Paragraph text only, mean pairwise Jensen-Shannon divergence between section distributions, vocabulary restricted to the top 500 types:
- observed JS 0.393
- token-shuffle null 0.193 +/- 0.005
- page-shuffle null (whole pages reassigned to sections) 0.227 +/- 0.028

So the effect survives a page-level null at about 6 sigma, not 90. Their 90-sigma figure comes from an i.i.d. token null, which ignores that tokens within a page are not independent.

Within-language:
- Currier A: observed 0.462, token null 0.308, excess 0.154 (their +0.1495)
- Currier B: observed 0.285, token null 0.148, excess 0.137 (their +0.108)

Page-level validity (the sharper test): JS of each page to its own section's leave-one-out mean versus to the pooled other sections:
- all pages 0.496 vs 0.602 (difference 0.106)
- Currier A 0.514 vs 0.617 (0.103)
- Currier B 0.396 vs 0.463 (0.067)
- Currier B AND hand 2 only 0.420 vs 0.527 (0.107)

So pages really are typed by their section, and the effect survives holding scribe and language constant (hand 2, language B, sections H vs B: 25 vs 19 pages).

Held-out gain (unigram, add-0.1, section model vs global model on held-out section tokens): 0.70 bits/word overall, 0.65 within A, 0.47 within B. Their 0.32 is smaller; the estimator matters, the direction does not change.

Caveats for the user-facing claim:
- the $I codes are the cataloguers' illustration classes, assigned from the drawings, not a text-derived segmentation; they correlate with quire and date
- the effect is a modest shift in average word frequencies (a page is ~18% closer in JS to its own section than to the rest), not a strong per-page signature
- it is consistent with topic vocabulary, and equally with period/dialect drift between quires; it does not by itself show meaning

### 2. Word-table grammar: PARTLY

My symmetric procedure (top-20 prefixes, top-24 suffixes, stems seen at least twice), empty affix allowed:
- Voynich 0.924 to 0.941 (their 0.925 reproduced)
- Latin 0.879 to 0.926 (their 0.634 NOT reproduced)
- Italian 0.942

Without empty affixes:
- Voynich 0.77 to 0.82, Latin 0.67 to 0.78, Italian 0.53 to 0.58

So the Voynich coverage number is right, but Latin is nearly as decomposable under the same procedure. The 92.5% vs 63.4% contrast looks like an asymmetry between the two decompositions, not a property of the languages.

### 3. Line filling: REFUTED as stated

- Width CV: 0.700 over ALL loci (labels and circular text included, mean width 42 characters). Paragraph lines only: 0.365 (mean 49.6, sd 18.1). Lines with 4+ words: 0.320. The 0.70 is an artefact of mixing label and circular loci with running text.
- corr(width used before last word, last word length) = -0.209, r2 = 4.4%, not -0.083 and 0.7%. Within-line shuffle null: -0.080 +/- 0.013, so the effect is about 10 sigma.
- P(last word >= 6) = 0.340 versus null 0.405; mean last word length 4.89 versus about 5.1 for the line average.
- P(word length >= 6) by line quartile: 0.423, 0.404, 0.398, 0.336; within-line shuffle null flat at about 0.396. Flat for three quartiles, clearly down in the last.
- Within-section regression of last-word length on remaining space: positive slope in every section with n>100, +0.02 to +0.05 characters per character of remaining space, correlation 0.23 to 0.36.

Reading: the effect is weak but real and points the way line filling predicts. The corrected reasoning chain (0.7% of variance, flat quartiles, CV 0.70) fails on all three of my recomputations. The honest verdict is "weak end-of-line filling", not "no line filling".

### 4. Copying: CONFIRMED

- repeated bigram types 2,574; repeat events 5,521 (their 5,171)
- median gap between successive occurrences 3,061 words (their 2,608); shuffled-word null 7,235 +/- 176 (their 6,634)
- same-line repeats 73 of 5,521 = 1.32% (their 1.4%)

Direction and magnitude agree: repeats sit closer together than chance, but only 1.3% are local, so no line-by-line copying.

## Files

Scripts: mpd.py, mpd2.py, mpd3.py, mpd_gen.py, gen.py, auc2.py, section.py to section7.py, grammar.py, grammar2.py, lines_copy.py, lines2.py, hmm_control.py, hmm2.py, hmm3.py, entropy_theory.py, wordhit.py. Outputs: mpd_out.json, section_mi.json, section2.json, hmm3.json.
