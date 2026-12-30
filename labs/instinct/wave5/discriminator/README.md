# Wave 5 lane B: a corpus-level discriminator, and the pinned reference

One lane, two jobs. The first was asked for by wave 4's own closing note: the branch's
discriminative test is per page, and a page carries about 190 of the corpus's 4,823
types, so the test cannot see a global inventory error. A generator 18 per cent short of
the inventory scored 0.543 against a 0.493 floor. This lane builds the corpus-level
instrument, calibrates it against real corpora, and re-scores the shipped rounds with it.
The second job is housekeeping: `generator/metrics/REAL_PINNED.json` carried pre-correction
minimal-pair numbers, and this lane corrects it.

Bottom line in four sentences:

1. **The per-page AUC has no calibrated floor, and on these rows it ranks the evidence
   upside down.** A second transcription of the same manuscript (IT2a against ZL3b) scores
   **0.737** on the branch's 15-feature page test: above every tuned round (R11 0.597 to
   R13 0.679), above the full rule set in sample (0.675) and above it held out (0.547).
   Only the rule generator *without* its inventory rule scores higher, at 0.769. The
   branch's floor, 0.493, is a split-half of the real corpus and is **0.24 AUC too low**
   for the question it was used to answer.
2. **A corpus-level test calibrated on real corpus pairs separates all of them.** Its
   features exist only once the whole token stream is in hand (type count, hapax share,
   vocabulary growth, Zipf slope, top-k concentration, count dispersion, phrase
   repetition, and how many pages a type lives on). The transcription control passes it
   (0 of 13 features), every generator fails it (3 to 11 of 13), in both languages.
3. **It sees the error the per-page test cannot.** The quire-held-out rule generator is
   18.1 per cent short of the type inventory, **8.4 real-corpus-pair bands** out, while
   the per-page test puts it 0.054 above a floor it should never have been measured
   against.
4. **No generator is rescued, and the failure is not Voynich-specific.** The Latin control
   fails the same concentration, breadth and repetition features at 11 of 13, so the
   residual is a property of the generator family. What *is* Voynich-specific is the
   inventory: the Latin generator lands on 6,824 types against 6,830 (−0.1 per cent,
   0.1 bands), the Voynich one held out lands 18 per cent short.

Nothing here is a decipherment and nothing here says what any word means. It is a
measurement about the branch's instrument, plus one corrected file.

---

## 1. What the per-page test can and cannot see

The per-page test is fifteen features per page, a logistic regression, five folds grouped
by quire, and real pages against generated pages of the same length. It is a good test of
*arrangement*: the sandhi, the boundary statistics, the page letter dialects and the
line-fill correlation all live at page scale, and the test sees them.

It cannot see the global inventory, for a structural reason: a page holds about 190 of
the corpus's 4,823 types, and a generator that never invents a type but spreads the ones
it has differently can match any page's type richness while being short at corpus level.
Wave 4 found this and reported it as an open item.

This lane adds a second, sharper reason to distrust the number. The test was always
reported against a floor measured by splitting a real page in half: 0.493 ± 0.033. That
floor answers "can the test tell a page from another half of itself", which is not the
question. The question is "can the test tell a real corpus from a different real corpus of
the same text", and the manuscript comes with an answer: a second transcription.

| comparison | per-page AUC | what it is |
|---|---|---|
| half a real page against the other half | 0.493 ± 0.033 | the branch's floor: within-page noise |
| **ZL3b against IT2a** | **0.737 ± 0.008** | **two real readings of the same manuscript** |
| ZL3b against IT2a, page lengths matched | 0.732 | same, with each page pair cut to equal length |
| R11 SYNTH11 (the arc's best) | 0.597 ± 0.028 | tuned generator |
| R13 SYNTH13 | 0.679 ± 0.023 | tuned generator |
| wave-4 G1, in sample | 0.675 ± 0.020 | rule-built, no tuning |
| wave-4 G0, in sample | 0.769 ± 0.029 | rule-built without the inventory rule |
| wave-4 G1, quire-held-out | 0.547 ± 0.030 | rule-built, 18% short of the inventory |
| wave-4 G0, quire-held-out | 0.569 ± 0.032 | rule-built, 33% short |

The transcription control is not a length artefact: matching page lengths per pair moves
it from 0.737 to 0.732. It is what a different transcriber does to word segmentation and
spelling, and the per-page features are sensitive to it.

So on these rows the test's ordering is: real second reading 0.737, generator without the
inventory rule 0.769, generator with it 0.675, generator held out 0.547. A reader who took
0.547 as "cannot be told apart" was reading the bottom of a scale whose real reference
point sits at 0.737, above every generator in the branch's arc.

This does not retract the per-page results. It retracts the reading of them. "R11 is
rejected at 0.726" was true and meant less than it looked: the same test rejects a real
corpus harder than it rejects R11, the full rule set in sample, or the full rule set held
out.

---

## 2. The instrument

### 2.1 Features

Fourteen features that need the whole token stream, in four families, plus the six the
per-page test already uses (carried as a control set, never used for a verdict).

| family | feature | what it is |
|---|---|---|
| inventory | `types` | distinct word types in the corpus |
| | `hapax_share` | share of types occurring once |
| | `hapax_token_share` | share of tokens that are hapaxes |
| | `growth` | types in the second half of the token stream / types in the first |
| | `zipf_slope` | slope of log frequency on log rank, ranks 1 to 1,000 |
| concentration | `top10_share`, `top100_share` | share of tokens in the ten / hundred commonest types |
| | `count_dispersion` | sd of the type counts / their mean |
| repetition | `rep3` | distinct trigrams occurring at least twice |
| | `rep3_token_share` | share of token positions inside a repeated trigram |
| | `distinct3_per_token` | distinct trigrams / tokens |
| breadth | `type_page_breadth` | mean number of pages a type appears on |
| | `single_page_type_share` | share of types confined to one page |
| structure | `H1`, `H2`, `IoC`, `MPD_corpus`, `boundary_MI`, `lag1_repeat_pct` | the per-page test's own quantities, at corpus scale |

`rep4` is computed and reported but not used in a verdict: the real corpus holds exactly
one repeated 4-gram, so the statistic's null band is zero and it has no resolution.

### 2.2 Page groups, and why they are reported

The corpus is cut into sixteen contiguous page groups of about 1,450 tokens (1,191 to
1,762, following the transcription's page order). Every feature is recomputed on every
group, for the real corpus and for the candidate, and the per-group gap is reported with
its sign consistency: how many of the sixteen groups move in the same direction as the
corpus-level gap.

The groups are not the test. They are how this lane says whether a gap is a uniform shift
or a redistribution. For the held-out rule generator the type gap is a redistribution:
8 of 16 groups move with the corpus gap and 8 against it, because the generator has to
spend its rare types somewhere. A corpus-level count alone would hide that.

### 2.3 The null: a real corpus pair

Every tolerance in this lane comes from the gap between two real corpora of the same
text, measured two ways:

- **the second transcription** (IT2a against ZL3b): a real corpus pair at full size, no
  scaling needed. Available for Voynich only.
- **random split-halves** of the real corpus, forty splits, gap scaled from half size to
  full size by 1/√2. Available for both languages; the Latin control has no second
  transcription and uses this alone.

The tolerance for a feature is **three times whichever band is wider**. A candidate is
rejected on a feature when its gap exceeds that. The factor three is a stated choice, not
a discovery; every raw gap, band, ratio and sign count is in
`tables/corpus_level_paired.csv`, so a reader can apply a different one.

The bands are not uniform across features, and that is the first result of the lane:

| feature | real | split-half band | transcription gap | tolerance |
|---|---|---|---|---|
| `types` | 4,823 | 103.6 | −3 (−0.06%) | 310.8 |
| `hapax_share` | 0.6817 | 0.0050 | −0.0099 (−1.5%) | 0.0298 |
| `hapax_token_share` | 0.1421 | 0.0056 | −0.0002 | 0.0167 |
| `growth` | 1.216 | 0.058 | −0.006 | 0.173 |
| `top10_share` | 14.69 | 0.657 | −0.043 | 1.97 |
| `count_dispersion` | 4.392 | 0.060 | −0.054 | 0.181 |
| `rep3` | 110 | 4.60 | −17.0 (−15.5%) | 51.0 |
| `rep3_token_share` | 0.01317 | 0.0012 | −0.0019 (−14.3%) | 0.0057 |
| `type_page_breadth` | 3.019 | 0.0356 | −0.0050 | 0.107 |
| `single_page_type_share` | 0.686 | 0.0045 | −0.0089 | 0.0267 |

The inventory is stable across transcriptions to a fraction of a per cent; phrase
repetition is not (15 per cent between two readings of the same text). Any statistic of
this kind needs its own null, and the branch has been using one number, 0.493, for
everything.

---

## 3. Result: the corpus-level verdicts

Real Currier B prose: 82 pages, 23,143 tokens, 4,823 types, `daiin` 305.

| corpus | per-page AUC | corpus features separated | `types` | gap in bands | verdict |
|---|---|---|---|---|---|
| **IT2a, second transcription** | 0.737 | **0 of 13** | 4,820 (−0.06%) | −0.03 | not rejected |
| R11 SYNTH11, arc best | 0.597 | 5 of 13 | 4,451 (−7.7%) | −3.6 | rejected |
| R13 SYNTH13 | 0.679 | 3 of 13 | 4,365 (−9.5%) | −4.4 | rejected |
| wave-4 G1, in sample | 0.675 | 7 of 13 | 4,818 (−0.1%) | −0.02 | rejected |
| wave-4 G0, in sample | 0.769 | 10 of 13 | 3,424 (−29.0%) | −13.5 | rejected |
| **wave-4 G1, quire-held-out** | **0.547** | **9 of 13** | **3,951 (−18.1%)** | **−8.4** | rejected |
| wave-4 G0, quire-held-out | 0.569 | 10 of 13 | 3,217 (−33.3%) | −15.5 | rejected |

One page-set note: SYNTH11 and SYNTH13 each carry 83 pages, including a generated `fRos`
that has no Currier B prose counterpart in ZL3b. Every comparison here is on the 82 common
pages, which costs SYNTH11 22 types (4,473 in the shipped metrics, 4,451 on the common
pages) and is the only reason the corpus-space and metric-space type gaps for R11 differ.

The instrument passes the control it must pass (a real corpus, 0 of 13) and rejects every
generator. The two rows that matter most are the last-but-one and the first: the corpus
the per-page test called indistinguishable (0.547) is 8.4 bands out on the inventory, and
the corpus the per-page test placed above every generator in the arc (0.737) is inside
every tolerance.

### 3.1 Feature detail

Gaps as per cent of the real value; `X` marks a feature past its tolerance.

| feature | IT2a | R11 | G1 in sample | G1 held out | G0 in sample |
|---|---|---|---|---|---|
| `types` | −0.06 | **−7.7 X** | −0.1 | **−18.1 X** | **−29.0 X** |
| `hapax_share` | −1.5 | **+5.4 X** | **+12.8 X** | **−30.1 X** | **−47.3 X** |
| `hapax_token_share` | −0.1 | −0.3 | **+12.7 X** | **−42.7 X** | **−62.6 X** |
| `growth` | −0.5 | **−38.6 X** | **−38.8 X** | **−18.8 X** | **−30.9 X** |
| `top10_share` | −0.3 | +7.8 | −10.7 | −9.7 | −3.4 |
| `count_dispersion` | −1.2 | +0.2 | **−7.1 X** | **−15.9 X** | **−19.7 X** |
| `rep3` | −15.5 | −25.5 | **−78.2 X** | **−75.5 X** | **−76.4 X** |
| `rep3_token_share` | −14.3 | −24.4 | **−79.8 X** | **−76.8 X** | **−76.8 X** |
| `type_page_breadth` | −0.2 | **+5.2 X** | +2.1 | **+26.0 X** | **+41.3 X** |
| `single_page_type_share` | −1.3 | **+4.9 X** | **+15.3 X** | **−28.4 X** | **−44.4 X** |

Three readings.

**The tuned rounds keep the page layer and lose the inventory.** R11's page AUC is the
lowest of the generators (0.597) and its type count is 7.7 per cent short. It reproduces
the sandhi and the line structure — that is what its thirty tuned parameters were fitted
to — and it does not reproduce the vocabulary.

**The inventory rule buys the count and pays in shape.** In sample, G1 lands on 4,818
types against 4,823 (−0.1 per cent, a tenth of a band) and still fails 7 of 13 features.
It buys the count by spending each rare type exactly once, and that shows up as
`hapax_share` +12.8 per cent, `single_page_type_share` +15.3 per cent and
`hapax_token_share` +12.7 per cent: the same number of types, distributed differently
across the pages. This is the mechanism wave 4 could only describe as "the inventory rule
is the single most valuable rule"; the corpus-level test says what it does and what it
costs.

**Held out, the shape inverts.** The held-out generator has *fewer* types (3,951),
a *lower* hapax share (0.477 against 0.682) and a *higher* breadth (3.80 against 3.02):
its rare types cannot be minted for a quire the training never saw, so the vocabulary it
does have is spread thin across more pages. That is a different failure from the in-sample
one, and the per-page test scores both at about the same distance from real.

Seed spread, five in-sample seeds of G1: types 4,815 to 4,820, 6 to 8 features separated,
always including `hapax_share`, `growth`, `rep3` and `single_page_type_share`. The verdict
does not depend on the seed.

---

## 4. Result: the Latin control

Caesar, *De Bello Gallico* 1 to 8, chapter as page and sentence as line, subsampled to
23,612 tokens exactly as wave 4 does. Real: 6,830 types, hapax share 0.614, 245 repeated
trigrams. There is no second transcription of Caesar, so the band is the split-half one
alone: 42.4 types at full size, tolerance 127.

| corpus | per-page AUC | corpus features separated | `types` | gap in bands |
|---|---|---|---|---|
| latin G1, in sample | 0.627 | 11 of 13 | 6,824 (−0.1%) | −0.1 |
| latin G0, in sample | 0.653 | 10 of 13 | 5,054 (−26.0%) | −41.9 |

Latin G1 matches the Latin type inventory to 0.1 per cent and is still rejected on eleven
features: `hapax_share` +25.5 per cent, `hapax_token_share` +25.4, `single_page_type_share`
+26.2, `rep3` 245 → 5 (−98.0), `rep3_token_share` −98.0, `growth` −39.7, `top10_share`
−13.2, `top100_share`, `zipf_slope`, `count_dispersion` −6.5, `distinct3_per_token`.
`type_page_breadth` (+2.5) is the one concentration-like feature it passes.

The conclusion wave 4 reached with the per-page test holds with the corpus-level test and
is now sharper:

- **The concentration and phrase-reuse failures are the generator family's, not
  Voynich's.** A rule-built generator on a language we can read fails the same features,
  by larger margins.
- **The inventory deficit is Voynich's.** The Latin generator lands on its inventory
  because Latin has fewer hapaxes to misplace (hapax share 0.614 against Voynich's 0.682,
  and a much flatter frequency spectrum). The Voynich generator, held out, cannot.

So a corpus-level test does not by itself say anything about the manuscript either. What
it does is stop the branch from reading a page-scale number as a corpus-scale verdict.

---

## 5. Result: the shipped rounds, re-scored

The rounds shipped metric files, not corpora, so they are re-scored in metric space. Five
of the thirteen corpus-level features have a counterpart in the shipped metrics
(`types`, `hapax_share`, `top10_share`, `rep3`, `distinct3_per_token`), against the same
bands and the same three-band tolerance, against the pinned real column the rounds were
scored on. The other eight corpus-level features (`hapax_token_share`, `growth`,
`zipf_slope`, `top100_share`, `count_dispersion`, `rep3_token_share`,
`type_page_breadth`, `single_page_type_share`) do not exist in the shipped files, so this
table is weaker than section 3 and is not a substitute for it.

| round | `types` gap | in bands | corpus-level features separated (of 5) | verdict |
|---|---|---|---|---|
| R1 (`METRICS-f4fcab29`) | — | — | — | no `metrics` block in the other rounds' shape |
| R2 | −5.16% | −2.4 | 2: `hapax_share`, `top10_share` | rejected |
| **R3** | **−0.17%** | **−0.1** | **2: `hapax_share` −11.3%, `top10_share` +19.0%** | rejected |
| R4 | −8.44% | −3.9 | 3: `types`, `hapax_share`, `top10_share` | rejected |
| R5 | −20.94% | −9.7 | 2: `types`, `hapax_share` | rejected |
| R6 | −9.31% | −4.3 | 1: `types` | rejected |
| R7 | −8.81% | −4.1 | 1: `types` | rejected |
| R8 | −8.15% | −3.8 | 3: `types`, `hapax_share`, `top10_share` | rejected |
| R9 | −8.77% | −4.1 | 1: `types` | rejected |
| R10 | −8.09% | −3.8 | 2: `types`, `hapax_share` | rejected |
| **R11** | **−7.01%** | **−3.3** | **2: `types`, `hapax_share` +5.6%** | rejected |
| R12 | −7.28% | −3.4 | 1: `types` | rejected |
| R13 | −8.81% | −4.1 | 1: `types` | rejected |

What changes, and what does not:

- **No round flips from rejected to accepted.** All twelve were rejected by the per-page
  test and all twelve are rejected here. The arc's conclusion stands.
- **The ranking changes.** The per-page test ranked R11 best in the arc (0.726, against
  0.879 for R1). On the type inventory R11 is third of twelve at −7.0 per cent, behind R3
  (−0.17 per cent, a tenth of a band) and R2 (−5.2 per cent), and eight rounds sit within
  a point of it between −7.3 and −9.3. The round the branch packaged and shipped as its
  best corpus is not the closest to the real text on the statistic the per-page test
  cannot see.
- **The reason for rejection changes.** R3 and R2 are the two rounds with a real type
  count, and both fail on the shape of the vocabulary instead: `hapax_share` −11.3 and
  −21.2 per cent, `top10_share` +19.0 and +14.9 per cent. Five rounds (R6, R7, R9, R12,
  R13) pass `hapax_share` and are rejected on the type count alone. R11 fails both.
- **One feature the per-page test uses moves with the inventory and is not counted.**
  `MPD_corpus` is in the structure family here because wave 4's own null showed it is
  largely a function of how many types a corpus has. It is still in the tables: R11's is
  4.3 per cent low, 5.2 bands.
- **Where both instruments can score the same corpus they agree.** R11 is −7.0 per cent on
  types in metric space and −7.7 per cent in corpus space; the small difference is one page
  (below).

## 6. Part 2: `REAL_PINNED.json`

### 6.1 What was wrong

`labs/instinct/generator/metrics/REAL_PINNED.json` carried the pre-correction minimal-pair
numbers. The corrected values are 0.820 and 0.616 corpus-wide and per page, as
`labs/instinct/README.md` and `wave4/generator/README.md` both already state. The pinned
file was the only place still holding the old ones.

```diff
--- REAL_PINNED.precorrection.json
+++ REAL_PINNED.json
@@ -4,8 +4,8 @@
  "H1": 3.8602,
  "H2": 1.9304,
  "IoC": 0.0767,
- "MPD_corpus": 0.7815,
- "MPD_page": 0.5411,
+ "MPD_corpus": 0.8196,
+ "MPD_page": 0.6156,
  "boundary_MI": 0.2489,
```

`0.8196` and `0.6156` are the corrected parse's measured values at this file's own
four-decimal convention; they are the 0.820 and 0.616 the README quotes. Recomputed here
from `data/ZL3b-n.txt` with the corrected parse (Currier B prose, `<->` and `<~>` as word
separators): tokens 23,143, types 4,823, `daiin` 305, MPD corpus **0.8196**, MPD per page
**0.6156**. The old parse, which deletes `<->` instead of turning it into a space, gives
0.7919 and 0.5953 — not the pinned 0.7815 and 0.5411, so the pinned numbers came from a
third, older run whose parse this lane could not reconstruct. The corrected values are not
in doubt: two independent implementations now agree to four decimals.

The old file is kept alongside as `REAL_PINNED.precorrection.json`.

### 6.2 `daiin` 305 is not wrong

The brief flagged `"daiin": 305` as looking wrong against the 849 every other file agrees
on. Checked before touching it: 305 is the **Currier B prose** count and 849 is the
**all-loci** count, and the pinned file is a Currier B prose reference column. Recomputed:

| scope | tokens | types | `daiin` |
|---|---|---|---|
| all loci | 38,982 | 8,163 | 849 |
| all prose loci (`P`) | 35,062 | 7,104 | 817 |
| Currier B prose | 23,143 | 4,823 | **305** |

305 is right for this file. Nothing changed.

### 6.3 `tokens` and `types` are left alone

The pinned file carries tokens 23,120 and types 4,810; the corrected parse gives 23,143 and
4,823. The difference is the parse, not an error in the file: the pinned column is the
reference every shipped round was scored against, and rewriting its token and type base
would silently move every round's "real" comparison. It is flagged here, not changed. A
future lane that wants the corrected base should pin a new file rather than edit this one.

### 6.4 Does anything read it?

No. A search for `REAL_PINNED` and for `pinned` across every `.py` and `.sh` in the
repository returns no code reference. It is read by six reports as a documented reference
column (`generator/reports/FINAL_REPORT.md`, `REPORT_ROUND9.md`, `REPORT_ROUND10.md`,
`generator/verification/R9_VERIFY.md`, `wave2/reports/REPORT_ROUND16.md`,
`wave4/generator/README.md`), and `wave4/generator/README.md` already says the file is
stale. The correction cannot break a script.

### 6.5 The same stale column is embedded in eight more files

Eight metric files carry a `real` block, and all eight carry the same pre-correction
values (`MPD_corpus` 0.7815, `MPD_page` 0.5411): `COMPARE_FINAL.json`,
`METRICS-f4fcab29.json`, `METRICS_R8`, `R9`, `R10`, `R11`, `R12`, `R13`. They are run
records of what was computed at the time, so this lane did not edit them. A reader
comparing a round's minimal-pair number to its own `real` block is comparing against the
wrong number by about 0.04. The re-scoring in section 5 uses the corrected pinned column
and the rounds' generated-corpus columns, so it is unaffected.

---

## 7. Two runnability faults found in wave 4's shipped code

Both were found while running this lane's Latin control, and neither is a statistical
claim.

1. **`wave4/generator/code/run_experiments.py` cannot find the transcriptions.**
   `ROOT` is resolved as four levels up from `code/`, which lands on `labs/`, not on the
   repository root, so `python3 run_experiments.py real` (and `all`) dies immediately with
   `FileNotFoundError: labs/data/ZL3b-n.txt`. One more `'..'` fixes it. The wave-4 README
   advertises `python3 run_experiments.py all` as the way to reproduce the wave; as
   shipped it does not run.
2. **The Latin control's source files are not in the repository.** The wave-4 README says
   "The fetched files (`gall1.html` ... `gall8.html`, public domain) sit in `code/` so the
   control runs offline." They do not. This lane fetched them from
   `thelatinlibrary.com/caesar/gall1.shtml` ... `gall8.shtml` and ships them in `latin/`,
   and the script falls back to `code/` if they are ever put there. With them, the Latin
   real corpus reproduces wave 4's exactly: 23,612 tokens, 198 pages, 6,830 types.

---

## 8. Nulls, controls and limits

| control | result |
|---|---|
| second transcription, per-page AUC | 0.737 ± 0.008 (0.732 length-matched) |
| second transcription, corpus level | 0 of 13 features separated; `types` −0.06%, −0.03 bands |
| split-half of the real corpus, per-page AUC | 0.493 ± 0.033, the branch's floor |
| split-half band, `types` at full size | 103.6 types (median of 40 splits, scaled by 1/√2) |
| split-half band, `rep3` at full size | 4.60 repeated trigrams |
| Latin split-half, per-page AUC | 0.477 ± 0.049 |
| Latin split-half band, `types` at full size | 42.4 types |

Limits, in the open:

- **One manuscript, one section mix, 82 pages.** The split-half band for `types` (103.6)
  is an *unpaired* estimate: two random halves differ in which sections they contain, so
  it is wider than a composition-matched band would be. The type verdict is therefore
  conservative, and the two Voynich bands for `types` differ by a factor of 35 (3 types
  for the transcription, 104 for the split-halves). The wider one is used. Under the
  tighter one every rejection in section 3 is stronger, not weaker.
- **The tolerance factor three is a choice.** The CSVs carry the raw ratio for every
  feature so another factor can be applied without re-running anything.
- **`growth` depends on the page order.** Both corpora are read in the same order, so the
  comparison is fair, but a different page order would move the number. It is in the
  verdict set because the gap is large and consistent across seeds, not because the
  feature is well understood.
- **The Latin verdicts are less well calibrated than the Voynich ones.** Latin has no
  second transcription, so its band comes from split-halves alone.
- **`rep4` is reported and not used** (one repeated 4-gram in the real corpus, zero band).
- **The rounds are re-scored in metric space, not corpus space**, because the corpora were
  not shipped. Seven of the fourteen corpus-level features have no counterpart in the
  shipped metrics (`hapax_token_share`, `top100_share`, `type_page_breadth`,
  `single_page_type_share`, `rep3_token_share`, and `growth` and `zipf_slope` in most
  rounds), so the round table is weaker than the corpus table. Where both exist the two
  agree: R11 in metric space is −7.0 per cent on types, and the same corpus scored in
  corpus space is −7.3 per cent.
- **Nothing here is a decipherment.** No feature in this lane says what a word means.

---

## 9. Reproducing

```bash
cd labs/instinct/wave5/discriminator
python3 corpus_disc.py probe     # static corpora only, about 1 s
python3 corpus_disc.py voy       # Voynich arm, about 1 min
python3 corpus_disc.py lat       # Latin control, about 1 min
python3 corpus_disc.py rounds    # re-score the shipped METRICS files, about 7 s
python3 corpus_disc.py all       # everything
```

Requirements: Python 3.10, numpy, and the transcriptions already in `data/`. The generator
comes from `wave4/generator/code` unchanged, including its measured letter-mix parameter
(σ 0.481, fitted once and shared by every seed), so the corpora scored here are the same
corpora wave 4 scored. The Latin HTML sits in `latin/`.

Files:

- `corpus_disc.py` — the whole lane: features, bands, the paired group table, the three
  experiments.
- `data/p00_probe.json` — the static corpora, every feature.
- `data/c01_voynich.json` — the Voynich arm: bands, the transcription control, all seven
  candidates, seed spread, the page floor.
- `data/c02_latin.json` — the Latin arm.
- `data/c03_rounds_rescored.json` — the twelve rounds, every feature.
- `tables/corpus_level_summary.csv` — one row per candidate: page AUC, features separated,
  type gap, verdict.
- `tables/corpus_level_paired.csv` — one row per candidate and feature: real, candidate,
  gap, band, tolerance, gap over band, sign consistency, group AUC.
- `tables/rounds_rescored.csv` — one row per round.
- `latin/gall1.html` ... `latin/gall8.html` — the Latin control's source, public domain,
  fetched from thelatinlibrary.com.
