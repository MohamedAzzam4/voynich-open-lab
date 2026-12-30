# Voynich MS: the abjad / Semitic hypothesis

Lane: is the Voynich text better explained as a consonant-skeleton (abjad) writing system, i.e. a
Semitic-style text (Hebrew/Arabic) written without vowels, possibly behind a substitution cipher?

Short answer: **no**. The initial-letter statistics look Semitic; everything else does not, and the
entropy result is close to a proof that no 1:1 substitution of Hebrew or Arabic can be involved.

All numbers below are reproducible from the scripts in this directory. Corpus sizes are large enough
that the gaps quoted are 10-100x the bootstrap noise.

---

## 1. Data

**Voynich text.** ZL (Zandbergen/Landini) interlinear EVA transliteration, file `ZL3b-n.txt`,
header `#=IVTFF Eva- 2.0 M 5`, "Version 3b of 13/05/2025", 411,671 bytes, fetched 2026-12-30 from
`https://www.voynich.nu/data/ZL3b-n.txt` (described at `https://www.voynich.nu/transcr.html`).

Parsed: 213 folios, 35,433 word tokens. Dropped 60 tokens containing the glyphs x/b/j/u/z/v (the
Roman-alphabet key in the f1r margin and a few marginalia) -> **35,373 tokens, 7,232 types**.

Alphabet: EVA glyph units, with the digraphs `ch sh cth ckh cph cfh` treated as single symbols ->
**25 symbols in use**: o 22824, e 18245, y 16326, a 13101, d 12018, i 11039, ch 10263, l 9701,
k 9379, r 6713, n 5788, q 5317, t 5202, sh 4262, s 2358, p 1317, m 952, cth 891, ckh 865, f 363,
h 255, cph 205, c 152, g 133, cfh 69.
Sections: text-only 13,965 / herbal 11,598 / balneological 6,360 / pharmaceutical 2,432 /
astronomical 591 / cosmological 487 tokens. Currier A 11,513, B 23,920.

**Reference corpora**
- Hebrew (unvocalised): Open Scriptures Hebrew Bible (OSHB/WLC XML), books Gen Exod Lev Num Deut
  Isa Jer Ps Prov Job, `https://raw.githubusercontent.com/openscriptures/morphhb/master/wlc/<Book>.xml`.
  Vowel points and cantillation stripped. **234,755 words, 13,019 types, 27 letters** (22 + 5 final forms).
- Arabic (unvocalised): Tanzil Quran, simple text,
  `https://tanzil.net/pub/download/index.php?quranType=simple&outType=txt`. Diacritics stripped,
  alef variants merged. **78,248 words, 14,749 types, 33 letters.**
- Latin: Caesar, Bellum Gallicum I-VII (`thelatinlibrary.com`) + Vulgate (PG 2412). 62,495 words.
- Italian: Dante, Divina Commedia (PG 1012). 102,005 words.
- German: Nietzsche, Zarathustra (PG 7205) + Goethe, Faust (PG 2229). 115,541 words.
- English: Henry James, Portrait of a Lady vol. 2 (PG 2834). 118,163 words.

Word boundaries in the Voynich text = the dot separators of the transliteration. This is an
assumption (see caveats).

---

## 2. Order-2 conditional entropy: the decisive test

H2 is the conditional entropy of a letter given the previous one, in bits, computed on the letter
stream with a word-boundary symbol. **Any 1:1 letter substitution preserves H2 exactly** (it only
renames symbols). So if Voynich is a substitution cipher over a Semitic consonant text, its H2 must
equal that text's H2.

| corpus | tokens | types | alphabet | H1 | **H2** | H3 | mean word len |
|---|---|---|---|---|---|---|---|
| **Voynich** | 35,373 | 7,232 | 25 | 3.857 | **2.251** | 2.015 | 4.45 |
| Hebrew | 234,755 | 13,019 | 27 | 3.915 | **3.324** | 2.774 | 2.54 |
| Arabic | 78,248 | 14,749 | 33 | 4.081 | **3.515** | 2.809 | 4.25 |
| Latin | 62,495 | 11,626 | 26 | 4.074 | **3.399** | 2.766 | 5.69 |
| Italian | 102,005 | 12,897 | 37 | 4.019 | **3.156** | 2.677 | 3.97 |
| German | 115,541 | 13,129 | 30 | 4.086 | **3.174** | 2.513 | 4.84 |
| English | 118,163 | 7,093 | 31 | 4.054 | **3.269** | 2.564 | 4.10 |

Block-bootstrap 95% CI (200 chunks, 30 reps): Voynich H2 **2.251 [2.100, 2.318]**;
Hebrew **3.324 [3.228, 3.371]**; Arabic **3.515 [3.481, 3.520]**; Latin [3.331, 3.409].

The CIs do not overlap. Voynich H2 is **0.91 bits below** Hebrew's lower bound and **1.16 bits below**
Arabic's. Under an injective substitution these are the same number, so the gap cannot be closed by
any mapping of glyphs to Hebrew or Arabic letters. Every one of the seven corpora sits at 3.15-3.52
except Voynich at 2.25.

Robustness:
- Splitting the digraphs (`ch`->c+h etc., 19-symbol alphabet): Voynich H2 = 2.123, H3 = 1.860. Gap unchanged.
- Excluding the boundary symbol (within-word bigrams only): Voynich 2.218, Hebrew 3.807, Arabic 3.671, Latin 3.251.
- Currier A alone H2 = 2.347, B alone 2.124. Both far below any reference.

**The one loophole, stated honestly.** A *lossy* writing system that merges distinct letters into one
symbol can lower H2. Greedy search for the merges that minimise H2:
- Hebrew 27 -> 25 symbols (merge ו and ה into י): H2 = **3.040**. Still 0.7 bits above Voynich.
- Arabic 33 -> 25 symbols (merge ا ل م ن ه ت ب ك all into و): H2 = **2.253**, i.e. it reaches Voynich's value.

So the entropy argument kills injective substitution (which is what an abjad cipher is), and to rescue
the hypothesis you have to posit a writing system that collapses eight distinct Arabic letters,
including the article lam and the most frequent consonants, into one glyph. That system destroys the
information needed to read the text and no attested alphabet does it. It is not a live option.

---

## 3. Positional structure: the one place the abjad idea fits

| corpus | H(initial) | H(final) | H(medial) | H(ini)/log2 A | H(fin)/log2 A | top-3 initials |
|---|---|---|---|---|---|---|
| **Voynich** | 3.464 | **2.508** | 3.335 | 0.746 | **0.540** | 51.8% |
| Hebrew | 4.026 | 3.831 | 4.155 | 0.847 | 0.806 | 36.8% |
| Arabic | 3.740 | 3.661 | 4.222 | 0.741 | 0.726 | 48.9% |
| Latin | 4.188 | 3.562 | 3.963 | 0.891 | 0.758 | 28.9% |
| Italian | 4.072 | 3.218 | 4.024 | 0.782 | 0.618 | 31.0% |
| German | 4.138 | 3.415 | 3.966 | 0.843 | 0.696 | 32.3% |
| English | 4.096 | 3.732 | 3.978 | 0.827 | 0.753 | 33.5% |

Voynich initials: o 20.9%, ch 16.0%, q 14.9%, d 9.5%, sh 8.6%, a 5.1%, y 5.0%, l 4.0% ...
Voynich finals: **y 40.7%, n 16.2%, l 15.6%, r 14.8%**, o 3.4%, s 3.3% (87% in four glyphs).

Two readings:
- Initials: 70% of words start with five glyphs. That is genuinely Semitic-like (Arabic: ا 27.5%,
  و 12.9%, م 8.6%, ف 6.4%, ل 6.2% = 62% in five; Hebrew's top seven letters = 65%). If you are looking
  for a proclitic system (ו-/ה-/ב-/ל-/מ-/ال-/و-), Voynich's initial profile is where it shows.
- Finals: nothing Semitic looks like this. Hebrew's finals are spread (ו 17.0%, ה 13.7%, ל 10.1%,
  י 9.9%, ם 8.7%, ת 7.8%; H = 3.83 bits). Arabic: ا 21.9%, ن 19.0%, م 13.4% (H = 3.66). Voynich's
  H(final) = 2.51 bits, the lowest of all seven corpora by a wide margin. A single glyph ending
  40.7% of all words has no counterpart in either language; the closest thing in Semitic is the
  Arabic accusative/indefinite -an and the Hebrew plural ‎-ים, neither above ~20%.

## 4. Clitic behaviour

**Short words.** A clitic system produces masses of 1-2 letter words. Share of tokens with <= 2 letters:

| | Voynich | Hebrew | Arabic | Latin | Italian | German | English |
|---|---|---|---|---|---|---|---|
| len<=2 | 11.9% | **50.4%** | 15.3% | 16.7% | 32.7% | 8.6% | 24.8% |
| len=1 | 3.6% | **33.1%** | 0.0% | 1.3% | 12.0% | 0.5% | 6.6% |

Voynich's one-glyph words are s(323) y(272) l(172) o(166) r(144) d(53) c(26) ... - they exist, and
they are also among the frequent initials, which is what a preposition/article would look like. But
at 3.6% of tokens they are an order of magnitude rarer than in Hebrew. This is a real negative for the
Hebrew-style hypothesis and neutral-to-weak against Arabic (Quranic orthography attaches و/ب/ل/ال).

**Prefix vs suffix asymmetry.** Strip the first letter (or last letter) and ask: is the remainder an
independent word of the corpus? Weighted over the four most frequent initials / finals:

| | Voynich | Hebrew | Arabic | Latin | Italian | German | English |
|---|---|---|---|---|---|---|---|
| strip initial | **83.9%** | 62.7% | 50.9% | 23.5% | 41.6% | 28.3% | 44.2% |
| strip final | 56.9% | 73.8% | 29.4% | 32.3% | 53.6% | 46.4% | 29.1% |

The *direction* of Voynich's asymmetry (prefix side much more productive than suffix side) matches
Arabic (+21 points) and English, and is opposite to Hebrew (-11) and German (-18). The *magnitude*
(84%) exceeds every real language, which is a warning that the measure is inflated by Voynich's small
alphabet and repetitive vocabulary rather than by real morphology. Read it as: consistent with a
prefixing system, not proof of one.

**The `qo-` prefix.** 5,112 tokens (14.4%) begin with `qo`; 720 distinct stems follow; **93% of those
stems also occur as independent words**. Top stems: keedy(306), keey(303), kain(278), kedy(274),
kaiin(262), kal(191). `o-` behaves the same way (7,233 tokens, 1,444 stems, 86% free stems).
`qo-`/`o-` look like a proclitic attached to a lexical stem, exactly the pattern the abjad hypothesis
predicts - and exactly the pattern a constructed/generated text with a slot grammar also produces.
It is the single most "Semitic" fact in the whole text, and it is not enough on its own.

## 5. Root-and-pattern productivity

Measure: probability that two randomly chosen word *types* share a letter trigram, versus the same
statistic after shuffling the letters inside each word (null), plus an order-1 Markov synthetic
control built from each corpus's own letter bigrams and word-length distribution (this isolates
"letter-level redundancy" from "morphology").

| corpus | observed | shuffle null | z | Markov-synthetic | observed / synthetic |
|---|---|---|---|---|---|
| **Voynich** | 0.0647 | 0.0084 | 739 | 0.0363 | **1.78x** |
| Latin | 0.0751 | 0.0153 | 1096 | 0.0136 | **5.52x** |
| German | 0.0800 | 0.0142 | 962 | - | - |
| Italian | 0.0314 | 0.0087 | 871 | - | - |
| English | 0.0441 | 0.0086 | 666 | - | - |
| Arabic | 0.0075 | 0.0033 | 157 | - | - |
| Hebrew | 0.0027 | 0.0013 | 132 | 0.0010 | **2.60x** |

Voynich's raw trigram sharing (0.065) is in the European range (Latin 0.075, German 0.080), not the
Semitic range (Hebrew 0.0027, Arabic 0.0075). Against its own letter-level Markov baseline it exceeds
by only **1.78x**, less than Latin (5.5x) and less than Hebrew (2.6x). Semitic root-and-pattern
morphology is precisely a mechanism that puts structure *above* the letter-level baseline; Voynich
shows less of it than Latin does. So: no evidence of triliteral-root-style consonantal frames.

## 6. Vowel/consonant slot structure

Best 2-colouring of the letter-transition graph (maximise the share of letter transitions that cross a
single V/C boundary). High = vowels are written and alternate with consonants; low = consonant-heavy,
abjad-like.

| corpus | crossing share | classes found |
|---|---|---|
| Latin | **0.551** | {a e i k o u y} vs the rest - the vowels, recovered unsupervised |
| **Voynich** | **0.489** | {a c e n o y} vs the other 19 |
| German | 0.477 | |
| Italian | 0.454 | |
| English | 0.443 | |
| Arabic | 0.404 | |
| Hebrew | **0.284** | |

Voynich's slot structure is European, not Semitic: it sits next to Latin and German, far above
Hebrew. The procedure also recovers a plausible vowel class {a, e, o, y} (+c, n) for Voynich, the same
kind of class it finds in Latin. Consistent with the successor-entropy profile: Voynich `o` has the
highest successor entropy of any real glyph (H=3.12, 26 distinct successors) - it behaves like a
written vowel, not like a consonant that is sometimes omitted. An abjad does not have such a glyph.

## 7. Substitution decipherment (simulated annealing)

Method: conditional-bigram model of the plaintext language (add-0.5 smoothing), score = sum of
log2 P(b|a) over the ciphertext bigram types, simulated annealing over injective glyph->letter maps
(swap moves, 60 restarts x 15,000 steps, cooling 3.0 -> 0.02, incremental scoring). Word boundary is
mapped to itself. Null = 1,500 random injective maps. Two controls:
- **CONTROL**: a genuine substitution cipher made by encrypting 60,000 words of Hebrew with a random
  letter permutation, deciphered against the Hebrew model. This tests whether the pipeline can solve
  a substitution at all.
- **NEGCTRL**: a substitution cipher of *Latin*, deciphered against the *Hebrew* model. This tests
  whether the score can tell a right answer from a wrong one.

| run | z vs random maps | bits/bigram (plaintext self) | tokens that are real target words, len>=1 | len>=4 | random-map baseline len>=4 (mean / max of 200) |
|---|---|---|---|---|---|
| Voynich -> Hebrew | 4.45 | -3.683 (-3.324) | 22.5% | **6.1%** | 0.4% / 4.1% |
| Voynich -> Arabic | 5.31 | -3.585 (-3.515) | 13.2% | **4.3%** | 0.2% / 3.9% |
| **CONTROL** Heb-cipher -> Hebrew | 6.05 | -3.227 (-3.324) | **100.0%** | **100.0%** | 0.8% / 5.9% |
| NEGCTRL Latin-cipher -> Hebrew | 4.96 | -4.246 (-3.324) | 8.8% | 1.2% | 0.2% / 1.9% |
| Voynich -> Latin | 6.03 | -3.551 (-3.399) | 12.3% | 3.1% | 0.0% / 0.3% |

What this says:
1. The pipeline works. The control recovers Genesis 1:1 exactly from a random substitution:
   `b r'$yt br' 'lhyM 't h $myM w 't h 'rY w h 'rY` = בְּרֵאשִׁית בָּרָא אֱלֹהִים אֵת הַשָּׁמַיִם וְאֵת הָאָרֶץ.
   100% of its tokens are attested Hebrew words.
2. **z is not evidence.** Every source, including the Latin ciphertext that is definitely not Hebrew,
   reaches z = 4.4-6.0. The annealer always finds a mapping that beats random ones by several sigma.
   Anyone quoting a hill-climb z-score as evidence of a decipherment is quoting noise. That is why
   the parent's instruction to demand a statistical case is the right one.
3. On the criterion that does discriminate, Voynich scores 6.1% real Hebrew words among 4+ letter
   tokens - barely above the best of 200 random maps (4.1%) and nowhere near the control's 100%.
   The 6% are the systematic short words the optimiser is forced into (see the mapping below), not a
   decipherment.
4. Best Hebrew mapping found (Voynich glyph -> Hebrew letter):
   a>נ c>צ cfh>ס ch>מ ckh>ק cph>ג cth>פ d>ב e>ש f>ט g>ך h>ז i>י k>א l>ו m>ן n>ם o>ל p>ד q>כ r>ה
   s>ת sh>ע t>ח y>ר.
   Sample: `Tnmrt r'nw nh nHnyyM `lw `lhr ph$t r 'lh `lwbr tlhr qnh lh r 'nyh mHnyyM ...`
   Frequent words under it: daiin->bnyyM, ol->lw, chedy->m$br, aiin->nyyM, chol->mlw, or->lh,
   qokeedy->kl'$$br, qokeey->kl'$$r, qokain->kl'nyM.
   Note what the optimiser did: it mapped the frequent prefix `qo-` onto Hebrew כל+ה/א ("all the",
   "as the"), so every qo- word becomes kl'-something and looks tantalisingly Hebrew. That is the
   trap. It is a frequency artefact: `qo-` is the most frequent initial bigram and `kl'` the most
   frequent Hebrew bigram of the right shape. H2 forbids it: the resulting text still has
   H2 = 2.25 bits, and no Hebrew can.
5. Voynich -> Latin behaves the same way (12.3% of tokens, 3.1% of 4+ letter tokens, z = 6.03,
   gibberish), confirming that the search finds "plausible-looking" output against any model.

---

## 8. Verdict

**The abjad/Semitic hypothesis, in its testable form, is false.** Specifically:

- Voynich cannot be a 1:1 substitution or transliteration of a Hebrew or Arabic consonant text. Its
  order-2 conditional entropy (2.25 bits, CI 2.10-2.32) is 0.9-1.2 bits below both, and substitution
  preserves that quantity exactly. No letter mapping, however clever, can change this. Only a lossy
  system that merges eight Arabic letters into one could, and that is not a writing system.
- The positional profile that an abjad predicts is half-present and half-violated: the initial
  distribution is Semitic-like (70% of words in five initials, `qo-` a productive proclitic with 93%
  free stems), but the final distribution is not remotely Semitic (y 40.7%, H(final) = 2.51 bits, the
  tightest of seven corpora; Hebrew 3.83, Arabic 3.66).
- The clitic signature that actually distinguishes Semitic is missing where it should be strongest:
  11.9% of tokens are <= 2 glyphs, against 50.4% in Hebrew.
- Root-and-pattern productivity is absent as a distinctive signal: Voynich's shared-letter-sequence
  rate is European, and it exceeds its own letter-level Markov baseline by less than Latin or Hebrew.
- The vowel/consonant slot structure is European (0.489, next to Latin 0.551 and German 0.477;
  Hebrew 0.284), and the best bipartition recovers a vowel-like class including `o`, the glyph with the
  highest successor entropy in the corpus. An abjad does not write its vowels.
- The decipherment itself produces gibberish at chance word-attestation levels, while the same code
  recovers a real substitution cipher perfectly.

What would have to be true for the hypothesis to survive: the dot-separated units are not words (so
all word-level tests above are measuring the wrong object), the text is Semitic but the surface string
has been through a non-substitution encoding (in which case the abjad hypothesis makes no testable
prediction about the surface and stops being a hypothesis), or the reference corpora are the wrong
register. The last is the weakest escape: letter-level entropy and clitic structure are stable across
registers of the same language; biblical vs 15th-century scientific Hebrew differ in vocabulary, not
in H2 or in the frequency of ו-/ה-.

## 9. What I would try next

1. **Re-segment the text.** Test whether the dot units are morphemes rather than words: merge or split
   at the `qo-`, `o-`, `ch-`, `-y`, `-dy` boundaries and re-run the H2 and clitic tests on the
   resulting units. This is the only version of the abjad hypothesis my tests do not reach.
2. **Formal slot grammar.** The prefix productivity (93% free stems) plus the narrow final set (87% in
   four glyphs) looks like a generative slot system. Fit an explicit grammar (prefix x stem x suffix
   with a closed class of slots) and measure how much of the corpus it generates and how many degrees
   of freedom it needs. If a small grammar generates most of the text, the morphological reading loses
   its force and "constructed/generated text" becomes the better explanation - which is a question for
   the statistics lane, not mine.
3. **Mater lectionis test.** If a Semitic reader wrote these, the 40.7% final -y should behave like a
   vowel letter (mater lectionis) rather than a consonant: test whether word-final y is predictable
   from the preceding vowel-like glyph (it is highly predictable in Voynich) and compare with Hebrew
   final י and Arabic final ا. A writing system that uses one glyph to close 40% of words is doing
   something other than Semitic orthography.
4. **Only then** retry decipherment with a non-injective map plus a length-constrained word lexicon
   (dictionary attack instead of letter-bigram fit). The bigram objective is the wrong objective: it
   rewards frequency matching, which is exactly the trap in section 7.

## 10. Files

- `vlib.py` - parsing (EVA, OSHB XML, Arabic, Latin/Gutenberg) and statistics.
- `build_corpora.py` -> `corpora.json` - tokenised corpora.
- `stats1.py` -> `out/stats.json` - entropy, positional, clitic, trigram sharing.
- `stats2.py` -> `out/stats2.json` - prefix/suffix asymmetry, successor entropy, `qo-` productivity, Currier A/B.
- `stats3.py` -> `out/entropy.json` - bootstrap CIs, Markov synthetic control, frequent-word decipherment.
- `anneal.py` -> `out/anneal_*.json` - annealing decipherment, nulls, controls, mappings.
- `diag.py` -> `out/diag.json` - word-attestation baselines, V/C alternation.
- `eva_zl3b.txt` - the transcription as fetched (sha256 in `SOURCES.txt`).

## 11. Caveats

- EVA is a transliteration, not the manuscript. Glyph segmentation choices matter at the margin; I
  ran the entropy test both with digraphs (25 symbols) and without (19 symbols) and the conclusion is
  unchanged.
- Treating the dots as word boundaries is inherited from the transliteration, not established.
- Reference registers: biblical Hebrew (10 books) and Quranic Arabic, not 15th-century scientific
  prose. This affects vocabulary-sensitive measures, not letter-level entropy or clitic behaviour.
- OSHB contains ketiv/qere double readings; both were kept, which slightly inflates Hebrew type counts.
- H2 is measured on letters. A language with a genuinely small phoneme inventory (Hawaiian-sized)
  could have a low H2, so the entropy argument rules out Semitic and European languages specifically,
  not every conceivable language.
