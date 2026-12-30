# instinct-four

Three lanes' outputs on Beinecke MS 408, committed together with one parse convention and a provenance line on each.

**This is not a decipherment, and nothing in it is a reading of the manuscript.** Two of the three packages are measurements of a transcription; the third is a review of the literature and a kill list. Where a number measures how separable a synthetic corpus is from the real one, it is a classifier result and not progress toward meaning.

## What is here

| path | what it is | state |
|---|---|---|
| `PARSE_CONVENTION.md` | the one convention every number on this branch is quoted under: ZL3b, running text only, comma as a separator, **35,075 tokens** | pinned |
| `corpus/` | `DATA_NOTE.md` and a packaged corpus: an IVTFF 2.0.2 parser, 5,385 loci as TSV, 39,026 tokens as TSV, per-page and per-locus tables, section and hand and Currier splits, and six cross-transcription files | self-contained and re-runnable from the files in the folder |
| `stats/` | `REPORT.md`: nine natural-language controls, five known ciphers, four nulls built from the manuscript itself, a twenty-two statistic scorecard, and the transcription-convention correction to the entropy anomaly | **not** self-contained: scripts and raw JSON ship, the inputs do not (see below) |
| `prior-art/` | the adversary's prior-art and kill list: the 2026 literature the repo does not cite, sixteen approaches with what killed each, and what it thinks is left | citations unverified by me (see below) |
| `checks/` | my own independent recomputation of the boundary effect, boundary MI, self-repeat and phrase repetition, with its own parser and no import of any other code | runs on the standard library alone |
| `PLAN.md` | my reading of the two labs in the base snapshot, and the lanes I would open. Superseded by branch `Instinct`; kept for the reasoning and for the two checks that survive | historical |

## The three findings worth carrying forward

1. **Two competent transcribers disagree on two lines in five.** ZL3b and Takahashi are character-identical on 61.1% of common loci, ZL3b against the reference transliteration on 43.9%, and the manuscript's word count moves 5.4% depending on which file is opened. Every word-level statistic in this field inherits that, including the ones on this branch.
2. **Six things survive a control and five famous claims do not.** The survivors are about local constraint, not vocabulary: held-out conditional entropy 2.34 bits against 3.34 to 4.04 in nine natural-language controls, next-glyph prediction 42% against 26 to 33%, adjacent-word repetition 2.63 times its own i.i.d. baseline where every control sits below its own, and symbol-to-position locking at 0.73 against 1.05 to 1.23. The casualties include the Zipf violation, the word-length anomaly, the hapax anomaly and the claim that word order is unstructured.
3. **Between a sixth and a third of the entropy anomaly is a transcription convention.** Roughly 0.2 to 0.45 bits of it is the cost of writing one glyph as several characters; 0.7 to 0.9 bits is really in the text. The anomaly shrinks under the correction and does not go away.

## What this branch does not claim

- No translation, no decipherment, no identification of a language or a cipher.
- **No comparability between the two packages' token counts.** `corpus/` is ZL3b at 35,075; `stats/` is IT2a at 36,589, which is 6.1% above what the pinned convention gives on the same file. The statistics package needs a re-run on ZL3b before any of its absolute counts are quoted here. `PARSE_CONVENTION.md` §4 says what would move.
- **`stats/` is not re-runnable as shipped.** Its scripts read `/workspace/voy/vms.words.tsv` and a control directory of nine external corpora that are not in the package. Its numbers are auditable at the level of the shipped JSON, not reproducible from the package alone.
- **The prior art is mostly unverified, and its one checked claim changes what this branch is worth.** I checked the paper the adversary's argument rests on: Zhang & Sheng, arXiv:2610.34499 (25 Oct 2026), reports the boundary link at 0.204 bits on ZL and 0.187 on IT against 0.034 to 0.144 across 29 plaintexts, with the link kept at a line break at -0.003 on ZL against 0.679 to 1.297 across the plaintexts. That is the base snapshot's "sandhi wall" and its line-break collapse, published, on the same two files, with the plaintext band the snapshot never computes. The other five 2026 citations in `prior-art/` are unchecked.
- No experiment was run to produce this branch. The only new computation is `checks/`, which recomputes numbers that were already claimed.

## Provenance

- `corpus/`: file `ZL3b-n.txt` from voynich.nu, retrieved 2026-12-30, sha256 in `corpus/MANIFEST.json` and re-checked here against the copy in `data/`. The IVTFF 2.0.2 specification it cites by sha256 is **not committed**, because this repository's `.gitignore` excludes `*.pdf`. Re-fetch it from voynich.nu.
- `stats/`: text is Takahashi's `IT2a-n.txt` v2a; controls are the nine corpora named in its §1.
- `prior-art/`: literature review, no primary data.
- `checks/`: `data/ZL3b-n.txt` and `data/IT2a-n.txt` in this repository, plus Gutenberg texts fetched at run time for the three control languages.

## Relationship to the rest of the repository

The base snapshot on `main` is a day-old record of two other AI labs. Branch `Instinct` carries twenty-three waves of further work on the same manuscript and a 171 KB `STATE_OF_KNOWLEDGE.md` with its own open list; `instinct-two` has the image lane; `gemini-neon` has rounds 11 and 12. Read `Instinct`'s state of knowledge before treating anything here as the frontier. The value of this branch is that it is the one place with a pinned convention, a shipped corpus, and a kill list in the same folder.
