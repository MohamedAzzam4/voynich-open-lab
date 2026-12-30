# Voynich: what the repo is, what is dead, what is left

> **Committed as received. One citation checked, the rest not.**
> The load-bearing claim in section 2 was checked against the paper on 2026-12-30 and it holds. **Zhang & Sheng, "Can Statistics Tell Whether an Undeciphered Text Is Language? Calibrated Tests on the Voynich Manuscript", arXiv:2610.34499, 25 Oct 2026** (https://arxiv.org/abs/2610.34499) reports exactly what this review says it does, and its Table 4 gives the numbers: link across the space 0.204 bits on ZL and 0.187 on IT, against 0.034 to 0.144 across 29 plaintexts, and the same link kept at a line break at **-0.003** on ZL against **0.679 to 1.297** across the plaintexts. Its conclusion is also as reported: HABIT, SPACE and STRING all reach the link and none explains it, all three are rejected on the spaces, and the paper closes with no program passing.
>
> So the base snapshot's "sandhi wall" and its collapse at the line break are published, better controlled, on the same two files, with a plaintext band the snapshot never computes. That is the single most consequential thing in this folder.
>
> **Everything else in section 2 and every row of section 3's evidence column is still unverified** by whoever committed this file: Rozanova & Temerev (arXiv:2608.17096), Parisel (2026), Averyanov (2026), Schwartz (2026), Timm (2026) and the 2026 Cryptologia paper. Treat them as leads to check, not as checked references.

Adversarial review for the `instinct-four` lane. Written 30 Dec 2026.
Sources checked: the repo itself (cloned, read in full, headline numbers re-derived from `data/ZL3b-n.txt`), plus the 2026 literature below.

---

## 1. What the repo actually is

`MohamedAzzam4/voynich-open-lab` is an AI-lab notebook, not a lab. One commit, created 2026-12-30 04:42, 0 stars, 0 forks, 0 issues, one contributor. It contains 33 "controlled experiments" in 10 rounds produced by one agent session (a Gemini/Antigravity workspace, per the hardcoded `C:\Users\LOQ\.gemini\antigravity\brain\...` paths in every script), plus a snapshot of a second AI swarm's reports under `labs/peer-ai/` (that bundle links to a private `files.instinct.com` page, so one of the two "labs" is our own platform's output from earlier today).

It claims no translation and no decipherment. What it does claim is 12 "proven laws" and 13 "dead ends closed by mathematical proof". Both claims are overstated in the same way: most of the laws are known results restated with new numbers, and most of the dead ends were closed between 1970 and 2020 by people the repo never cites.

**What is honest about it.** The arithmetic reproduces. I wrote an independent IVTFF parser and recomputed the two headline results on Currier B:

| Measure | Repo | My independent parse |
|---|---|---|
| `-y` before `qo-`, within line | 78.12% | 78.15% (n=3,688) |
| `-y` before bare `o-`, within line | 38.08% | 37.47% (n=4,857) |
| same, across a mid-paragraph line break | 44.72% / 36.22% | 44.67% / 38.30% |
| line-final `-m` vs interior `-m` | 15.60% / 0.95% | 18.0% / 0.50% |
| boundary MI I(last char; first char) | 0.2479 bits | 0.3229 bits |

Token conventions differ slightly (they get 38,966 tokens, I get 36,541, Zhang & Sheng 2026 get 37,554 on the same file), which moves the MI figure but not the direction of anything. The `peer-ai` verifier lane also caught real errors in its own side's work (unit-mixing in the minimal-pair-density comparison, an entropy equation stated too strongly). That is better practice than most of the field.

**What is not honest.** Three things.

1. **The scripts do not run.** All 15 import from a private Windows scratch directory (`SCRATCH = Path(r"C:\Users\LOQ\...")`) and none reads `data/`. `CONTRIBUTING.md` requires self-contained scripts reading from `data/`. Nothing in the repo meets its own standard, so "reproducible" currently means "you can retype our method", which is the opposite of what the repo is for.
2. **There is no literature.** The only outside names are Timm, Schinner, Rugg, Bowern, Lindemann, Stolfi and Takahashi, and they are targets, not prior art. The repo does not cite Smith & Ponzi (2019), Feaster (2022), Parisel (2026), Rozanova & Temerev (2026) or Zhang & Sheng (2026), which between them contain the repo's headline finding three times over (section 2).
3. **One refutation is a straw man.** "Boundary MI is 30x higher than an i.i.d. word table" is arithmetic, not evidence: under i.i.d. sampling the two words are independent by construction, so the MI is zero by definition. The peer lane had already measured real word order at +0.077 bits per pair, not zero. The correct comparison is against natural languages (0.034 to 0.144 bits), and the repo has that number too, buried.

---

## 2. The novelty problem, stated precisely

The repo's two "discoveries" are the field's most-discussed open anomaly of 2026. All three of these papers report the same thing, better controlled, and the repo cites none:

- **Rozanova & Temerev, arXiv:2608.17096 (Aug 2026).** Glyphs are not letters, tokens are not words, and blanks are not one kind of space. Glyphs at token edges share 0.2 bits of mutual information, more than any prose control. Separators the transcribers marked uncertain are physically narrower on the page (AUC 0.905 from image coordinates), and learned units cross them.
- **Parisel (2026).** Boundary link of 0.230 bits in the manuscript against 0.054 to 0.173 in four natural languages.
- **Zhang & Sheng, arXiv:2610.34499 (Oct 2026).** Link across the space = 0.204 bits on ZL (0.187 on IT), against 0.034 to 0.144 across 29 plaintexts; and "unlike the link in every plaintext it ends at the line break" (ratio -0.003 for the manuscript, 0.679 to 1.297 for the plaintexts).

The line-break collapse is older still: Currier (1976) argued the line is a functional entity, and Ito (2002) measured `qo-` left-context dependence and showed `am`/`dam` sit at line end (56 of 69 `am`, 58 of 91 `dam`). The repo's "Sandhi wall" is Ito's result with a Z-score attached, and its "-m jumps 16.4x at line end" is Ito's `am`/`dam` count restated.

That does not make the measurements wrong. It makes them the starting line, not a finding.

---

## 3. Kill list

Do not spend a night on any of these. The evidence column is why.

| # | Approach | Killed by |
|---|---|---|
| 1 | Monoalphabetic substitution, any language | H2 about 2.3 bits/char against 3.2 for Latin, IC 0.078 against 0.075, no homophone structure (1 of 153 pairs at p>0.01). Closed in the 1970s (Tiltman, Friedman); the repo re-derives it. |
| 2 | Homophonic substitution | 32 symbols for 23 letters caps IC near 0.038; observed 0.078. Simulation confirms it moves the wrong way. |
| 3 | Polyalphabetic (Vigenere/Alberti) | Raises H2 to about 4.3 bits and destroys the Zipf slope. |
| 4 | Verbose cipher, fixed bigram or trigraph per letter | Entropy budget gives 1.0 to 1.4 glyphs per plaintext letter, i.e. no expansion. Rozanova & Temerev's BPE substitution attack recovers 74 to 93% of the key on synthetic Latin and nothing on the manuscript. |
| 5 | Abjad, vowelless Semitic, Hebrew anagrams | Real Arabic abjad gives the highest H2 of anything tested (3.51 bits), the opposite of the manuscript. Hauer & Kondrak's anagram reading is unfalsifiable and was rejected. |
| 6 | "It is a known language, no cipher" | 16-language calibration (Zhang & Sheng): nothing combines this conditional entropy with this positional rigidity. |
| 7 | Named-language claims | Nahuatl/Aztec (pigments and radiocarbon), Cheshire's proto-Romance (untestable rules), Etruscan (extinct before the vellum), Old Turkic/Ardic (goropism, rejected on submission), Romani 2026 preprint (not confirmed), Caspari-Faccini Italian key 2025 (not confirmed numerically), Slavic bukvitsa and Sanskrit (sign count, word length), Ukrainian/Stojko (1970s). All dead or untestable. |
| 8 | Plant-name cribs in the first word of a page (Bax) | The name channel is falsified: the plant name does not survive in the first word, first line, or opening words. |
| 9 | Zodiac degree tables (al-Biruni), Lleida calendar | Both were false positives, one retracted by its own author. |
| 10 | Rugg's Cardan grille as the explanation | Two independent traces come out zero (Averyanov 2026). Rugg survives only as a demonstration that gibberish can look like this. |
| 11 | Timm-Schinner self-citation as the explanation | Fails 5 of 6 discriminative measures (Averyanov 2026) and all 7,030 trials (Schwartz 2026). Note the asymmetry: Zhang & Sheng still find this generator predicts held-out statistics better than any one-key cipher. Dead as "this generator", alive as "the text may be meaningless". |
| 12 | Naibbe as the answer | Greshko says it is not a solution. It reproduces many Currier B statistics but not the vocabulary or the line effects. |
| 13 | i.i.d. word table / pure codebook | The boundary coupling kills it. The repo's own peer lane said so first. |
| 14 | Modern forgery (Voynich, Rudolf II, Kelley) | Vellum radiocarbon-dated 1404-1438; ink and pigments consistent. |
| 15 | Simulated-annealing readings on short cribs, 1-to-1 phonetic keys on labels | False-positive machines: random label sets score 2.9 to 4 hits where the real set scores 4 (p=0.20). The repo's own EXP-25 warning is correct and matches the field's history. |
| 16 | "AI solved it" headlines (2019 Hebrew, 2024 Turkic, 2025 Italian key) | Language identification on ciphered text is not decipherment. None has produced a readable passage. |

---

## 4. What is actually open, ranked by what a lane is worth

**1. The edge-glyph coupling and the two regimes of blank. (Worth one lane. Modeling, not measuring.)**
This is the one structure that no cipher and no generator reproduces: 0.204 bits across the space, dying at the line break, with blanks that fall into two physically different regimes. Rozanova & Temerev's image result (uncertain separators are narrower, AUC 0.905) points at a production process, not an encryption. The open question is mechanical: what writing procedure produces both the coupling and the two blank types? Zhang & Sheng's SPACE and STRING programs tried and failed; that failure is a defined target, not a closed door.

**2. The two-key nomenclator with heavy miscopying. (Worth one lane. Narrow and concrete.)**
It is the only cipher class that survives Zhang & Sheng's calibrated battery, it requires a scribe who miscopies more than half the words, and their solver excludes it in 14 of 16 languages. It stays open only for Arabic and Hebrew. Concretely: implement the Arabic and Hebrew nomenclator solvers and see whether either reads anything; and compute the shortest planted message their search cannot rule out, since "a short message could still hide" is currently a bound with no number attached in the abstract.

**3. Is the book one drifting process or two keys? (Medium. Cheap.)**
Timm (2026) argues the text changes gradually as it grows, and a 2026 Cryptologia paper makes the same case against every static-system assumption. Zhang & Sheng's best-fitting programs need a second key for Currier B or word-class encoding to explain the A/B glyph divergence. The repo's `-ol -> -edy` suffix rewrite is a real handle here, mis-framed as "two dialects". The testable version: does the divergence accumulate smoothly across quires, or switch at a boundary?

**4. Labels as the only anchored text. (Low prior, cheap.)**
The 40 jar labels (`Lc`) are the most anomalous layer in the manuscript and remain unexplained. The month names and zodiac labels have been mined and mostly rejected. Nobody has a good account of why jar labels have a prose-bigram perplexity of 9.10 against 4.10 for length-matched prose.

**5. Material and archival work. (Real, open, and not a compute problem.)**
The erased cipher table in the right margin of f1r (only partly visible under UV), the 1640 Marci letter and the Kircher correspondence, the 14 missing folios, quire and binding structure. The 2024 multispectral work moved this forward. No swarm can help; a person with archive access can.

---

## 5. Straight answer to "is anything left"

For a week of agents pointed at the text: no translation. The calibrated work of 2026 is good and it says the manuscript is not a letter cipher, not a word code, not a syllable code, and not a plain natural language; the copying account fits the held-out statistics best, while the edge-glyph coupling fits nothing. The manuscript may well be structured nonsense, and the honest deliverable of a swarm here is a well-calibrated negative result plus, at best, one small new fact.

The two things a lane could realistically produce this week: a clean replication of the three 2026 calibrated tests with the repo's numbers pinned to one parser, and a first-pass test of the Arabic/Hebrew nomenclator. Everything else is either already published or already dead.
