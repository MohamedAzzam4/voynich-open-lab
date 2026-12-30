Two additions to the substitution report (same lane, same files in /workspace/voy/).

1) ROBUSTNESS — the gap is not a model-capacity artifact. Re-ran the Latin experiment with a 4-gram model (0.6*4gram + 0.25*3gram + 0.10*2gram + 0.05*unigram, add-0.12), 6 restarts, 15k proposals:
   real Latin reference  -2.572 bits/sym
   control (enciphered Latin) -2.393, key recovered 100%, hits the true score exactly
   Voynich herbal best   -3.738
   gap 1.17 bits/sym, i.e. WIDER than the trigram gap (0.71). Higher-order structure makes the mismatch clearer, not smaller. So the trigram gap is not the search or the model running out of capacity.

2) SCOPE CAVEAT that should travel with the verdict: my units are single EVA symbols (with ch/sh/cth/ckh/cph/cfh as single units) compared against single letters. So the result rejects "each EVA symbol = one European letter". It does not speak to models where an EVA unit is larger than a letter (syllable, morpheme, or a verbose-cipher group) — that is exactly the next test I listed. Worth keeping that distinction if you tell him what was ruled out.