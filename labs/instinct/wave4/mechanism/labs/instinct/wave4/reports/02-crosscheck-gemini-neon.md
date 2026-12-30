# Independent check of the gemini-neon Round 11-12 claims

Wave 4, lane C, part 2. I wrote my own parser and my own code for every check below and
did not run the other lab's scripts. Raw output: `data/part2.json`, `data/part2b.json`;
code: `code/crosscheck/`.

Claims examined: EXP-34 to EXP-36 (Round 11) and EXP-37 to EXP-39 (Round 12).

---

## Verdict table

| claim | verdict | my number |
|---|---|---|
| f49v 26-glyph margin column is period-7, lag-7 = 36.84% against a 7.76% null, p = 0.0001 | **reproduces** | lag-7 0.3684, null 0.0762, p = 0.0005 (ZL3b); IT2a 0.3684, p = 0.0014 |
| Quire 20 conjugate bifolios beat the 720 bijections, rank #2/720, Z = +2.69 | **direction reproduces, rank does not** | Q=T raw rank 6/720, Z +2.23; `{q,e,y,i}` core rank 20/720, Z +1.97 |
| Conjugate bifolios beat adjacent leaves | **reproduces** | 0.691 vs 0.637 (Q=T), and in every quire I can test |
| Manuscript-wide 9/9 quires positive, Hand 1 pooled Z = +3.26, p = 0.0004 | **direction reproduces, exact statistic does not** | 8/8 quires testable by my code are positive, Z +1.6 to +2.3; quire B has an odd leaf count and is not testable this way |
| Real-Voynich baseline row of the 15-metric scorecard | **reproduces within definitional slack** | IoC 0.0767 (theirs 0.0767), bMI 0.2464 (0.2488), lag-1 0.93% (0.92%), final `-m` ratio 33.2× (35.2×), H2 1.94 (2.00), line-fill −0.163 (theirs −0.205) |
| Five-axiom cipher AUC 0.7338 / 0.7103 / 0.7609 beats the peer models | **not reproducible from the repository**, and the model ranking is below the resolution of the test | see §3 and §4 |
| EXP-39 star rubrication audit | **not checkable here** | depends on page images and a hand-built CSV of pigment measurements; nothing in the repository lets it be recomputed |

---

## 1. f49v period-7 margin column: confirmed, with a scope note

I extracted the left-margin loci of f49v directly from both transcription files and ran my
own 10,000-shuffle null on the lag-7 exact-match rate.

- ZL3b: 26 glyphs, lag-7 match 0.3684 (7 of 19), shuffle mean 0.0762, p = 0.0005.
- IT2a: 26 entries, lag-7 match 0.3684, shuffle mean 0.1037, p = 0.0014. Takahashi writes
  the three rare glyphs as `?`, and the periodicity survives that coarsening.

Their 36.84% and p = 0.0001 are correct. Two scope notes:

- The statistic is one 7-glyph formula (`p, o, @192;, y, e, @140;`) written three times,
  not a periodic grid over the whole column. In my null the *maximum* over 10,000 shuffles
  reached 0.421, so a 26-symbol sequence can reach this value by chance in the tail; the
  p-value is real but it is the strongest thing 26 symbols can support.
- `@140;`, `@164;` and `@192;` are IVTFF references to rare glyphs, not EVA letters. The
  claim that this is a 7-cycle of *Voynich glyphs* depends on those three being three
  distinct signs, which the transcription asserts and does not demonstrate.

## 2. Conjugate bifolio symmetry: right direction, softer than claimed

I rebuilt the test from `$Q` and `$B` headers: for each quire, leaves in bound order, the
physical pairing from `$B`, and an exhaustive enumeration of every bijection between the
first half and the second half, scoring each by mean cosine over leaf word-count vectors.

| quire | sheets | observed | null mean | rank | Z | adjacent leaves |
|---|---:|---:|---:|---:|---:|---:|
| A | 4 | 0.546 | 0.487 | 2/24 | +1.77 | 0.443 |
| C | 4 | 0.548 | 0.446 | 1/24 | +2.30 | 0.494 |
| D | 4 | 0.524 | 0.387 | 3/24 | +1.83 | 0.321 |
| E | 4 | 0.601 | 0.435 | 2/24 | +1.77 | 0.502 |
| F | 4 | 0.479 | 0.333 | 2/24 | +2.07 | 0.254 |
| G | 4 | 0.463 | 0.344 | 2/24 | +2.12 | 0.310 |
| M | 5 | 0.806 | 0.731 | 2/120 | +2.18 | 0.729 |
| T | 6 | 0.691 | 0.614 | 6/720 | +2.23 | 0.637 |

(ZL3b, raw EVA. The `{q,e,y,i}`-stripped core gives the same ordering with slightly
smaller Z: Q=T rank 20/720, Z +1.97.)

So the effect is real in the sense they claim — in all eight quires the physical pairing
beats a random bijection, and in all eight it beats the adjacent-leaf pairing — but my
ranks are worse than theirs on the two quires where the rank means most (T: 6/720 against
their 2/720; 20/720 against their 6/720 on the core). Their exact headline numbers are not
reproducible without their similarity definition.

**Methodological caveat.** The 720-bijection null treats leaves as exchangeable, but
leaves are ordered and the hypothesis is about a spatial arrangement, so the permutation
null does not model the spatial structure it is testing. The reason the result is
interesting is visible in the last column: adjacent leaves are *less* similar than random
pairs (0.443 against a 0.487 null mean in quire A), i.e. there is an anti-distance
gradient in leaf similarity. That gradient is a fact; the p-values quoted against an
exchangeable null are optimistic, because the null should preserve it.

## 3. The 15-metric scorecard: the baseline row is sound, the shipped code is not the shipped result

Their real-Voynich row reproduces on my parse of Currier B to within definitional slack:
IoC 0.0767 (theirs 0.0767), bMI 0.2464 (0.2488), lag-1 0.93% (0.92%), final `-m` line-end
ratio 33.2× (35.2×), H2 1.94 (2.00), line-fill correlation −0.163 against their −0.205.
H1 3.861. So the baseline against which their models are scored is not the problem.

The shipped `yqo_gap` function is. It defines the comparison class as
`b.startswith('o')`, which includes every `qo-` word, and then reports
`P(y|qo-) − P(y|o-)`. On this corpus that inclusive class gives a 23.5-point gap, not the
40.0 their scorecard reports; 40.0 needs the exclusive definition (`qo-` removed from the
`o-` class), which my numbers give as 40.6. So `run_round11_experiments.py` as shipped
cannot have produced `round11_experiments_results.json` as shipped. Any number in that
family that depends on `yqo_gap` should be re-derived before it is quoted.

## 4. The five-axiom AUC: not reproducible, and its ranking claims are below resolution

**Not reproducible.** The plaintext controls are fetched live from Project Gutenberg at
run time (`requests.get('https://www.gutenberg.org/cache/epub/218/pg218.txt')` and four
others) and silently skipped when the fetch fails or the text is too short. No copy and no
hash of the fetched text is shipped, so the Latin, Culpeper, Dante and Faust inputs are
whatever Gutenberg served on the day, and a run with a failed fetch produces a table with
rows missing rather than an error. The Voynich side is reproducible; the model side is not.

**Resolution.** With 82 pages in each class, the null standard deviation of the AUC is
**0.045** (my simulation, 20,000 draws), and 0.063 for a 41-vs-41 split. That has three
consequences for their reading:

1. Their "sanity" figure of 0.596–0.601 sits inside the 95% null band for 41 vs 41
   ([0.375, 0.623]). It is not a floor, and it should not be used as one; "the honest
   residual gap 0.7338 vs 0.596 sanity" compares a real separation against noise.
2. Each of their model AUCs (0.6927, 0.7338, 0.7103, 0.7148, 0.7609) is above that band,
   so each is a genuine separation from the real corpus. At 0.734 the separation is 3.7
   standard errors above chance using the conservative 41-vs-41 error, or 5.2 using the
   82-vs-82 error: real, and modest rather than a near miss.
3. The differences *between* their models are not resolvable. The standard deviation of
   the difference between two AUCs at this sample size is 0.06–0.09, so German Faust
   0.7103 against Culpeper 0.7148 against Italian 0.7662 is not an ordering, and
   EXP-34C's 0.7338 against EXP-37A's 0.7103 is not a result. Only the large gaps are
   real — German 0.71 against classical Latin 0.92 is about five standard errors.

The one comparison in their Round 11-12 material that survives is the large one: a
five-axiom cipher at 0.734 against an i.i.d. word table at 0.979. That is a genuine and
interesting gap and it does not need the language-ranking story to be true.

## 5. What I did not check

EXP-35A (cross-dialect parallel passages), the length-matched pharma-triplet falsification
inside EXP-35A, and EXP-39 (star rubrication, comet tails, `red_pct`) all depend on
material that is not in the repository or on page images: EXP-39 rests on
`q20_star_pigment_measurements.csv`, which is a set of hand measurements with no
independent source. I did not attempt them. Their own falsification of the pharma triplet
bridge is, on its face, the right kind of result and I have no reason to dispute it.
