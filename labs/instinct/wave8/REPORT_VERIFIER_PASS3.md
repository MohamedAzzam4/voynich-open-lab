# Verifier pass 3 — the forward-tests lane, recomputed and attacked

Date: 30 Dec 2026. Independent verifier lane. Own code throughout; the lane's scripts were not
read or run. Manuscript: `data/ZL3b-n.txt`. Hebrew: Tanach (11 books) and Mishnah (8 tractates)
pulled from the Sefaria API today, niqqud and cantillation stripped. Latin: Pliny *Naturalis
Historia* books 2-6 from the Latin Library, 43,466 words.

Verdict up front: **all three claims survive.** One leg of the Hebrew argument is
convention-dependent and should not be quoted as decisive; one number (the entropy gap) is ~20%
smaller when both sides are computed with one code. Nothing in the report is refuted.

## My baselines vs the lane's (same manuscript, my code)

| quantity | lane | mine | verdict |
|---|---:|---:|---|
| tokens / types / TTR | 38,991 / 8,210 / 0.211 | 39,055 / 8,172 / 0.209 | agree |
| line-final `-am` / `-ry` / `-om` | 0.724 / 0.693 / 0.586 | 0.726 / 0.700 / 0.586 | agree |
| `-y`→`qo-` sandhi lift | 1.80 | 1.87 | agree |
| gallows, line-initial / interior | 16.9% / 8.3% | 18.0% / 8.4% | agree |
| repeat fraction (EVA convention) | 0.404 | 0.405 | agree |
| H2, glyph given previous glyph | 2.155 | 1.845 | convention differs by 0.31 |

My H2 convention is my own (boundary symbols, character-level). Every comparison below is computed
with one code on both sides, so the gaps are what to read.

## Test 1 — Hebrew forward. SURVIVES, with one correction and one caveat.

**Entropy gap: confirmed, but 1.5 bits rather than 1.8.** Random per-type anagram of the Hebrew,
then measured with my code: Mishnah H2 2.974 → **3.311**, Tanach 3.025 → **3.374**; manuscript
**1.845**. Gap **1.47 bits** (Mishnah) and **1.53** (Tanach), against the lane's 1.81. The direction
and the size are right; the lane's Hebrew H2 reads ~0.55 higher than mine while its manuscript H2
reads ~0.31 higher, so its gap is inflated by about a fifth. Anyone quoting this should say
"1.5 to 1.8 bits depending on the entropy convention", not 1.8 flat.

I confirmed the direction the lane claims and that I first got backwards: an anagram **raises**
conditional entropy (Mishnah 2.974 → 3.311). A *sorted* per-type anagram lowers it (2.974 → 2.392),
because sorting makes the word deterministic. The lane's reading is the correct one for a random
anagram, and anyone re-running this must use a random permutation, not a sort.

**Inventory: confirmed.** Per-type anagrammed Hebrew matches the manuscript's type count and TTR
(0.235 against 0.209 in my code; the lane reads 0.207 against 0.211). The vocabulary is not the
obstacle. Correct.

**Merge frontier: confirmed by a different method.** I merged by frequency rank rather than by
greedy maximum-H2, and the conclusion is the same: the k that matches the manuscript's H2 (k=6,
H2 1.844) has TTR 0.084; the k that matches its TTR (k=11, TTR 0.197) has H2 2.633; k=14 gives
TTR 0.216 with H2 2.891. **No single merge level reaches both.** The three targets are ~5-7 merge
levels apart. This is the strongest part of the report and it holds under a different merge rule.

**Repeat fraction: the one leg that is convention-dependent, and it reverses.** The lane's 0.404 is
the character-level number. Mine, same data:

| convention | alphabet | repeat fraction |
|---|---:|---:|
| characters (`ch`→c,h; `ii`→i,i) | 26 | 0.4054 |
| EVA glyphs (`ch` one symbol, `i` separate) | 32 | 0.3754 |
| collapsed (`ch`, `sh`, `iin`, `in`, `ee` as units) | 35 | 0.1721 |

Hebrew letters: Mishnah 0.1895, Tanach 0.2469.

So at character or EVA level the manuscript repeats symbols about twice as often as Hebrew despite
a larger alphabet, exactly as the lane says. Under the collapsed convention — the one the same
report uses for its H1/H2 figures two sections earlier — the manuscript is **0.172, below both
Hebrew corpora**, and the second failure disappears. The lane cannot have it both ways: the
entropy comparison is run in the collapsed convention and the repeat comparison in the EVA one.

What to do about it: keep the repeat fraction, but state it as EVA-convention only, and say why the
collapsed convention reverses it. The honest form is "at EVA glyph granularity the manuscript
repeats twice as often as Hebrew; if `iin`/`in`/`ee` are single glyphs the comparison inverts, so
this leg is not decisive on its own." The entropy leg does not need it: it moves by ~0.05 bits
between conventions.

**What I could not break.** A homophonic (expanding) map can only *lower* the repeat fraction, so
it moves Hebrew further from the manuscript, not closer; a lossy merge can raise it but destroys
TTR. The lane's structure of the argument is sound.

## Test 2 — abbreviated Latin. SURVIVES.

I rebuilt the abbreviation layer from the lane's description (suspension of final `-m`, `-que`→`q`,
`-bus`→`b`, `-rum`/`-ris`→`r`, `-tis`/`-tur`→`t`, common contractions, suspension of words of 8+
letters, applied with probability p) on Pliny NH 2-6, 38,991 tokens:

| corpus | types | TTR | H2 | mean len | wl TVD vs ms |
|---|---:|---:|---:|---:|---:|
| manuscript | 8,172 | 0.209 | 1.845 | 4.97 | — |
| Pliny, p=0 | 13,834 | 0.355 | 2.990 | 5.96 | 0.265 |
| Pliny, p=0.3 | 13,988 | 0.359 | 2.999 | 5.58 | 0.197 |
| Pliny, p=0.9 | 11,416 | 0.293 | 2.974 | 4.82 | 0.184 |

The mechanism is confirmed: abbreviation pulls mean word length from 5.96 to 4.82 and the length
distribution from TVD 0.265 to 0.184, and it leaves conditional entropy where it was (2.990 →
2.974). The gap to the manuscript stays **1.13 bits** after abbreviation (the lane reads 1.26).
Abbreviated Latin explains the length and vocabulary side and none of the entropy. Correct.

My TVD does not fall as far as the lane's (0.184 against 0.084) because my abbreviation layer is
mine, not theirs; the direction and the entropy result are what matter and both replicate.

## Test 3 — the Naibbe structural claims. SURVIVES, and the argument is stronger than the surrogate.

The lane's claim is structural: the cipher has no line state, so line-final rates must equal base
rates, the sandhi must be flat, and line-initial gallows must equal interior gallows. I tested that
without building a Naibbe surrogate at all: take the manuscript's own words, shuffle them, and
re-lay them into the manuscript's own line-length sequence. That is the strongest possible version
of "no line state" — same vocabulary, same layout, no positional information.

| measure | manuscript | shuffled (3 draws) | lane's Naibbe surrogate |
|---|---|---|---|
| line-final `-am` | 0.726 | 0.140 / 0.147 / 0.163 | 0.157 |
| line-final `-ry` | 0.700 | 0.107 / 0.130 / 0.141 | 0.170 |
| line-final `-om` | 0.586 | 0.154 / 0.095 / 0.089 | 0.126 |
| `-y`→`qo-` lift | 1.87 | 0.975 / 0.992 / 1.000 | 1.00 |
| gallows line-initial / interior | 18.0 / 8.4 | 9.7 / 9.6 | 21.8 / 21.2 |

The lane's surrogate lands on the shuffled-null profile, which is exactly what the structural
argument predicts. The claim that no codebook can fix this is correct, and it does not depend on
the surrogate's details: **any** generator with no line state reproduces that profile, and the
manuscript is nowhere near it. The lane's hedge ("this is not an artifact of my codebook") is
justified and I can strengthen it — the result follows from the shuffle alone.

## Summary

| claim | verdict |
|---|---|
| Hebrew forward: entropy gap | survives, 1.5-1.8 bits depending on convention |
| Hebrew forward: inventory/TTR matches | survives |
| Hebrew forward: no single merge k | survives, confirmed by a different merge rule |
| Hebrew forward: repeat fraction 0.404 vs 0.197/0.247 | survives at EVA granularity; **reverses** under the collapsed convention the same report uses for entropy |
| Abbreviated Latin: length side works, entropy gap remains | survives (1.13 bits by my code) |
| Naibbe: positional laws out of reach structurally | survives, and holds for any line-state-free generator |
| Word-pair trace not reproduced | not checkable by me; the lane's own hedge is appropriate |

## Files

`verify/v8_forward_baseline.py` (baselines, repeat fraction under three conventions),
`v9_hebrew.py` / `v10_anagram.py` (Hebrew fetch analysis, anagram variants),
`v11_naibbe_logic.py` (shuffle null), `v12_gallows_merge.py` (gallows + merge frontier),
`v13_abbrev.py` (abbreviated Latin). Hebrew and Latin corpora under `/workspace/heb/`.
