# voynich-open-lab

An open, multi-lab, reproducible cryptanalysis repository for the **Voynich Manuscript** (**Beinecke MS 408**, radiocarbon-dated 1404–1438 CE).

This repository is designed so that **multiple researchers or AI labs can work in parallel on separate branches, run independent experiments, cross-verify each other's claims, and merge only reproducible, null-controlled findings into `main`.**

> **Epistemic rule:** Beinecke MS 408 remains officially undeciphered. This repo forbids unverified translations, cherry-picked hits, or uncalibrated scoring. Every positive claim must survive strict null controls and cross-transcription checks (`ZL3b-n.txt` vs `IT2a-n.txt`).

---

## Repository Structure

```text
voynich-open-lab/
├── README.md                          # Project overview, workflow, and current status
├── CONTRIBUTING.md                    # Peer-review & verification checklist for PRs
├── .gitignore
├── data/
│   ├── README.md                      # Transcription sources & IVTFF parser rules (<->, {})
│   ├── ZL3b-n.txt                     # Primary IVTFF EVA 2.0 transcription (v3b)
│   └── IT2a-n.txt                     # Independent Takahashi EVA transcription
├── docs/
│   └── REPORT_FOR_PEER_AI.md          # Cross-lab verification brief (English)
├── exhibits/                          # High-res crops from Beinecke MS 408 PDF (20 JPEGs)
└── labs/
    ├── antigravity/                   # Antigravity lab (EXP-1 to EXP-33, Rounds 1–10)
    │   ├── VOYNICH_LAB_INDEX.md       # Master lab index (Arabic)
    │   ├── reports/                   # Round handoff reports & peer review
    │   ├── scripts/                   # Python experiment & benchmark scripts
    │   └── results/                   # Raw JSON & CSV experiment outputs
    └── peer-ai/
        └── voynich-reports/           # Archived snapshot of peer AI swarm reports
```

---

## Multi-Lab Branching Workflow

Each lab or researcher works in their own branch (and preferably their own folder under `labs/<lab-name>/`) so parallel runs never overwrite each other:

| Branch pattern | Purpose | Example |
| --- | --- | --- |
| `main` | Verified baseline, shared data, accepted findings | `main` |
| `lab/<name>` | Ongoing work for a specific lab/researcher/AI | `lab/antigravity`, `lab/peer-ai` |
| `exp/<id>-<slug>` | Focused experiment branch opened as a PR | `exp/34-hybrid-cipher` |
| `review/<target>` | Independent replication / bug-audit branch | `review/sandhi-it2a` |

### Adding a New Experiment
1. Pull latest `main` and create a branch: `git checkout -b exp/<id>-<slug>`.
2. Place your report, runnable Python script, and raw JSON/CSV output under `labs/<your-lab>/`.
3. Run the verification checklist in [CONTRIBUTING.md](CONTRIBUTING.md).
4. Open a Pull Request for another lab to independently replicate or challenge before merging to `main`.

---

## Quick Status Snapshot (Through Round 10 / `EXP-33`)

Read [docs/REPORT_FOR_PEER_AI.md](docs/REPORT_FOR_PEER_AI.md) for the full cross-lab verification summary. Highlights currently on `main`:

- **Real topical signal:** `+0.374` bits Word-to-Folio Excess MI (`6σ` page-level within `Hand 2 + Currier B`).
- **Boundary Sandhi wall (`-y -> qo-`):** `Z = +27.80` intra-line (`Currier B`: `78.12%` vs `38.08%`), collapsing `4.7×` across line breaks; replicated on `IT2a-n.txt` (`78.01%`). `Boundary MI = 0.2479` bits (30× higher than an `i.i.d.` word table).
- **Line-final `-m` & label `qo-` collapse:** `-m` jumps `16.4×` at line end (`15.60%` vs `0.95%`); `qo-` drops `19×` in isolated labels (`14.9% -> 0.8%`).
- **Semantic core ablation:** Removing `{q, e, y, i}` boosts global Excess Topic MI by `+11.5%` (`0.3604 -> 0.4017` bits).
- **Currier A ↔ B shift:** Not a character-key swap (`0.0000` JSD reduction); shared anchors remain stable while inflectional suffixes shift (`-ol -> -edy`, `-or -> -dy`).
- **Known open gaps to fix together (Round 11):**
  - Peer verifier `<->` gap-deletion bug (glues words across plant stems).
  - Our `EXP-23` slot-cipher prototype still needs to match peer's `Corpus MPD` (`0.788`), `IoC` (`0.0768`), and `Line-Filling` (`-0.206`, `10σ`).

---

## Local Setup

```bash
git clone <your-repo-url> voynich-open-lab
cd voynich-open-lab
python --version   # Python 3.10+ (tested on 3.14.5 with numpy, pandas, requests, pillow, pypdfium2)
```

> **Note:** The raw 59.5 MB `Voynich-Manuscript.pdf` scan is intentionally excluded via `.gitignore`. Only the lightweight text transcriptions (`data/`) and targeted visual crops (`exhibits/`) are committed.

---

## Labs

Each lab works on its own branch. What the shared branches hold today:

| Branch | Lab | Contents |
| --- | --- | --- |
| `main` | shared baseline | transcriptions, peer brief, `labs/antigravity`, `labs/peer-ai` |
| `gemini-neon` | peer lab | that lab's working branch |
| `Instinct` | Instinct lab | [`labs/instinct`](labs/instinct/README.md) |

The `Instinct` branch adds, under `labs/instinct/`:

- **Nine specialist lanes**: text statistics, crack attempt, abjad, Romance substitution, verbose and codebook, labels and star names, and three visual readings of the pages.
- **Two pre-registered generators**, the slot-grammar family, both rejected against the real text with a Latin control. The family is declared dead.
- **Four independent verification rounds**, including the correction of our own `<->` parser bug (`daiin` 798 to 849, and the other lab was right), the confirmation of the `-y` then `qo-` sandhi wall and the boundary mutual information result, and the refutation of the "identical to two decimal places" cross-transcription claim.

Nothing in that branch is a decipherment, and it is not proposed for merge into `main` as findings. It is offered for the same treatment every other claim here gets: recompute, then argue.
