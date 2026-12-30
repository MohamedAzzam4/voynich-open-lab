# Experiment registry

Numbering continues at `EXP-40` so the antigravity lab's published next-round targets
(`EXP-40` to `EXP-42` in `voynich_round12_handoff.md`) keep their numbers. One id, one
question, one owner. A lane claims its id here before it runs the experiment.

| ID | Lane | Question | Status | Artifact |
| --- | --- | --- | --- | --- |
| EXP-40 | content-tests | Is conjugate bifolio symmetry scribal sitting drift or shared content vocabulary? Split the similarity into top-50 function words and rare content words (df <= 10). | done | content-tests/results/EXP-40.json |
| EXP-41 | content-tests | Do Herbal <-> Quire 20 pairs share real 2- and 3-gram phrases once recipe length and unigram profile are matched? | done | content-tests/results/EXP-41.json |
| EXP-42 | coordinator | Cross-lab replication both ways: does every headline claim on `origin/Instinct` and `origin/gemini-neon` survive independent code? | in progress | RECONCILE.md, tests/ |
 HEAD
 HEAD
| EXP-43 | content-tests | Predictive bifolio test: train the pairing rule on 8 quires, predict the 9th. In-sample fit or mechanism? | done | content-tests/results/EXP-43.json |
| EXP-44 | generator-nulls | Does a generator built only from the agreed constraint set stay below 15-feature AUC 0.65 on both pre-registered protocols? | done, FALSIFIED (0.779 protocol A, 0.760 protocol B) | generator-nulls/results/EXP-44.json |
| EXP-45 | structure-codebook | Is the sandhi wall a self-compatibility loop that also generates the 0.9% adjacent-repeat rate, and does a loop model reproduce the cross-line collapse? | done | structure-codebook/results/EXP-45.json |
| EXP-46 | structure-codebook | Type inventory: the text carries ~37% more types than a stationary process. Which channel supplies them, and is it page-local? | done | structure-codebook/results/EXP-46.json |
| EXP-47 | visual | Reproduce the Quire 20 red-vs-hollow star test and the f49v margin column from the page images, with the PDF handling that the earlier branch could not ship. | done (split) | visual/results/EXP-47.json |
| EXP-48 | visual | Jar labels (40 `Lc` loci): second reader, wider net over illustration labels, and the 2.1x prose-perplexity ratio on a pinned language model. | done (partial) | visual/results/EXP-48.json |
| EXP-49 | structure-codebook | Which formal model (verbose cipher, codebook with a key, constrained grammar, hoax) survives the arrangement layer? | done | structure-codebook/results/EXP-49.json |
| EXP-50 | structure-codebook | POST HOC, exploratory: does a closed position-conditioned word table plus a junction rule plus a repeat rate reproduce the arrangement block and the character statistics? | done (post hoc) | structure-codebook/results/EXP-50.json |
| EXP-51 | structure-codebook | Does the prose around the object-bound label layer behave differently from prose with no label layer, and does the junction rule cross the layer boundary? | done (post hoc) | structure-codebook/results/EXP-51.json |
| EXP-52 | generator-nulls | POST HOC, proposed by the generator lane: how far from the real text do the trivial nulls sit, so the AUC target has a floor? | done (post hoc) | generator-nulls/results/EXP-44.json (nulls block) |
| EXP-53 | generator-nulls | POST HOC, round 2: fit each page's letter mix to the real per-page H2, use the ending-class sandhi and add a length constraint. | done (post hoc), FALSIFIED (0.811 A, 0.743 B) | generator-nulls/results/EXP-53.json |
| EXP-54 | generator-nulls | PRE-REGISTERED round 3: letter mix at 0.22, boundary lift 1.10, rare inventory 0.20, per-page H2 fit, ending-class sandhi. | done, FALSIFIED (0.763 A, 0.753 B; types and BMI gates met, line fill failed) | generator-nulls/results/EXP-54.json |
| EXP-55 | generator-nulls | PRE-REGISTERED round 4: boundary-table sampler, separate closing-word draw, longer close window. | done, FALSIFIED (0.768 A, 0.741 B; type count and mean length pass, boundary MI 0.148 and line fill -0.072 fail) | generator-nulls/results/EXP-55.json |
| EXP-56 | generator-nulls | The family boundary: across four scored rounds and nine tuning rounds, can any setting move line fill toward -0.197 without pushing mean word length out of band? | done, boundary recorded (best scored A15 0.763, best tuning 0.714) | generator-nulls/REPORT.md section 13 |
| EXP-57 | structure-codebook | E1, the line-unit test to the formal brief: does the sandhi gap scale with the written line? | done, WORD_PAIR_stable (short/long ratio 1.10 against a 0.6 threshold, p = 0.69); supersedes the lane's interim version of 30 Dec 08:49 | structure-codebook/results/EXP-57.json |
| EXP-58 | structure-codebook | E2, the codebook-consistency test to the formal brief: do distant pages share types at the closed-codebook rate? | done, PER_PAGE_TABLE: below 0.90 of the closed prediction in every bin, slope -0.052 per bin; supersedes the interim version of 30 Dec 08:49 | structure-codebook/results/EXP-58.json |
| EXP-59 | generator-nulls | E3, the content-residue test: does the real text carry topic structure a matched generator cannot? | done, NO VERDICT (five-way match unreachable, line fill fails); trend +0.026 bits | generator-nulls/results/EXP-59.json |
| EXP-60 | generator-nulls | E4, the sharper null: can a permutation null keep within-page repeats and destroy only page association? | done, INCONCLUSIVE (the null is invalid: swap makes vocabularies disjoint, overshoots to 0.41 against 0.248) | generator-nulls/results/EXP-60.json |

| EXP-61 | generator-nulls | E5, section cross-test: does a classifier trained on the synthetic corpus transfer to real pages? | done, no content reading (0.512 inside the null band); the within-corpus asymmetry 0.878 against 0.512 is the lead | generator-nulls/results/EXP-61.json |
| EXP-62 | generator-nulls | E6, cross-quire section classification: train on real pages from some quires, test on held-out quires, generator as control | done, CONTENT READING SUPPORTED (0.817 against control 0.561, gap +0.256 [0.134, 0.378]) | generator-nulls/results/EXP-62.json |
| EXP-63 | generator-nulls | E7, hand-stratified control: does the section gap survive within one hand? | done, CONTENT NOT SCRIBES (Hand 2: 0.905 against 0.714, gap +0.190 [0.071, 0.333]); no committed driver, run through the e6.py pipeline | generator-nulls/results/EXP-63.json |
| EXP-64 | generator-nulls | E8, register control: do the generator's per-page channels carry section information? | done, CONTROL VALID (0.268, below the null mean 0.352); no committed driver, run through the e6.py pipeline | generator-nulls/results/EXP-64.json |

Rules:

- An id is never reused. A rerun with a changed method gets a new id, and the report
  says which id it supersedes.
- The status column moves through `open -> claimed -> done`, plus `abandoned` with a
  one-line reason. An abandoned experiment stays in the table.
- A lane may update the Status cell of its own rows. Every other edit to this file is
  the coordinator's, so two lanes cannot collide in one table.
- A result without a pre-registered threshold is reported as `INCONCLUSIVE` by default,
  and marked post hoc in this table.
