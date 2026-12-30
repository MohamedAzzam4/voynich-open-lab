# Pre-registration — generator and nulls (EXP-44), lane `gen/`

Written 30 December 2026, before the first generator build on this branch and before
any AUC number was computed here. Everything below is frozen. A change is a new
experiment id, and any number produced after a change is labelled post-hoc.

Lane owner: generator/nulls direction of the `instinct-two` swarm.
Experiment: **EXP-44** (claimed in `experiments/REGISTRY.md`).

## 1. Corpus and parse

| | |
| --- | --- |
| Manuscript | `data/ZL3b-n.txt`, sha256 `bf5b6d4a…eccafc` |
| Cross-check | `data/IT2a-n.txt`, sha256 `7f27a8b0…536fb5` (used only for the type-minting check) |
| Parser | `lib/ivtff.py`, `ParseSpec(braces=unwrap, uncertain=glyph, alt=first)` |
| Page set | `Corpus.page_lines("B", min_prose_tokens=40)` → 87 pages |
| Real baseline | `lib/metrics.corpus_metrics` on that page set: 23,510 tokens, 4,911 types, `daiin` 314, `BMI_within` 0.2468, `linefill_corr` −0.1965 |

The plan's "types within 3 % of 4,810" is restated against this parse's 4,911, because
4,810 comes from the old generator-lab parse that is not in the repository. Both are
quoted in the report.

## 2. The two AUC protocols (frozen)

Both are page-level, two-class (real page = 1, generated page = 0), one generated page
per real page with the same word count, trained on held-out quires, pooled out-of-fold
AUC.

**Protocol A — verifier reconstruction.** The Instinct verifier's code was never
committed, so A is rebuilt from `labs/instinct/generator/verification/R6…R13_VERIFY.md`:
15 page features, 5-fold by quire, L2 logistic regression on standardized features
(`lib/stats.held_out_group_auc`), repeated over the frozen seed band
`[3, 5, 11, 13, 17]`, reported as mean ± sd.

Feature list A (order fixed):

1. `page_H2_boundary` — conditional char entropy, space between words
2. `page_H1`
3. `page_IoC`
4. `page_len_mean`
5. `page_len_sd`
6. `page_len_entropy`
7. `page_MPD_char`
8. `page_hapax_share`
9. `page_top10_share`
10. `page_BMI_within`
11. `page_adjacent_repeat_pct`
12. `page_linefill_corr`
13. `page_bigram_inventory_per_char`
14. `page_q_init_pct`
15. `page_y_final_pct`

Six-feature subset A6 = {1, 4, 6, 7, 11, 12} — the features the verifier's own
"what is left in the classifier" tables name.

**Protocol B — antigravity exact.** A verbatim port of `extract_page_18_features` and
`held_out_quire_auc` from `origin/gemini-neon` (`labs/antigravity/scripts/
run_round11_experiments.py`, commit 6dae2c3), including its own fold assignment,
its own logistic fit (reg = 2.0, 400 steps, lr = 0.2) and its 18 features. Reported
for cols 0–14 ("15-feature", the number they publish) and cols 0–17 ("18-feature").

No protocol, feature list or fold rule is changed after this file. Both protocols are
scored on the same generated corpora.

## 3. Nulls (frozen list, each scored on both protocols)

| ID | Null | What it measures |
| --- | --- | --- |
| N0 | split-half real | two random halves of the same real page, one labelled real | protocol noise floor at page size |
| N1 | per-page oracle | i.i.d. draw from each real page's own empirical word distribution, same count | floor reachable by any generator that matches per-page word frequencies |
| N2 | global i.i.d. | i.i.d. draw from the manuscript's own global word frequencies | the codebook null both labs quote |
| N3 | ablations | final generator minus one mechanism: boundary lift, per-page letter mix, dominant-word channel, sandhi, collocation | what each mechanism buys on the AUC |
| N4 | seed band | final generator built on 5 seeds | generator's own noise floor |

N0 and N1 are the load-bearing controls: without them an AUC of 0.72 cannot be read as
"72 % separable" rather than "the protocol is noisy at 280 words per page".

## 4. Tuning and stopping rule

- A **round** is one parameter setting, built with tuning seeds `[11, 12, 13]`.
- The **primary metric** is the 3-seed mean of Protocol A's 15-feature AUC.
- Secondary metrics, in order: Protocol B 15-feature AUC, `BMI_within`,
  `linefill_corr`, types.
- Tuning changes at most two parameters per round, chosen by a coordinate walk on the
  15-metric scorecard, never by looking at per-feature AUC except to pick which
  mechanism to ablate next.
- **Stop** when any of: (a) four consecutive rounds fail to lower the primary metric by
  ≥ 0.005; (b) twelve rounds have run; (c) the target is met.
- The **reported** number is the best round rebuilt on five fresh seeds
  `[21, 22, 23, 24, 25]` that were never used for tuning. Tuning seeds are never
  reported as the result.
- A round that fails is reported as failed. Ablations and nulls are reported even when
  they are inconvenient.

## 5. Target (from `PLAN.md` §Phase 2)

Success requires all four, on the fresh seed set:

1. Protocol A 15-feature AUC < 0.65
2. Protocol B 15-feature AUC < 0.65
3. `BMI_within` ≥ 0.24
4. `linefill_corr` ≤ −0.18
5. types within 3 % of 4,911 (4,764 – 5,058)

## 6. What counts as locating the wall

If the target is not met, the wall is located by three numbers, not by a story:

1. **N1** (per-page oracle): the lowest AUC any generator can reach while keeping the
   real per-page word frequencies. If the best generator sits at N1, the remaining
   separation is protocol noise at page size, and no mechanism can remove it.
2. **The residual feature table**: single-feature AUC for every feature of both
   protocols on the best round, so the reader sees which features still carry signal.
3. **The trade-off curve**: for each residual feature, the parameter that moves it and
   the metric that pays for it. A wall is proven when every route to a residual feature
   costs another metric by more than it buys.

## 7. Files

- `gen/gen.py` generator, `gen/build.py` corpus builder, `gen/score.py` scorecard,
  `gen/auc.py` both protocols, `gen/nulls.py` N0–N4, `gen/run.py` the round driver.
- `gen/results/EXP-44.json` in the `lib/stats.write_result` envelope.
- `gen/REPORT.md`.
