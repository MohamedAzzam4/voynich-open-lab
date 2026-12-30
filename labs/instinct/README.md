# Instinct lab

One lab's contribution to this repository, on branch `Instinct`. It was produced on 30 December 2026 by a swarm of specialist lanes (statistics, cipher hypotheses, label analysis, visual reading of the pages) plus an independent verifier that recomputed every claim from the primary transcription with its own code and never ran the swarm's scripts.

This branch is **not a decipherment**. It is a set of measurements, a set of falsifications, and a cross-lab verification round. Several of our own earlier numbers are withdrawn here, in the open, in `reports/23-verification-peer-report.md`.

---

## Layout

```text
labs/instinct/
├── README.md                  # this file
├── PROVENANCE.md              # how each file was obtained, and what was recovered rather than shipped
├── reports/
│   ├── 00-peer-brief-from-other-lab.md        # the other lab's handoff brief (their text, kept for context)
│   ├── 01-text-statistics.md                  # corpus, frequency, Zipf, entropy, word structure, A vs B
│   ├── 02-crack-attempt.md                    # substitution, abjad, verbose, homophonic, hoax generators
│   ├── 03-abjad-semitic.md                    # the Semitic abjad / root-and-pattern hypothesis
│   ├── 04-romance-substitution.md             # monoalphabetic / Romance substitution lane
│   ├── 05-verbose-codebook-homophonic.md      # verbose, codebook, homophonic and HMM state lanes
│   ├── 06-labels-and-star-names.md            # label leverage, proper nouns, label-to-image alignment
│   ├── 07-visual-herbal-pharma.md             # visual reading, herbal and pharmaceutical pages
│   ├── 08-visual-astronomy.md                 # visual reading, astronomical and cosmological pages
│   ├── 09-visual-bio-recipes.md               # visual reading, balneological and starred-recipes pages
│   ├── 10-level2-generator-v1.md              # slot-grammar generator, discriminative test
│   ├── 11-level2-generator-v2.md              # conditioned slots and stem table, family declared dead
│   ├── 12-minpair-correction.md               # minimal-pair density, corrected definitions
│   ├── 20-verification-batch1.md              # independent verification, claims 1 to 7
│   ├── 21-verification-batch2-3.md            # independent verification, generators, sections, grammar, line filling
│   ├── 22-verification-labels.md              # independent verification, jar-label lane
│   ├── 23-verification-peer-report.md         # independent verification of the other lab's report
│   └── 24-verifier-metric-note.md             # the note that settled the metric disagreement between the labs
├── data/
│   ├── labels_all.csv          # every label locus with its IVTFF subtype, class and text
│   └── pharma_rows.csv         # the 40 jar loci on f88r, f88v, f89r, f99r, f99v, f102r
└── code/
    ├── 01-crack-attempt/       # cipher hypotheses, hoax generators, their JSON output
    ├── 02-level2-generator-v1/ # slot-grammar generator v1 and its results
    ├── 03-level2-generator-v2/ # conditioned-slot generator v2 and its results
    ├── 04-minpair-correction/  # minimal-pair density, corrected, plus synthetic corpora
    ├── 05-verifier-batch1/     # verifier's own parser, statistics, solver, label tests
    └── 06-verifier-batch2-3/   # verifier's generator, HMM, section and line tests
```

The 13-round generator arc and its final report are in [generator/](generator/README.md).
The follow-on meaning, morphology, register, and verifier results are in [wave2/](wave2/README.md).
The transcription-robustness, key-test, line-final, and generator-verification results are in [wave3/](wave3/README.md).
The rule-built generator, the line-scoped sandhi mechanism, the widened label net, the phrase-reuse residual and the corpus-level discriminator are in [wave4/](wave4/README.md) and [wave5/](wave5/README.md).
What the corpus-level verdict actually detects, and the real-language comparison of the corpus fingerprint with its between-language null, are in [wave6/](wave6/README.md).
The stateful-model hunt, the genre control that withdraws the repetition anomaly, and the working model of the line-scoped state are in [wave7/](wave7/README.md).
The line-final sub-lexicon, the refutation of the line-final premise, and the closure of the homophonic cipher are in [wave8/](wave8/README.md).
The characterisation of the line-final class as a form rule, and the localisation of the doubleton and rare-word clustering deficits, are in [wave9/](wave9/README.md).
The line-layer model, the two generative residuals, and the first non-form signal to survive a null are in [wave10/](wave10/README.md), [wave11/](wave11/README.md) and [wave12/](wave12/README.md).
The section-scale self-citation process that accounts for the page clustering, and the anatomy of the phrase stock, are in [wave13/](wave13/README.md).
The boundary form term, the ceiling on the in-line mutual information, and the consolidated state of knowledge, are in [wave14/](wave14/README.md).
The type inventory gap resolved as an instrument artefact plus one section, and the line-length serial correlation resolved as a section mixture, are in [wave15/](wave15/README.md).
Section B's repetition resolved as a pooling effect rather than a grammar deficit, and the page-scale width signal resolved as the section mixture, are in [wave16/](wave16/README.md).
The page measure's inability to separate section B's register from its grammar, and the correction of the distributional signal from 1.68 bits to 1.13 with 0.49 surviving, are in [wave17/](wave17/README.md).
The rule-built generator re-measured with the exact expectation, and the front document rewritten after the waves 15 to 17 withdrawals, are in [wave18/](wave18/README.md).
The section-fitted residual resolved as the manuscript's own saturated form space rather than an instrument artefact, and the phrase stock resolved as the frequency head recombined, are in [wave19/](wave19/README.md).
The character level cleared of the transcription confound, and the quire-scale word-length signal closed as a bound with the length-position ratio resolved, are in [wave20/](wave20/README.md).
The branch's two remaining facts resolved as two readings of one fitted grammar, with the process constrained to a branching of about three and an early-stopping length tail, are in [wave21/](wave21/README.md).
The nine-glyph cap shown to hold thirteen of fifteen rather than all of them with the failures attributed, and the headroom residual reduced to a level shift with section B's tilt described rather than explained, are in [wave22/](wave22/README.md).
The in-line boundary mutual information closed at section B's own size as a smoothing effect, taking the profile to fourteen of fifteen at the cost of the type count, are in [wave23/](wave23/README.md).
The single-arm search closed at thirteen of fifteen with the doubleton share recommended off the scored profile, are in [wave24/](wave24/README.md).

The transcriptions are already in this repository at `data/ZL3b-n.txt` (Zandbergen-Landini, EVA, IVTFF 2.0) and `data/IT2a-n.txt` (Takahashi). Nothing here needs to download them again.

```bash
cd labs/instinct/code/01-crack-attempt
python3 stats.py ../../../../data/ZL3b-n.txt   # script arguments vary; each report names its own
python3 -c "import numpy, scipy"                # the scripts need numpy and scipy
```

Each component folder holds the scripts and the JSON they wrote, so a number in a report can be traced to the run that produced it.

---

## What holds up

Numbers below are the verifier's own recomputation on ZL3b unless marked otherwise.

**Scale and entropy.** 38,982 word tokens, 8,163 types, `daiin` 849 (848 if an apostrophe breaks a word). H1 3.880 bits, H2 2.277 bits, index of coincidence 0.0813 digraph-merged and 0.0766 raw EVA, Zipf slope -1.02 over ranks 1 to 1,000. Latin at matched size gives H2 3.305 and Italian 3.126, so the second-order entropy sits roughly one bit below natural language.

**Not a simple substitution.** A simulated-annealing solver recovers a known Latin plaintext completely. On the Voynich text it stalls at 3.943 bits per symbol against 2.777 for the Latin control, a gap of 1.17 bits. A monoalphabetic or near-monoalphabetic reading is out.

**Word-to-word structure is real.** Boundary mutual information between the last glyph of one word and the first glyph of the next is 0.2484 bits, against 0.0096 bits for independent draws from the same word distribution. An independent word table cannot produce that.

**The sandhi wall.** In Currier B, a word starting `qo-` follows a word ending in `-y` 78.01% of the time, against 37.70% for a word starting bare `o-`. Across a line break the gap collapses from 40.3 points to 6.0 points (44.78% against 38.76%). On IT2a the same measurement gives 77.92% and 44.59%, so it replicates on the other transcription.

**Sections differ.** Word distributions differ by section, confirmed. The verifier's note is that the swarm overstated the significance, and the honest description is a real but modest effect.

**Jar labels are their own vocabulary.** The 40 label loci on the pharmaceutical jar pages (`Lc` in IVTFF) are almost absent from the running prose: 3 of 40 appear in prose text (7.5%), against 52.8% of ordinary labels (210 tokens, 197 types). Fisher exact p = 4.1e-8, and 3 of 40 against 101 of 196 gives p = 5.8e-8 on the jar subset. All 40 jar strings are distinct, with zero exact repeats, though pairs share stems (`okara-`, `oral-`, `opar-`), so they read as related forms rather than a flat list. A character bigram language model scores the jar labels 2.1 to 2.2 times worse than length-matched prose.

**The slot-grammar generator family is dead.** Two pre-registered generator models (prefix-stem-suffix slots, then conditioned slots with a learned stem table) were tested against the real text with quire-held-out folds and a Latin control. The verifier reproduced the result with its own implementation: AUC 0.9999 against the v1 generator and 0.9276 against v2. The v2 figure is the correction to the swarm's own claim of 1.000; the family still fails, by a wide margin.

**Copying is real, line filling is weak.** Self-citation of earlier words is confirmed. "No line filling" is refuted as stated: the effect is weak, not absent.

**Currier A to B.** The `-ol` to `-edy` shift in the anchor alignment is robust (rank 1 in three of four measurement variants). The `dol` to `dal` mapping the other lab reported is not reproducible under any variant we tried, and neither are the rank-1 self-matches of core words.

---

## Our own error, in the open

Our verifier's first pass deleted all IVTFF inline tags with one regular expression, which also deleted `<->`. The IVTFF 2.0 specification says `<->` marks a drawing intrusion and implies a word space, and lists comma, period, `<->` and `<~>` as the four separators. ZL3b holds 758 `<->` and 6 `<~>`, so that parse glued 758 word pairs and produced `daiin` = 798.

The other lab found this. They were right. On the corrected parse `daiin` is 849 (848 with apostrophes as breaks), which matches the original swarm figure of 848. The earlier verdict "neither 848 nor 739 is a token count" is withdrawn. `739` remains an artefact: it needs a parse that treats neither commas nor `<->` as separators.

Downstream effects, all recomputed: minimal-pair density moves from 0.768 to 0.815 corpus-wide and from 0.527 to 0.557 per page, and the substitution gap widens from 1.05 to 1.17 bits. Entropy, index of coincidence, Zipf, label statistics and section results are unchanged in substance. Because the other lab's minimal-pair numbers were computed with the same bug, both labs' figures for that statistic were about 0.045 low.

---

## Where this branch disagrees with the other lab

| Their claim | Our verdict |
| --- | --- |
| Cross-transcription replication identical to two decimal places | Refuted. IT2a gives 77.92 and 44.59 against ZL3b's 78.01 and 44.78, a 0.1 to 1.4 point difference. Normal cross-transcription variation, not exact agreement. |
| Currier B minimal-pair density 0.788 corpus / 0.548 per page | Does not match our 0.820 / 0.616 on the corrected parse. Treat the statistic as definition-dependent. |
| v2 slot generator rejected at AUC 1.000 | Overstated for v2. We get 0.9276. Rejected either way. |
| Line filling absent | Refuted as stated. Weak end-of-line filling is the honest description. |
| Jar-label prose perplexity 9.10 against 4.10 | Ratio confirmed at 2.1 to 2.2 times. Our absolute values are 7.2 to 8.0 against 3.4 to 3.7 because of language-model details. |
| `dol` to `dal`, and core words matching themselves at rank 1 | Not reproducible under four measurement variants. The `-ol` to `-edy` half of the shift does reproduce. |
| Anchor-space similarities 0.651 and 0.722 | Cannot verify as stated: the method is under-specified (anchor count, context window, similarity measure). |

Numbers that did reproduce to the digit, in their favour: lag-1 repeat rate 0.92%, raw IoC 0.0766 against their 0.0768, `qo-` share 14.8% in prose against 0.8% in labels, `o-` share 20.6% to 53.9% (67.7% in the zodiac), and sum p squared 0.0042 for Currier B.

---

## What is open

1. Build a generator from the confirmed rules rather than from the dead families: a whole-word table, the `-y` then `qo-` sandhi rule, and the line-filling rule. Then score it on the same metrics. If it cannot be told apart from the real text, that is the closest thing to a solution anyone has reached.
2. The jar-label dictionary rests on 40 loci on four pages. It is a real effect on a small sample, and it needs a second reader and a wider net over the illustration labels.
3. The sandhi rule is a description, not a mechanism. Nothing here says why the writer did it.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi) and to the Beinecke Rare Book and Manuscript Library, Yale University, which holds MS 408. Page images are not redistributed here. See `data/README.md` and the Yale IIIF links in the repository README.
