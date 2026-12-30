# gen lane — generator and nulls (EXP-44)

Direction 1 of the `instinct-two` swarm. Lane directory: `labs/instinct-two/generator-nullserator-nulls/`.
Nothing is pushed anywhere; the coordinator gets a patch and a bundle.

## 1. What was asked

Rebuild the Instinct round-11 generator (its code was never committed), make it
runnable, pre-register the AUC protocol and the stopping rule **before** measuring, push
it as far as it goes, and if it cannot pass the wall, prove where the wall is with
numbers. Deliverable: a report, a patch, a bundle.

## 2. What is in the lane

| file | what it does |
| --- | --- |
| `PRE_REGISTRATION.md` | frozen before the first build: parse, both AUC protocols, 15/6-feature lists, nulls N0–N4, tuning seeds, stopping rule, target |
| `gen.py` | the generator: eleven mechanisms from `FINAL_REPORT.md` with the parameter values from `METRICS_R11-9a52b28b.json`, plus two channels the round-11 corpus lacked |
| `build.py` | builds a corpus, matches each page's token count to its real counterpart, writes IVTFF |
| `score.py` | the 15-metric scorecard against the pinned real page set, with the delta table |
| `auc.py` | both protocols (A = verifier reconstruction, B = verbatim port of the antigravity classifier) and the N0–N2 null generators |
| `evaluate.py`, `run.py`, `final.py` | round driver, tuning driver, final pre-registered run |
| `results/EXP-44.json` | the result envelope (`lib/stats.write_result`) |
| `corpora/SYNTH44_final_s21.txt` | the delivered corpus, seed 21, 87 pages, 23,118 tokens |

Scope of every number below: `data/ZL3b-n.txt`, `lib.ivtff` default ParseSpec, Currier B
prose pages with ≥ 40 words, 87 pages, 23,510 real tokens, 4,911 real types.

## 3. The reconstruction, and what broke on the way

The round-11 report gives eleven mechanisms and the metrics file gives 40 parameters.
Rebuilding them surfaced four defects that had to be fixed before any AUC meant anything:

| round | change | what it fixed |
| --- | --- | --- |
| R0 | first build | 22,701 tokens, 4,962 types, but `line_final_m_ratio` 0.9 against 34.2 and `linefill_corr` −0.098 against −0.197 |
| R1 | line-final `-m` channel (18.1 % of real line-final words end in `-m`, 0.53 % elsewhere) | `m_ratio` 0.9 → 11 |
| R2 | length-expectation correction on the per-page letter multipliers | a long word multiplies more log-normal factors, so the channel silently biased every page toward long words (`len_mean` 5.39 → 5.17) |
| R3 | margin fitting rebuilt: linear overflow penalty + mild fill pull, applied only inside a short window | the original squared form either did nothing (`corr` −0.10) or forced exact fills and inflated word length (`len_mean` 5.84 at fit 26) |
| R4 | **alignment bug** | pages were aligned to the real token count by resampling with replacement, which destroys adjacency, repeats and line fill. That alone produced AUC **0.998** — a measurement artefact, not a result. Fixed by making the builder hit each page's token count directly (per-page width scaling, ≤ 4 attempts) |
| R5 | rare-inventory queue replayed per page | the queue was copied instead of advanced, so the same rare types were injected on every page (`types` 2,250, hapax 0.39) |
| R6 | length profile estimated on the pool the generator actually draws from | the reserved rare types are longer; including them in the profile shortened the pool and undershot the corpus mean |
| R7 | per-page line width + per-line residual | a page has one right margin; drawing every line from the global width distribution widened within-page variance and killed the line-fill correlation |
| R8–R9 | coordinate walk on `zipf`, `lift_exp`, `fit_bonus`, `last_window`, `p_rare` | BMI 0.17 → 0.25, types 5,160 → 4,870 |

Parameter files and the walk are reproducible: `run.py --params '{...}'`.

## 4. The pre-registered round (fresh seeds 21–25)

`results/EXP-44.json`. Verdict as written by the run: **FALSIFIED** (target not met).

| | seeds 21–25 | target |
| --- | --- | --- |
| Protocol A, 15 features | **0.779** (sd 0.017; range 0.724–0.822) | < 0.65 |
| Protocol A, 6 features | 0.707 | — |
| Protocol B, 15 features | **0.760** (sd 0.014) | < 0.65 |
| Protocol B, 18 features | 0.795 | — |
| `BMI_within` | 0.254 (real 0.247) | ≥ 0.24 ✔ |
| `linefill_corr` | −0.086 (real −0.197) | ≤ −0.18 ✘ |
| types | 4,867 (real 4,911) | within 3 % ✔ |

Scorecard, generated vs real (mean over the five seeds): tokens 23,118 / 23,510,
types 4,867 / 4,911, `daiin` 241 / 314, `H2_char_boundary` 2.077 / 2.008, `MPD_char`
0.787 / 0.782, `IoC` 0.0760 / 0.0767, `lag1` 0.963 / 0.841, `len_mean` 4.905 / 5.079,
hapax 0.731 / 0.682, top-10 0.155 / 0.146, `q_init` 16.1 / 17.8, per-page letter TVD
0.110 / 0.124, `line_final_m_ratio` 7.7 / 34.2.

This is the same place the old lab stood: AUC 0.72–0.78 with a corpus that matches most
corpus-level statistics to a few per cent. The reconstruction is faithful enough to
reproduce the plateau, which is the first thing the lane had to establish.

## 5. The nulls — and the one that changes how the AUC should be read

| null | A15 | B15 |
| --- | --- | --- |
| **N0** two random halves of the same real page | 0.521 | 0.520 |
| **N1** i.i.d. from each page's own word frequencies, same count | **1.000** | **1.000** |
| **N2** i.i.d. from the manuscript's global frequencies | 0.952 | 0.879 |

N0 says the protocol has no small-sample artefact: two halves of one page are
indistinguishable, so AUC 0.5 is reachable at this page size.

N1 is the surprise, and it is a result about the manuscript rather than about the
generator. A draw from a page's *own* empirical word distribution — the most generous
null any word-frequency model can offer — is caught at AUC 1.000, because it destroys
the page's repeat structure: the real page has a hapax share of **0.799**, the oracle
draw **0.478**, and the two distributions do not overlap (single-feature AUC 1.00).
Real Voynich pages repeat words *less* than multinomial sampling from their own
frequencies would. That is why the classifier is not noise-limited, and why "AUC 0.72 is
close to the floor" was the wrong reading: the floor for anything that draws words
independently is 1.0, and the only way down is to reproduce the within-page repetition
and line-level arrangement.

## 6. The ablations — two round-11 mechanisms cost separability

One seed (21), final setting, one mechanism removed at a time:

| removed | A15 | `BMI_within` | `linefill_corr` |
| --- | --- | --- | --- |
| — (final) | 0.779 | 0.254 | −0.086 |
| boundary lift | 0.848 | **0.021** | −0.084 |
| per-page letter mix | **0.925** | 0.271 | −0.120 |
| dominant words | 0.775 | 0.249 | −0.051 |
| sandhi multipliers | 0.810 | 0.248 | −0.084 |
| **collocation channel** | **0.687** | 0.245 | −0.108 |
| **line-final `-m` channel** | **0.706** | 0.253 | −0.111 |
| margin fitting | 0.784 | 0.247 | −0.066 |

Two mechanisms make the corpus *more* detectable: the collocation channel (`p_pair`
0.13) and the line-final `-m` boost. Both were fitted to corpus-level statistics that
neither protocol uses (`rep3`, `line_final_m_ratio`) and both add page-level structure the
protocols do detect. Removing them is free separability.

Boundary lift and the per-page letter mix are load-bearing the other way: without them
the corpus loses 0.05–0.15 of AUC, and without the letter mix it loses per-page letter
dialect (`per_page_letter_tvd` falls back toward the pooled corpus).

## 7. The round the walk stopped on (provisional, one seed)

`p_pair` 0 and `m_final_boost` 1, everything else unchanged, seed 21:

| | A15 | B15 | types | BMI | `m_ratio` | lag1 |
| --- | --- | --- | --- | --- | --- | --- |
| final round | 0.779 | 0.760 | 4,867 | 0.254 | 7.7 | 0.963 |
| collocation off | 0.687 | 0.702 | 4,922 | 0.245 | 7.2 | 0.781 |
| collocation off + `-m` off | **0.669** | **0.690** | 4,898 | 0.233 | 1.0 | 0.686 |

One seed is not a result; it is the next round. It is also the honest shape of the wall:
0.67 is reachable immediately by deleting two mechanisms, and the cost is paid in corpus
fidelity (`m_ratio` 1.0 against 34.2, `BMI` 0.233 against the 0.24 gate).

## 8. Where the wall is

Per-feature AUC of the final round (Protocol A features):

| feature | AUC | generated | real |
| --- | --- | --- | --- |
| per-page H2 | 0.691 | 2.077 | 2.008 |
| BMI | 0.669 | 0.494 (page) | 0.495 |
| H1 | 0.669 | 3.880 | 3.871 |
| line fill | 0.656 | −0.086 | −0.197 |
| IoC | 0.655 | 0.0760 | 0.0767 |
| mean word length | 0.646 | 4.905 | 5.079 |
| length sd | 0.625 | 1.818 | 1.781 |
| y-final share | 0.619 | 42.7 | 45.0 |
| top-10 share | 0.614 | 0.155 | 0.146 |
| length entropy | 0.590 | — | — |
| bigram inventory | 0.585 | — | — |
| adjacent repeat | 0.567 | 0.963 | 0.841 |
| hapax share | 0.562 | 0.731 | 0.682 |
| MPD | 0.521 | 0.787 | 0.782 |
| q-initial | 0.501 | 16.1 | 17.8 |

No single feature is broken any more (the round-0 build had hapax at 0.99 and mean length
at 0.75). What is left is a broad residual across six to eight features at 0.60–0.69,
which is the signature of a joint-distribution mismatch rather than a missing mechanism:
the generator matches each marginal to a few per cent but not the per-page *covariance*
of (length profile, entropy, boundary structure, line fill).

The three candidate walls, each measurable:

1. **Line fill.** −0.086 against −0.197 while `len_mean` is already 0.17 short. Closing
   line fill by the margin mechanism pushes mean length up (R3 measured 5.84 at
   `fit_exp` 26), so the two constraints pull in opposite directions under one weight
   vector. A per-position length *profile* solves the mean but not the correlation.
2. **Per-page H2.** 2.077 against 2.008. H2 is a function of the letter-transition mix
   inside a page; the generator's per-page letter multipliers were tuned to the *pooled*
   entropy and overshoot per page by 0.07.
3. **`-m` and collocation.** Both are fidelity mechanisms that cost AUC. The manuscript
   has 34× the line-final `-m` rate; matching it is detectable at 0.07 AUC. That is a
   real trade-off between corpus fidelity and indistinguishability, not a bug.

## 9. What the next run should do

1. Score the `p_pair` 0 / `m_final_boost` 1 setting on the fresh seeds and report it as
   round 2 of EXP-44 (a new id if the method changes). Expected A15 ≈ 0.67.
2. Re-fit the per-page letter multipliers against *per-page* H2 instead of the pooled
   entropy: that is the largest single residual that is not a trade-off.
3. Add the per-position length profile as a constraint on the line-fill term rather than
   as an independent tilt, so `len_mean` and `linefill_corr` stop fighting.
4. Report N1 (page oracle) as a standing null for every future generator claim on this
   branch: it is the number that decides whether an AUC is about the corpus or the
   protocol.

## 10. Which numbers depend on a convention

- `BMI_within`, `linefill_corr`, `lag1_min1_pct`, `H2_char_boundary`, `MPD_char`,
  `MPD_glyph`, `per_page_letter_tvd` come from `lib/metrics` with its documented
  defaults; the alternative variants (`BMI_sequence`, `MPD_glyph`, `lag1_min2`) move
  by the amounts `RECONCILE.md` records.
- Both AUC protocols are convention-bound by construction: A is a reconstruction (the
  verifier's code was never committed) and B is a port pinned to commit `6dae2c3`. The
  two numbers are not interchangeable with the old lab's 0.726, which came from a
  parser and page set that are no longer in the repository.
- The per-page feature values are convention-free once the parse and page set are fixed.

## 11. Round 2 (EXP-53, post-hoc) — the parent asked for three changes mid-session

`PRE_REGISTRATION-R2.md` records the setting and, plainly, that it was written after the
run: main asked for the round mid-session and it was executed in the same call, so this
round is post-hoc, not pre-registered. Fresh seeds 26–30.

| | round 1 | round 2 | real / target |
| --- | --- | --- | --- |
| Protocol A, 15 features | 0.779 | **0.811** (sd 0.029) | < 0.65 |
| Protocol B, 15 features | 0.760 | **0.743** | < 0.65 |
| types | 4,867 | 4,399–4,624 | 4,911 ± 3 % ✘ |
| `BMI_within` | 0.254 | 0.261–0.289 | 0.247 |
| `linefill_corr` | −0.086 | −0.024 to −0.101 | −0.197 ✘ |
| per-page H2 (single-feature AUC) | 0.691 | **0.530** | 0.5 |

What worked: fitting each page's letter mix to a target H2 drawn from the real per-page
distribution removed the largest single feature in Protocol A (0.691 → 0.530) and put the
corpus H2 at 1.995 against 2.008.

What it cost: the refit letter mix also raised boundary MI above the real value
(0.27 against 0.247) and the length constraint cut the type inventory below the 3 %
band (4,400–4,620). Protocol A moved the wrong way, Protocol B the right way. The two
protocols disagree because Protocol A carries H1, IoC and length-shape features that the
refit letter mix distorts, while Protocol B carries `freq_spread` and the boundary
harmony terms that the lower collocation rate helps.

That disagreement is the useful output of the round: with the arrangement mechanisms
removed, the corpus's letter-level structure is over-tight (BMI high, types low) and its
word-level structure is loose. Round 3 has to move them together, which is the
"per-page covariance" wall of section 8, now with a mechanism that can address it.

## 12. Round 3 (EXP-54, pre-registered before the run)

`PRE_REGISTRATION-R3.md`, committed at `c1dd22e` before the first fresh-seed build.
Fresh seeds 31–35.

| | round 1 | round 2 | round 3 | gate |
| --- | --- | --- | --- | --- |
| Protocol A, 15 features | 0.779 | 0.811 | **0.763** (sd 0.030) | < 0.65 ✘ |
| Protocol A, 6 features | 0.707 | — | 0.641 | — |
| Protocol B, 15 features | 0.760 | 0.743 | 0.753 | < 0.65 ✘ |
| types | 4,867 | 4,399–4,624 | **4,807** | 4,911 ± 3 % ✔ |
| `BMI_within` | 0.254 | 0.261–0.289 | **0.243** | ≥ 0.24 ✔ |
| `linefill_corr` | −0.086 | −0.024…−0.101 | −0.060 | ≤ −0.18 ✘ |

Verdict: **FALSIFIED**. Three of the five gates pass (types, BMI, and the run is the
best of the three rounds on Protocol A); the AUC and the line fill do not.

Ablations of the round-3 setting (seed 31, one mechanism removed at a time):

| removed | A15 | types | BMI | H2 | reading |
| --- | --- | --- | --- | --- | --- |
| — (round 3) | 0.754 | 4,797 | 0.247 | 2.00 | |
| `fit_page_h2` | 0.809 | 4,826 | 0.241 | 2.036 | the H2 fit buys 0.055 |
| per-page letter mix | 0.817 | 4,787 | 0.241 | 1.990 | buys 0.063 |
| boundary lift | 0.858 | 4,787 | **0.018** | 2.002 | buys 0.104 and the whole boundary structure |
| rare inventory | **0.984** | **1,394** | 0.326 | 1.867 | the inventory channel is the type count; without it the corpus collapses to 1,394 types |
| length constraint | 0.807 | 4,842 | 0.239 | 2.023 | buys 0.053 |
| sandhi multipliers | **0.696** | 4,791 | 0.201 | 2.035 | **costs 0.058** — as implemented, the sandhi boost overshoots and is detectable |

N1 page-oracle on the round-3 corpus: **A15 1.000, B15 1.000** — unchanged, and it stays
the control that decides whether any AUC on this branch is about the corpus or the
protocol.

The picture after three rounds: four mechanisms are load-bearing (boundary lift, per-page
letter mix, H2 fit, rare inventory), two are negative as implemented (collocation,
line-final `-m` — both removed in rounds 2–3) and one more is now suspect (the sandhi
multipliers, worth 0.058 of AUC when removed). The remaining gap to 0.65 sits in line
fill and in the word-level features (mean length, length sd, y-final share), not in the
letter layer any more.

## 13. Round 4 (EXP-55, pre-registered) — the two mechanism changes, and the boundary

`PRE_REGISTRATION-R4.md`, committed at `e0c3f93` before any build. Fresh seeds 36–40.

| | round 3 | round 4 | gate |
| --- | --- | --- | --- |
| Protocol A, 15 features | 0.763 | 0.768 (sd 0.032) | < 0.65 ✘ |
| Protocol A, 6 features | 0.641 | 0.738 | — |
| Protocol B, 15 features | 0.753 | 0.741 | < 0.65 ✘ |
| types | 4,807 | 4,853 | ±3 % ✔ |
| `BMI_within` | 0.243 | **0.148** | ≥ 0.24 ✘ |
| `linefill_corr` | −0.060 | −0.072 | ≤ −0.18 ✘ |
| `len_mean` | 5.03 | **5.093** (real 5.079) | — |

Verdict: **FALSIFIED**, on three gates.

The two changes did opposite things:

- **The closing-word draw worked on length and failed on line fill.** Mean word length
  is now exact (5.093 against 5.079, the first time any round has been inside 0.02) and
  line fill is −0.072, no better than round 3. The closing draw fixes the mean because
  the closing word is chosen from a width-matched pool; it does not fix the correlation
  because the *body* of the line is unchanged, and the correlation is between the body's
  width and the closing word's length.
- **The boundary-table sampler is strictly worse than the multiplier it replaced.** BMI
  fell from 0.243 to 0.148. The ablation says why: with the sampler off, the lift
  multiplier still in place, BMI returns to 0.236. Sampling the first-two-letters class
  from the table and then drawing inside the class applies the boundary preference once,
  at the class level, where the lift multiplier applies it to every candidate word;
  the two-stage draw loses strength in the second stage. The structure lane's table is
  right; sampling it is a worse implementation of it than multiplying by it.

Ablations (seed 36):

| | A15 | types | BMI | line fill | len_mean |
| --- | --- | --- | --- | --- | --- |
| round 4 (frozen) | 0.768 | 4,853 | 0.148 | −0.072 | 5.093 |
| sampler off | 0.736 | 4,840 | 0.236 | −0.055 | 5.117 |
| closing draw off | 0.840 | 4,859 | 0.143 | −0.092 | 5.052 |
| both off | **0.714** | 4,814 | 0.230 | −0.117 | 5.063 |

N1 page-oracle on the round-4 corpus: A15 1.000, B15 1.000 — unchanged across all four
rounds.

## 14. The boundary, stated plainly

The pre-registration's boundary condition is met: `linefill_corr` stayed above −0.10
(−0.072 frozen, best −0.117 across the three settings) while `len_mean` stayed within
0.10 of 5.079 (5.052–5.117) in every setting of this round. Across nine tuning rounds
and four scored rounds, no setting moved line fill toward −0.197 without either pushing
mean length out of that band or leaving line fill where it was.

**So this is the boundary of this generator family.** Line fill and mean word length are
coupled through one weight vector: any term strong enough to make the closing word short
also shortens the body, and any term that keeps the body at the real length leaves the
closing word at the real length too. A family that decouples them needs the line's word
lengths to be drawn as a sequence with a position profile before the words are chosen —
a different model, not a parameter.

The best AUC this family reached is **0.714 on Protocol A** (round-4 setting with both
new mechanisms off, i.e. round 3 plus the closing draw removed and the lift retained),
with BMI 0.230 and types 4,814. That is the number to quote for the family, and it does
not pass 0.65. The two mechanisms that would have to change are named above; neither is
a tuning knob.

## 15. E3 (EXP-59) — excess word-to-folio topic information, and why this branch cannot answer it

Brief: coordinator's `E3-content-residue-271087f6.md`. Metric: `e3.py`
(`excess_topic_mi_fast`), committed in the lane, `ExMI = MI(words; pages) − mean of
5,000 page-size-preserving shuffles`, seed 11.

| corpus | ExMI (bits) | p | BMI | sandhi gap | line fill | H2 | types |
| --- | --- | --- | --- | --- | --- | --- | --- |
| real | **0.2483** | 0.0002 | 0.2468 | 40.1 | −0.197 | 2.008 | 4,911 |
| synth seed 41 | 0.1818 | 0.0002 | 0.2417 | 45.6 | −0.083 | 1.990 | 4,804 |
| synth seed 42 | 0.2055 | 0.0002 | 0.2432 | 46.5 | −0.054 | 2.002 | 4,818 |
| synth seed 43 | 0.2794 | 0.0002 | 0.2358 | 46.9 | −0.108 | 2.027 | 4,838 |
| synth mean | 0.2222 (sd 0.051) | — | 0.240 | 46.3 | −0.082 | 2.006 | 4,820 |

Match gates, against the brief's thresholds:

| gate | required | achieved | verdict |
| --- | --- | --- | --- |
| boundary MI | 0.247 ± 0.01 | 0.236–0.243 | fails on one seed |
| sandhi gap | 40 ± 2 points | 45.6–46.9 | **fails** |
| line fill | −0.20 … −0.16 | −0.054 … −0.108 | **fails** |
| H2 boundary | 2.00 ± 0.02 | 1.990–2.027 | fails on one seed |
| types | 4,911 ± 3 % | 4,804–4,838 | passes |

**Verdict: none.** The brief's own rule applies: with the five-way match impossible, no
verdict is available, and the comparison is partial. The gate that cannot be reached is
line fill, exactly as rounds 3 and 4 predicted, and the sandhi gap fails with it because
the lift multiplier that produces the boundary structure also overshoots the `qo-`/`o-`
gap.

The trend, reported as a trend and not as a result: the real text carries **+0.026 bits**
more apparent topic structure than the matched generator (0.248 against 0.222), which is
half the +0.05 threshold, inside the generator's own seed spread (sd 0.051, 2 sd = 0.10),
and therefore consistent with both the content reading and the mechanism reading. It is
also the direction the content hypothesis predicts, so it is worth a cleaner test, but it
is not evidence.

Two calibration notes for whoever picks this up:

- Both earlier labs published `ExMI = +0.374` bits. This run's real value is 0.248 on the
  87-page Currier B prose set, so the published figure is not reproduced by this
  definition (page filter and normalisation differ). Any comparison against +0.374 has to
  be redone with one function, which is why the brief asked for the function to live in
  the lane: it now does.
- The shuffled-page null is a weak probe: it destroys topic *and* the within-page repeat
  structure at once. The N1 page-oracle null from EXP-44 (AUC 1.000) already showed that
  i.i.d. resampling destroys far more than topic, so a null that preserves the repeat
  structure and destroys only the page association would give a sharper test. That null
  does not exist yet.

**Statement for the synthesis:** the branch cannot answer the content question with this
generator, because the generator family cannot be brought inside the line-fill gate; a
matched comparison needs a generator whose line-fill and mean-length are decoupled, which
section 14 identifies as outside this family.

Not run in this round: the brief's secondary check (train a section classifier on the
synthetic corpus, test it on the real one, and the reverse). It is the right second route
and it does not depend on the line-fill gate; it needs about one run of its own.

## 16. E4 (EXP-60) — the sharper null, and why permutation cannot build it

`PRE_REGISTRATION-E4.md`. The N1 result called for a null that keeps within-page repeat
structure and destroys only the page association. The construction tried was a
frequency-profile-preserving label swap: for a random pair of pages, permute whole word
labels between them within each within-page count class, so every page's count profile is
unchanged.

| corpus | ExMI | BMI | line fill |
| --- | --- | --- | --- |
| real | 0.2483 | 0.2468 | −0.197 |
| null, swap seed 1 | **0.4083** | 0.0678 | −0.115 |
| null, swap seed 2 | **0.4103** | 0.0772 | −0.116 |
| null, swap seed 3 | **0.3876** | 0.0784 | −0.090 |
| generator (E3) | 0.222 (sd 0.051) | 0.240 | −0.082 |

**Verdict: INCONCLUSIVE — the null is invalid, and the reason is the result.** Swapping
whole word classes between pages preserves each page's count profile but makes the two
pages' vocabularies disjoint, and ExMI is a measure of exactly that disjointness, so the
null overshoots the real value by 0.14 bits instead of matching it. It also destroys
adjacency, so boundary MI collapses to 0.07: it is not repeat-preserving in the sense the
test needs.

The pre-registered rule, read mechanically, would say "repeat structure explains the
residue" because `ExMI(null) ≥ ExMI(real) − 0.02`. That reading is rejected here and the
report says why: a null that lands 0.14 bits *above* the observation has not matched the
structure it was supposed to hold fixed.

What this establishes is narrower but real: **ExMI is dominated by between-page vocabulary
sharing.** The real manuscript shares more vocabulary across pages than a random
reassignment does, which is why its ExMI is lower than the swap null's. Any future test of
page association has to hold the sharing fixed, and permutation cannot do that while also
holding adjacency fixed. The only topic-free model on this branch that holds both is the
generator itself, which is E3's comparison — partial, for the line-fill reason.

The E5 section-classifier cross-test (`PRE_REGISTRATION-E5.md`, also committed) was not
run in this session; it is the next run and does not depend on any of the above.

## 17. E5 (EXP-61) — section-classifier cross-test: the asymmetry

`PRE_REGISTRATION-E5.md`. Four sections recovered from the page comment blocks: herbal
32 pages, astronomical 31, balneological 19, pharmaceutical 0 among the 87 Currier B
prose pages (the pharma pages are labels, not prose). 82 pages in three classes.

| direction | accuracy | baseline |
| --- | --- | --- |
| synthetic → real | **0.512** | majority 0.390; permutation null mean 0.362, p95 0.562 |
| real → synthetic | 0.476 | majority 0.390 |
| real half → real half | **0.878** | 0.390 |
| synthetic half → synthetic half | 0.512 | 0.390 |

**Verdict: no content reading by the pre-registered rule.** The transfer accuracy sits
inside the permutation null's 95 % band, so the cross-test does not clear the bar the
brief set.

The informative number is the within-corpus pair. Real pages separate by section at
**0.878** — nearly perfectly on 15 word-level features. The generator's pages separate at
0.512, which is what a corpus with no section mechanism should do. So section structure is
present in the real text and absent from this generator family, and a classifier trained
on the synthetic corpus has nothing to transfer: the cross-test fails because the training
side carries no signal, not because the real side lacks one.

That asymmetry is the branch's clearest positive lead, and it is not the test the brief
pre-registered: the transfer design assumes both corpora contain the signal and asks which
has more. The design that would use the 0.878 is the opposite one — train on real pages
from half the quires and test on real pages from the other half, with the generator used
only as a control for what 15 word-level features can achieve without section structure.
That is a content test on the manuscript alone, and it is the next run if the coordinator
wants it.

## 18. E6 (EXP-62) — cross-quire section classification: the branch's first content result

`PRE_REGISTRATION-E6.md`, committed before the run. 82 Currier B prose pages in three
sections, 12 quires, 5-fold grouped by quire so no page's quire appears on both sides.

| | accuracy | 95 % CI |
| --- | --- | --- |
| **real, cross-quire** | **0.817** | 0.732 – 0.902 |
| generator control (same pipeline, same labels) | 0.561 | — |
| majority baseline | 0.390 | — |
| permutation null (labels shuffled, 200 draws) | mean 0.337, p95 0.440 | — |
| **gap, real − control** | **+0.256** | **+0.134 – +0.378** |

**Verdict: CONTENT READING SUPPORTED.** All three pre-registered conditions hold: the real
accuracy (0.817) clears the permutation null's 95th percentile (0.440) by a wide margin;
the gap (+0.256) clears the +0.15 threshold; and the bootstrap CI of the gap excludes
zero.

Two caveats, both stated before the run and both load-bearing:

1. **The control is not at chance.** The generator reaches 0.561 on the same split, well
   above the 0.390 majority, so 15 word-level features carry section-correlated structure
   even with no section channel. The gap is the part that channel-free structure does not
   explain — which is why the control was pre-registered as the comparison rather than the
   majority baseline.
2. **Section structure is not automatically meaning.** The manuscript's sections differ in
   hand, register and subject matter; a page-level word-statistics classifier will separate
   them if any of those differ. What E6 establishes is that the real text carries
   section-specific word-level structure that a section-free generator of the same
   arrangement statistics does not, on a held-out-quire split, by 0.256 accuracy. Whether
   that structure is scribal, register or semantic is not decided here, and the honest
   label for it is content in the weak sense: page-level information the arrangement model
   does not contain.

With E3, E4 and E5 this makes a coherent picture: the arrangement layer is reproducible
without meaning (E3's +0.026 bits is inside the generator's own seed spread), the
page-association statistic cannot be nulled by permutation because it is dominated by
between-page vocabulary sharing (E4), and the section layer is not reproducible at all
(E6: 0.817 against 0.561). The manuscript carries page-level structure that no
arrangement-only model on this branch has produced.

## 19. E7 (EXP-63) — single-hand stratification: the gap shrinks but does not collapse

`PRE_REGISTRATION-E7.md`, committed before the run. **Hand 1 has no Currier B prose pages
in this page set**, so the stratification was run on Hand 2 (42 pages: herbal 20,
balneological 19, astronomical 3), the only single hand spanning all three sections. That
substitution was stated in the pre-registration, before the run.

| | accuracy | 95 % CI |
| --- | --- | --- |
| **real, Hand 2, cross-quire** | **0.905** | 0.810 – 0.976 |
| generator control, same pages | 0.714 | — |
| majority baseline | 0.476 | — |
| permutation null | mean 0.437, p95 0.573 | — |
| **gap** | **+0.190** | **+0.071 – +0.333** |

**Verdict: CONTENT, NOT SCRIBES.** The gap survives hand stratification: 0.905 against
0.714, CI excluding zero, clearing the +0.15 threshold.

Three honest limitations:

1. It shrinks. E6's gap was +0.256; holding the hand fixed leaves +0.190, so about a
   quarter of E6's gap was hand. The rest is not.
2. The control rises to 0.714. Within one hand, 15 word-level features already separate
   the sections well without any section channel, so the structure-free baseline is strong
   and the gap is what is left beyond it, not the whole 0.905.
3. The sample is small and unbalanced: 42 pages, 3 of them astronomical, and the bootstrap
   CI is correspondingly wide (+0.071 to +0.333). A three-page class can be carried by two
   or three pages.

Read with E6, the result is that section structure in the real text is neither an artefact
of the arrangement statistics nor of scribal hand, at the resolution these 15 features
have. What it does not distinguish is register from meaning: the sections differ in subject
matter, and a word-statistics classifier will see that difference whatever its cause.

## 20. E8 (EXP-64) — register control: the generator's channels carry no section

`PRE_REGISTRATION-E8.md`. E6 and E7 treat the generator as a section-free control; this
run tests that instead of asserting it. The five per-page quantities the generator draws
(concentration regime, letter-mix strength actually used, target H2, dominant words'
mean frequency rank and mean length) were recorded at build time and put through the same
cross-quire classifier.

| | accuracy |
| --- | --- |
| generator channels → section | **0.268** |
| permutation null | mean 0.352, p95 0.452 |
| majority baseline | 0.390 |

**Verdict: CONTROL VALID.** The channels do not predict section; the accuracy sits below
the null's mean and below the majority baseline, which is what a classifier on noise looks
like. No per-page draw has a route to section by construction — the H2 target is drawn
from the real per-page distribution without regard to which page it belongs to, the regime
exponent and the dominant words are drawn by frequency, and the letter-mix strength adapts
to the page's own generated H2.

So the E6/E7 gap is a comparison between a corpus with no section information in any of
its channels and the real manuscript, and the gap is not a control artefact.

## Where the lane stands

| experiment | question | result |
| --- | --- | --- |
| EXP-44…51 | can a constraint-set generator reach AUC 0.65? | no: plateau 0.71–0.78, boundary is the line-fill/length coupling |
| EXP-59 (E3) | does the real text carry more topic structure than a matched generator? | +0.026 bits, inside the generator's seed spread; no verdict (line-fill gate) |
| EXP-60 (E4) | can a repeat-preserving null be built by permutation? | no: the swap null overshoots to 0.40 against 0.248; ExMI is sharing-dominated |
| EXP-61 (E5) | does a section classifier transfer across corpora? | no (0.512, inside the null band), but real 0.878 against synthetic 0.512 within-corpus |
| EXP-62 (E6) | does section structure survive a held-out-quire split? | **yes: 0.817 against control 0.561, gap +0.256 [+0.134, +0.378]** |
| EXP-63 (E7) | is that just scribes? | **no: one hand, 0.905 against 0.714, gap +0.190 [+0.071, +0.333]** |
| EXP-64 (E8) | is the control leaking section? | no: 0.268, inside/below the null band |
