# voynich-open-lab: plan for the next branch

Draft for review, 30 December 2026. Nothing here is committed and no code has been written on the new branch yet.
Review base: `main` (1b345ae), `origin/gemini-neon` (6dae2c3, Rounds 11 and 12), `origin/Instinct` (816904d, lab `labs/instinct/` plus the 13-round generator arc).

---

## 1. What each branch actually reached

| | `origin/gemini-neon` | `origin/Instinct` |
| --- | --- | --- |
| Adds | Rounds 11 and 12 of the antigravity lab: `EXP-34` to `EXP-39`, two scripts (1,447 + 1,078 lines), two results JSONs, two exhibits, a star-pigment CSV | A second lab under `labs/instinct/`: 20 reports, 59 scripts, four verification rounds, a 13-round generator arc with 13 metric files and two synthetic corpora |
| Method | One family: the "5-axiom" cipher. Start from a real plaintext (Latin, Italian, German, Culpeper's herbal), encode it under the five constraints both labs agreed on, then score the synthetic corpus against real Voynich pages with a held-out-quire classifier | Two tracks: a swarm of hypothesis lanes (cipher, abjad, codebook, labels, visual), then an independent verifier that recomputed every claim with its own code and was told not to run the swarm's scripts. Separately, a generator built only from the constraint set, with no plaintext |
| Best result | `EXP-37A` German Faust plaintext: 15-feature AUC 0.7103, 18-feature 0.7609. Beats both earlier generators on their own metric (i.i.d. 0.743/0.989, v2 0.747/0.995) | Round 11 generator: verifier AUC 0.726 (15-feature 0.719). Reproduces H1, IoC, MPD, page letter mix, top-10 share, max word count without any plaintext |
| New empirical claims | Conjugate bifolio symmetry: manuscript-wide, 9 of 9 multi-sheet quires positive, pure Hand 1 pooled Z = +3.26 (p = 0.0004) and +3.04 on IT2a. Quire 20 splits into 5 topical clusters. Red/hollow star alternation is decorative (falsified) | Pages are letter-level sub-dialects (page-vs-corpus letter TVD 0.120). The type inventory is 37% more productive than a stationary process. Rare types are page-isolated, common types are not. Sandhi is a self-compatibility loop. Jar labels (40 loci) are their own vocabulary, Fisher p = 4.1e-8 |
| Self-correction on the branch | None published; `EXP-35A` Part 2 falsifies its own pharma-bridge result under a length-matched null, which is honest and in the report | Publishes its own parser error in full (`23-verification-peer-report.md`), withdraws the earlier `daiin` verdict, and recomputes every downstream number |

Both branches leave the root `README.md` untouched, so it still describes the Round 10 baseline. Neither branch cross-checks the other's newest work: gemini's `EXP-42` asks for a review of `origin/Instinct`, and the Instinct verifier only saw the peer's Rounds 1 to 10.

---

## 2. Where the two labs now agree

1. Not a simple substitution, homophonic, fixed-bigram verbose, HMM-state, Semitic abjad, or shorthand cipher. Both labs reached this independently and neither later result overturns it.
2. The word list behaves like a codebook. An i.i.d. draw from the manuscript's own word frequencies reproduces H1, H2, IoC, MPD, word length and the frequency profile.
3. The signal lives in the arrangement, not the words: boundary mutual information 0.22 to 0.25 bits against 0.01 for an i.i.d. table, the `-y` to `qo-` sandhi wall, adjacent repeats at 0.9%, weak end-of-line filling.
4. Labels are a separate layer from running prose, and the 40 apothecary jar labels are the most isolated set in the manuscript.
5. Neither lab has a generator that is indistinguishable from the manuscript. Both land at AUC 0.71 to 0.73 on their own protocols. That is the honest ceiling so far.

---

## 3. Where they disagreed, and what my own re-run says

I re-derived the load-bearing numbers with my own parser and my own metric code, and re-ran both of gemini's round scripts on a clean clone.

| Claim | Their number | My number | Verdict |
| --- | --- | --- | --- |
| ZL3b scale, corrected parse (`<->` as space, braces unwrapped) | Instinct verifier 38,982 tokens / 8,163 types / `daiin` 849 | identical to the digit | Confirmed |
| IT2a scale | verifier 37,886 / 8,078 / 864 | identical to the digit | Confirmed |
| ZL3b scale, gemini convention | 38,835 / 8,104 / 848 | 38,982 / 8,163 / 849 | 0.4% apart; bracket and uncertainty-marker handling, not substance |
| Within-line `-y` before `qo-` vs bare `o-` (Currier B) | peer 78.12 / 38.08, verifier 78.01 / 37.70 | 78.05 / 37.93 (n = 3,800 / 5,022) | Confirmed |
| Cross-line gap, same measure | peer 44.72 / 36.22 (4.7x collapse), verifier 44.78 / 38.76 (6.7x) | 45.18 / 38.06, gap 7.1 points, 5.6x collapse | Confirmed in substance; the collapse factor is definition-dependent |
| Same, on IT2a | peer "identical to 2 decimals" | 77.93 / 38.04 and 45.00 / 37.36 | Replication real, the "identical" claim is false |
| Boundary MI, Currier B | peer 0.2479, verifier 0.2484 | 0.2214 over the full paragraph sequence (n = 23,687); 0.2488 is within-line only | Confirmed; the gap is a definition difference, not a disagreement |
| Adjacent repeat rate | 0.92% | 0.836% (paragraph sequence, all repeats) | Confirmed |
| gemini Round 11 script, re-run here | published numbers | results JSON byte-identical after regeneration | Reproducible |
| gemini Round 12 script, re-run here | published numbers | `EXP-37` AUCs and `EXP-38` quire table identical to the report | Reproducible |
| gemini `EXP-39` Part 1 (red vs hollow stars) | all 7 features null | cannot run: the measurement path needs the 59 MB manuscript PDF at a hardcoded Windows path | Not reproducible from the repo; the committed CSV only supports the page-level part |

---

## 4. Gaps that block the next step

**On `origin/Instinct`:**
- The generator's code is not in the repository. `FINAL_REPORT.md` names `gen/corpus.py`, `gen/gen2.py`, `gen/final.py`, `gen/tune.py`, `gen/cd.py`, `gen/rs.py`, `gen/score4.py`; none of them exist on the branch. Only the corpora, the metric files and the reports were committed, so the round-11 corpus cannot be regenerated and no one can extend it.
- Verifier scripts carry hardcoded `/workspace/voynich/...` paths.
- The metric definitions live inside experiment scripts, not in a shared module, which is how the two labs ended up with two MPDs and two boundary-MI numbers.

**On `origin/gemini-neon`:**
- Control corpora are fetched live from Gutenberg and the German Wikipedia with no checksum, so the plaintexts can drift under the numbers.
- `EXP-39`'s within-page star test depends on the PDF path above.
- MPD is character-level over types; the Instinct verifier's is glyph-tuple. Both are defensible, neither is pinned, and the difference (0.781/0.541 vs 0.815/0.557) is quoted in both reports as if it were a finding.
- The AUC protocol is its own (5-fold by quire, 15 features, real-vs-real sanity 0.60). The Instinct verifier's is another. The two AUC numbers are not comparable head to head, yet both reports compare them.

---

## 5. The plan

Naming: branch `instinct-two`, work under `labs/instinct-two/`, experiment IDs continue at `EXP-40` so gemini's already-published next-round targets (`EXP-40` to `EXP-42`) keep their numbers.

### Phase 0. One harness, one parse, pinned corpora

Deliverables: `labs/instinct-two/lib/ivtff.py` and `lib/metrics.py`, replacing the six ad-hoc parsers; `labs/instinct-two/lib/corpora.py` that fetches each control text once and verifies a committed sha256; a `RECONCILE.md` table with one row per published number and its delta.

Definitions to pin, each with the value the old code produced so nothing is silently changed: braces unwrapped vs stripped; `?` and `!` as glyph-level vs space-level; MPD character-level vs glyph-tuple; boundary MI within-line vs across-line; lag-1 with and without a minimum length; cross-line gap over all line breaks vs mid-paragraph only.

Done when both labs' published tables regenerate from the one code path, and every delta is either explained or logged as a correction.

### Phase 1. Cross-lab replication (this is gemini's own `EXP-42`, run both ways)

Deliverable: `labs/instinct-two/replication/` with one verdict per headline claim on each branch: confirmed, confirmed with a correction, or not reproducible, each with the script that shows it. Both labs' scripts already run on a clean clone (I ran them), so this is bookkeeping plus the claims that need new code.

Done when no headline claim on either branch lacks a verdict from independent code.

### Phase 2. One merged generator, pre-registered

Chassis: the Instinct round-11 generator, because it needs no plaintext. Add gemini's full two-class boundary harmony matrix in place of the single `-y` to `qo-` rule, and gemini's end-of-line fitting term.

Pre-registered before the first run: both AUC protocols, both feature sets, seed set, and the stopping rule. Target: 15-feature AUC below 0.65 on both protocols, boundary MI at or above 0.24, line-fill at or below -0.18, types within 3% of 4,810.

Done when the pre-registered round is scored, pass or fail, and the report states which gaps remain. A failed round that is reported as failed counts as done.

### Phase 3. The content tests neither lab has run

These are the tests that can say something about the manuscript rather than about a null model.

- `EXP-40` (gemini's own proposal): split the bifolio symmetry into scribal sitting drift (top-50 function words) and shared content vocabulary (document frequency <= 10). This distinguishes "one scribe wrote a sheet in one go" from "the source sheets were grouped by topic".
- `EXP-41`: phrase-level 2 and 3-gram parallel passages between Herbal and Quire 20, under a null matched on recipe length and unigram profile. The gemini lab already showed its own single-word version collapsed once length was matched; this is the version that survives or does not.
- `EXP-43` (new): predictive bifolio test. Train the pairing rule on 8 quires and predict the 9th's conjugate pairing. A rule that predicts unseen quires is a mechanism; a rule that only fits in-sample is a description.

### Phase 4. Repository hygiene

One status page that says what is verified, what is superseded, and what is open; per-lab provenance; the corrections kept visible rather than tidied away; a citation and licence block that matches `data/README.md`.

---

## 6. Open design questions

1. **Headline.** Do you want the next branch to keep chasing the generator (statistics, AUC, null models), or to make the content tests the headline (bifolio cause, parallel passages, Quire 20 clusters) with the generator kept as a standing null? My recommendation is the second: both labs are stuck at AUC 0.72, and `EXP-40` is the one test that can produce a fact about the manuscript instead of another null model.

2. **Canonical parse.** Which convention becomes the repo standard: the Instinct verifier's (38,982 tokens, 8,163 types, `daiin` 849) or gemini's (38,835 / 8,104 / 848)? Every MPD, type and frequency number downstream moves with this choice.

3. **EGM before code.** Your standing rule is plan, then EGM review, then implement. Do you want that here? I cannot spawn fresh reviewer agents myself; if you want a real EGM pass, main has to start them on this plan first.

4. **Push access.** There is no token for this repo yet. Do you want a vault entry with write access to `voynich-open-lab` so the branch is pushed directly, or should I deliver patch and bundle files for you to apply?

5. **The manuscript PDF.** Should I pull the Yale IIIF scan into the workspace so the visual and star work becomes reproducible (and `EXP-39` Part 1 can be re-run), or keep this branch text-only?

6. **Layout.** Work under `labs/instinct-two/` next to the two existing labs, or a merged `labs/merged/` that both labs feed into?

7. **Tone on corrections.** Keep publishing corrections of the other lab's numbers in the open, the way the Instinct branch did, or report deltas neutrally without a "their claim, our verdict" table?

---

## 7. What I did not do

- No code on the new branch, no commits, no pushes. Everything above is read-only work on a clean clone.
- I did not read the peer lab's `labs/antigravity/` rounds 1 to 10 in full, only the handoff brief and the round 11 and 12 reports. Phase 1 is where those get a proper pass.
- I did not evaluate the visual lanes (herbal, astronomy, balneological reports). They are reading of the page images, and I have not opened the images.
