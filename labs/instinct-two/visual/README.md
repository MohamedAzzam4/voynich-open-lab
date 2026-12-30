# Lane: visual

Question this lane owns: what do the pages themselves show, and which visual claims
survive a second look?

Status: `EXP-47` done (split verdict), `EXP-48` done (partial), image pipeline shipped.
Nothing pushed. Everything below re-runs from the Yale IIIF manifest with no PDF.

---

## 1. What was broken, and what this lane fixed

Every visual claim in the repository was made against images nobody kept. `EXP-39`
on `origin/gemini-neon` cannot be re-run at all: the script reads the 59 MB Beinecke
PDF from a hardcoded Windows path. The peer lab's three visual reports describe 134
downloaded canvases that are not in the repository.

This lane adds the missing layer:

- `scripts/fetch_iiif.py` caches the IIIF manifest, writes the folio -> image-id index
  (`data/iiif_index.csv`, 213 canvases) and downloads a fixed page set at a fixed
  width, recording a sha256 for every file (`data/image_provenance.json`,
  `data/images.sha256`). It goes through the manifest, not PDF page offsets: the PDF
  has 214 pages against 213 canvases because it repeats three scans, so an offset
  mapping lands on the wrong folio.
- `lib/stars.py` measures the Quire 20 marginal stars from those images.
- `scripts/exp47_stars.py`, `scripts/exp48_labels.py` produce `results/EXP-47.json`
  and `results/EXP-48.json` through `lib/stats.write_result`.
- Crops for every visual claim are committed under `exhibits/`, named by folio.

The images are Yale's current rendering of MS 408 (object 2002046), not the 2014
multispectral set and not the PDF the antigravity lab used. Page numbers in that
lab's `EXP-39` do not line up with these canvases; folio labels do.

---

## 2. `EXP-47`: the Quire 20 stars, and the f49v margin column

Full numbers: `results/EXP-47.json`. Data: `data/q20_star_classes.csv` (every star
with its measured red fraction), `data/q20_paragraph_stars.csv` (every paragraph
start with the star assigned to it and the residual in line pitches).

### 2.1 The red versus hollow test

`EXP-39` Part 1 compared recipes opening with a red star against recipes opening
with a hollow one, found all seven features null, and called the alternation
decorative. Reproduced here from the images:

| | `EXP-39` (PDF, not reproducible) | this lane (IIIF images) |
| --- | --- | --- |
| pages in the test | 9 of 23 | 11 of 24 |
| red/hollow classification | fixed pixel threshold in a missing script | within-page relative red fraction, `max(0.10, 0.5 x page p75)` |
| star to paragraph mapping | not stated | paragraph starts placed by line number; nearest star within one line pitch |
| recipe length | p = 0.629 | **p = 0.026, Z = +2.26** |
| opening `p`/`f` gallows | p = 1.000 | p = 0.757 |
| opening `k`/`t` gallows | p = 0.263 | p = 0.660 |
| `qo-` rate | p = 0.730 | p = 0.318 |
| `lk-` rate | p = 0.861 | p = 0.598 |
| `chedy`/`shedy` | p = 0.128 | **p = 0.012, Z = +2.43** |
| `daiin` | p = 0.642 | p = 0.073, Z = -1.80 |

Verdict `INCONCLUSIVE`, by the rule written into the script before the first
successful run (reproduced = at least six pages and all seven features above
p = 0.05; refuted = any feature below Bonferroni p = 0.0071; otherwise
inconclusive). Two features fall below 0.05 and neither survives Bonferroni over
seven tests, so the honest reading is that this is a different measurement of the
same question, not a replication of the published null.

Three things the images establish that the earlier branch did not:

1. **The red/hollow distinction is not a stable pixel threshold across pages.**
   On f103r the red stars are bright vermilion and a fixed threshold separates them
   cleanly (7 of 19 stars, verified by eye against the annotated strip in
   `exhibits/v_f103r_margin_stars.jpg`). On f104r the same objects are a dark
   red-brown whose red fraction never reaches the global threshold, so a fixed rule
   calls the whole page hollow. The classification in this lane is therefore made
   *within* the page, from the page's own red-fraction distribution, and the raw
   fractions are committed so the choice can be overruled.
2. **Stars are not one per paragraph.** On f103r there are 19 stars against 18
   paragraph starts, and a hollow and a red star sit 24 px apart inside a single
   three-line paragraph. Across the 24 pages the ratio of stars to paragraph starts
   runs from 0.73 (f106r) to 3.5 (f111r). The one-star-one-recipe premise holds on
   some pages and fails on others, so a test that needs it can only speak for the
   pages where it holds. This is also the likely reason `EXP-39` ended up with 9
   usable pages out of 23.
3. **The star layer changes character between pages.** f111r and f111v carry a
   dense column of comet-tailed stars (about 21-22 per page) against 6-8 paragraph
   starts; those are the pages `EXP-39` flagged as comet-tailed, and they are
   decorative on their face. f103r, f104r, f113v carry ordinary stars at roughly
   one per paragraph. See `exhibits/v_f111r_comet_stars.jpg` against
   `exhibits/v_f103r_margin_stars.jpg`.

Known limit: the detector fails on pages whose margin sits further left than the
page's letter column, f108v for one (`exhibits/v_f108v_margin_stars.jpg` shows the
binding edge where the crop expected stars). That page reports 19 detections in the
table and they are not all stars. Any page whose count is far from its paragraph
count should be read before it is trusted.

### 2.2 The f49v margin column (`EXP-35B`)

Reproduced **to the digit** from the transcription, then checked on the image.

- `ZL3b` carries 26 single-glyph `L0` loci on f49v: `f o r y e @140; k s p o @192;
  y e @140; @164; p o @192; y e @140; d y e k y`.
- Lag-7 repeat rate **36.84% (7 of 19 pairs)**, exactly the published figure; every
  other lag is at or below 22%.
- The repeats are not a global period: they come from one six-glyph run
  (`p o @192; y e @140;`) that appears twice, plus one later match. Calling this a
  "period-7 column" overstates it; "a repeated six-glyph run" is what the data says.
- Line coupling: mutual information between the margin glyph and the first glyph of
  the line beside it is 3.196 bits against a permutation null of 3.208 (p = 0.987,
  5,000 permutations, seed 11). The column does not track the text it sits beside.
- On the image (`exhibits/v_f49v_margin_columns.jpg`) there are **two** single-glyph
  columns in the left margin, not one, and the leftmost one begins with marks that
  read as `1 2 3 4 5`. The reading stops working further down, where the same forms
  recur in an order that is not a numeral sequence. So the peer report's
  "numeral-like, may be quantities" is plausible at the top of the column and
  unsupported below it. Which of the two columns `ZL3b` transcribes is not stated
  in the file; the 26 loci match the transcription's own note, not a count I made
  from the image.

---

## 3. `EXP-48`: the 40 `Lc` jar labels

Full numbers: `results/EXP-48.json`. The model is a character bigram with add-0.1
smoothing, word-boundary symbols and no external dependency, trained on `P` loci
only, so the ratio is comparable with the published one but not identical to it.

| label type | loci | words | perplexity | length-matched prose | ratio | share of words that occur in prose |
| --- | --- | --- | --- | --- | --- | --- |
| `Lp` full plant | 3 | 5 | 10.38 | 4.63 | 2.24 | 0.60 |
| **`Lc` jar** | **40** | **40** | **9.54** | **4.37** | **2.18** | **0.07** |
| `L0` not near a drawing | 288 | 359 | 7.63 | 4.56 | 1.67 | 0.66 |
| `Lf` herb fragment | 194 | 210 | 6.95 | 4.34 | 1.60 | 0.55 |
| `Lx` marginal | 3 | 9 | 6.23 | 4.25 | 1.47 | 0.67 |
| `Lz` zodiac element | 299 | 350 | 6.25 | 4.29 | 1.46 | 0.58 |
| `Ls` star | 76 | 86 | 6.04 | 4.37 | 1.38 | 0.57 |
| `Lt` tub | 47 | 56 | 5.61 | 4.31 | 1.30 | 0.62 |
| `La` astro/cosmo | 7 | 10 | 5.55 | 4.32 | 1.28 | 0.60 |
| `Ln` nymph | 63 | 65 | 5.27 | 4.23 | 1.25 | 0.80 |

- **The 2.1x ratio reproduces**: 2.18 against the published 2.1-2.2 (peer lab 9.10
  against 4.10; this lane 9.54 against 4.37, so the absolute values also land in the
  same place). But the ratio is not what makes jar labels special: `Lp` reaches 2.24
  on five words, which is noise, and every other label type sits between 1.25 and
  1.67. On the ratio alone the jar labels are the top of a continuum, not an outlier.
- **The isolation is much sharper than the ratio.** Only **7% of jar-label words
  occur anywhere in the prose** (3 of 40, matching the Instinct verifier's "37 of 40
  never occur in prose"), against 55-80% for every other label type. On that
  statistic the jar labels are not a continuum: they are a separate list. The
  disagreement between the two labs about "how isolated the jar labels are" is
  settled in the direction of isolation, and the perplexity ratio was the weaker
  instrument for showing it.
- Second reader: started, not finished. `data/lc_second_reader.csv` holds the first
  three judgements (f88r), where the `Lc` label sits at the neck of the jar while
  the fragment labels on the same page sit above their roots and are typed `Lf`.
  Reading all 40 against the images is the obvious next step and the file format is
  ready for it.

---

## 4. What the drawing types say about the text

The IVTFF locus type records which drawn object a label belongs to
(`Lz` zodiac element, `Ls` star, `Lc` container, `Lf` herb fragment, `Ln` nymph,
`Lt` tub, `Lp` full plant, `La` astro/cosmetic element, `L0` near nothing). That
makes the drawing-to-text relation testable without reading every image, and it is
the one channel this lane can add to the text lanes.

Parsed from `data/ZL3b-n.txt` and checked against Zandbergen's published inventory
(`voynich.nu/transcr.html`): every label count matches exactly, which is the
validation for the parse.

| type | this parse | published |
| --- | --- | --- |
| `P0` | 3,885 | 3,885 |
| `Lz` | 299 | 299 |
| `Lf` | 194 | 194 |
| `Ls` | 76 | 76 |
| `Ln` | 63 | 63 |
| `Lt` | 47 | 47 |
| `Lc` | 40 | 40 |
| `La` | 7 | 7 |
| `Lp` | 3 | 3 |
| `Lx` | 3 | 3 |

Two consequences worth carrying to the other lanes:

1. **299 `Lz` loci against 299 surviving nymphs** (29 Pisces + 4 half-panels of 15 +
   7 complete signs of 30). The label count and the independently counted figure
   count agree exactly, so in the zodiac the drawing fixes the number of text items:
   one nymph, one label, no exceptions. Whatever the labels mean, their count is not
   a scribal accident.
2. **The label layer exists exactly where objects are itemized.** The herbal section
   has 3 `Lp` labels in the whole section, while the pharmaceutical section carries
   194 `Lf` plus 40 `Lc`. The herbal pages put their short words in the running text
   or leave them untyped near the drawing; the pharma pages keep a separate,
   typed, one-per-object list. So "labels are a separate layer from running prose"
   is true of the pharma, zodiac and astro pages and barely true of the herbal
   pages, which is a distinction neither lab's label work draws.

---

## 5. What this lane did not do

- No full second reading of the 40 `Lc` loci (3 of 40 done).
- No comet-tail test. The tails are visible and countable on f105r-v, f106r-v,
  f107r, f111r, f112r, but classifying "has a tail" needs the same per-page
  calibration the fill class needed, and I did not do it. `EXP-39`'s Mantel test on
  tails is therefore neither reproduced nor refuted here.
- No paragraph-level alignment better than the line-number placement. A reader who
  wants the within-page test settled should align on detected text rows and a
  hand-checked star list for the pages used, which is roughly a day of reading.
- The Rosettes fold-out and the zodiac panels were downloaded and are in the index
  but not analysed. The nymph count of 299 comes from the peer report and Stolfi,
  not from my own count; it agrees with the `Lz` count, which is why I trust it, but
  it is not an independent count by me.

## 6. Re-running

```bash
python3 labs/instinct-two/visual/scripts/fetch_iiif.py          # index + 66 pages, sha256 recorded
python3 labs/instinct-two/visual/scripts/exp47_stars.py         # results/EXP-47.json
python3 labs/instinct-two/visual/scripts/exp48_labels.py        # results/EXP-48.json
```

`fetch_iiif.py` needs network access to `collections.library.yale.edu`. The two
experiment scripts need only the downloaded images and `data/ZL3b-n.txt`.
