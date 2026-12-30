# Independent verification: Voynich Manuscript swarm claims

Verifier: separate task agent. I did not read or re-run any swarm code. Everything below was recomputed from primary data in this workspace.

## Data

- ZL3b-n.txt, fetched 2026-12-30 from https://www.voynich.nu/data/ZL3b-n.txt
  - 411,671 bytes, 8,510 lines, header "#=IVTFF Eva- 2.0 M 5", "Version 3b of 13/05/2025"
  - sha256 bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc (matches the expected bf5b6d4a...)
- Latin reference: Caesar, Bellum Gallicum I-VII, https://www.thelatinlibrary.com/caesar/gall1.shtml ... gall7.shtml, 275,834 letters
- Italian reference: Dante, La Divina Commedia, Project Gutenberg ebook 1000, https://www.gutenberg.org/cache/epub/1000/pg1000.txt, 398,751 letters
- Name lists: Wikipedia "List of proper names of stars" (714 IAU names, fetched 2026-12-30), Wikipedia "IAU designated constellations" (88 Latin names + genitives), Latin month and zodiac names
- Hebrew/Arabic corpus: not fetched. No verdict below depends on it.

## Parse conventions (these matter)

IVTFF uses both "." and "," as word separators (commas appear at line ends). Inline markup `<!...>`, `<%>`, `<$>` removed; `[a:b]` resolved to the first reading; `{}`, `?`, `!`, `*`, digits and `@nnn;` codes stripped. Digraph treatment for entropy: cth, ckh, cph, cfh, ch, sh each merged to one symbol.

Result: 5,612 text loci, 38,219 word tokens, 8,544 types, 6,086 hapax, mean word length 5.08.
Token counts by locus type: paragraph 34,311, circular (astro) 2,372, label 1,175, right-justified 350.

## Verdicts

| # | Claim | Verdict | My number vs theirs |
|---|-------|---------|---------------------|
| 1 | ~38k tokens, ~8.1k types | CONFIRMED (scale) | 38,219 tokens, 8,544 types |
| 1b | "daiin" 848 vs 739 | both wrong | 798 on ZL3b |
| 2 | H1 ~3.9, H2 ~2.0-2.3 vs Latin 3.2 / Italian 3.1 | CONFIRMED | H1 3.880, H2 2.295; Latin 3.305; Italian 3.126 |
| 3 | Substitution solver: control recovered, Voynich 0.5-1.0 bits worse | CONFIRMED (my gap 1.05, top of range) | control 100% recovered; Voynich 3.825 vs Latin 2.777 bits/sym |
| 4 | Labels ~3%, no star/month/constellation matches, herbal has ~no plant labels | CONFIRMED on names; PARTLY on the herbal count | 3.07%; 0 strict matches; herbal 11 candidate strings on 5 pages |
| 5 | i.i.d. word codebook reproduces H1/H2/lengths; slot generator does not | CONFIRMED | i.i.d. dH2 +0.002, length L1 0.006; slot dH2 +0.659, L1 0.163 |
| 6 | Voynich IoC ~0.078, at/above Latin; homophonic would give ~0.04-0.05 | CONFIRMED | 0.0771 raw EVA, 0.0813 digraph-merged; Latin 0.0728; homophonic sim 0.032-0.037 |
| 7 | Zipf slope near -1 | CONFIRMED | -1.10 (ranks 10-5,000), -1.02 (ranks 1-1,000) |

## Detail

### 1. Parse scale and the daiin discrepancy

38,219 tokens and 8,544 types. The type count is 5% above "8.1k", which is within "about" but worth stating precisely.

"daiin" occurs 798 times as a token (766 in paragraph loci, 24 in astro circular text, 5 in labels, 3 in right-justified lines).

- 739 is reproducible, at 738, if a parser splits only on "." and not on ",". That drops 2,745 tokens (total 35,474) and loses 60 daiin. It is a parsing bug, not a transcription difference.
- 848 is not reproducible as a token count under any convention I tried (both alternatives expanded 799, longer-alternative reading 798, hyphen-join 798, digits kept 798). A raw word-boundary string count over the file gives 853, which counts "daiin" inside bracket alternatives and other markup, not tokens. 848 looks like that kind of string count.
- Word-initial matches ("daiinoly" etc.) give 836, also not 848.

So neither agent's number is the ZL3b token count. The right number is 798.

### 2. Entropy

Order-1 conditional entropy H(X_t | X_{t-1}), letters only, word space included as a symbol:

- Voynich (digraph-merged, 31 symbols): H1 3.880, H2 2.295, H3 2.066
- Voynich without the space symbol: H2 2.542
- Latin Caesar: H1 3.994, H2 3.305 (3.455 without space)
- Italian Dante: H1 4.023, H2 3.126 (3.410 without space)

Gap to Latin: 1.01 bits with space, 0.91 without. Gap to Italian: 0.83 / 0.87. The anomaly is real and about a bit. Absolute values move by ~0.25 bits depending on whether the word space counts as a symbol; that alone explains small disagreements between agents (2.0-2.3 vs 2.5).

Robustness: paragraph-only text gives H2 2.260. Truncating Latin to the same 174k characters gives 3.298, so corpus size is not driving the gap.

### 3. Substitution decipherment

My own hill-climbing/annealing solver, 20 cipher symbols mapped bijectively onto Latin letters, cost = mean negative log2 trigram probability under an interpolated Latin model (0.72 trigram, 0.24 bigram, 0.04 unigram) trained on Caesar I-VI.

- Control: held-out Caesar VII (53,465 chars) enciphered with a random substitution. Plaintext cost 2.7775 bits/sym, ciphertext 7.6184. Solver recovered 23 of 23 letters correctly (accuracy 1.00) at 2.7768 bits/sym.
- Voynich: best of 9 restarts 3.825 bits/sym (restart spread 3.82-4.16). Gap to Latin plaintext 1.05 bits/sym.
- Cross-check with an Italian trigram model: Italian plaintext 2.744, best Voynich 4.17, gap 1.42 bits.

So the control is confirmed and the Voynich gap is confirmed, but my gap sits at the top of the claimed 0.5-1.0 range rather than inside it, and it is larger under an Italian model.

### 4. Labels

1,175 label tokens = 3.07% of 38,219. 854 distinct. 48% of distinct label types also occur in running text, i.e. labels are drawn from the ordinary vocabulary.

Name matching (854 distinct labels, lowercase, letters only):
- Latin star/constellation/month/zodiac set (2,629 strings: 88 constellation nominatives and genitives, 27 descriptive heads x 88 genitives, 12 months, 12 zodiac, plus Regulus, Spica, Capella etc.): 0 exact matches.
- IAU star-name list (795 strings): 1 exact match, "ain", a 3-letter Arabic-derived name. Coincidence.
- Permissive transliteration (ch->c, sh->s, cth->ct, ii->i, y->i, k->c, v->u): 1 match ("chor").
- Consonant-skeleton matching: 132-142 hits, but skeletons are short and the rate is not interpretable.
- Edit distance <=1 to any name: 48 hits vs a shuffled-label null of 15.8 +/- 3.6. Restricted to labels of 6+ characters (where chance is negligible): 11 hits vs null 3.0 +/- 1.7, and every hit is junk ("calsain", "cfali", "ctali", "ocori").

Verdict: no star, month or constellation names in the labels. The small excess over chance comes from Latin-like phonotactics in EVA (al-, -ol, -ar), not from name correspondences.

Herbal section (f1-f66, 132 pages): 87 label tokens on 8 pages. 71 of those tokens are single letters on three alphabet/key pages (f49v, f57v, f66r). Excluding those pages: 11 distinct multi-letter strings on 5 pages (ytoail, ios, an, on, dd, oteeeon, oiil, keeredal, otaim, dam, alam). So "essentially no plant labels" holds, but "about 3 candidate strings in 129 pages" undercounts; I get 11 on 5 pages.

### 5. Codebook

Real text: H1 3.880, H2 2.295, mean length 5.083.

- i.i.d. draws of 38,219 words from the empirical word distribution: H1 3.881, H2 2.297, length distribution L1 distance 0.0057.
- Prefix + stem + suffix with independent slots (40 prefixes and 60 suffixes learned by frequency, 3,000+ stem types): H1 3.971, H2 2.954, length L1 distance 0.163.

The i.i.d. word model reproduces the character statistics almost exactly; the independent-slot model misses H2 by 0.66 bits and shifts the length distribution (it produces almost no 1-letter words, 0.4% vs 3.5%). Claim confirmed. Caveat: the slot result depends on the chosen inventory, so this confirms "independent slots fail", not "no slot model could ever fit".

### 6. Index of coincidence

- Voynich: 0.0771 on raw EVA (25 symbols), 0.0813 digraph-merged (31 symbols)
- Latin: 0.0728, Italian: 0.0716
- Homophonic cipher built from Latin, symbols per letter proportional to letter frequency: 33 symbols -> 0.0374, 37 -> 0.0321, 46 -> 0.0242, 54 -> 0.0201

Voynich sits at or above plain Latin, and a homophonic cipher pushes IoC to 0.03-0.04, even lower than the claimed 0.04-0.05. Claim confirmed.

### 7. Zipf

Slope of log frequency vs log rank: -1.10 for ranks 10-5,000 (freq >= 2), -1.02 for ranks 1-1,000, -0.64 for the top 100. Language-like. Confirmed.

## Trap flags

(a) Many-to-one mappings. Tested directly. Allowing the 20 Voynich symbols to map onto Latin letters with duplicates (not a permutation) improves the fit from 3.82 to 3.07 bits/sym, and the optimizer collapses onto 6 distinct letters. That is a 0.75-bit free gain from a non-invertible mapping. It still does not reach Latin (2.78), but any result that reports Voynich fitting "as well as" or "better than" real text is almost certainly buying the fit with many-to-one mappings or with a target model trained on the decoded output.

(b) Frequency matching. I could not test a specific qo-/Hebrew mapping without the agents' code. The signature to reject: assigning the most frequent Voynich word or bigram to the most frequent target-language word or bigram (qo- to a top Hebrew bigram, daiin to "and"/"et"/"e"). Such an alignment is forced by frequency, produces no predictive success, and is not evidence.

## Other load-bearing findings

1. The token and type counts in the swarm (38k / 8.1k) are approximately right, but the daiin counts are both wrong. Any downstream statistic that used the 739 parse (35,474 tokens) is computed on a corpus that lost every word after a line-end comma.
2. H2 values are convention-dependent (space as symbol or not). Quote the convention or the numbers look inconsistent.
3. Labels are ordinary vocabulary words (48% of distinct label types occur in running text), which is independent evidence against labels being proper names of stars, months or plants.
4. Nothing in my recomputation supports a decipherment. The strongest positive result in the swarm's list is the codebook one, and it is a negative result about structure, not a reading of the text.

## Reproduction

Scripts and outputs in this workspace: parse.py, variants.py, variants2.py, stats.py, stats2.py, model.py, voy.py, solve2.py, more.py, itmodel.py, codebook.py, labels2.py, homo.py, many2one.py; results in solve_results.json, codebook_out.json, labels_out.json, tokens.json, LOG.npy, vseq.npy. Corpora cached: ZL3b-n.txt, latin.txt, italian.txt, pg1000.txt, gall1-7.shtml.
