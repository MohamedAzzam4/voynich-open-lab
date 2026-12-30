# Lane: structure and codebook

Question this lane owns: what mechanism produces the arrangement layer, and how is the
word list organised?

## Experiments

- `EXP-45` sandhi as a self-compatibility loop. The wall is 78.07% against 37.95%
  within a line and collapses to a 6.5 point gap across a line break. The Instinct
  generator report claims the loop also produces the 0.9% adjacent-repeat rate. Test
  that as a mechanism: build the loop model, and check whether it reproduces the
  collapse, the `qo-...y` versus `qo-...n/r/l` repeat asymmetry (4.5x measured), and
  the line-final `-m` compensation (34x) without being tuned to each.
- `EXP-46` type inventory. The text carries about 37% more types than a stationary
  process resamples from its own frequencies, and rare types are page-isolated (17.9%
  of hapaxes have a one-glyph neighbour on the same page, against 72.4% of types with
  count >= 3). Which channel supplies the inventory, and is it page-local?

## Interface notes

- `metrics.sandhi()` takes pairs; get them from `metrics.within_line_pairs()` and
  `metrics.cross_line_pairs_from_corpus(corpus, mode="continuation")`. The two modes
  are different numbers and both are published; never mix them in one table.
- Glyph-level work uses `lib.ivtff.glyphs()`; do not re-tokenise by character.
- Report `MPD_glyph` for anything about the type inventory; `MPD_char` is the
  antigravity definition and is sensitive to EVA digraph length.
