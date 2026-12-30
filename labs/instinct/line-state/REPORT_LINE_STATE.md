# Wave 23 lane: encodings with line state, and what the line layer is worth

**Instinct lab, 30 December 2026. English. Descriptive and negative results. Nothing here reads the text.**

The prior-work survey and the verifier's fourth pass left one gap named as the largest: **any cipher
that consults the line** — a writer or encoder choosing line-final forms, a last-glyph to first-glyph
link, gallows at paragraph and line starts — was never tested, because every family tested so far
assumed no line state. This lane tests it three ways: what a line layer can carry in bits, whether a
line-planning cipher on a real plaintext reproduces the positional laws, and whether the line layer
can be stripped off the manuscript to leave something more language-like.

All criteria, the split and the nulls below were fixed before the numbers were computed. The split is
the manuscript's pages by parity: parameters are fitted on the even pages, every score quoted as
*held out* is computed on the odd pages.

---

## Bottom line

1. **The line layer carries 0.044 bits per glyph, held out, on both transcriptions.** Conditioning the
   glyph-conditional entropy on the token's line position moves ZL3b from 2.243 to 2.199 and IT2a from
   2.256 to 2.214; the same conditioning *costs* 0.009 to 0.030 bits on every real corpus relaid into
   the manuscript's own line lengths, so the estimator is unbiased and the manuscript's gain is real.
   A finer position class (six cells) buys less, not more: −0.036 and −0.034. In word units the line
   layer is **0.25 bits per token**, which agrees with the independent estimate from the word-position
   mutual information (0.238 to 0.251 against 0.000 to 0.010 on the relaid plaintexts).
2. **That is 4 to 5 per cent of the entropy gap.** The manuscript's held-out 2.114 (Currier B prose)
   sits 1.02 bits below the nearest real corpus in the set (Italian recipes, 3.135) and 1.32 below
   Pliny (3.432). In bits per token the gap is 4.7 and the line layer supplies 0.25.
3. **Creating a line layer where the text has none buys no more than exploiting the one it has.** An
   oracle that deletes every line-final token — the most any line rule could ever remove — gains
   **0.044** bits. A maximally predictable line-final code of 20 or 50 forms gains **0.055 to 0.058**
   and costs 13 per cent of the type-token ratio (0.208 to 0.180). The line layer is not a hiding place
   for one bit, let alone for 1.2.
4. **The positional laws split in two, and only one half is a line-state law.** The break-placement
   laws — line-initial gallows, the length-position ratio, the sandhi — are reachable by a
   line-planning cipher on a real plaintext: with seven parameters fitted on the even pages, three of
   them land inside tolerance on the odd pages (line-initial gallows 0.24 against 0.239, class
   coverage 0.47 to 0.50 against 0.485, length-position 1.08 against 1.06) and the sandhi comes within
   12 per cent. The ending-class laws are not reachable, and not because of the line rule: **the
   manuscript's ending marginals are outside every plaintext's**. 45.1 per cent of manuscript tokens
   end `-y` against 0.0 to 5.8 per cent in the plaintexts, and 2.4 per cent end `-m` against 0.0 to
   15.8. A letter cipher inherits its plaintext's ending marginal, so the six-ending law and the `-m`
   law cannot be produced by any letter-level cipher of these languages, with or without line state.
5. **The `-m` law has a feasibility bound that Latin fails.** At the manuscript's 9.38 tokens per line
   a text can reach P(line-final | ends `-m`) = 0.808 only if its `-m` class is at most 13.1 per cent
   of tokens. Pliny's is 14.7 per cent, so the ceiling at that width is **0.726**; Columella's 15.8
   per cent gives **0.676**; Italian has no `-m` class at all. The manuscript reaches 0.808 because its
   `-m` class is 2.4 per cent — a vocabulary fact, not a line fact.
6. **The line layer cannot be stripped to leave something more language-like.** Deleting the line-final
   token of every line changes the text exactly as much as deleting the line-initial token: held-out
   entropy 2.070 against 2.067, collocation excess 3.012 against 3.009, and both move the text *away*
   from the real corpora's range (3.05 to 3.37 on the same instrument) rather than toward it. Random
   deletion and interior deletion leave the entropy at 2.113 and 2.120. There is nothing under the
   line layer to uncover.
7. **There is also nothing to normalise.** Line-final forms are ordinary word types, not variants:
   84.2 per cent of line-final tokens have an interior type at substitution distance one, against
   91.1 per cent of interior tokens — the line-final position has *fewer* near-variants, not more. The
   line-initial gallows is not a separable marker: stripping the gallows glyph leaves an attested word
   in 74.5 per cent of line-initial gallows tokens, against 72.6 per cent of interior gallows and 80.8
   per cent of all line-initial words. What the line-final position does have is a partly separate
   vocabulary — 663 types occur only at line ends, against 372 ± 9.5 when the line-final slot is moved
   at random inside its line — and that vocabulary is the branch's 803-type class, 1,138 types here,
   53 per cent of them hapaxes: a selection over the same form space, not a code.
8. **What this changes.** The Naibbe-family exclusion rested on "the cipher has no line state". That
   assumption is now tested and it does not hold as an exclusion: a line-state cipher on a meaningful
   plaintext does reproduce the break-placement laws. What excludes the family is the information
   budget, and the budget is now measured — 0.04 to 0.06 bits per glyph, against a 1.0 to 1.3-bit gap
   — so the exclusion no longer depends on an untested assumption about the encoder.

---

## 1. What was asked, and the decision rule fixed before the numbers

The brief: test encodings with line state (line-final forms, last-glyph to first-glyph link, gallows
at paragraph and line starts) layered on a meaningful plaintext; test whether any such mechanism
reproduces the laws **and** the entropy; and test whether the line layer can be stripped from the
manuscript to leave something more language-like.

**Decision rule, fixed in advance.** A line-state family counts as *live* only if, fitted on the even
pages, it reaches on the odd pages (a) the manuscript's held-out glyph-conditional entropy within
0.2 bits, (b) its type-token ratio within 0.02, (c) its repeat fraction within 0.05, and (d) at least
five of the seven positional targets within the tolerance in §5. Anything else is a negative, reported
with the size of each miss. The strip test is a route only if the residue's collocation excess rises
by two standard errors over its own deletion null **and** its held-out entropy moves at least a
quarter of the way toward the real corpora's range.

**Nulls, fixed in advance.** (i) The same cipher with no line state, breaks at a fixed width.
(ii) The same corpus relaid into the manuscript's line lengths, where line position carries no
information by construction, which calibrates the estimator. (iii) Deletion nulls: random token,
line-initial token, and interior token, six seeds each. (iv) A within-line shuffle of the line-final
slot, for the line-final-only type count.

## 2. Instrument

Parsed with the branch's own parser (`wave10/linebreak/code/w10lib.parse_marks`, which reproduces the
canonical corpus exactly: 23,143 tokens, 4,823 types on Currier B prose). Three scopes: Currier B
prose (23,143 / 4,823), all prose A+B on ZL3b (35,062 / 7,104), all prose on IT2a (34,486 / 7,090).

Statistics, all computed by one code path on every candidate:

- **H2**, the conditional entropy of a glyph given the previous glyph with `^` and `$` boundary
  symbols. Every value quoted as held out is an add-0.2 smoothed model fitted on the even pages and
  scored as log-loss on the odd pages; the plug-in value on the whole corpus reads 2.535 on ZL3b A+B
  and 2.349 on B prose, so the two conventions differ by about 0.3 bits and only held-out numbers are
  compared across texts.
- **Position conditioning.** `pos3` is the token's class (first / interior / last in its line);
  `pos6` adds a finer count from each end. `wp` is the within-word class of the glyph (first /
  interior / last), which is a cipher-free control: it measures how much of the entropy is word-edge
  structure rather than line structure.
- **Line-position mutual information** I(w; pos), the mutual information between the token and its
  position class, minus a within-page shuffle null (five shuffles).
- **Bits per token** = H(word) + (glyphs per token − 1) × the pooled within-word conditional entropy.
- **The positional laws** as the branch defines them: P(line-final | ends `-m`), the `-y` rate, the
  803-type class coverage, line-initial gallows, tokens per line, the length-position ratio, and the
  within-line `-y` → `qo-` sandhi lift.
- **Collocation excess** among the corpus's 70 most frequent words, adjacent inside a line, against
  the expectation from each line's own word bag: Σ O log2(O/E) per adjacent top-70 pair.

## 3. What the line layer carries: the held-out decomposition

| corpus | base | + line class | Δ | + word class | Δ | + both |
|---|---:|---:|---:|---:|---:|---:|
| **ZL3b A+B prose** | **2.243** | 2.199 | **−0.044** | 1.795 | −0.448 | 1.758 |
| **ZL3b Currier B prose** | **2.114** | 2.070 | **−0.044** | 1.691 | −0.423 | 1.652 |
| **IT2a A+B prose** | **2.256** | 2.214 | **−0.042** | 1.805 | −0.451 | 1.770 |
| Latin, Pliny | 3.432 | 3.442 | +0.010 | 3.070 | −0.362 | 3.084 |
| Latin, Columella | 3.345 | 3.354 | +0.009 | 2.978 | −0.367 | 2.990 |
| Italian, recipes | 3.135 | 3.144 | +0.009 | 2.736 | −0.399 | 2.750 |
| English, herbal | 3.276 | 3.296 | +0.020 | 2.880 | −0.397 | 2.906 |
| English, technical | 3.218 | 3.233 | +0.015 | 2.803 | −0.415 | 2.824 |
| German, pharmacopoeia | 3.568 | 3.598 | +0.030 | 3.224 | −0.345 | 3.264 |

Three things follow.

- **The line layer is real and small: 0.044 bits per glyph, replicated on the second transcription to
  0.002.** The plaintexts relaid into the manuscript's own line lengths pay 0.009 to 0.030 bits for the
  same conditioning, which is the estimator's own noise; the manuscript's gain is 1.5 to 5 times that
  and in the opposite direction.
- **A finer position class does not buy more.** `pos6` gives −0.041 on A+B, −0.036 on B prose and
  −0.034 on IT2a: the extra cells cost more in estimation than the position detail returns. The line
  layer's information is about the *class* of position, not the exact slot.
- **The word-edge structure is large on both sides and is not the anomaly.** Conditioning on the
  within-word position class takes 0.35 to 0.45 bits off every corpus, manuscript and plaintext alike;
  it is a property of words, not of the manuscript. With both classes in, the manuscript reads 1.652
  to 1.770 against 2.75 to 3.26 in the plaintexts — a gap of 1.0 to 1.5 bits that no positional
  conditioning closes.

In word units, the two estimators agree:

| corpus | I(w; pos), bits/token | line-class gain × glyphs/token | H(word) | bits/token |
|---|---:|---:|---:|---:|
| ZL3b A+B | **0.238** | 0.044 × 4.46 = 0.196 | 10.23 | 17.87 |
| ZL3b B prose | **0.251** | 0.044 × 4.61 = 0.203 | 9.80 | 17.19 |
| IT2a A+B | **0.240** | 0.042 × 4.53 = 0.190 | 10.28 | 18.10 |
| Latin, Pliny | 0.005 | +0.010 × 6.01 = +0.060 | — | 28.14 |
| Italian, recipes | 0.004 | +0.009 × 4.80 = +0.043 | — | 20.69 |
| English, technical | −0.003 | +0.015 × 4.27 = +0.064 | — | 18.44 |

The line layer is 0.24 to 0.25 bits of a token that carries 17 to 18 bits, and the manuscript's deficit
against Italian recipes is (3.135 − 2.114) × 4.61 = **4.7 bits per token**. The line layer is **5 per
cent** of it.

## 4. What a line-state encoding could buy, measured by oracle

If a cipher could make the line-final position fully predictable, how much entropy could it remove?
Two oracles, both on ZL3b Currier B prose, both scored held out on the odd pages.

| arm | held-out H2 | gain over base | TTR |
|---|---:|---:|---:|
| manuscript | 2.114 | — | 0.208 |
| delete every line-final token | **2.070** | **0.044** | — |
| line-final token replaced by a draw from a 20-form code | 2.059 | 0.055 | 0.180 |
| line-final token replaced by a draw from a 50-form code | 2.055 | 0.058 | 0.180 |
| line-final token replaced by a draw from a 200-form code | 2.086 | 0.028 | 0.181 |

Deleting the line-final token removes its information completely and buys 0.044 bits. Replacing it
with a maximally predictable form — a lossy line-final code, the strongest version of the hypothesis —
buys 0.058 and costs 13 per cent of the type-token ratio, which is the signature of the information the
code destroys. **The line layer is worth about 0.05 bits per glyph whether it is exploited or
manufactured, and the gap to a real corpus is 1.0 to 1.3.** Even an encoder free to make every line
ending a form of its choosing cannot move the entropy by a twentieth of what is needed.

## 5. The laws split: break placement is a line law, the ending classes are a vocabulary law

A line-planning cipher on a real plaintext: a letter substitution of Latin (Pliny) and Italian (recipe
book) onto a Voynich-like glyph inventory with five digraph merges and `c` → `qo`, then a break hazard
that reads the length so far, the form of the word that would end the line and the form of the word
that would start the next, plus a within-line sandhi rewrite and a line-initial gallows rewrite. Seven
parameters fitted on the manuscript's even pages; the table is the odd pages.

| measure | manuscript, odd pages | Latin cipher (3 seeds) | Italian cipher (3 seeds) |
|---|---:|---:|---:|
| H2 | 2.354 | **3.446–3.450** | **3.422–3.427** |
| TTR | 0.257 | 0.501–0.504 | 0.251–0.253 |
| repeat fraction | 0.351 | 0.608–0.609 | 0.478 |
| P(final \| `-m`) | 0.778 | 0.370–0.379 | **0.000** |
| P(final \| `-y`) | 0.100 | 0.371–0.381 | 0.330–0.346 |
| class coverage | 0.485 | 0.472–0.498 | 0.239–0.270 |
| line-initial gallows | 0.239 | **0.239–0.251** | **0.245–0.264** |
| tokens per line | 9.47 | **3.26–3.27** | **3.06–3.07** |
| length-position ratio | 1.059 | **1.075–1.091** | **1.043–1.052** |
| sandhi lift | 1.704 | 1.505–1.592 | 0.994–1.041 |

Bold marks a target reached within tolerance. The break-placement laws are reachable — gallows at the
line start, the length-position ratio, and the sandhi within 12 per cent — and the class coverage comes
close on the Latin arm. Three targets are missed on both arms: the `-m` law, the `-y` rate, and the
line width, which collapses from 9.5 to 3.3 tokens once the form boosts are strong enough to move the
`-m` law at all. And the decision rule fails on the entropy by 1.09 to 1.34 bits, on the TTR for
Latin, and on the repeat fraction for both.

**The misses are not the line rule's fault.** They are the plaintext's ending marginals, which the
cipher inherits letter for letter:

| corpus | `-y` | `-m` | `-n` | `-l` | `-r` | `-e` | `-s` |
|---|---:|---:|---:|---:|---:|---:|---:|
| **ZL3b Currier B** | **0.451** | **0.024** | 0.170 | 0.141 | 0.140 | 0.002 | 0.024 |
| Latin, Pliny | 0.000 | 0.147 | 0.054 | — | — | 0.137 | 0.179 |
| Latin, Columella | 0.000 | 0.158 | — | — | — | 0.136 | 0.180 |
| Italian, recipes | 0.000 | 0.000 | 0.070 | 0.056 | 0.022 | 0.231 | 0.001 |
| German, pharmacopoeia | 0.002 | 0.044 | 0.219 | — | — | 0.142 | 0.088 |
| English, technical | 0.053 | 0.025 | 0.082 | — | — | 0.247 | 0.121 |

Nearly half the manuscript's tokens end `-y`; no plaintext in the branch's set puts more than 5.8 per
cent there, and the manuscript's `-y` words are *not* mainly line-final (their line-final rate is
0.100). The `-m` class is the mirror image: 2.4 per cent in the manuscript, 14.7 to 15.8 per cent in
Latin, absent in Italian.

**The `-m` law is a joint constraint, and Latin fails it.** Line-final slots are 1/9.38 = 10.7 per cent
of tokens at the manuscript's width. If a fraction f of `-m` tokens are line-final, then f × rate(-m)
≤ 0.107, so the largest P(final | `-m`) a text can reach at that width is 0.107 / rate(-m):

| corpus | rate(-m) | ceiling at 9.38 tokens/line | 0.808 reachable? |
|---|---:|---:|---|
| ZL3b Currier B | 0.024 | 4.47 | yes (it is the manuscript) |
| Latin, Pliny | 0.147 | **0.726** | **no** |
| Latin, Columella | 0.158 | **0.676** | **no** |
| German, pharmacopoeia | 0.044 | 2.41 | yes |
| English, technical | 0.025 | 4.25 | yes |
| Italian, recipes | 0.000 | class absent | **no** |

A letter cipher of Latin cannot reach the `-m` law at the manuscript's line width, and a cipher of
Italian cannot reach it at all. The law is a statement about a vocabulary whose `-m` class is 2.4 per
cent of tokens — which is the branch's own finding (wave 11: a form class of 217 types, 72 per cent
hapaxes) seen from the cipher side.

## 6. Can the line layer be stripped?

Three strips of ZL3b Currier B prose, each scored against its own deletion null (six seeds).

| arm | held-out H2 | collocation excess, bits | O/E | I(w; pos) |
|---|---:|---:|---:|---:|
| manuscript | **2.114** | **3.123** | **7.56** | **0.255** |
| delete every line-final token | 2.070 | 3.012 | 6.98 | 0.161 |
| delete every line-initial token | 2.067 ± 0.000 | 3.009 ± 0.000 | 6.99 | 0.127 |
| delete one random token per line | 2.113 ± 0.002 | 3.043 ± 0.005 | 7.15 ± 0.04 | 0.227 ± 0.005 |
| delete one interior token per line | 2.120 ± 0.001 | 3.049 ± 0.007 | 7.22 ± 0.04 | 0.236 ± 0.003 |

Real corpora on the same collocation instrument, wrapped into the manuscript's own line lengths:
Pliny 3.373 (O/E 9.85), Italian recipes 3.250 (8.86), English herbal 3.161 (8.20), English technical
3.052 (7.51). The manuscript's 3.123 sits inside that range, and every strip moves it *below* the
range's floor rather than toward it.

- **Deleting the line-final token is indistinguishable from deleting the line-initial token.** H2 2.070
  against 2.067; collocation 3.012 against 3.009; the only difference is in I(w; pos), which falls to
  0.161 rather than 0.127 because the line-final position is the one that carries the class. The line
  layer is not a wrapper over a more ordinary text: it is the same text at both ends of the line.
- **The strip moves the text away from language, not toward it.** Every arm lowers the held-out entropy
  (2.114 → 2.067 to 2.120) and the collocation excess; the real corpora are 1.0 to 1.3 bits *above* the
  manuscript on entropy and at or above it on collocation.
- **Nothing survives to read.** I(w; pos) falls, as it must, but the residue's entropy is still 2.07
  against a real range of 3.05 to 3.57, and its collocation is below every real corpus. Removing the
  line layer does not reveal a language underneath it.

## 7. Is there anything to normalise? Two form tests

If the line-final forms were positional allomorphs of interior words, a reading could be recovered by
normalising them. They are not.

| test | line-final | interior | reading |
|---|---:|---:|---|
| tokens with an interior type at substitution distance one | **0.842** | **0.911** | the line-final position has fewer near-variants, not more |
| gallows glyph stripped, remainder an attested type | 0.745 | 0.726 (interior gallows); 0.808 (all line-initial words) | no gallows-marker effect |
| types occurring only at line ends | **663** of 1,138 | 372 ± 9.5 under a within-line shuffle | a real sub-lexicon, z ≈ 30 |
| line-final types that are hapaxes | 0.529 | — | the class is not a small code |
| line-final token occurrences whose type also occurs interior | 0.681 | — | two thirds are ordinary words |

The line-final position selects a partly separate vocabulary — 663 types appear nowhere else, against
372 expected — but that vocabulary is 1,138 distinct forms, more than half of them used once, not a
code of 20 or 50. And the line-initial gallows is not a marker that can be peeled off: a line-initial
gallows word is no more likely to leave an attested word when its gallows is removed than an interior
gallows word is (0.745 against 0.726), and less likely than a line-initial word of any shape (0.808).
The positional system is a selection over one form space, which is the branch's wave-9 result measured
from the other side.

## 8. What this changes in the record

1. **The Naibbe-family exclusion loses its assumption.** The forward-test lane wrote that the
   positional laws are out of reach "because nothing in the cipher consults the line", and the
   verifier's fourth pass named a line-planning layer as the largest untested gap. Tested: a cipher
   that consults the line does reproduce the break-placement laws on a meaningful plaintext. The
   exclusion of that family cannot rest on the positional laws.
2. **It rests on the information budget instead, and that budget now has a number.** 0.044 bits per
   glyph from exploiting the line layer (both transcriptions), 0.055 to 0.058 from manufacturing a
   maximally predictable one, against a gap of 1.0 to 1.3 bits. Line state is 4 to 5 per cent of the
   entropy question and none of the ending-class question.
3. **The ending-class laws are vocabulary laws, not line laws.** The `-m` law's ceiling at the
   manuscript's line width is 0.726 for Pliny and 0.676 for Columella, and the class is absent in
   Italian; the `-y` class is 45.1 per cent of manuscript tokens against at most 5.8 per cent in any
   plaintext. Any family that reproduces them must reproduce the ending marginals, which is a
   statement about the form space — the branch's open item 4.2, not the line layer.
4. **The strip route is closed.** The line layer is not masking a language: removing it moves the text
   away from every real corpus on entropy and collocation, and the line-final forms are ordinary word
   types rather than variants. Whatever a reading will be built on, it is not underneath the line
   breaks.
5. **One number to carry:** the line layer's information, 0.25 bits per token on both transcriptions,
   measured two ways that agree (0.238 to 0.251 from the word-position mutual information, 0.190 to
   0.203 from the entropy conditioning). It is the tightest quantity the branch has for the line
   layer, and it is small.

## 9. Limits

- **The line-class gain is an upper bound on exploitation, not on manufacture.** A cipher could create
  a stronger line layer than the manuscript's, which is why §4 measures that direction with an oracle
  and a lossy code. Both land at 0.05 bits.
- **The plaintext cipher is one design.** A letter substitution with five digraph merges and a
  seven-parameter planner is not the family's best member; a free codebook could match the ending
  marginals by assigning them, which is the designed-codebook family the verifier's pass 4 already
  flagged as not excluded. What §5 shows is that the *line* rule cannot do that work, not that no
  cipher can.
- **The A+B prose scope differs from the branch's canonical by 99 tokens** (35,062 against 34,963),
  because pages without a language tag are included here. Currier B prose reproduces the canonical
  23,143 / 4,823 exactly, and every headline number in §3 and §6 is quoted on that scope.
- **The collocation instrument is this lane's own** and is not comparable with wave 17's 0.49 bits: it
  reads 3.123 on the manuscript where wave 17's reads 0.49, because the expectation is the line's own
  bag with independent slots and no bias correction. It is used only to compare arms of one table and
  against four real corpora measured the same way.
- **The held-out protocol is page parity.** The manuscript's pages come in section blocks, so the even
  and odd pages are not exchangeable; both halves carry every section, but the split does not control
  for register.
- **The ending-marginal comparison uses the branch's existing corpora**, which are Latin, Italian,
  German, English, Spanish, Arabic and Hebrew; a 15th-century technical text in another language could
  have a different marginal. The `-m` ceiling is arithmetic and holds for any text.
- Nothing here is a decipherment. No number here says what a word means.

## 10. Files

```
wave23/line-state/
├── REPORT_LINE_STATE.md        this report
├── code/
│   ├── lib23.py                parse, glyphs, statistics, the positional diagnostics
│   ├── exp_a.py                the corpus table and bits per token
│   ├── exp_a2.py               the held-out entropy decomposition (§3)
│   ├── exp_b2.py               the line-planning cipher on Latin and Italian (§5)
│   ├── exp_c.py                the strip test and the form tests (§6, §7)
│   ├── exp_d.py                the oracle and the lossy line-final code (§4)
│   └── exp_e.py                the feasibility bound, the sweep, the strip nulls
└── data/
    ├── a01_budget.json         per-corpus entropies, I(w;pos), bits per token
    ├── a02_heldout.json        the held-out decomposition
    ├── b01_cipher.json         the cipher arms, three seeds each
    ├── c01_strip.json          the strip and form tests
    ├── d01_limits.json         the oracle arms, the ending marginals, the sweep
    └── e01_limits.json         the feasibility bound and the replicated strip nulls
```

Reproduce: `python3 lib23.py` (baselines), then `exp_a.py`, `exp_a2.py`, `exp_d.py`, `exp_c.py`,
`exp_e.py`, and `exp_b2.py` (about 65 s, the only fitted arm). Python 3.10, numpy, scipy, no network.
