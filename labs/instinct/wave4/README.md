# Wave 4

Three lanes run in parallel on 30 December 2026, each with its own report, runnable scripts and raw JSON. Same rules as every other wave here: null controls, cross-transcription checks, and corrections kept in the open.

| Lane | Folder | Question |
| --- | --- | --- |
| C | [mechanism/](mechanism/README.md) | What produces the sandhi, and do the other lab's newest claims reproduce? |
| B | [labels/](labels/README.md) | Does the jar-label effect generalise beyond 40 loci? |
| A | [generator/](generator/README.md) | Can a generator built from the confirmed rules be told apart from the real text? |

Lane D (key-like sequences and ink) is recorded in [REPORT_KEY_SEQUENCES_AND_INK.md](REPORT_KEY_SEQUENCES_AND_INK.md): the f57v band as a 17-sign sequence wrapping five times and the tests that exclude it as a key, the f1r margin transcription and its attribution to Marci, and the ink and multispectral negatives.

## What wave 4 changes

**The sandhi is a writing-procedure effect, not a language law.** Every association between the previous word's final glyph and the next word's `qo-` status is scoped to the physical line. Within a line the `-y` attraction is 1.66 and the `-n/-r/-l` suppression is 0.36/0.29/0.52 of base; across a line break they fall to 1.09 and 0.81/1.08/1.32. Boundary mutual information drops from 0.246 to 0.074 bits across the break, and across an ordinary comma the effect is stronger than within a line (3.60). A rule of the spoken language cannot know where the scribe's line ended, and a comma is a stronger linguistic break than a line end.

**Boundary MI is not a sandhi measurement.** Deleting the `q-` layer and keeping everything else leaves 0.188 of the 0.246 bits. About 0.06 bits belongs to the sandhi itself. Any model scored against bMI as a sandhi target is being scored against the wrong quantity.

**The jar result survives as a class-level fact and stays a 40-word curiosity.** Widened to all 1,029 label loci, `Lc` is the only class whose words are not prose words: 3/40 types in prose against 0.50-0.79 for every other class. It does not generalise to other label classes, and it does not shrink either.

## Cross-lab

Lane C recomputed the newer `gemini-neon` claims with its own code. The f49v period-7 result is confirmed (lag-7 0.3684 against a 0.0762 null, p=0.0005). The bifolio-symmetry direction is confirmed, the exact ranks are not, and the 720-bijection null treats leaves as exchangeable while the result depends on adjacent leaves being *less* similar, so those p-values are optimistic. The five-axiom AUC is not reproducible from the repository: its plaintext controls are fetched live from Gutenberg and silently skipped on failure, and at 82 pages per class the AUC null SD is 0.045, so the 0.710/0.715/0.766 ordering is below the resolution of the test. The large gap that does survive is 0.734 against an i.i.d. table at 0.979.

Nothing in this wave identifies the manuscript's language, meaning or mechanism.
