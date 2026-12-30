# instinct-two: the shared skeleton

This directory is the common ground for the swarm working on branch `instinct-two`.
It exists because the two earlier labs published different numbers under the same
names: two MPDs, two boundary-MI figures, two AUC protocols, and a parser bug that
made both labs' minimal-pair numbers about 0.045 low. Every convention those reports
left implicit is now an argument with a frozen default, and a golden test pins the
published values.

Nothing here is a result. Results live in the lane directories.

## Layout

```text
labs/instinct-two/
├── lib/                 shared code: the only files every lane imports
│   ├── ivtff.py         pinned IVTFF parser (ParseSpec: braces / uncertain / alt)
│   ├── metrics.py       the 15-metric scorecard, both variants of every contested metric
│   ├── stats.py         seeds, permutation nulls, held-out-quire AUC, result envelope
│   └── corpora.py       pinned control corpora (sha256 lock)
├── corpora/             corpora.lock.json and folio_map.csv (committed), cache/ (gitignored)
├── tests/               golden tests against the published numbers
├── experiments/         REGISTRY.md: which EXP id belongs to which lane
├── RECONCILE.md         published number -> regenerated number -> verdict
├── tools/               fetch_corpora.py, manuscript.py
├── generator-nulls/     lane: generator and null models
├── content-tests/       lane: bifolio cause, parallel passages, clusters
├── structure-codebook/  lane: sandhi mechanism, type inventory, codebook structure
└── visual/              lane: page images, stars, margins, labels
```

## The interface every lane matches

Import from your lane directory with two lines:

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # labs/instinct-two
from lib.ivtff import load_corpus
from lib import metrics, stats, corpora
```

Four rules:

1. **Parse once, through `lib.ivtff`.** Do not write a parser. If your experiment needs
   a convention the module does not have, add it as a `ParseSpec` field and tell the
   coordinator, because every other lane's numbers move with it.
2. **Name your scope.** Every number you publish states corpus, parse spec, page set
   and variant. `metrics.corpus_metrics()` returns the variants side by side; quote the
   one you mean by its key.
3. **Write results through `stats.write_result()`** to `<lane>/results/<EXP-id>.json`.
   The envelope is `{exp_id, lane, claim, pre_registered, scope, metrics, nulls,
   verdict, seeds, code_sha, notes}`. A missing key raises.
4. **Claim your experiment id in `experiments/REGISTRY.md` before you run it.** The
   numbering continues at `EXP-40`, so the antigravity lab's published next-round
   targets keep their numbers. Two lanes must never use the same id.

Files a lane may touch: everything under its own directory. Files a lane must not
touch: `lib/`, `tests/`, `experiments/REGISTRY.md`, `RECONCILE.md`, the root
`README.md`, and the other lanes. If your work needs a change in `lib/`, report it to
the coordinator with the failing case; the coordinator makes the change once for
everyone.

## The conventions, with the numbers they reproduce

| Convention | Default | Value it reproduces (ZL3b, Currier B prose) |
| --- | --- | --- |
| Parse | `braces=unwrap, uncertain=glyph, alt=first` | 38,982 tokens, 8,163 types, `daiin` 849 (IT2a: 37,886 / 8,078 / 864) |
| Parse, brace variant | `braces=strip` | 38,963 tokens, 7,948 types, `daiin` 850 |
| H1, H2 | boundary-inclusive (space symbol between words), H2 = H(joint) - H1 | H1 3.871, H2 2.008 |
| IoC | character level, no boundary symbol | 0.0767 raw, 0.0817 glyph-merged |
| MPD | `MPD_char` (antigravity) and `MPD_glyph` (verifier) both reported | 0.782 / 0.819 |
| Boundary MI | `BMI_within` for comparison with both labs | 0.247 within-line, 0.223 across line breaks |
| Sandhi | within-line and cross-line, `continuation` mode | 78.07 / 37.95 within, 45.18 / 38.64 across, gap collapses 40.1 -> 6.5 points |
| Lag-1 | `min_len=1` for comparability, `min_len=2` for the antigravity table | 0.84% |
| Line fill | correlation of used width against last-word length, lines with >= 4 words | -0.197 |
| Line-final `-m` | ratio of line-final to non-final share | 34.2x |
| Page set | Currier B pages with >= 40 prose tokens | 87 pages on ZL3b (the antigravity lab reports 82; see RECONCILE.md) |
| Seeds | `stats.SEEDS`: smoke 3, main 11, band 3/5/11/13/17, 5,000 permutations | - |
| AUC | 5-fold by quire, logistic on standardized features, pooled out-of-fold | see `stats.held_out_group_auc` |

## Running it

```bash
# from the repository root
python3 labs/instinct-two/tools/fetch_corpora.py          # once; writes corpora/corpora.lock.json
python3 -m unittest discover -s labs/instinct-two/tests -v
```

Dependencies: `numpy` (present in the sandbox). Nothing else is imported by `lib/`.
Lanes may add `scipy`, `pandas`, `pillow` in their own scripts and must say so in
their report.

## The manuscript scan

The Beinecke scan is pinned but never committed. `tools/fetch_corpora.py` downloads it
into the gitignored cache and records its sha256:

- `manuscript_pdf`: `https://collections.library.yale.edu/pdfs/2002046.pdf`, 214 pages,
  113 MB, sha256 `b048d098...`. It is the Yale "Download as PDF" rendering. It carries
  duplicate scans (the antigravity lab found pp. 179-180, 181-182 and p. 195 repeating
  f106r), so **never compute a PDF page from a folio by offset**.
- `manuscript_manifest`: the IIIF Presentation 3 manifest, 213 canvases, each labelled
  with its folio. This is the authoritative folio map, and it is what the visual lane
  should use.

```bash
python3 labs/instinct-two/tools/manuscript.py list                 # every canvas and its label
python3 labs/instinct-two/tools/manuscript.py url 88v --width 3000 # IIIF URL at 3000 px wide
python3 labs/instinct-two/tools/manuscript.py crop 88v --width 3000 --out /tmp/f88v.jpg
python3 labs/instinct-two/tools/manuscript.py pdf                  # cached PDF path
```

`corpora/folio_map.csv` records the resolved mapping for all 202 folios in ZL3b, with
the canvas label, the canvas index and whether the match was exact, compound (foldout
labels such as `94v and 95r`) or a `(part)` scan. All 202 resolve; none are missing.

## What a lane hands back

A patch touching only `<lane>/`, containing:

- `results/<EXP-id>.json` for every experiment it ran, in the envelope above;
- `<lane>/REPORT.md`: what was asked, what was found, the null controls, the verdict
  (CONFIRMED / INCONCLUSIVE / FALSIFIED), and what a next round should do;
- the scripts that produced the JSON, runnable from the repository root;
- one paragraph in the report saying which of its numbers depend on a convention in
  the table above and which are convention-free.
