# Pre-registration — E3, excess word-to-folio topic information (EXP-52)

Committed before any E3 measurement. Written 30 December 2026, 08:45 CET.

## Question

Does the real manuscript carry word-to-folio topic information beyond what a corpus
matched on its arrangement statistics carries? If the real text has more, the surplus is
content (words chosen for their meaning on that page); if the matched generator has the
same amount, the page-level vocabulary structure needs no meaning to appear.

## Statistic (frozen)

`E(corpus) = MI(words; pages) − mean_shuffle MI`, in bits per token, where

- `MI(words; pages)` is the mutual information between a word token and the page it sits
  on, over the 87 pages, each page weighted by its token count;
- the null re-shuffles the corpus's word tokens globally and re-splits them into the same
  page sizes, 20 times, with `random.Random(seed)` seeds 1–20 (fixed);
- definition ported from `compute_excess_topic_mi` in
  `origin/gemini-neon:labs/antigravity/scripts/run_round11_experiments.py` (6dae2c3),
  with 20 shuffles instead of 8 and a fixed seed list.

## Corpora

- Real: `data/ZL3b-n.txt`, Currier B prose, 87 pages, 23,510 tokens, 4,911 types.
- Matched synthetic: the generator at its best setting — round 4 with both new
  mechanisms off (`boundary_sampler` 0, `close_draw` 0), which scored A15 0.714 — built
  on seeds **41–45**, a seed set never used in any earlier round of this lane.

## Matching criteria (frozen, with tolerances)

A synthetic corpus counts as matched only if all four hold against the real corpus:

| statistic | tolerance |
| --- | --- |
| `BMI_within` | ±0.015 bits |
| sandhi within-line, `qo-` share | ±3 points |
| `linefill_corr` | ±0.05 |
| `H2_char_boundary` | ±0.03 |

Parameters may be adjusted to reach the tolerances, using seeds 11 and 21 only; the
scored corpora use 41–45. If a criterion cannot be met by any setting tried, the
comparison is reported as **not matched on that criterion**, and the verdict is
INCONCLUSIVE rather than CONFIRMED — an unmatched corpus cannot carry a content claim.

## Decision rule (frozen)

- **CONTENT** if all four matching criteria hold and `E_real − E_synth ≥ +0.05` bits per
  token, with the margin exceeding the seed spread of `E_synth` (mean ± 2 sd over the
  five corpora).
- **NO CONTENT SURPLUS** if all four criteria hold and the difference is below +0.05.
- **INCONCLUSIVE** if the matching criteria are not met, or if the difference falls
  inside the seed spread.
- Either way the report gives `E` for the real corpus, `E` for each matched corpus, the
  seed spread, the four matching statistics side by side, and a sensitivity table: `E`
  measured on corpora built at settings that deliberately miss one matching criterion,
  so a reader can see whether `E` is being driven by the mismatch rather than by content.
