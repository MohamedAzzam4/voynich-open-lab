# Pre-registration: EXP-52 (line unit) and EXP-53 (codebook consistency)

Written and committed **before** either experiment was run. Corpus, parse and scope as in
`PREREGISTRATION.md`: ZL3b, `ParseSpec()` default, prose loci, Currier B page set
(87 pages, 23,510 tokens) as the reference, with the section-controlled variants named below.

## EXP-52. Is the sandhi wall the same in short lines and long lines?

Question: is the junction rule a per-boundary rule (so its strength is the same whatever the
line length) or a per-line device (so it weakens or disappears in short lines)?

Statistic: the published sandhi gap, `share of qo- targets whose predecessor ends -y` minus the
same share for bare `o-` targets, computed on within-line pairs **within each line-length bin**.
Bins by words per line: 2-4, 5-7, 8-11, 12+. Lines of one word contribute no pairs and are
excluded and counted.

Decision rule, fixed now:

| outcome | reading |
| --- | --- |
| gap in the 2-4 bin **below 10 points** and gap in the 12+ bin **above 30 points** | generator: the rule scales with the written line |
| the two gaps within **10 points** of each other | cipher: the rule is a per-boundary property |
| anything else | INTERMEDIATE, reported as such with the bin table |

Secondary, also fixed now:
- The same table within Currier B only, and within the herbal section only (`$I=H`), because
  short lines are disproportionately pharmaceutical, zodiac and astronomical, and EXP-51 showed
  prose on label-bearing pages is a different register.
- The same table with the conditional direction reversed, `P(next starts qo- | this word ends
  -dy/-ey)`, which is the ending-class form EXP-45 established.
- Line-initial and line-final pairs are **kept** in the main table: excluding them would remove
  exactly the pairs whose behaviour the test is about.

Prediction recorded in advance: I expect the gap to be roughly flat across bins, because the
junction rule is a word-boundary property in every model that reproduces it (EXP-49: a 26x26
boundary table reproduced the gap without any line-length term). A flat result counts against
the per-line generator reading, not for the cipher reading on its own: a syllabary cipher and a
word-boundary generator both predict flatness.

## EXP-53. Do distant pages share types at the rate a closed codebook predicts?

Question: is the type inventory one closed table shared by the whole manuscript (a codebook),
or does it drift page by page (a per-page process)?

Two statistics, both fixed now.

1. **Excess shared types against page distance.** For every pair of pages (i, j) in reading
   order, observed shared types minus the expectation under independence,
   `E = sum over t in page i of (1 - (1 - p_t)^n_j)` with `p_t` the corpus-wide frequency of t
   and `n_j` the tokens of page j. Binned by |i - j| in pages. Null: the same statistic with the
   page order permuted (200 permutations, seed 11), which preserves every page's type set and
   its marginals and destroys only the distance structure.
2. **Mean page distance per type.** For every type with count 2-10, the mean pairwise distance
   between the pages it occurs on, against the null that scatters its occurrences across pages
   by page size (200 reps, seed 11). Ratio observed/null below 1 means drift.

Decision rule, fixed now:

| outcome | reading |
| --- | --- |
| near/far excess ratio between **0.90 and 1.10**, and mean-distance ratio between 0.95 and 1.05 | closed codebook: no distance structure beyond the marginals |
| near/far ratio **above 1.10** or mean-distance ratio **below 0.95**, with the null outside | drift: a per-page or per-quire process |
| otherwise | INCONCLUSIVE |

Prediction recorded in advance: EXP-46 found page spread at 0.86-0.99 of the null, which is
mild drift, so I expect the mean-distance ratio to sit just below 1 and the near/far ratio just
above 1. If that is what comes out, the honest verdict is "mild drift, too weak to call a
per-page process", and the test will be reported that way rather than forced into one reading.

No threshold changes after seeing a number. A rerun with a different method gets a new id.
