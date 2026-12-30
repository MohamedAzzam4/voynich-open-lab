# Voynich open lab, wave 4

Lane C of wave 4: the sandhi mechanism (open item 3) and an independent check of the
`gemini-neon` Round 11-12 claims. Worked 30 December 2026.

This is a report of measurements and falsifications. It is not a decipherment, and
nothing here identifies a language, a meaning or a cipher.

## Contents

- [reports/01-mechanism.md](reports/01-mechanism.md) — what produces a word-initial
  `qo-` after a word-final `-y`, tested by rule transplant against five candidate
  mechanisms.
- [reports/02-crosscheck-gemini-neon.md](reports/02-crosscheck-gemini-neon.md) —
  independent recomputation of EXP-34 to EXP-39.
- `code/mechanism/` — parser, profile, diagnostics, and the simulations.
- `code/crosscheck/` — the other lab's claims, recomputed from scratch.
- `data/` — raw JSON per experiment. Every number in a report traces to one of these.

Nothing here imports or executes code from the other lab or from earlier waves. The
parser is this wave's own implementation of IVTFF 2.0 separators (`<->` and `<~>` become
word breaks, `[x:y]` takes the first reading, `{...}` unwrapped, `@nnn;` glyph references
removed). It reproduces the branch's canonical parse exactly on ZL3b: 38,982 tokens,
8,163 types, `daiin` 849.

## What holds after this wave

- **The sandhi is line-scoped, and that is a mechanism result, not a restatement.**
  Across a mid-paragraph line break the rule is absent (lift 1.09 against 1.66 within a
  line) even when its trigger is present; across a comma it is fully active (3.60); across
  a `<->` drawing gap it is mostly absent (1.17). Only ~13% of the boundary state survives
  a line break. A phonological rule, a clitic particle, and a syntactic class selection
  are each ruled out by that pattern.
- **The conditioning class is the two descenders.** `-y` lifts the next word's `qo-` rate
  1.73×, `-d` 1.34×, and every other final glyph sits below 0.5×.
- **The effect is an onset effect.** Beyond the first glyph, the previous word's final
  glyph carries *less* information about the next word than a random interior glyph of the
  same word does (0.58 bits against 1.01).
- **bMI 0.246 is mostly not the sandhi.** Delete the `q-` layer and keep everything else:
  0.188 bits. The sandhi contributes about 0.06.
- **Line ends and line starts are separately selected.** Six endings are enriched at line
  ends (-am 0.796, -om 0.840, -ry 0.661, -ly 0.532, -ls 0.471, -an 0.267 against a 0.105
  baseline) and the sandhi carriers are depleted there (-edy 0.057). Gallows onsets are
  24.0% of line-initial words against 4.7% of interior words.
- **f49v's margin column is periodic at lag 7** (0.3684 against a 0.0762 null, p = 0.0005),
  reproducing the other lab's number, though it is one 7-glyph formula written three times
  rather than a grid.
- **Conjugate bifolio symmetry** holds in all eight quires my code can test (Z +1.6 to
  +2.3), in the direction the other lab reports.

## What this wave falsifies or withdraws

- The reading of the sandhi as a property of the language. It is a property of how the
  line was produced. The wave 3 register-sandhi correlation survives as a correlation and
  needs reinterpreting.
- The other lab's `yqo_gap` implementation: as shipped it cannot produce the scorecard it
  is attached to (inclusive `o-` class gives a 23.5-point gap, not 40.0).
- The other lab's model rankings on the held-out-quire AUC. At 82 pages per class the AUC
  has a null standard deviation of 0.045, so 0.7103 against 0.7338 against 0.7662 is not
  an ordering. Their own "sanity 0.596" is inside the null band and is not a floor.
- Their exact bifolio ranks: I get 6/720 and 20/720 on quire T where they report 2/720 and
  6/720. Direction only.
- Their four-language AUC sweep is not reproducible from the repository: the plaintext
  controls are fetched live from Gutenberg and no copy or hash is shipped.

## What is still open

1. Cipher state against copyist state. Both fit every measurement here. The drawing-gap
   result leans toward the copyist (survival 0.25 and 0.09 at a gap against 0.13 at a line
   break) but the samples are 224 and 217 pairs and the two transcriptions disagree.
2. Whether the line-scoping is a property of the writer's procedure or of the transcription
   conventions shared by both witnesses. Both transcriptions are EVA; a non-EVA witness
   (CD2a, FG2a, GC2a) would settle it, and those need an alphabet mapping first.
3. A modest residual lexical component in the `-y` class survives page stratification
   (chi2 805 on 588 df). It is not explained by anything in this wave.

## Running it

```bash
cd labs/instinct/wave4/code/mechanism
python3 measure.py        # the profile on both transcriptions
python3 diag.py           # conditioning set, lexical/segmental test, line-final endings
python3 analyze3.py       # separator-conditioned onsets, the 2x2 constraint test
python3 analyze4.py       # forward conditionals at each boundary type
python3 analyze5.py       # position-2 recovery, glyph-vs-word decomposition control
python3 sim2.py           # the rule-transplant simulations
python3 sim3.py           # survival of the boundary state by interruption type

cd ../crosscheck
python3 run_part2.py      # f49v, bifolio, page features
python3 part2b.py         # corpus features, AUC null simulation
```

Paths at the top of each script point at the repository's `data/` directory and assume the
script is run from its own folder. `numpy` is required; nothing else.
