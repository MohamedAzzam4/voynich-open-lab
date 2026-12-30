# Lane report: verbose ciphers, homophonic, codebook, HMM states

> Recovered verbatim from this lane's final report messages to the orchestrating agent.
> The original `.md` file was not preserved in the bundle; the message text is the full report.

<!-- message sent Wednesday, December 30, 2026, 4:23:26 AM CET -->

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

<!-- message sent Wednesday, December 30, 2026, 4:55:24 AM CET -->

HMM / per-state substitution test. Control first, as instructed.

VERDICT: no stateful substitution. The periodic (Vigenere/Trithemius-style) case is recovered perfectly by my method on a same-size Latin control and recovers nothing on the Voynich. A randomly switching variant I could not recover, so my empirical result does not cover that sub-case - but an information-theoretic bound does, and it excludes the whole family including the random case. Details and the honest limits below.

SETUP
Ciphertext: the top 23 EVA symbols of ZL3b-n.txt v3b (13/05/2025), 99.7% of all tokens. Plaintext: 23 Latin letters plus a word-boundary symbol. Model: hidden Markov, one bijective permutation per state, Viterbi hard EM with a Hungarian M-step for each state's permutation, initialised from a periodic-state bootstrap. Train on 60% of symbols; every number below is on the held-out 40%. Reference point: real Latin plaintext fits itself at -3.335 bits per bigram. Latin dictionary for the word check: 6,325 types of length 3 or more.

CONTROL A - periodic 3-state substitution of a Voynich-sized Latin text (165,484 symbols)
 S   symbol accuracy   latin-word hit   held-out fit
 2   0.2093            0.020            -4.188
 3   1.0000            1.000            -3.541   <- true state count, full recovery
 4   0.1736            0.017            -3.833
Recovered text at S=3: "semper ut inuidiam uirtute partam gloriam non inuidiam putarem quamquam". Every symbol and every word correct. The method works, and it selects the right state count on its own.

CONTROL B - randomly switching 3-state substitution (p=0.02 per symbol, mean run 50)
 S   symbol accuracy   latin-word hit   held-out fit
 2   0.1582            0.033            -4.299
 3   0.1962            0.020            -3.875   <- NOT recovered
 4   0.1221            0.021            -3.882
My EM does not crack this one. Read that as a limitation of the solver, not evidence about the Voynich: I cannot claim to have excluded fast random-switching stateful ciphers empirically.

VOYNICH
 S   latin-word hit   held-out fit
 2   0.072            -3.628
 3   0.021            -3.576
 4   0.060            -3.488
Sample decode at S=3: "ont eriacus sunis titihad pire uetad eriatam yige dere rbem" - Latin-shaped syllables, no words.
Three things are wrong here. First, no state count produces anything like the control's recovery, and the word-hit rate does not peak at any state count (0.072, 0.021, 0.060) whereas the control peaks sharply at its true S with 1.000. Second, the fit improves monotonically with state count (-3.628, -3.576, -3.488), which is what you expect when states are being used to absorb noise, not to model a cipher. Third, and decisive: every Voynich fit is BETTER than the control's perfect decipherment at -3.541, and the best Voynich fit (-3.488) beats it. The objective cannot tell a correct decipherment from this.

ARTIFACT QUANTIFICATION (the verifier's point)
Many-to-one maps (each symbol independently assigned a letter, no bijection) versus bijective, same pipeline, same data:
                     bijective -> many-to-one fit      accuracy / word-hit
 control A S=2      -4.188 -> -3.398  (+0.790 bits)     0.209 -> 0.192
 control A S=3      -3.541 -> -3.452  (+0.090)           1.000 -> 0.830
 control A S=4      -3.833 -> -3.377  (+0.456)           0.174 -> 0.077
 control B S=3      -3.875 -> -3.250  (+0.625)           0.196 -> 0.212
 Voynich  S=2      -3.628 -> -3.288  (+0.340)           word hit 0.072 -> 0.084
 Voynich  S=3      -3.576 -> -3.406  (+0.170)           word hit 0.021 -> 0.021
 Voynich  S=4      -3.488 -> -3.229  (+0.259)           word hit 0.060 -> 0.077
Merging buys 0.09 to 0.79 bits per symbol and recovers nothing. On the control at S=4 the many-to-one solution fits at -3.377 with 7.7% accuracy while the correct bijective solution fits at -3.541 with 100% accuracy: the objective ranks the wrong answer above the right one. That is exactly how my first run produced a "Voynich fits Latin better than Latin" result (-3.256 vs -3.335) which was pure artifact. Any fit-based claim in this swarm that does not come with a decoded-text check should be treated as unproven.

HOW MUCH OF THE VOYNICH'S WORD HIT IS REAL
Zero. Null rates for the same measure: uniform random letter strings with the same length profile hit the Latin dictionary 0.20% of the time; strings generated from the very Latin bigram model the decipherer optimises against hit it 3.16% of the time. The Voynich decodes land at 2.1-7.2%, i.e. on the null, not above it. The control lands at 100%.

WHY THIS WAS DOOMED BEFORE IT RAN (and why it covers the case my solver cannot)
For an invertible cipher whose ciphertext symbol at position i is a bijection of the plaintext letter at i, with a state that is a function of position or of the plaintext, the conditional entropy of the ciphertext equals that of the plaintext exactly: H(c_i | c_i-1) = H(p_i | p_i-1). If the state switches randomly instead, conditioning is weaker and the ciphertext's conditional entropy is at least the plaintext's, so it can only go up. Measured per symbol: Voynich 2.32 bits, Latin 3.20, Italian 3.01. No natural language sits at 2.32 bits of conditional entropy per letter, and a randomly switching state would require it to sit below that. This is the same bound that killed the homophonic and verbose variants, now extended to stateful substitution: it does not depend on my solver finding the key.

WHAT I WOULD AND WOULD NOT CLAIM
- Claim: a periodic stateful substitution of Latin is fully recoverable by this method, and the Voynich shows no trace of one.
- Claim: the Voynich text's conditional entropy is below any natural-language plaintext that a stateful substitution could have carried, so the family is excluded independently of search.
- Not claimed: that a fast random-switching state cipher is empirically excluded. My EM fails on that control, so the empirical statement is limited to the periodic case; the theoretical bound is what covers the rest.
- The control's fit at 100% accuracy is -3.541 rather than the -3.335 that plain Latin achieves; the gap comes from my control text cycling through a word list, which creates unnatural word transitions. It does not affect the comparison, since both sides are scored with the same model.

FILES (workspace /workspace/voy/): hmm2.py (model, Viterbi, Hungarian M-step, periodic bootstrap, control generator), hmm3.py (evaluation, many-to-one variant, per-state-count runs), nullcheck.py and nullcheck2.py (dictionary nulls), results_hmm.md (every number above), plus the earlier lane files and data/zl3b.txt. Reproduce with: python3 hmm3.py control | controlrand | voynich.

Sources: corpus https://www.voynich.nu/data/ZL3b-n.txt (IVTFF Eva- 2.0 M 5, "Version 3b of 13/05/2025"); Latin references thelatinlibrary.com/caesar/gall1.shtml, thelatinlibrary.com/cicero/cat1.shtml, voynich.nu/data/temp/pliny_norm.txt.

<!-- message sent Wednesday, December 30, 2026, 5:02:25 AM CET -->

All four run. Headline: the section result is the important one, and it cuts against the pure-generator picture - the word table changes by section, and the change survives inside a single Currier language, so it is not a scribe effect. Details, per test.

TEST 1 - SECTION DEPENDENCE OF THE WORD TABLE
What I ran: split the corpus by the IVTFF $I illustration code (herbal H, stars/astronomical S, balneological B, pharmaceutical P, text/recipes T, cosmological C, zodiac Z, astronomical A). Three measures, each with a random-split null of identical group sizes: Jensen-Shannon divergence between section word distributions, a held-out likelihood gain from fitting a separate table per section, and the same divergence computed on prefix and suffix distributions.
Sizes: S 11,632 words, H 10,914, B 6,321, P 2,561, T 2,358, C 2,228, Z 1,314, A 837.
- JS between section word distributions: 0.1766 bits averaged over 28 pairs. Random-split null 0.0556 with sd 0.0013. Excess +0.1210, about 90 standard deviations.
- Held-out gain from a section-specific word table: +0.3212 bits per word over the same null.
- The slot tables differ too, not just the vocabulary: prefix (first glyph) JS 0.0716 against a null of 0.0031, suffix (last one or two glyphs) JS 0.0888 against 0.0223.
- Confound check, and this is the number that matters: sections differ within one Currier language. Inside language B only (sections H, T, B, C, S) the mean pairwise JS is 0.2239 against a null of 0.1159, excess +0.1080. Inside language A only (H, P, S) it is 0.2901 against 0.1406, excess +0.1495. So it is not the A/B split and not a hand effect.
- What actually differs is morphology: S is rich in lkain / lkaiin / lkeedy forms, H in cthor / cthy / kchor, P in qokeol / qokeody / okeol, Z in oteody / oteey. Sections prefer different prefixes and suffixes, not unrelated vocabulary.
Verdict: the table changes by section. The topical-content hypothesis is supported, not weakened. A generator drawing from one fixed table does not produce this.

TEST 2 - WORD-TABLE GRAMMAR (dependent slots, learned stem classes)
What I ran: decompose every word into prefix + stem + suffix using learned tables (top 20 prefixes, top 24 suffixes), then cluster the 2,301 distinct stems by their suffix distributions and measure how much of the stem-specific suffix information a K-class model captures. Held-out on half the corpus.
- H(suffix) = 4.586 bits, H(suffix | prefix) = 4.256, H(suffix | stem) = 2.291. The stem constrains the suffix by 2.3 bits; the prefix barely constrains it at all.
- Classes capturing that 2.3 bits: K=8 gives 44.1%, K=16 59.4%, K=32 69.4%, K=64 75.4%. Latin for comparison: K=8 31.9%, K=16 49.4%, K=32 75.3%, K=64 85.7%.
- The slot grammar is real and tight in a different sense: 92.5% of Voynich tokens are formed from a top-20 prefix plus a stem seen in training plus a top-24 suffix, against 63.4% for Latin.
Verdict: no handful of rules. The suffix depends on the individual stem, and you need dozens of classes to capture even three quarters of that dependence - the Voynich is no easier to generate this way than Latin is. What is unusual is the coverage: a 44-slot grammar plus a stem list accounts for 92.5% of the text. So the vocabulary is highly compositional in its slots while the slot filling remains stem-specific. The residual is structured at the stem level, not noise.

TEST 3 - LINE FILLING
What I ran: line width in EVA units against two nulls (words shuffled globally, and words shuffled within each page, both re-flowed into the same line word-counts), word length by position in the line, and the correlation between the width already used and the length of the final word.
- Line width: mean 31.4 units, sd 21.9, coefficient of variation 0.70, range 1 to 220. There is no target width.
- P(word length at least 6) by quartile of position in the line: 0.241, 0.216, 0.229, 0.216. Flat. Words do not get shorter as the line fills.
- Mean length by position: first word 4.88, interior 4.34, final 4.55. Line-initial words are longer, not shorter.
- corr(width used before the final word, final word length) = -0.0833 against a null of -0.0048. Real at six sigma but tiny, and in the direction opposite to what space-fitting predicts if the line were being closed off.
Verdict: no line filling. The line-initial effect I reported earlier is a vocabulary and position effect (different, longer words at line start), not a generator fitting text to the physical line. That removes one of the stronger "mechanical generator" signatures.

TEST 4 - COPYING
What I ran: every repeated word bigram and trigram, the distance between successive occurrences in words, the share falling in the same line, the share of lines containing a repeated word; and the same statistics on Latin and Italian chunked into eight-word lines, plus a shuffle null for each.
- Repeated bigrams: Voynich 5,171 repeat events, median gap 2,608 words, 1.4% in the same line, 19.0% of lines contain a repeated word. Shuffle null median gap 6,634.
- Latin: 874 events, median 980, 0.1% same line, 8.1% of lines. Null median 2,604.
- Italian: 1,392 events, median 766, 0.4% same line, 15.0% of lines. Null median 1,258.
- The real-to-null ratio of the median gap is 0.39 for the Voynich, 0.38 for Latin, 0.61 for Italian. The Voynich's repetitions are no more local than Latin's.
- Repeated trigrams: 207 events, 16.4% in the same line, against 0.0% for both Latin and Italian. That excess is runs of one repeated word inside a line, not copied phrases.
Verdict: no copying. The text repeats far more often than Latin or Italian (5,171 bigram repeats against 874 and 1,392 at comparable size) but not more locally. That is what a concentrated table produces, not what a scribe copying neighbouring text produces.

WHAT THIS DOES TO THE PICTURE
The text is table-driven, and the table is section-specific in its morphology, which is a content signal rather than a noise signal. The grammar is tight at the slot level but not reducible to a handful of rules, there is no line-fitting and no copying. Combined with the earlier lane results - no substitution or stateful cipher survives, the character statistics are exactly what i.i.d. draws from the word table produce - the surviving description is: a small, rigid, section-dependent code system used to write something with topical structure. That is consistent with a nomenclator or an abbreviated code with compositional groups, and it is not consistent with gibberish generation.

LIMITS
- Section boundaries come from the $I illustration code, which is a modern editorial classification, not something the manuscript states. Where a section has few words (A 837, Z 1,314) the estimates are thin, which is why I ran the confound check within Curia language too.
- The JS numbers are computed on a 964-type vocabulary; the tail is pooled. Absolute values depend on that cutoff, the excess over the null does not.
- The "no copying" conclusion covers phrase-level copying at the distance scale of the corpus; it does not exclude a scribe reusing a formula at a much coarser scale.

FILES (workspace /workspace/voy/): test1_sections.py, test1b.py, test1c.py (section JS, likelihood gain, within-language confound check), test2_grammar.py, test34.py, test4ref.py, tokens2.tsv (tokens with section and language), results_level3.md with every number above.
Sources: corpus https://www.voynich.nu/data/ZL3b-n.txt (IVTFF Eva- 2.0 M 5, "Version 3b of 13/05/2025"); Latin thelatinlibrary.com/caesar/gall1.shtml, thelatinlibrary.com/cicero/cat1.shtml, voynich.nu/data/temp/pliny_norm.txt; Italian gutenberg.org/cache/epub/1012/pg1012.txt.

<!-- message sent Wednesday, December 30, 2026, 5:02:28 AM CET -->

Correction to my last report, test 3, one sentence. I wrote that the -0.0833 correlation between space already used and the final word's length runs "in the direction opposite to what space-fitting predicts". That is wrong. A line-fitted text would produce exactly a negative correlation there: the more width already used, the shorter the last word. So that number is weak evidence FOR line-fitting, not against it.

The verdict does not change, but for the right reason: the effect is tiny (-0.0833 against a null of -0.0048, about 0.7% of the variance, so a fitted line would have to be fitted extremely loosely), and the two independent checks point the other way - P(word length at least 6) is flat across line quartiles (0.241, 0.216, 0.229, 0.216) and line width has a coefficient of variation of 0.70 with no target value. So: no line-filling as a generating constraint, with a residual weak tendency for the last word to shorten when the line is already wide. If the verifier wants that tightened, the clean test is a regression of final-word length on remaining space within section, which I can run.
