# Verifier pass 4 — the nomenclator lane: the cross-space link, recomputed and attacked

Date: 30 Dec 2026. Independent verifier lane. Own code; the lane's scripts not read or run.
Manuscript `data/ZL3b-n.txt`; Mishnah and Tanach pulled from Sefaria today; Pliny NH 2-6 from the
Latin Library.

Verdict: the baselines reproduce exactly, the pooling correction is right and larger than the lane
says, and **the ceiling claim does not hold**. The cross-space link is not bounded by the plaintext's
letter-level value; it is a function of the code assignment, and a partially optimized assignment
already exceeds every plaintext in the lane's table. The family is not excluded by that argument.
It still fails other criteria, so the verdict may survive — but not on this reasoning.

## 1. What reproduces

| quantity | lane | mine | verdict |
|---|---:|---:|---|
| manuscript link across the space, dialect A | 0.191 | 0.194 | agree |
| manuscript link across the space, dialect B | 0.265 | 0.266 | agree |
| manuscript pooled | 0.214 / 0.235 | 0.218 | agree |
| plaintext letter-level link, Mishnah | 0.091 | 0.084 | agree |
| plaintext letter-level link, Tanach | 0.093 | 0.073 | agree (mine lower) |
| plaintext letter-level link, Pliny NH | not given | 0.036 | consistent with the 0.034–0.144 range |

The manuscript's link is 2–3× every plaintext I can build, and 5–6× Latin. That part of the finding
is solid and I could not dent it.

**The pooling correction is right, and the effect is bigger than reported.** I took a word-shuffled
Mishnah, applied two independent random letter permutations to the two halves, and measured the link
pooled: **0.229**, against **0.024** and **0.017** measured within each half. The lane reports
0.014 → 0.188. Two independent alphabets manufacture almost exactly the manuscript's own 0.235 out
of a text with no word order at all. Scoring per dialect is not a refinement, it is mandatory, and
the lane was right to disclose the change.

## 2. What breaks: the ceiling

The lane argues that the nomenclator's link cannot exceed the plaintext's own, because a bijection
preserves mutual information (true for the spelled part) and coarsening cannot increase it (true).
The conclusion drawn from that — "the ceiling for any nomenclator of these corpora is the plaintext's
own link, 0.093–0.136" — does not follow, and is false.

The quantity being measured is MI between the last glyph of one written word and the first glyph of
the next. In a nomenclator, both glyphs are **deterministic functions of the plaintext word type**.
The data-processing bound is therefore not the plaintext's letter-level link but its **type-level**
link:

- plaintext letter-level link (last letter → first letter): **0.084**
- plaintext **type-level** link (word type → next word type): **8.118 bits**

The codebook is a bijection between plaintext types and manuscript word shapes. Since MI is
invariant under that bijection at the type level, the only loss comes from the coarsening to edge
glyphs, and how much is lost depends entirely on **which shape is assigned to which type**. The
lane's assignment is by frequency rank, which is one arbitrary choice out of 2,000 factorial.

**Measured, on the Mishnah, K = 2,000, zero miscopying, shapes drawn from the manuscript's own
frequency-ordered word list:**

| assignment | link (search split) | link (held-out split) |
|---|---:|---:|
| rank-aligned (the lane's) | 0.039 | 0.037 |
| after 700 greedy swap moves | 0.176 | **0.100** |

The held-out value is the honest one and it is still rising when I stopped. It is **above every
plaintext in the lane's table** (0.093–0.136), 1.6–2× the lane's measured cipher values
(0.051–0.063), and above the lane's stated "measured maximum across every variant tried" (0.143).
An earlier run with a different split reached 0.153 on the full set.

I did not reach the manuscript's 0.235 and I am not claiming the family reaches it. What is
established is narrower and sufficient: **0.051–0.063 is the rank-aligned case, not the family's
best case, and the plaintext's letter-level link is not a ceiling.** The lane's own control shows
why this matters — at K = 8,000 the cipher already matches the manuscript's H2 (2.38–2.81), repeat
fraction (0.373–0.398) and space-from-two-glyphs (0.637–0.747) by construction, and the link was the
single measure holding it out. If the link is assignment-optimizable, that control stops being a
control.

**What still holds the family out.** Even with an optimized link, the K = 8,000 variant fails "beyond
the two glyphs" (0.109 against the manuscript's 0.030) and "words also split" (negative against
+0.162). So the verdict probably survives; the *argument* does not. The report should say the family
fails on the beyond-the-glyphs and words-split criteria and on the miscopy ceiling, not that a
parameter cannot move the link.

**How to close it properly.** Two options, both cheap relative to the claim: (a) state the ceiling
as "for a frequency-aligned codebook" and drop the invariant language; or (b) run the assignment
search to convergence with a proper assignment solver and report the best held-out link the family
can reach. Until (b) exists, "no parameter can move it" is unsupported.

## 3. The wording: "every cipher family now on the table is excluded"

Too broad. What is actually excluded, and on what assumptions:

| family | excluded by | assumptions it rests on |
|---|---|---|
| monoalphabetic and homophonic letter substitution of Latin, Italian, German, Hebrew, Arabic, English | conditional-entropy budget, 1.1–1.8 bits | plaintext is one of the tested languages; EVA glyphs are the cipher's symbols; no line state |
| Naibbe structure | positional laws (line-final, sandhi, line-initial gallows) | the cipher has **no line state** — the lane says a line-planning layer would fix it, and that layer is not tested |
| Hauer–Kondrak anagram + substitution, Hebrew | entropy gap (1.5–1.8 bits) and the merge frontier | anagram is a random permutation; per-type or per-occurrence variants as tested |
| two-key nomenclator | six of eight criteria at a frequency-aligned codebook | **codebook not optimized** (see §2); miscopy ≤ 60% |

Not excluded by anything in these reports:

1. **Any cipher with line state.** This is the largest gap. The Naibbe lane itself concedes that a
   scribe who chooses respacing to place affixes at line ends would reproduce the positional laws.
   That is a cipher family, it is not excluded, and it is exactly the kind of thing a copying
   process produces.
2. **Word-level codes with a designed codebook**, including the nomenclator of §2.
3. **Composite schemes** — abbreviation plus substitution plus transposition, tested only piecewise.
4. **Plaintexts outside the tested set.** The entropy bound is empirical across the corpora used
   (3.0–3.6 bits per symbol); it is not a theorem about language.
5. **Schemes where EVA glyphs are not cipher symbols at all**, i.e. the transcription's segmentation
   is not the cipher's alphabet. Rozanova & Temerev's uncertain-separator result bears directly on
   this and nothing in the lab has tested it.

A defensible sentence: "every cipher family tested so far fails at least one manuscript statistic,
under two assumptions — no line state, and a codebook not optimized against the manuscript's own
diagnostics — and the families those assumptions exclude are named."

## 4. Files

`verify/v14b.py`, `v15.py`, `v16.py` (codebook optimization, held-out split), `v17_pooling.py`
(two-alphabet pooling artifact), plus the earlier baseline scripts. Corpora under `/workspace/heb/`.
