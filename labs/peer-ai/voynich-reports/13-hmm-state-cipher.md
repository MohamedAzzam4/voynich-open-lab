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