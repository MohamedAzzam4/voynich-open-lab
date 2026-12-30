# Verifier pass 2 — the survey's four load-bearing papers, and the laws inside single hands

Date: 30 Dec 2026. Independent verifier lane.

## A. The four arXiv papers exist and say what the survey reports

All four fetched from arxiv.org and read. No claim in the survey was contradicted.

**arXiv 2610.34499** — Zhang & Sheng, "Can Statistics Tell Whether an Undeciphered Text Is Language?
Calibrated Tests on the Voynich Manuscript", cs.CL/cs.CR, v1 2026-10-25, v2 2026-11-04, CC BY-NC-ND.
Checked against the text:
- §4.5 is titled "The link between neighbouring words" and says "No program so far reproduces the link
  between the last glyph of a word and the first glyph of the next." Survey's claim: correct.
- Its table gives boundary MI **ZL 0.204 / IT 0.187 bits**, 29 plaintexts **0.034–0.144**, and a
  line-break ratio of **−0.003 (ZL) / −0.013 (IT)** against **0.679–1.297** in the plaintexts.
  Survey Part 3 quotes these exactly. Correct.
- "28 texts in 16 natural languages", the manuscript at half the strength of the weakest. Correct.
- Nomenclator with two keys, scribe miscopying more than half: "excluded in 14 of the 16 languages …
  remains open only in Arabic and Hebrew". Correct.
- "40 percent of their words are miscopied" is a real, separate number: it is the abbreviated-Latin
  control's miscopy rate, not the nomenclator's (>half). The survey uses both correctly; anyone
  merging them into one figure would be wrong.
- §5.4 (conditional entropy, entropy classifier, repetition measure, Yule's K cannot tell copying from
  language) and §7 ("a numbering of the zodiac figures") both exist as cited.
- Limit of my check: the fetched text truncates at 50,000 characters (through §4.5), so §5–§8 were
  confirmed only through the abstract, section references and the HTML front matter.

**arXiv 2608.17096** — Rozanova & Temerev, "A Glyph Is Not a Letter, a Token Is Not a Word, a Space Is
Not a Space: What the Units of Voynichese Are Not", 2026-08-17. Verified in text: uncertain separators
are **AUC 0.9053** (folio-bootstrap 0.8972–0.9127), 86.7% sensitivity / 80.1% specificity
leave-one-folio-out; conditional entropy **2.7 bits against ~3.5**; token identity predicts the next
token by **under 1%** of token entropy against **2–10%**; edge glyphs share **0.2 bits**; quire-level
resampling; 3,880 lines on 206 pages in 50 bifolios and 16 quires. Survey's characterisation: correct.

**arXiv 2509.10573** — Parisel, "Directionality of the Voynich Script", v4 2025-09-24. Verified:
manuscript corpus is **RF1b-e**; controls are Moby Dick and Monte Cristo (LTR) plus the Big Arabic
Corpus and SVLM Hebrew Wikipedia (RTL) — the survey's "same four control corpora". The statistic is
Δ = X_LTR − X_RTL with Δ>0 = RTL-optimised, and the paper reports consistent RTL optimisation.
Survey's characterisation: correct.

**arXiv 2404.13069** — Steckley & Steckley, "Subtle Signs of Scribal Intent in the Voynich
Manuscript", v1 2024-04-14. Abstract confirms the claim: token distributions within paragraphs vary
with positions defined not only by paragraph and line boundaries but by the hand-drawn plants.
Survey's characterisation: correct.

**One thing worth acting on.** Zhang & Sheng measure our boundary-MI law independently at 0.204 (ZL)
and 0.187 (IT). Our repo states 0.211 / 0.192; my own parse gives 0.218 / 0.190. Three independent
measurements agree within 0.03 bits, and their 29-plaintext range (0.034–0.144) puts the manuscript
outside every control. That is the strongest external corroboration any law in the repo has, and the
line-break collapse they measure (−0.003 / −0.013) is the same effect as our 0.246 → 0.074.
The law should now cite 2610.34499 §4.5 as independent replication.

## B. Do our laws hold inside single hands? (Davis 2020 five-hand map)

Hand map used: the `$H=1..5` tag on each page header in `data/ZL3b-n.txt` (Zandbergen's assignment,
which follows Davis's five-scribe analysis), cross-checked against IT2a, which carries the same tags
(113/46/32/26/7 pages). No external hand table was needed.

**Result: pass.** Every law holds in every hand stratum large enough to measure, and the variation
between hands is no larger than random page partitioning produces.

ZL3b, hand × register strata (register from the `$L=` tag):

| stratum | pages | tokens | boundary MI | lift `-y`→`qo-` | P(line-final \| `-am`) | P(line-final \| `-ry`) | lag-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| pooled | 226 | 38,593 | 0.217 | 1.87 | 0.726 | 0.699 | 0.914% |
| H1 / A | 112 | 10,890 | 0.198 | 1.51 | 0.606 (106/175) | 0.667 (58/87) | 1.016% |
| H2 / B | 46 | 11,185 | 0.293 | 1.71 | 0.770 (141/183) | 0.738 (45/61) | 1.028% |
| H3 / B | 28 | 10,968 | 0.274 | 1.91 | 0.831 (216/260) | 0.630 (34/54) | 0.821% |
| H4 / (untagged) | 26 | 3,093 | 0.244 | 1.79 | 0.667 (56/84) | 0.846 (33/39) | 0.509% |
| H5 / B | 7 | 927 | 0.333 | 1.45 | 0.739 (17/23) | 0.875 (7/8) | 0.764% |

IT2a reproduces the same pattern (H1/A 0.141, H2/B 0.270, H3/B 0.254, H4 0.216, H5/B 0.304; lifts
1.42–1.89; `-am` 0.601–0.821).

Every effect survives at 0.6–1.4× its pooled size. Nothing vanishes. The smallest ratio is H5's lift
(1.45 vs 1.87 pooled) on 927 tokens, and H1's `-am` rate (0.606 vs 0.726), which is the register
difference showing through, not a hand effect.

**Random-partition null** (the survey's prescribed control): re-deal the same pages into pseudo-hands
of the same sizes, 300 draws. Observed spread across strata is *inside* the null in both files:

| | observed spread | null median | null 95th pct |
|---|---:|---:|---:|
| ZL3b boundary MI | 0.211 | 0.448 | 0.819 |
| ZL3b lift | 1.38 | 0.744 | 2.113 |
| IT2a boundary MI | 0.163 | 0.279 | 0.516 |
| IT2a lift | 0.47 | 0.433 | 1.278 |

So there is no hand-specific signature to explain: the between-hand variation is what shuffling pages
into groups of those sizes already produces.

**Cross-hand replication within one register.** H2 and H3 both write B, with comparable mass
(11.2k and 11.0k tokens) and are different hands: boundary MI 0.293 vs 0.274, lift 1.71 vs 1.91,
`-am` 0.770 vs 0.831, `-ry` 0.738 vs 0.630, lag-1 1.03 vs 0.82. The laws replicate across hands
inside a register, which is the result the survey's test was looking for.

**The limit that must be stated with it.** Hand and register are confounded in this manuscript.
H1 writes only A (112 pages); H2, H3 and H5 write only B; H4's 26 pages carry no register tag at all
(the balneological/zodiac block). Only H3 has both (2 A pages, 732–755 tokens, far too few).
So "holds within a hand" here mostly means "holds within a register". The text alone cannot separate
a hand-level law from a register-level one, and no claim that a law is a property of a scribe rather
than of a dialect is supported by this test. What the test does establish is the weaker, useful
thing: the laws are not artefacts of pooling pages across scribes, and they hold in five different
scribal units including one outside the A/B tagging.

## C. Same provenance gap as pass 1

RF1b-e and VT0e are not in the repository, so the third witness cannot be checked for any of this.
