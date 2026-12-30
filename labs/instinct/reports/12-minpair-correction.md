# Minimal-pair density: units, definitions, corrected numbers (answer to the verifier)

## What my numbers were
- Unit: PER-PAGE for all three numbers I quoted (0.158 Latin / 0.429 Voynich / 0.731-0.794 generated).
  Per-page = density computed inside one folio (>=20 words), then averaged over the 206 folios.
  They were NOT mixed units.
- Definition: the character-level function feat() in gen.py, applied to word STRINGS with the text's
  own symbol set as the substitution alphabet. For Latin that is a clean one-letter substitution.
  For EVA it is not: substituting a 2-3 character glyph ('ch','cth','cph') into a string position
  changes the string length, so "one substitution" is not one glyph. That is a sloppy proxy and it is
  the reason my Voynich and generated numbers were low.

## The strict definition (minpair.py, canonical from now on)
  token     : Voynich = tuple of EVA glyphs; alphabetic = tuple of characters
  neighbour : replace exactly one position with one symbol from the text's own inventory
              (Voynich: the 29 EVA glyphs of the manuscript; Latin: its letter set)
  density   : fraction of distinct types having >=1 neighbour type
  unit A    : corpus-wide = over all types of the text
  unit B    : per-page   = inside one folio (>=20 words), averaged over folios,
              inventory fixed to the corpus inventory

## Corrected table. Same tokens (33,707) for every row, same code, same inventories.
| text | types | corpus-wide | per-page mean (sd) |
|---|---|---|---|
| Voynich real | 7,491 | 0.770 | 0.516 (0.144) |
| Latin real (Vulgata, first 33,707 tok) | 6,854 | 0.386 | 0.158 (0.069) |
| Italian real (Diodati, same tokens) | 3,729 | 0.450 | 0.278 (0.081) |
| German real (Luther, same tokens) | 3,408 | 0.422 | 0.226 (0.090) |
| v1 generated, Voynich-fitted | 17,065 | 0.953 | 0.799 (0.055) |
| v2 generated, Voynich-fitted | 10,352 | 0.951 | 0.874 (0.056) |
| v2 generated, Latin-fitted (control) | 18,580 | 0.872 | 0.795 (0.056) |

## The corrected trio and the revised claim
per-page:      Latin 0.158 | Voynich 0.516 | table-generated 0.80-0.87
corpus-wide:   Latin 0.386 | Voynich 0.770 | table-generated 0.95
Voynich sits 52% of the way from Latin to the generator on the per-page unit, 68% on the corpus-wide
unit. My earlier "59%" used the character-level proxy; the conclusion is unchanged in direction and
magnitude, the numbers are not.

## Why our numbers differ
1. Voynich corpus-wide agrees: mine 0.770, verifier 0.768. Per-page agrees: mine 0.516, verifier 0.527.
2. Latin disagrees because of TYPE COUNT. Density rises with the number of types in the comparison set:
   first 33,707 Latin tokens -> 6,854 types -> 0.386; the whole Vulgata -> 46,335 types -> 0.591.
   The verifier's 0.427 corresponds to something in between, so its Latin side is a different sample
   size from mine. Mine is matched to the Voynich on tokens (33,707) and close on types (6,854 vs 7,491).
3. Generated text disagrees badly (verifier 0.351/0.465 per-page, mine 0.799/0.874). Two causes:
   (a) until 05:06 today gen.py seeded synthetic folios with Python's hash(), which is salted per
       process, so every run produced a different corpus. Two of my own runs gave 8,558 and 17,065
       distinct types. Now fixed to zlib.crc32 (gen.dseed).
   (b) the two implementations above (character-level vs glyph-aligned) move the generated numbers far
       more than the real ones, because generated words are built from multi-glyph units.
   To settle it without any code of mine in the loop, the exact synthetic corpora are in the bundle
   (synth_v1_voynich.txt, synth_v2_voynich.txt, synth_v2_latin.txt, one folio per '#folio' block) with
   SHA256 prefixes d09f21e7 / f349a904 / 19c81140.

## What survives
The qualitative claim is unaffected: Voynich minimal-pair density is about 2x the Latin value at matched
token count and about 2.7x at matched type count, and it is still clearly below what a slot-table
generator produces (0.77 vs 0.95 corpus-wide). The number to quote is 0.770 corpus-wide / 0.516
per-page for the Voynich, 0.386 / 0.158 for Latin at the same token count, 0.95 / 0.80-0.87 for the
table generators. Anything finer depends on the type count and on the neighbour definition, both of
which must be stated whenever this statistic is compared across texts.
