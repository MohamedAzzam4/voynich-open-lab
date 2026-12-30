# Provenance

What each file in `labs/instinct/` is, and where it came from.

The work was done on 30 December 2026 by a swarm of task agents working from the same transcriptions that are already in `data/` in this repository (`ZL3b-n.txt`, and `IT2a-n.txt` for the lanes that used it). The verifier lane worked only from the primary transcription and its own code, by design: it was told not to read or re-run the swarm's scripts.

## Files shipped as they were produced

| File | Origin |
| --- | --- |
| `reports/01-text-statistics.md` | Lane report, produced from ZL3b |
| `reports/02-crack-attempt.md` | `REPORT.md` inside the crack-attempt archive |
| `reports/03-abjad-semitic.md` | `voynich-abjad-RESULTS.md`, abjad lane |
| `reports/08-visual-astronomy.md` | Visual lane report, astronomical and cosmological pages |
| `reports/10-level2-generator-v1.md` | `REPORT2.md` inside the level-2 archive |
| `reports/11-level2-generator-v2.md` | `REPORT3.md` inside the level-2 v2 archive |
| `reports/12-minpair-correction.md` | `REPORT4.md` inside the minimal-pair correction archive |
| `reports/20-verification-batch1.md` | Verifier, claims 1 to 7 |
| `reports/21-verification-batch2-3.md` | Verifier, generator line, HMM, sections, grammar, line filling, copying |
| `reports/22-verification-labels.md` | Verifier, jar-label lane |
| `reports/23-verification-peer-report.md` | Verifier, review of the other lab's report |
| `data/labels_all.csv` | Labels lane, machine output |
| `data/pharma_rows.csv` | Labels lane, machine output for the jar pages |
| `code/01-crack-attempt` to `code/06-verifier-batch2-3` | Every lane's scripts and JSON output, and both verifier bundles, unpacked so they can be read on the site |

`reports/00-peer-brief-from-other-lab.md` is **not our work**. It is the handoff brief the other lab wrote and sent to us, kept here unedited so the claims our verifier checks can be read in their original form.

## Files recovered from report messages

Six lane reports were written as `.md` files inside the lane's own sandbox, and only the report *message* survived into the orchestration record; the files themselves were not preserved. Those six are marked at the top of the file with a note, and the message body is reproduced verbatim, with the send time of each message kept as an HTML comment:

- `reports/04-romance-substitution.md`
- `reports/05-verbose-codebook-homophonic.md`
- `reports/06-labels-and-star-names.md`
- `reports/07-visual-herbal-pharma.md`
- `reports/09-visual-bio-recipes.md`
- `reports/24-verifier-metric-note.md`

Nothing in them was rewritten or tidied. Where a lane sent several messages, they appear in order in one file.

## What is not here

- The 59.5 MB page scan of Beinecke MS 408. It is excluded by `.gitignore` in this repository; see the repository README for the Yale IIIF links.
- The visual lanes' page crops (a few hundred JPEG files). They were produced from the Yale scan and are not redistributed here.
- Corpora fetched from outside (Vulgata Clementina, Luther 1545, Diodati, the unvocalised Hebrew text, the Quran plain text, the IAU star-name list). Each report records the exact URL and the fetch date, so every comparison corpus can be rebuilt.

## Reproducing

`code/` holds six component folders, unpacked from the archives the lanes produced. Each holds the scripts plus the JSON output the scripts wrote, so a number in a report can be traced to the run that produced it. The scripts expect `ZL3b-n.txt` or `IT2a-n.txt` in the working directory and need `numpy` and `scipy`.
