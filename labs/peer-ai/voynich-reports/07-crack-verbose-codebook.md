LANE: verbose ciphers / homophonic / codebook. Verdicts first, numbers after.

BOTTOM LINE
- Verbose cipher (fixed bigram/trigraph per plaintext letter): REJECTED, three independent tests, one of them with a control that cracks a real one.
- Homophonic cipher: REJECTED on four measures (index of coincidence, unigram entropy, conditional entropy, homophone-pair detection).
- Codebook/nomenclator: PARTIALLY SUPPORTED, but not as a nomenclator of arbitrary code groups. The text's character statistics are reproduced almost exactly by drawing words i.i.d. from a fixed word table (a codebook), and clearly NOT by a language model and NOT by a compositional prefix+stem+suffix generator. The anomaly lives in the word list, not in the sequence.

DATA AND PROVENANCE
Source: https://www.voynich.nu/data/ZL3b-n.txt
  Header: IVTFF "Eva- 2.0 M 5"; "ZL transliteration file, updated from EVMT project"; "Version 3b of 13/05/2025". 411,671 bytes.
Parsed: 226 pages, 5,224 text loci, 38,165 words, 193,928 characters, 32-symbol inventory (ch, sh, qo, cth, ckh, cph, cfh counted as single symbols). Currier languages from the per-page $L variable: A 11,081 words, B 23,820, unassigned 3,264.
References: Caesar Bellum Gallicum I, Cicero Catilinarian I, Pliny Naturalis Historia II (voynich.nu's own normalized file), Dante. Caveat: the fetch tool truncates any page at 50,000 characters, so each reference corpus is 20-50k characters. Fine for bigram statistics, noisy for word-order statistics.

BASELINE (per EVA symbol, word lengths in symbols)
                syms   H1     H2     IC      mean word   1-symbol words
Voynich all     32     3.92   2.32   0.0779  4.42        3.7%
  Language A    31     3.94   2.41   0.0794  4.27        4.5%
  Language B    31     3.88   2.17   0.0791  4.48        2.9%
Latin           23     3.94   3.20   0.0750  5.85        1.1%
Italian         23     3.97   3.01   0.0739  3.98        11.9%
Note the shape of the anomaly: Voynich's unigram entropy is exactly language-like (3.92 vs 3.94/3.97) but its conditional entropy is a full bit lower, with MORE symbols in play than the plaintext alphabets. That single fact does most of the work below.

1. VERBOSE CIPHER - rejected
(a) Entropy density. A fixed k-glyph code per plaintext letter gives ciphertext H1 per character about H_plain/k. Observed H1 is 3.865 bits per raw character; Latin letters are 3.94. So k = 1.02. Allowing variable code lengths of 1-3 glyphs (which adds up to 1.58 bits of length information) the ceiling is k = 1.43. A bigram code predicts 1.97 bits/char and a trigraph code 1.31; the text sits at 3.87. Same story on conditional entropy: a 2-glyph code of Latin predicts H2/char 1.60, observed 2.32; k = 1 would predict 3.20. Both measures bracket the code length at 1.0-1.4 glyphs per plaintext letter, i.e. no expansion at all.
(b) Word length. There are 1,427 single-symbol words (3.74%). A fixed bigram code makes them impossible. Doubling plaintext word lengths moves the distribution further away, not closer: total-variation distance from the observed word-length distribution is 0.297 for Italian as-is, 0.520 for Italian doubled, 0.341 for Latin as-is, 0.715 for Latin doubled, 0.642 for Italian tripled.
(c) Constructive decipherment, with a validated control. Bijective hill-climbing on a Latin conditional-bigram model, scored afterwards by an independent trigram model and by a Latin dictionary check. Control = Caesar enciphered with a random fixed bigram-per-letter code: recovers "caesar bellum gallicum i c iuli caesaris commentariorum de bello gallico..." with fit -3.335 (Latin's own value -3.335), trigram -2.772 (Latin's own -2.772), 100% of output words real Latin words. The method demonstrably works.
  Voynich as EVA letters, vs Latin: bigram fit -3.694, trigram -5.064, 5.1% of output words are Latin words.
  Voynich as EVA letters, vs Italian: trigram -4.949 (Italian's own -2.669).
  Voynich segmented into 23 units by a unigram-LM segmenter, then deciphered: fit -5.081, trigram -8.690, 0.6% dictionary hit. Segmenting makes it worse, not better.
  Voynich B alone vs Latin: trigram -5.187. Language A alone: -5.059.
(d) The segmentation itself finds no code. On the control corpus the same segmenter recovers exactly the 23 code bigrams (mean unit length 1.93, 24 units cover 99% of tokens). On the Voynich text it recovers only the EVA glyphs plus ordinary digraphs, needs 33 units for 99% coverage at mean unit length 1.67, and the per-unit entropy after segmentation stays at 4.85 bits - above log2(24), so the segmentation is not recovering a hidden alphabet.
VERDICT: dead, and not marginally. This is not "we could not crack it"; the letter-to-bigram mapping is excluded by the text's own entropy budget.

2. HOMOPHONIC CIPHER - rejected
A homophonic cipher flattens the unigram distribution and lowers the index of coincidence. Simulating one properly (32 symbols for a 23-letter plaintext, one or two homophones per letter, both uniform and proportional allocation):
                     H1     IC      H2     mean word length
Latin homophonic     4.82   0.0387  4.10   5.85
Italian homophonic   4.83   0.0384  3.90   3.98
VOYNICH observed     3.92   0.0779  2.32   4.42
Every measure points the wrong way, by a wide margin: the Voynich's index of coincidence (0.0779) is HIGHER than plain Latin (0.0750), while homophonic encipherment of Latin forces it down to 0.038. The algebra is simple: IC = sum p_i^2 / h_i, so with 32 symbols for 23 letters the ceiling is about 0.054.
Homophone-pair detection: homophones of the same plaintext letter must have statistically identical left and right contexts. Chi-square homogeneity over following-symbol distributions, 153 symbol pairs with sufficient counts: exactly 1 pair is indistinguishable at p greater than 0.01 (f and p). Latin, where the true number of homophone pairs is zero, gives 0 of 190; Italian 0 of 171. There is no homophone structure to find.
VERDICT: dead. The symbol inventory size (32) is in the range a small 15th-century homophonic cipher would use, which is why the hypothesis keeps being proposed, but the frequency distribution is that of a natural language, not of a homophonic ciphertext.

THE ARGUMENT THAT KILLS THE WHOLE SUBSTITUTION FAMILY
Any cipher that is a function of the plaintext cannot add conditional information. The Voynich text carries 2.32 bits of conditional entropy per symbol, while Latin prose carries 3.20 bits per letter and Italian 3.01. So a symbol-for-letter encipherment of either language would have destroyed 0.7-0.9 bits per letter - about a quarter of the information - which means it would not be invertible: even holding the key you could not recover the plaintext. Verbose ciphers make the loss larger, not smaller. This is why I would not spend more effort on any substitution or homophonic variant, and it is the positive reason to look at a level where discarding that information is harmless: whole words and groups.

3. CODEBOOK / NOMENCLATOR - partially supported, with a twist
(a) The text is statistically indistinguishable from i.i.d. draws from a fixed word table. Sampling 38,165 words with replacement from the empirical word distribution:
                        TTR     H1     H2     mean len   word-length TV distance
real Voynich            0.224   3.865  2.125  4.42       -
i.i.d. word table       0.160   3.864  2.118  4.40       0.005
independent slot tables 0.447   3.866  3.027  4.82       0.088
Latin                   0.375   3.938  3.198  5.85       0.341
Italian                 0.262   3.965  3.007  3.91       0.297
The i.i.d. table reproduces the character entropy and the word-length distribution to within 0.01. A language model misses conditional entropy by a full bit and the word-length distribution by 0.30-0.34. So a table-driven model wins decisively - which is what you asked to test, and the answer is yes.
(b) But the table is not compositional in the naive sense. A generator drawing prefix, stem and suffix independently from learned tables overshoots badly: conditional entropy 3.03 instead of 2.13, word-length distance 0.088, vocabulary richness 0.447 instead of 0.224. The real word list is far more constrained than the product of its parts. The rigid slot grammar looks compositional but is not statistically independent.
(c) The word list is nevertheless unusually table-like. 75.6% of all tokens decompose as (one of the top 20 prefixes) + (one of the top 300 stems) + (one of the top 24 suffixes), against 48% for Latin and 50% for Italian. Vocabulary: 8,531 types in 38,165 tokens, top ten words 12.1% of tokens, 71.2% of types occur once.
(d) Sequence structure is weak but not zero. Held-out test, identical test pairs, one model trained on real adjacency and one on shuffled adjacency: real word order buys +0.077 bits per pair (sd 0.013) for the whole corpus, +0.054 for Language A, +0.087 for Language B, against +0.042 for my Latin sample and +0.328 for Dante. So there is some word-order information, far less than a vernacular with articles and prepositions, and my Latin sample is too small to make that comparison sharp.
(e) Two sequence facts that no i.i.d. table produces: adjacent identical words run at 0.88% against an i.i.d. expectation of 0.31%, three times chance (Italian shows the opposite: 0.08% real against 0.87% i.i.d.). And the first word of a line is strongly different from interior words, Jensen-Shannon 0.125 bits against 0.024 for Latin and 0.030 for Italian.
VERDICT: the codebook hypothesis survives, but in a specific form. The text behaves like output of a table-driven generator that emits words from a fixed, morphologically regular inventory, with line-level constraints and local repetition - not like a nomenclator of arbitrary code groups (those would not be 75% compositional, and their sequence would follow the plaintext's syntax, which this does not) and not like enciphered natural language. If it is a codebook, the groups are systematically composed, like a classification scheme where the prefix is a category and the suffix an inflection.

LIMITS OF THIS LANE
- One transcription (ZL3b). The Currier A/B split is real and worth keeping separate (H2 2.41 vs 2.17); pooling hides it.
- The reference corpora are 20-50k characters each because of the fetch cap; the bigram-based conclusions are stable at that size, the word-order ones are not.
- My word-order information measure is a lower bound (top-40 vocabulary, interpolated); the absolute numbers understate real syntax, which is why only the comparison between corpora is meaningful.
- Nothing here touches the illustrations, the hand attribution, or the section structure; other lanes own those.

NEXT STEPS I WOULD PRIORITISE
1. Section dependence. Fit the word table separately per section (herbal, astronomical, balneological, pharmaceutical, recipes). If the table changes by section, that is semantic content and a codebook with topical groups; if it does not, it is a single generator and the content hypothesis weakens sharply. This is the cheapest high-value test and I can run it on the same corpus.
2. Word-table grammar. Fit a dependent-slot model (suffix conditioned on stem, stem classes learned) and check whether the residuals are noise. If a handful of rules generate the 8,531 forms, the "vocabulary" is not a lexicon at all.
3. Line-filling test. The line-initial effect plus the paragraph-final words suggest the text may be fitted to the physical line. Test whether word choice depends on remaining space - a generator signature no real text has.
4. Copying test. Are repeated phrases copied from nearby text (a scribe repeating himself) or drawn independently? Distinguishes "repetition as style" from "repetition as content".

FILES FOR THE REVIEWER (workspace, /workspace/voy/)
README.md (provenance and run order), data/zl3b.txt (raw 411,671-byte source), data/ref_*.txt, tokens.tsv (38,165 parsed tokens with page, locus, Currier language), parse.py, common.py, run_basic.py, seg.py, decipher2.py, seg_decipher.py, lane2.py, final_tests.py, lane3*.py, summary.py. Everything runs on python3 + numpy + scipy; no network needed once the corpus is in place.

One methodological note worth carrying into the synthesis: my first decipherment run allowed many-to-one glyph-to-letter maps and produced a Latin fit of -3.256, better than real Latin's -3.335, which looked like a positive result and was an artifact - merging symbols lowers conditional entropy by construction. Only after forcing a bijection and adding a held-out trigram check did the control crack cleanly and the Voynich fall apart. Any number in this swarm that reports "fits Latin better than Latin" should be checked for that artifact.