# Verifier pass 5 — the line-state lane: the budget, recomputed and attacked

Date: 30 Dec 2026. Independent verifier lane. Own code; the lane's scripts not read or run.
Manuscript `data/ZL3b-n.txt`, Currier B prose (2,478 lines, 23,203 tokens, 9.36 tokens/line).
Held-out protocol: pages by parity, add-0.2 smoothing, fit on even, score on odd — the lane's own.

Verdict: the decomposition reproduces and the estimator-bias control reproduces exactly. Two numbers
are understated: the manufacture ceiling is ~2.3× what the report claims, and "deleting the line-final
token" is not the maximum a line rule could remove. The qualitative conclusions survive; the
percentages do not.

## 1. What reproduces

| quantity | lane | mine | verdict |
|---|---:|---:|---|
| held-out H2 gain from a 3-class line position | −0.044 | **−0.054** | agree, same order |
| six position classes buy less than three | −0.036 vs −0.044 | −0.049 vs −0.054 | agree |
| same conditioning on Pliny relaid into manuscript line lengths | +0.009 to +0.010 | **+0.0098** | exact |
| deleting every line-final token | 0.044 | **0.040** | agree |
| `-y` share of tokens, B prose | 0.451 | 0.451 | exact |
| `-m` share of tokens, B prose | 0.024 | 0.024 | exact |
| tokens per line | 9.47 | 9.36 | agree |
| Pliny `-m` share | 0.147 | 0.149 | agree |

The estimator-bias control is the strongest thing in the report and it holds: the same conditioning
that gains the manuscript 0.05 bits **costs** a real corpus 0.010 when that corpus is laid into the
manuscript's own line lengths. The manuscript's line effect is real, not an artefact of the
conditioning.

**Richer conditioning does not buy more.** Tested four ways, held out:

| conditioning | held-out H2 |
|---|---:|
| previous glyph only | 2.4330 |
| + line position (3 classes) | 2.3756 (−0.057) |
| + within-word position (3 classes) | 2.1033 (−0.330) |
| + both | 2.0517 (−0.381) |

The line layer is worth ~0.05 bits whether or not within-word structure is already modelled, so it is
orthogonal to word-internal structure and does not operate inside words. Conditioning on the previous
**word type** instead of its final glyph overfits badly (held-out 3.46 against 2.43) and buys nothing.
Line-length buckets buy nothing (+0.010). The lane's claim that the effect is a class-of-position
effect, not a slot effect, is confirmed.

## 2. What is understated: the manufacture ceiling

The report's §4 says: "an oracle that deletes every line-final token — the most any line rule could
ever remove — gains 0.044", and "a maximally predictable line-final code of 20 or 50 forms gains 0.055
to 0.058". Both statements understate the case, and the first is wrong in principle.

Held out, same protocol, same manuscript:

| arm | held-out H2 | gain | TTR |
|---|---:|---:|---:|
| manuscript | 2.4521 | — | 0.208 |
| delete every line-final token | 2.4121 | 0.040 | — |
| line-final token drawn uniformly from the 20 commonest words | 2.3473 | **0.105** | 0.180 |
| line-final token drawn from the manuscript's own line-final distribution | 2.4533 | 0.001 | — |
| line-final token replaced by a single constant form | 2.3248 | **0.127** | 0.180 |

Three things follow.

1. **Deletion is not the maximum.** Deleting the slot removes that token's information; replacing it
   with a fully predictable form removes that token's information *and keeps the layout and the
   surrounding statistics intact*. The constant arm gains 0.127, three times the delete arm's 0.040.
   The sentence "the most any line rule could ever remove" should not stand.
2. **The "maximally predictable code" is not maximal.** A uniform draw from 20 forms gains 0.105 here,
   not 0.055. The lane's arm appears to draw from something close to the manuscript's own line-final
   distribution, which by construction changes nothing (my 0.001 arm). A code is maximally predictable
   when it is skewed or constant, and that is where the gain is.
3. **The TTR cost is real but smaller than implied.** Both my arms cost TTR 0.208 → 0.180, the same
   13 per cent the lane reports, and still gain 0.105–0.127.

**So the budget is:** 0.04–0.06 bits per glyph to *exploit* the existing line layer, and **up to ~0.13
to manufacture** a maximally predictable one. Against a gap of 1.0–1.3 bits that is 4–5 per cent
exploited and **10–13 per cent manufactured**, not 4–5 per cent in both cases. The conclusion ("the
line layer cannot hide a bit, let alone 1.2") survives; the margin is 8× rather than 20×, and the
"4 to 5 per cent" sentence should be split.

## 3. What survives unchallenged

- **The ending-class laws are vocabulary laws, not line laws.** `-y` is 45.1 per cent of manuscript
  tokens against 0.0–0.2 per cent in Latin and Italian; `-m` is 2.4 per cent against 14.9 in Pliny.
  A letter cipher inherits its plaintext's ending marginal. The `-m` ceiling arithmetic
  (0.107 / rate(-m)) is correct and Pliny's 0.149 gives 0.72, so the manuscript's 0.808 is
  unreachable at that line width. This is the strongest part of the report and I could not dent it.
- **The strip test.** Every deletion arm moves entropy and collocation away from the real-corpus range
  rather than toward it (my delete arm: 2.412 against a base of 2.452, plaintexts 3.1–3.4). Nothing
  more language-like appears underneath. The one strip the report does not run — normalising line-final
  forms to interior variants — is ruled out by its own form test (84.2 per cent of line-final tokens
  have an interior type at distance one against 91.1 per cent interior, i.e. no allomorphy to
  normalise), and that test is sound.
- **The Naibbe re-framing.** Since a line-planning cipher does reproduce the break-placement laws on a
  real plaintext, the family's exclusion has to rest on the information budget. Correct.

## 4. Defensible wording

Use: *"The line layer carries 0.04–0.06 bits per glyph that a model can exploit (both transcriptions,
0.25 bits per token), and a cipher that manufactures a maximally predictable line-final slot gains at
most about 0.13 bits per glyph, at a 13 per cent cost to the type inventory. Against a 1.0–1.3 bit
gap, line state is 5 per cent of the entropy question when exploited and at most 13 per cent when
manufactured. Richer positional conditioning does not help: six position classes buy less than three,
line length buys nothing, and conditioning on the previous word type overfits. Stripping the line
layer does not reveal a language: every strip moves the text away from the real-corpus range."*

Do not use: "the most any line rule could ever remove"; "a maximally predictable line-final code
gains 0.055 to 0.058"; "4 to 5 per cent of the entropy gap" without saying whether it is the exploit
or the manufacture case.

## 5. Files

`verify/v18_lineinfo.py` (plug-in decomposition and arms), `v19_heldout.py` (positional conditioning,
held out), `v20_arms.py` (manufacture arms, held out), `v21_checks.py` (marginals, Pliny relaid bias
control), `v22.py` (within-word vs line position, arm TTRs).
