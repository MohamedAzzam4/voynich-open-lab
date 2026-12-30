# Verifier pass 1 — independent recomputation of the reference document's core numbers

Independent verifier lane. Own parser written from the IVTFF 2.0 files shipped in the repo
(`data/ZL3b-n.txt`, `data/IT2a-n.txt`). No lane script was read or run. Date: 30 Dec 2026.

Parse used (documented rule only): `<->` and `<~>` to word breaks before tags are dropped;
`<!...>` / `<...>` tags dropped; `<$>` uncertainty mark dropped; `[x:y]` first reading;
`{...}` unwrapped; `@nnn` glyph refs removed; `?` (illegible) stripped; apostrophes stripped;
separators `.` `,` whitespace. Glyphs: `ch sh cth ckh cph cfh cch ee ii` as units, else single letters.

## Reproduces

| quantity | doc (ZL3b / IT2a) | mine (ZL3b / IT2a) | verdict |
|---|---|---|---|
| `daiin` | 849 | 849 | exact |
| word tokens | 38,982 | 39,055 | +0.19% |
| types | 8,163 | 8,172 | +0.11% |
| boundary MI, bits (within line, glyph-level) | 0.211 / 0.192 | 0.218 / 0.190 | holds |
| shuffled-within-line null | 0.018–0.022 | 0.021–0.026 | holds |
| P(next word starts `qo-` \| prev ends `-y`), within line | 26.0% / 26.3% | 25.3% / 25.6% | holds (−0.7 pp) |
| lag-1 self-repeat | 0.88% / 0.91% | 0.91% / 0.94% | holds |
| repeated 4-gram types, running text | 1 / 2 | 1 / 2 | exact |
| repeated 4-gram types, all loci | 19 / 16 | 19 / 16 | exact |
| P(line-final \| `-am`) | 72% / 73% | 73.0 / 73.3 | holds |
| P(line-final \| `-om`) | 59 / 60 | 57.5 / 58.6 | holds |
| P(line-final \| `-ly`) | 40 / 41 | 41.1 / 41.4 | holds |
| P(line-final \| `-ry`) | 66 / 64 | 63.1 / 61.9 | 2–3 pp low |
| P(line-final \| `-an`) | 38 / 39 | 36.5 / 36.9 | 1.5 pp low |
| P(line-final \| `-ls`) | 38 / 35 | 35.3 / 35.4 | ZL3b 2.7 pp low |
| `-edy` at line end (depletion) | 5.7% (§5) | 5.8 / 5.7 | holds |
| H1 (character unigram) | 3.880 | 3.865 | holds |
| IoC raw EVA | 0.0766 | 0.0771 | holds |
| IoC digraph-merged | 0.0813 | 0.0812 | exact |
| page `e` share / page SD | 0.129 / 0.041 | 0.123 / 0.045 | definition-dependent, holds |
| page SD vs binomial | 4.2× | 4.6–4.7× | holds |
| f57v coverage: glyph mass outside band set | 46.3% / 44.7% | 42.7 / 42.6% | 2–4 pp low, same conclusion |
| f57v coverage: body tokens spellable from band | 9.44% / 11.0% | 11.5 / 10.3% | holds |
| `v` in running text | 1 (`vor`, f3r) | 1 | exact |

All 15 `v` glyphs in ZL3b (9 in IT2a) sit on f57v's own circular band, plus the single `vor` on f3r.
The "v is absent from the body" claim is correct, and the band is the one place `v` lives.

## Does not reproduce as stated

1. **H2 = 2.277 bits.** My character-bigram conditional entropy is **2.363** (ZL3b) / 2.369 (IT2a).
   The branch's own `STATE_OF_KNOWLEDGE.md` §0.3 admits H1/H2 are used in three conventions in this
   repo (3.869/2.363/2.119 ladder; 3.860/1.931 word-internal; the README's 3.880/2.277). The quoted
   pair cannot be recomputed without knowing which convention it is. Not load-bearing on its own,
   but "one bit below natural language" rests on the same number family and should be quoted with its
   convention attached.
2. **"Every wave from 4 onward uses a parser that reproduces these three numbers exactly."**
   The triple is not reproduced by the documented rule alone. Variants I measured on ZL3b:
   raw tags kept 39,295 / 8,396 / 820; `<$>` stripped 39,290 / 8,058 / 850; documented rule plus
   `?`-stripping and apostrophe-stripping 39,055 / 8,172 / 849. The exact triple needs an unstated
   combination (my closest is 73 tokens and 9 types away). This is a lane-consistency check, not an
   independent standard, and should be described that way.
3. **§1's per-file "parsed token counts" (36,950 ZL3b / 35,919 IT2a / 36,451 RF1b-e / 36,779 VT0e)**
   are not the same parse as the canonical one, and I cannot reproduce them: my count is
   39,055 / 37,886, and dropping the comma separator gives 36,572 tokens but inflates types to
   10,083 (comma-joined strings become distinct types). §1 presents these numbers as one parse with
   the canonical triple; `STATE_OF_KNOWLEDGE.md` §0.1 correctly calls them an older convention.
   §1 should carry the same warning, or the sweep numbers should be recomputed.
4. **The sandhi KL (0.945 / 0.859)** is not reproducible from the description given. My
   operationalization (KL of next-glyph distribution given previous final glyph, weighted by class)
   gives 0.218 / 0.190. The number is not wrong, it is underspecified: the conditioning and
   conditioned alphabets are not stated. Any lane quoting 0.945 needs the definition attached.

## Provenance gap that blocks a real 3-witness check

The repo ships **two** transcriptions: `data/ZL3b-n.txt` and `data/IT2a-n.txt`. **RF1b-e and VT0e are
not in the repository** at any path. Every "verified across three witnesses" claim in the reference
therefore cannot be re-derived from the repo by anyone: the third witness's file is missing, and the
IT2a/VT0e identity claim (5,196 shared loci) is uncheckable. Either commit the two files (licence
permitting, as was done for ZL3b/IT2a) or downgrade the label to "two witnesses in-repo".

## Method notes for the lanes

- Line-final rates move 1.5–3 pp with the line-final definition (label loci counted as lines or not;
  trailing punctuation as part of the word or not). The §3 and §5 columns differ for this reason, as
  §5 already says. Quote the scope, never mix.
- Every glyph-level percentage moves with the tokenizer (`ch` as one glyph or two, `ee`/`ii` as one
  or two). The f57v coverage figure moves 2–4 pp on this alone; the conclusion does not.
- `?`-stripping vs `?`-as-separator changes token count by 60–100 and type count by 60–90 per file.
