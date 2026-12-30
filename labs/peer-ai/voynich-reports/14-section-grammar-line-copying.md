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