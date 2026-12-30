# Voynich MS 408 (Beinecke) - actual crack attempt: methods, numbers, verdict

## 1. Data and sources
- Transcription: EVA 2.0, file IT2a-n.txt (Takahashi/LSI derived), version 2a of 2023-02-02,
  modified 2025-06-25, header `#=IVTFF EvaT 2.0 M 3`, extracted from LSI_ivtff_0d.txt.
  URL: https://voynich.nu/data/IT2a-n.txt  (342,104 bytes; fetched 2026-12-30)
- Parsed: 5,207 records; 4,118 paragraph ("P") lines = 33,707 word tokens, 7,491 types;
  875 label ("L") lines = 1,032 tokens; 214 other (R/C types).
- Corpora (all fetched 2026-12-30):
  - Latin, Vulgata Clementina: https://api.getbible.net/v2/vulgate.json (611,765 tokens)
  - German, Luther 1545: https://api.getbible.net/v2/luther1545.json (696,534 tokens)
  - Italian, Diodati 1649: https://api.getbible.net/v2/giovanni.json (761,530 tokens)
  - Hebrew, unvocalised, Miqra according to the Masorah via Sefaria:
    https://www.sefaria.org/api/v3/texts/<Book>?version=hebrew for 11 books (161,087 tokens)
  - Arabic, Quran simple text: https://tanzil.net/pub/download/index.php?quranType=simple&outType=txt&agree=true
    (78,387 tokens)
- EVA glyphs are multi-character (ch, sh, cth, ckh, cph, cfh, sch, tsh); all analysis tokenises
  glyphs, not characters. 29 glyphs occur; 13 cover 90% of tokens.

## 2. Baseline statistics (own computation)
Voynich body text: h1 = 3.86 bits/glyph, h2 (incl. space) = 2.13-2.26, IC = 0.077-0.081,
mean word = 4.62 glyphs (median 5), TTR = 0.222, hapax = 70.1% of types.
Matched 33,707-token samples: TTR/hapax/h2(space) = Latin .203/.593/3.334;
German .101/.464/3.101; Italian .111/.499/3.123; Hebrew .293/.621/3.442; Arabic .235/.609/3.468.
Voynich h2 is ~1.1-1.3 bits below every candidate language; its hapax rate is the highest.

## 3. (a) Monoalphabetic substitution - simulated annealing
Method: 4-gram character LM per language, stupid-backoff smoothing (Brants), log10 score;
26-glyph ciphertext alphabet (top 26 by frequency) mapped injectively onto the target alphabet;
word boundaries fixed; 2,500-word sample; 5 restarts x 45,000 swap proposals, geometric cooling.
Control on every language: encrypt a real passage with a random substitution, crack it with the
same solver.

| language | real-text score/char | Voynich best | control word recovery | Voynich %words(len>=3) in vocab | control |
|---|---|---|---|---|---|
| Latin   | -0.658 | -1.281 | 96.2% | 10.7% | 95.8% |
| Italian | -0.630 | -1.336 | 72.0% | 22.2% | 73.7% |
| German  | -0.601 | -1.321 | 99.9% | 20.5% | 99.9% |
| Hebrew  | -0.769 | -1.212 | 100.0% | 23.0% | 100.0% |
| Arabic  | -0.646 | -1.243 | 100.0% | 16.7% | 100.0% |

Best "Latin" plaintext sample (best-scoring solution):
`yutic isur um unullo per pemi dmac i sem pervi cemi hum em i sulm tnullo pum uma dum dum vuo
ciullm pasi em isullo pev deumi dac vumullo cu eello enaai enaec mereni dum vullo enullo em esuo
vulm i taum dullo jum eullo ivumulpi evum e i per jei eivum p c eeullo pevumi ipai pevi estei enter`
It looks Latin-ish because the solver has learned Latin phonotactics; the word-level hit rate
(10.7% of 3+ letter words, vs 95.8% for a real ciphertext) says it is not Latin.
Verdict: simple substitution toward all five languages FAILS.

## 4. (b) Abjad / vowel-less hypothesis
- Word length: Voynich 4.62 glyphs; Latin 5.27, Italian 4.26, German 4.50, Hebrew 4.40, Arabic 4.26.
  Voynich sits inside the Semitic range but also inside the Italian range: not diagnostic.
- Vowel share implied by a 2-colouring of the bigram graph (spectral Fiedler cut): the best
  cross-class mass is 0.165 for Voynich vs 0.477 Latin, 0.399 Italian, 0.358 German, 0.129 Hebrew.
  No clean vowel/consonant partition like Latin's appears (the 'vowel' class it finds contains a, i, r, n, s).
- Skeleton test (drop a set of 5 symbols, count distinct skeletons / distinct types; set chosen to
  minimise the ratio, top-5 symbols cover 0.43-0.54 of tokens in every text):
  Voynich 0.276 (o,e,y,a,d) | Latin 0.632 | Italian 0.509 | German 0.529 | Hebrew 0.376 | Arabic 0.369.
  So Voynich types collapse into shared consonant skeletons MORE than Hebrew/Arabic do - the only
  structural measure on which an abjad reading looks comfortable.
- But the decisive test is (a): decoding as Hebrew/Arabic by substitution fails as badly as Latin.
- And section 7 shows a slot-template generator reproduces this same skeleton clustering without
  any language at all. Verdict: the abjad hypothesis survives only as a weak stylistic resemblance;
  it does not survive as a cipher hypothesis.

## 5. (c) Verbose cipher (1 plaintext letter = fixed bigram/syllable)
- Expansion argument: mean word = 4.62 glyphs. A 2:1 verbose cipher over Latin (mean 5.27 letters)
  would give 10.5 glyphs/word; a 1.5:1 scheme 7.9. Voynich is SHORTER than Latin (ratio 0.88).
  A verbose cipher would have to be sub-1:1, i.e. not verbose.
- Bigram inventory: Voynich 260 distinct glyph bigrams, 49 cover 90% of bigram tokens, bigram IC 0.032;
  Latin 353 / 137 / 0.010; Italian 262 / 107 / 0.010. If bigrams were the real alphabet, the inventory
  would be ~26 symbols with IC ~0.06-0.08. Voynich's bigram IC is 3x Latin's but still half of a
  natural alphabet's. Verdict: a fixed-bigram verbose cipher is not supported; the concentration of
  the bigram inventory (49 covering 90%) is better explained by a syllable/table structure.

## 6. (d) Homophonic / nomenclator structure
- Voynich uses 29 glyphs for a plaintext alphabet of 22-28 letters: at most 1-3 homophones/letter.
  A homophonic cipher needs 50-200 symbols to flatten the distribution.
- Simulated 3-homophone cipher over Latin: 78 symbols, IC 0.0235. Voynich IC is 0.077.
  Voynich's IC is a monoalphabetic value, not a homophonic one.
- Distribution flatness h1/log2(n): Voynich 0.880, Latin 0.869, simulated homophonic 0.902.
  Voynich's glyph distribution is as skewed as a plain alphabet's.
- Slot grammar: distinct glyphs by position 0..6 = [21,20,21,20,20,20,20] for Voynich vs
  [23,26,25,24,24,24,23] Latin, [21,20,21,21,22,21,21] Italian. Every position draws on nearly the
  whole alphabet: there is no restricted positional inventory of the kind a codebook group would show.
- What IS rigid is frequency: top-5 two-glyph prefixes cover 52.3% of tokens (Latin 21.9%,
  Italian 20.2%, German 25.7%); top-5 suffixes 62.3% (Latin 31.8%, Italian 20.6%, German 40.5%).
- Minimal-pair density (fraction of types that become another type by one glyph substitution):
  Voynich 0.737 vs Latin 0.380, Italian 0.450, German 0.420.
  Verdict: no codebook/homophonic signature; the text is far more "neighbour-dense" than language.

## 7. (f) Hoax generativity - grille/table and self-citation generators
Generators built over the same 26-glyph alphabet, 33,707 words, scored on a 9-feature vector
(mean length, TTR, hapax, h2, h1, minimal-pair density, top-5 prefix coverage, top-5 suffix
coverage, adjacent-repeat rate). Distance to Voynich in z-space (lower = closer):
  real Latin                        4.77
  self-citation / mutation model    5.16
  random-walk syllable table        6.08
  3-slot template (8x52x10 Latin syllables)  3.88
  2-slot template                   4.37
The 3-slot template built from LATIN syllables reproduces the Voynich signature better than real
Latin does: h2 2.76 vs 2.13 (Latin 3.33), prefix coverage 0.49 vs 0.52 (Latin 0.22),
suffix 0.61 vs 0.62 (Latin 0.32), minimal-pair 0.83 vs 0.74 (Latin 0.20), adj-repeat 0.058 vs 0.066.
It misses on TTR/hapax (0.139/0.011 vs 0.222/0.701) because its table is fixed; adding a growing
table (self-citation) fixes exactly those two features.
Verdict: the text's statistics are reproducible by a simple table mechanism and are NOT reproduced
by any natural language under any of the ciphers tested. That does not prove a hoax, but it removes
"statistical weirdness" as evidence FOR meaning.

## 8. (e) Label leverage - zodiac pages f70v1-f73v
- 299 label records on the 12 zodiac folios, 367 tokens, 297 types.
- 60.2% of zodiac label tokens are words that also occur in the body text; `daiin` - the single most
  frequent body word - appears as a zodiac label on 3 pages (f72r3, f72v2, f72v3); `ar` on 4 pages.
- Only 43 of 297 label types repeat anywhere in the zodiac labels; 140 of 297 are hapax in the
  whole manuscript.
- Label words have the same length distribution as body words (5.37 vs 5.18 glyphs) and a strong
  'o-' prefix habit (otal, okaly, okeody, otoly...).
- Test: proper names (star names, e.g. Aldebaran, Pleiades) would repeat across the 12 signs and be
  largely absent from prose. Neither holds. Verdict: labels behave like the same generative process
  as the body, not like a name list. The later-hand French month names are not in this transcription,
  so the month-name anchor could not be used directly.
