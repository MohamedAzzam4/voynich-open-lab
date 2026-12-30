# instinct-four: reading the lab, and where to attack

Instinct lab, branch `instinct-four`, 2026-12-30.

Companion: `labs/instinct/checks/verify.py` recomputes the numbers in section 3 and 4 from `data/` with its own parser and imports none of the existing scripts. Its output is in `checks/results.json`.

> ## Status, corrected the same hour this was written
>
> **This document was written against `main`, which is a day-old seed. It is not the state of this repository.**
>
> After writing it I found four further branches on the remote, all from today:
>
> | branch | last commit | what it carries |
> |---|---|---|
> | `Instinct` | 20:33 | **wave 23**, 1,129 files, 1.23 M lines: a 171 KB `STATE_OF_KNOWLEDGE.md`, 24 lane reports, a 13-round generator arc, 28 real control corpora, a fifteen-measurement band, and an explicit list of withdrawn claims |
> | `Instinct-3` | 19:47 | waves 8 and 9, nomenclator verification, line-state lane, verifier reports |
> | `instinct-two` | 14:16 | EXP-47/48 and EXP-67, a visual lane with the Beinecke IIIF images already fetched and indexed |
> | `gemini-neon` | 06:37 | rounds 11 and 12 (EXP-34 to EXP-39), the round the base snapshot proposes as "next" |
>
> So the lanes proposed below are not untried, and three of the four are already done better elsewhere in this repo:
>
> - **Lane 1**, forward simulation of a lossy word-level code, is the `Instinct` branch's 13-round generator arc (`labs/instinct/generator/`), scored against 28 real corpora on fifteen measurements.
> - **Lane 3**, a frozen benchmark, is that branch's fifteen-measurement band with its nulls and its bias corrections.
> - **Lane 4**, parallel passages, is killed there too, by the phrase-stock lane (`wave19/phrasestock`): 110 types from 70 words, the frequency head recombined. My independent check in section 6 reaches the same conclusion by a cheaper route.
> - **Lane 2**, the word unit and the EVA question, is partly done: `Instinct` §1.15 tests the character level against the merge and finds it does not depend on it, and §4.7 narrows what is left to a non-EVA witness (CD2a, FG2a, GC2a). `instinct-two` has already fetched and indexed the IIIF images.
>
> **Read `labs/instinct/STATE_OF_KNOWLEDGE.md` on branch `Instinct` before this document.** Its §4 lists thirteen open items, each with the number that shows it is open, and its §8 ranks what a new researcher should do next. That is the live programme; this is a snapshot of the seed it grew from.
>
> What survives here as new: the cross-transcription split in section 3 (the boundary effect holds as strongly on the 44% of lines where ZL3b and IT2a agree exactly as on the 56% where they disagree), and the calibration in section 4.1, which is consistent with the `Instinct` branch's band rather than a correction to it. Everything else is re-derivation. The verification script is worth keeping because it imports none of the existing code.

---

## 1. What this repository is

Not a paper and not a working decipherment. It is a snapshot of two independent AI research efforts on Beinecke MS 408, committed in one go on 2026-12-30, with no history behind it.

- `labs/antigravity/` — 33 experiments in 10 rounds, 13 Python scripts (~5,600 lines), 11 round reports in Arabic, raw JSON per round. The substantial part of the repo, and the only place with real structural findings.
- `labs/peer-ai/` — a second swarm working in separate lanes: statistics, three visual reports, five "crack" lanes (labels, verbose/codebook, broad sweep, Romance, Semitic abjad), two generator tests, an HMM test, a section/grammar/copying test, and two rounds of independent verification by a separate agent that re-derived everything from primary data with its own code.
- `docs/REPORT_FOR_PEER_AI.md` — antigravity's reply to the peer bundle. It refutes the peer's i.i.d. conclusion on four metrics, concedes the two peer metrics that break its own slot-cipher model, and proposes a joint next round.
- `data/` — the two standard IVTFF EVA transcriptions: `ZL3b-n.txt` (Zandbergen-Landini v3b, 411,671 bytes, sha256 `bf5b6d4a…`) and `IT2a-n.txt` (Takahashi, 342,104 bytes). The ZL3b hash matches the one the peer verifier cites, so the repo carries the published file, not a modified one.
- `exhibits/` — 20 JPEG crops from the Beinecke scan, 600 to 2100 px, legible down to individual glyphs.

Read as a whole, the repo is a record of two labs converging on the same description of the text from different directions, with one correcting the other and being corrected back. That exchange is worth more than any single conclusion in it.

---

## 2. Does it run, and can the data be trusted

**Code: it runs, but not as shipped.** Every script hardcodes `C:\Users\LOQ\.gemini\…` paths. I copied the 13 scripts out, rewrote the paths, and ran them: 12 of 13 ran, and `run_round10_experiments.py` reproduced its published numbers exactly (`r = 0.4774`, the `4.25×` self-repeat multiplier, the `4.17×` head-to-head, 14 missing folios, 292 starred recipes). The numbers are real and the code is honest about what it computed.

Two limits on that. `run_round8_experiments.py` cannot run from the repo at all: it needs the 59.5 MB Beinecke PDF, which `.gitignore` excludes, so EXP-26 (the pigment-to-text Mantel test) is not reproducible from what is published. And `run_round7_experiments.py` reads round 6's JSON output, so order matters, with no runner, no `requirements.txt` and no test. Dependencies are numpy, pandas, requests, pypdfium2 and pillow.

**Data: standard, and noisier than the reports imply.** ZL3b and IT2a agree on the token sequence of only 44.0% of paragraph lines, with 75.5% positional token identity. Both are legitimate and both are EVA, and they disagree about roughly a quarter of what they read. The three parse conventions in play give 38,966 / 38,835 / 38,219 tokens and `daiin` = 850 / 848 / 798: the labs could not agree on the count of the most common word in the manuscript.

Every word-level statistic in this repo sits on that substrate. It does not invalidate the structural findings below, but it caps their precision and it makes any argument that rests on the reading of a single word worthless.

---

## 3. What the lab established, re-verified here

I recomputed the load-bearing claims from `data/` with my own parser. Conventions: `<->` becomes a word break, `{…}` unwrapped, `[a:b]` resolved to the first reading, both `.` and `,` as separators, paragraph loci only.

| Claim | Repo | Mine | Verdict |
|---|---|---|---|
| Currier B, within line: `qo-` words preceded by a word ending in `-y` | 78.12% | **78.12%** (n = 3,776) | exact |
| same, bare `o-` words | 38.08% | **38.05%** (n = 4,938) | exact |
| the same gap across a line break | +8.50 pts | **+5.91 pts** (45.25 vs 39.34) | collapse confirmed |
| replication on IT2a | 78.01 / 38.15 | **78.01 / 38.15** | exact |
| boundary MI, last char to next first char, Currier B | 0.2479 bits | **0.2485 bits** | confirmed |
| `qo-…y` adjacent self-repeat vs `qo-…n/r/l` | 3.76% / 0.90% | **4.34% / 0.96%** | confirmed |

The sandhi effect is real, it is large, and it replicates on an independent transcription. Two further checks that are not in the repo:

- **It is not one transcriber's word division.** I split the paragraph lines into those where ZL3b and IT2a agree exactly (44.0%) and those where they do not (56.0%). The gap is 38.13 points on agreeing lines and 36.50 points on disagreeing ones. The effect does not depend on the lines the two readings agree about, so it is a property of the manuscript rather than of one scholar's spacing.
- **There is no phrase structure at all.** Zero repeated 5-grams in 18,881; zero repeated 6-grams in 15,224; one repeated 4-gram in 22,783. No phrase in this manuscript occurs twice. (Section 6 explains why this kills a lane rather than opening one.)

The negative lanes are the strongest thing here. Monoalphabetic, homophonic, fixed verbose bigram, HMM and periodic stateful, Semitic abjad, Cappelli shorthand, proper-noun labels: each was killed with a control that cracks the equivalent real cipher, and most are killed by an information argument rather than by a failed search. An invertible per-symbol encipherment cannot lose a bit of conditional entropy and stay decodable, and the Voynich sits about a bit below Latin and Italian on H2. Two labs and an independent verifier reached that separately. It is about as solid as anything in this field.

---

## 4. Where I would not believe the repo without more work

Five things. None is fatal, and the labs caught two of them themselves.

**1. "Boundary sandhi wall, 30× an i.i.d. table."** True as stated, and misleading as framed. The comparison is against a straw man. On the same measure, across-word character MI as a share of the entropy of the next word's first glyph:

| corpus | MI (bits) | share of H |
|---|---|---|
| Voynich, Currier B | 0.2485 | 8.0% |
| Italian (Dante) | 0.1334 | 3.3% |
| English (Austen) | 0.0823 | 2.0% |
| Latin (Pliny) | 0.0542 | 1.3% |

So the effect is two to six times a plaintext language, not thirty times. It is a strong version of a normal property, not a signature that identifies the mechanism, and the repo's headline framing invites exactly the wrong inference from it.

**2. "13 dead ends closed by mathematical proof" and "12 proven laws."** Some are information-theoretic and sound. Others are interpretation in the same clothes: a North Italian origin read off three month names in a later hand, "medical-pharmaceutical-astronomical book" as established genre, and the Currier A/B "Rosetta stone" as an established morphological map when it is a distributional alignment with no external anchor. The index presents all of it at one confidence level, and that habit is the one thing in this repo I would not carry forward.

**3. EXP-23, the "lossy stateful slot-harmonic cipher" reported as matching 12 of 12 fingerprints.** The same document shows it missing the peer's corpus MPD (0.94 to 0.98 against 0.788) and the line-filling correlation. It is a description fitted to the fingerprints, and the peer verifier's control shows a wrong key can fit better than the truth. Fitting is not identification.

**4. Line filling.** The peer called it refuted, corrected the sign of its own statistic in `14b`, and its verifier then measured a weak but real effect (−0.209, about 10σ, 4.4% of variance). The honest reading is "weak end-of-line filling", which is also what a line-by-line generator with no physical fit predicts. Live question, not a closed one.

**5. Section topicality.** The 90σ figure is against an i.i.d. token null. Against a page-level null it is about 6σ, and the effect is a modest shift in average word frequencies: a page is about 18% closer in JS to its own section than to the rest. Real, and weaker than advertised. The section labels are also a modern editorial classification derived from the drawings, not something the manuscript states.

---

## 5. The constraint that decides the search space

One number in this repo does more work than the rest: the conditional entropy. H2 per symbol is about 2.1 to 2.3 bits for the Voynich against 3.2 for Latin and 3.0 for Italian, at a similar alphabet size and a similar unigram entropy.

An invertible encipherment cannot destroy that much information and remain decodable. The lab reaches the same conclusion and it is right. What follows:

- The plaintext, if there is one, went through a process that **discards** information: a lossy word-level code, an abbreviation system, or a coarse bucketing of a larger vocabulary.
- The unit of the search is the **word**, or the abbreviation group, not the letter.
- A candidate mechanism has to be lossy in the specific way that produces the observed statistics, not merely "a code".

That also puts a specific and historically ordinary answer on the table that the repo never tested: a 15th-century medical practitioner's abbreviation-heavy shorthand. It is lossy, it is word-level, it is what a herbal-and-recipes book of that period actually looks like, and it fits a text whose statistics are a table of words with no phrase structure.

---

## 6. The attack: four lanes, three worth opening, one to kill

> Read the status block at the top first. Three of these four are already done on branch `Instinct`, and better. What follows is the reasoning that led to them, kept because the reasoning is still the right frame, not because the lanes are unclaimed.

### Lane 1 — forward simulation of a lossy medical abbreviation code. Open.

Instead of decoding the Voynich, encode something into it. Take a real 15th-century medical-pharmaceutical text in Latin, Italian or German, apply a lossy abbreviation scheme of the kind those manuscripts actually use (suspension, contraction, superscripts, standard sigla, coarse bucketing of inflections), and ask whether the output lands inside the Voynich fingerprint envelope: H1, H2, index of coincidence, word-length distribution, minimal-pair density, boundary MI, adjacent-repeat profile, section dependence.

Why this direction: every attempt in this field runs plaintext ← ciphertext and drowns in the same underdetermination. The reverse direction is a one-sided test with a fixed answer. It can only kill or narrow, which is what the field actually needs.

Why a swarm: the space is language × abbreviation system × bucketing × segmentation. Each trial is cheap, independent, and scored against a fixed statistic set. That is parallel work with no cross-talk, the shape multi-agent work is genuinely good at.

The falsifier, fixed in advance: if no plausible abbreviation scheme from any of the three languages lands inside the envelope on five independent statistics at once, the abbreviated-plaintext family is dead and the repo's own conclusion (a code system, not a language) gets its strongest support. If one does land, we have a decoding *procedure* and a corpus to test it against.

The trap: a scheme with enough free parameters always fits. Parameter count has to be fixed before the run, and the fit judged on held-out statistics, not on the ones used to choose the scheme.

### Lane 2 — the word unit itself, from the images. Open.

Stop trusting EVA. Build glyph-level ground truth from the Beinecke images, which are open: the IIIF manifest for MS 408 serves 213 canvases at 2972×3766 with no authentication and a level-2 image service, so any region can be pulled at native resolution.

The questions it settles:

- Do EVA word spaces correspond to physical gaps on the page, or are some of them the transcriber's judgement?
- Is `qo-` one written unit, or a gallows followed by a separate `o`?
- Where ZL3b and IT2a disagree on 56% of lines, is the disagreement systematic (one shape read two ways) or random?
- Does the `-y → qo-` effect exist at the stroke level, independent of where anyone put a space?

Why it matters more than another statistical pass: if the word unit is an EVA convention rather than a manuscript fact, a large part of this literature, including this repo, is measuring the transliteration. It is the one assumption everybody shares and nobody has tested at scale.

Stated honestly: about 15 pixels per millimetre at native resolution. Enough to segment glyphs and measure gaps. Not enough for stroke order or ductus.

### Lane 3 — a frozen benchmark. Open, cheap.

Fix the statistics, the nulls and the anti-illusion checks into one harness that any candidate has to pass blind:

- held-out prediction: tune on 80% of folios, predict the rest, beat the null;
- plaintext gates that do not reward fluency: dictionary hit rate far above the generator null (the peer measured 3.16% for a bigram generator and 100% for a true decipherment);
- no many-to-one mapping, which buys 0.09 to 0.79 bits of fake fit;
- a wrong key must not be able to outscore the right one;
- cross-transcription agreement: the same result on IT2a, and on the subset of lines where the two readings agree exactly.

This is not a research lane. It is what stops eight agents from producing eight fluent translations by morning. It costs about a day and it is worth more than the other three.

### Lane 4 — internal parallel passages. Kill.

The repo's own next-round plan (`EXP-34`, `EXP-35`) is to apply the Currier A→B morphological map and search for parallel passages between Herbal A, Herbal B and the 292 starred recipes. There is nothing to find. The paragraph text has 18,881 distinct 5-grams and zero repeats, 15,224 distinct 6-grams and zero repeats, and one repeated 4-gram in 22,783. An i.i.d. draw from the same word table also produces zero repeated 5-grams, so the absence is expected rather than surprising. Either way, a parallel-passage search has no material. Kill it before a lane spends a week on it.

---

## 7. What "working" looks like

The trap in this field is that every proposed solution is judged by how plausible the plaintext looks, and an LLM can make anything look plausible. The criteria have to be mechanical and fixed before the candidate is seen.

A result counts when:

1. it predicts held-out text above the null, on folios it was not tuned on;
2. its plaintext passes the dictionary gate far above the generator null, not near it;
3. the mapping is invertible;
4. it predicts the fingerprints as **consequences** rather than fitting them as parameters: a mechanism that explains `-y → qo-` should produce the rule, the 8% boundary-MI share, the H2 deficit and the absence of repeated 5-grams without a parameter for each;
5. it survives on IT2a, and on the subset of lines where the two transcriptions agree;
6. it is scored blind, and the score is published before the interpretation.

A result does not count when the plaintext is merely fluent, when the mapping collapses several symbols onto one, when the fit is measured on the data used to choose the model, when the same procedure fails on Latin or Italian, or when the "translation" appears only in the words the solver was free to choose.

---

## 8. What I would kill, and why

- **Letter substitution, homophonic and fixed verbose ciphers.** Dead on an information argument with working controls. Not worth another agent-hour.
- **Name-list and crib matching** (stars, months, constellations, plants). Done, negative, and the label data cannot support it. The peer's own caveat is decisive: 30% of label loci differ between the two transcriptions, so any letter-level match can be a transcription artifact.
- **Any further generative model fitted to the fingerprints.** That is what EXP-23 was. A model with enough parameters matching 12 of 12 is a description, not a discovery.
- **Plant identification from the drawings.** A century of failure, and the peer's visual lane already produced one confident visual claim that was false (jar labels said to repeat the same string).
- **Letting an LLM read the manuscript and translate it.** It will always produce something. The peer's own control shows the objective ranks a wrong key above the right one.

---

## 9. The honest prior, and what we get if the manuscript stays unread

A century of serious attempts, including the 2021 Annual Review survey the peer lane cites (Bowern and Lindemann), has produced no demonstrated decipherment, and the best current scholarly position is that the text has real structure and no demonstrated reading. The chance that a swarm cracks it in a week is low, and I would not promise otherwise.

What is winnable:

- deciding whether the word unit is real (lane 2), which either validates or demolishes the substrate the whole literature rests on;
- a decisive keep-or-kill on the abbreviated-medical-plaintext family (lane 1), the most historically plausible answer left standing, never tested in the generating direction;
- a benchmark that makes the next claim checkable instead of merely confident (lane 3).

All three are worth having even if the manuscript stays unread, and none of them requires the word "deciphered" to be true.

---

## 10. Reproduction

```
python3 labs/instinct/checks/verify.py          # prints the numbers
python3 labs/instinct/checks/verify.py --json   # writes checks/results.json
```

Standard library only. Control corpora (Italian, English, Latin) are fetched from Project Gutenberg when the network is available; the Voynich numbers compute without it.

For the existing lab scripts: copy `labs/antigravity/scripts/*.py` to a scratch directory, replace the hardcoded `C:\Users\LOQ\…` paths with that directory, place `ZL3b-n.txt` and `IT2a-n.txt` there, and run them in round order (round 7 reads round 6's JSON). Round 8 additionally needs the full Beinecke PDF, which is not in the repo.
