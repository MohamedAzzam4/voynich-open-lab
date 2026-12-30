# Pre-registration: arrangement layer (EXP-45, EXP-46, EXP-49)

Written and committed **before** any model corpus was generated or scored. The commit
order in this lane's history is the evidence: this file, then the code, then the
results.

Corpus: `data/ZL3b-n.txt`, `ParseSpec()` default (`braces=unwrap, uncertain=glyph,
alt=first`), prose loci only (`typ == "P"`), all Currier languages unless a row says
otherwise. Cross-check on `data/IT2a-n.txt`. Controls: the pinned `latin_caesar` and
`italian_dante` from `corpora/corpora.lock.json`, laid into lines with the
manuscript's own line-length distribution so line statistics are comparable.

## The manuscript's arrangement scorecard (already published, not re-derived here)

These are the values a model has to hit. They come from the shared lib and are
reproduced in `results/`; nothing in this file depends on them beyond being the
targets.

| statistic | key | value (Currier B page set) |
| --- | --- | --- |
| boundary MI, within line | `BMI_within` | 0.247 bits |
| sandhi gap, within line | `sandhi_within.gap_pts` | 40.1 points (78.07 / 37.95) |
| sandhi gap, across a continuing line break | `sandhi_cross_continuation.gap_pts` | 6.5 points (45.18 / 38.64) |
| adjacent repeats | `lag1_min1_pct` | 0.84 % |
| line-final `-m` ratio | `line_final_m_ratio` | 17–34x depending on definition |
| H2, boundary-inclusive | `H2_char_boundary` | 2.008 |
| mean word length | `len_mean` | 5.0 |

## EXP-49. Which formal model survives the arrangement layer

Models, all implemented in `structure/models.py`, all scored by the same functions:

1. **Verbose cipher** — fixed k-glyph code per plaintext letter, k = 1, 2, 3, applied
   to the pinned Latin text. Order and repetition structure are the plaintext's.
2. **Codebook with a key** — four variants: `opaque` (random code groups, lengths
   matched to the manuscript), `ms_words` (manuscript word types used as opaque
   codes), `phrase` (code entries for 1–3 word phrases), `syllabic` (phonotactically
   legal syllable codes). Order is the plaintext's in all four.
3. **Constrained grammar** — word-internal glyph bigrams learned from the manuscript,
   with rules switched on cumulatively: `none`, `junction`, `junction+lineedges`,
   `junction+lineedges+repeat`.
4. **Hoax** — words drawn i.i.d. from the manuscript's own word frequencies.
5. **Markov words** — first-order word model on the manuscript (in-sample upper bound
   on what word-to-word dependence can buy).

### Decision rule (fixed now)

A model **matches** a statistic if it lands inside the tolerance below. A model
**survives** only if it matches every statistic in the first block; it is
**refuted** if any one of them is outside tolerance, and the report names the
statistics that refute it. A model that matches the arrangement block but fails the
lexical block is reported as **partial**.

| statistic | tolerance for "matches" |
| --- | --- |
| `BMI_within` | ±0.020 bits of 0.247 |
| `sandhi_within.gap_pts` | ±5.0 points of 40.1 |
| `lag1_min1_pct` | ±0.15 points of 0.84 |
| `line_final_m_ratio` | within ±20 % relative of the manuscript's value |
| `H2_char_boundary` | ±0.15 bits of 2.008 |
| `len_mean` | ±0.30 of 5.0 |
| `types` at matched tokens | ±10 % relative of the manuscript's |
| `top10_share` | ±0.03 absolute |

Pre-registered predictions (recorded so that a surprise is visible as a surprise):

- Verbose cipher: fails `len_mean` and `H2_char_boundary` for every k ≥ 1, by a wide
  margin. Expected to *pass* boundary MI at k = 2 (a fixed code preserves the
  plaintext's letter-junction dependence), which is the point of running it: boundary
  MI alone cannot kill this family.
- Codebook, all four variants: fails `BMI_within`, `sandhi_within`, `lag1_min1_pct`
  and `line_final_m_ratio`; the `syllabic` variant may come close on `len_mean`.
- Grammar with `none`: fails boundary MI and sandhi (both ≈ 0 by construction).
- Grammar with `junction+lineedges+repeat`: passes the whole arrangement block. If it
  does, the arrangement layer is reproduced by four small tables and is therefore not
  by itself evidence of syntax.
- Hoax (i.i.d.): fails boundary MI, sandhi, lag1, line-final.
- Markov words: passes everything in-sample; reported as the upper bound, not as a
  surviving hypothesis.

## EXP-45. The sandhi mechanism

Four questions, each with a threshold fixed in advance:

1. **Is the boundary MI concentrated in a few cells?** Measure the effective number of
   contributing `(last glyph, first glyph)` cells (`mi_cells().cells`). Pre-registered:
   if the manuscript's effective cell count is at most **one third** of Latin's and
   Italian's computed the same way, the junction constraint is a rule table, not
   distributed phonotactics.
2. **Does the cross-line collapse come from the line-final word population?** Restrict
   cross-line pairs to line breaks whose last word ends in `-y` (the class the sandhi
   conditions on). Pre-registered: if the restricted cross-line gap is within 10 points
   of the within-line gap, the "collapse" is a population effect of line-final endings
   and not a boundary effect; if it stays below half the within-line gap, the boundary
   itself suppresses the rule.
3. **Is the wall specific to `qo-` or general to the following onset?** Full
   `P(onset | ending)` table. Pre-registered: if `-y` endings raise `qo-` and no other
   onset class by more than 1.3x baseline, the rule is `-y` → `qo-` specifically, not a
   general vocalic-junction constraint.
4. **Is the rule class-level or pair-level?** Recompute the sandhi gap after removing
   the 50 highest-contributing word pairs. Pre-registered: if the gap falls by more
   than half, the "rule" is a formulaic pair table; if it survives at more than 70 % of
   its value, it is a class-level rule.
5. **Residual word-order information.** Held-out bits/word at four context levels
   (`none`, `last`, `prev`, `prevpos`), same backoff, on the manuscript, Latin and
   Italian. Pre-registered: if knowing the previous word type buys less than
   **0.10 bits/word** beyond knowing only its last glyph and the position, the
   arrangement layer carries no syntax-level information.

## EXP-46. The type inventory

1. Reproduce the "37 % more types than a stationary process" claim: types observed vs
   types expected from i.i.d. resampling at matched tokens, with a bootstrap interval.
   Pre-registered: the claim stands if the observed count is above the resampling
   interval's upper bound by at least 10 % relative.
2. Page-locality of rare types: for each page, the share of hapax types with a
   one-glyph neighbour on the same page, against types with count ≥ 3.
   Pre-registered: page-locality stands if the hapax share is below half the frequent
   share on at least 70 % of pages with ≥ 40 prose tokens.
3. Which channel supplies the extra types: length (are the extra types long?), glyph
   substitution (are they one-glyph neighbours of common types?), or genuinely new
   stems. Pre-registered: the channel is named by whichever of the three accounts for
   the largest share of the excess over the i.i.d. expectation, with the shares
   reported so the margin is visible.

A result that misses its threshold is reported as `INCONCLUSIVE` in the envelope and
as a negative finding in the report. No threshold is changed after seeing a number;
a second run with a different method gets a new experiment id.
