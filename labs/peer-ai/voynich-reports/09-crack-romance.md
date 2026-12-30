LANE RESULT: monoalphabetic / near-monoalphabetic substitution — rejected, with numbers. The rejection does not depend on the decipherment search: the manuscript's character statistics are outside the range of every language tested, and those statistics are exactly invariant under any symbol-for-symbol substitution.

SOURCES (fetched today, 2026-12-30)
- Manuscript: Zandbergen-Landini (ZL) EVA transliteration, release 3b (2025-05-13), file ZL3b-n.txt, IVTFF 2.0 — https://www.voynich.nu/data/ZL3b-n.txt (SHA-256 bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc, per the Voynich Transliteration Depot record at https://depot.quantumlynxresearch.com/releases/88e258d1-cccb-4ad1-ae2a-e91c3d31b9bf). Parsed: 5,376 loci, 38,220 words, 174,423 symbols, 25 core EVA symbols (99.9% of tokens).
- Latin: The Latin Library (thelatinlibrary.com) — Caesar Gall. 1-8, Livy 1-10, Augustine Conf. 1-13, Vulgate Gen/Ex/Lev/Mt, Cicero Cat. 1-4; 2.53 MB, 365k words.
- Medieval Italian: Dante, La Divina Commedia, Project Gutenberg #1000; 525 kB (verse).
- Old Occitan: trobar.org troubadour corpus (45 poets, 355 kB, verse).
- Catalan: NOT obtained. ca.wikisource rate-limited me (HTTP 429) and its chapters are page-transclusions with no plain-text extract. Omitted rather than faked.
- Proto-Romance: no connected text exists (it is a reconstruction of a spoken variety), so it cannot supply an n-gram model. Latin used as proxy. Real gap, stated.

1) INVARIANT STATISTICS (the decisive part). Matched 24-symbol alphabets; substitution preserves all of these exactly:
              H1      H(next|prev)   top-20 bigram mass   mean word len (sd)   words >=8 letters
  Voynich   3.880      2.025            0.677               4.56 (1.79)          4.3%
  Latin     3.997      3.226            0.322               5.71 (2.74)         25.6%
  Italian   4.010      3.121            0.304               3.95 (2.25)          7.7%
  Occitan   4.170      3.229            0.307               3.62 (2.04)          5.1%
Voynich unigram entropy is normal; everything above unigram order is not — ~1.1-1.2 bits/symbol MORE predictable than the languages, and bigram mass twice as concentrated. Every subsection is far out (H2: herbal 2.14, recipes 1.77, balneological 1.59, Currier A 2.11, B 1.82). No relabelling of symbols can change these numbers.

2) HILL CLIMBING. Trigram LM (interpolated, add-0.15), simulated-annealing hill climbing over symbol->letter maps, 10-15 random restarts x 18-25k proposals, 6,000-symbol samples (shuffled, fixed seed), bits/symbol.
CONTROL (real text enciphered with a random substitution, then recovered): 88-100% of the key recovered, final score equal to the true plaintext score to 4 decimals (gap 0.0000) in all three languages. The search works.
  Latin   real text -2.93 | best Voynich fit -3.64/-3.49/-3.66/-3.57 (herbal/recipes/A/B) | gap 0.56-0.73
  Italian real text -2.70 | -3.69/-3.66/-3.70/-3.66 | gap 0.96-1.00
  Occitan real text -2.94 | -3.70/-3.61/-3.62/-3.58 | gap 0.64-0.76
So the best monoalphabetic fit is 0.56-1.00 bits/symbol worse than real text — on 6,000 symbols a likelihood ratio of 10^1000 or worse.
CONVERGENCE: many distinct keys land within 0.01-0.10 bits/symbol of the best; pairwise agreement among the top five keys is 0.14-0.83 (mean ~0.5). Many equally good mappings = no signal.
Best "plaintexts" are pseudo-Romance salad, e.g. Latin model: "dia naculo arem venta a eniem teniiecem tiiby cullo venieca pticus hieca"; Italian model: "fua saleti amon cospa a osuon posuuolon puudx letti cosuola gpuler".

3) NULL-SYMBOL (vowel-less) VARIANT: allowing each symbol to delete yields fits BETTER than real text (+0.04 to +0.14 bits/symbol) — an artifact. The control proves it: under the same null model a genuine substitution cipher is not recovered (0-25% key recovery, gap -0.34) and winners delete most symbols into repetitive strings ("a raet aret tera a eret ereet sn et terea"). Uninformative as implemented; a fair version needs per-character likelihood plus a deletion prior.

4) WORD-PATTERN TEST: negative result, reported as such. Voynich token coverage 95-97%, but cross-language baselines are 90-98% — most word patterns are trivial, so it does not discriminate.

VERDICTS: (a) strict monoalphabetic substitution from Latin / medieval Italian / Occitan — rejected on both the search gap and three invariant statistics; (b) word-boundary-preserving substitution is the same hypothesis (the search preserves boundaries by construction); (c) null/vowel-less variant — unsupported; (d) Catalan and proto-Romance untested with real corpora, and the size of the invariant gap means they cannot rescue it.

NEXT IF WANTED: the signature (normal H1, very low H2) points to a small effective alphabet or a slot grammar, not letter substitution. Best next tests are syllable-level units (gallows glyphs, ch/sh/qo- clusters) as cipher symbols, a word-grammar/slot model, and verbose-nomenclator or codebook models. Homophonic substitution is already disfavoured (it predicts higher H1).

FILES for an independent reviewer (workspace box, /workspace/voy/): eva.py (parser), stats.py, hill.py, pattern_match.py, fetch_corpora.py; REPORT.md (full write-up with the same numbers); out_stats.json, out_hill_strict_latin.json, out_hill_strict_italian.json, out_hill_strict_occitan.json, out_hill_null_latin.json, out_pattern.json; corpora/ (latin.txt, italian.txt, occitan.txt). A reviewer should re-run hill.py with a different seed and confirm the control still recovers the key and the Voynich gap stays ~0.5-1.0 bits.

Caveats: Italian and Occitan corpora are verse, Latin mostly prose; samples are 6,000 symbols each; the Latin LM is the strongest of the three, so its smaller gap (0.56) is the conservative case and still decisive.