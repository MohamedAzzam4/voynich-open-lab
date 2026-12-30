# Wave 4, lane D: key-like sequences and ink

**Descriptive record. Compiled 30 December 2026.**

This file collects three results that were delivered as lane messages and figures during 30 December but had no report file of their own: the f57v key-like band, the f1r right margin, and the ink and multispectral work. It documents what was measured, what it rules out, and what could not be tested. Nothing here reads or decodes the manuscript.

The figures referenced below are at the root of this folder: `f57_4x17-complete_annotated.png`, `row5.png`, `f1r_transcription_table.png`, `ink_classes_70v1.png`.

**Evidence grades.** *Verified* — independently recomputed by the verifier lane. *Single lane* — measured by one lane, with its nulls, not independently recomputed. *Speculative* — permitted by the data but not established.

---

## 1. The f57v band

### 1.1 What the literature gives

- **Stolfi, Note 034 ("The key-like sequences collected")**: the sequence sits in the second ring from the outside; V/U/H readings differ between transcribers; the four non-standard shapes are @169 "Lo^", @170 "h with detached top", @171 "gallows with three loops", @172 "upside-down lambda"; @169 occurs nowhere else in the text; the f57v, f66r and f69r sequences are original layout, not later scribbles.
- **Stolfi, Note 075**: at least three tracing and retracing layers; the differences between the repeats may all be retracers' mistakes.
- **voynich.nu (Zandbergen)**: four bands of circular text; the 17-versus-18 question (ZL3b and RF1b read @169 and `v` as two signs where IT2a reads one); quire 8.
- **ciphermysteries.com (2010)**: if the count is 4×18 = 72, then 72 × 5° = 360°, i.e. a nocturnal or astrolabe scale.
- **1997 Teddington meeting (via edukatesg.com)**: the 17 signs proposed as the consonants of an alphabet.
- **thevoynich.org F-OBS-2**: f1r margin alphabet aligned with the f57v ring — status Candidate, confidence LOW, untested.
- **voynich.site**: order is not reading; not one sign has been read.

### 1.2 The count: 17 signs, five passes, 85 cells

Stolfi's assembled grid has **85 cells, not 68**: five rows of 17 (01–17, 18–34, 35–51, 52–68, 69–85). The first segmentation on our side reported "four sets of 17" because it was counting the *repeats* and comparing them to each other.

Resolution, from the native-resolution clips:

- **Pass 5 is not blank.** All 17 cells carry real ink; six are faint but legible as shapes (78–81, 83–85); none is empty.
- **It is the same ring.** Cell size, ink colour, parchment grain and glyph style are uniform across all five rows.
- **Columnwise alignment holds across all five rows.** Position 1 is the `o`-with-tail form at 01/18/35/52/69; position 17 a `y`-like form at 17/34/51/68/85; position 14 a gallows at 14/31/48/65/82 (the simple form at 14, the doubled/complex form at 31/48/82).

So 85 = 5 × 17 exactly, and **"4 times 17" in Stolfi's note title counts the repeats, not the occurrences** (1 + 4 = 5). The band is therefore **a 17-sign sequence run continuously around the ring, wrapping five times**. The load-bearing number is **17**; the five-fold count is a consequence of ring length, not a scribal choice, so no argument should lean on "exactly four repetitions" as a designed feature.

### 1.3 Composition

Thirteen of the band's signs are standard EVA glyphs: **{c, d, f, k, l, m, o, p, r, t, v, x, y}**. `r` appears twice. Four positions carry non-EVA shapes (@169–@172). `v` occurs essentially nowhere in the body text — **one** occurrence (`vor`, f3r) on the verifier's parse.

### 1.4 Coverage test — decisive

Against the corpus (29 glyphs, 155,796 glyph tokens):

| present in band | share of corpus glyph tokens |
|---|---|
| o | 14.53% (rank 1) |
| y | 10.34% (3) |
| d | 7.64% (5) |
| l | 6.09% (8) |
| k | 5.90% (9) |
| r | 4.22% (10) |
| t | 3.21% (13) |
| p | 0.83% (16) |
| m | 0.64% (17) |
| f | 0.24% (20) |
| c | 0.08% (24) |
| x | 0.016% (28) |
| v | 0.000% |

**Absent** from the band: `e` 11.64% (rank 2), `a` 8.18% (4), `i` 7.08% (6), `ch` 6.47% (7), `n` 3.76% (11), `q` 3.44% (12), `sh` 2.62% (14), `s` 1.45% (15), plus `cth`, `ckh`, `cph`, `h`.

**46.3%** of glyph-token mass is signs the band does not contain, including the second, fourth and sixth most frequent and the digraphs `ch`/`sh`. Only **9.44%** of body word tokens can be spelled from the band's glyph set alone (41.4% on the ring text itself, where single-glyph words dominate).

Verifier, independently: **44.7%** absent glyph mass, **11.0%** of body words spellable, band glyph set confirmed as the 13 above, `v` exactly one occurrence. The coverage result is the one part of this lane that has been independently reproduced.

### 1.5 Keyed decode with nulls

Band position *i* → letter a..q, decode the f57v circular text, score with a Vulgata quadgram model. Self-check: the first run included the band line itself in the "ring text", which scores the band against its own key; that run was discarded and every number below excludes it.

| test | score (log10 per quadgram) |
|---|---|
| band order, 101 scoreable quadgrams | **−2.092** |
| null B: same 17 glyphs, order shuffled, 5,000 draws | −2.481 ± 0.254 → band at 94.3rd percentile, p = 0.057 |
| null A: random 17-glyph sets, coverage-matched, 452 draws | −2.558 ± 0.289 → 94.9th percentile |
| real Latin on the same model | **−0.640** |
| upper bound: best ordering of the band's own glyph set, 40 hill-climbing restarts | **−1.520** |

Leave-one-out: no single glyph drives the effect (dropping `y` gives −1.996, dropping `c` −2.111). Even the optimal ordering is 0.9 log units short of language and sits in the same range as the failed substitution attacks (−1.2 to −1.3).

The 94th-percentile order effect is not a finding: p = 0.057 uncorrected, one target alphabet, 101 quadgrams, unstable under leave-one-out, and it follows mechanically from the first positions holding the most frequent signs.

### 1.6 Order information

Band-adjacent pairs average 0.0029 corpus bigram frequency against 0.00175 for random pairs from the same 13 glyphs, but the whole excess is the single pair `o l` (0.043); without it, band-adjacent pairs fall below random. Spearman between band position and corpus frequency rank: **rho 0.331, p = 0.27, n = 13**. No table structure in the order.

### 1.7 The other key-like sequences

Label lines on f49v, f66r, f69r, f75v and f76r contain 5–11 of the band's 13 glyphs (f66r 11/13). The band's glyphs are ordinary script signs reused in the other special sequences; nothing is band-specific except the four weirdos, which appear nowhere else.

### 1.8 Verdict

**The band is not a key and cannot be one.** It lacks 46% of the glyph tokens of the script including its second most frequent sign, carries a sign that never occurs in the text, four signs that occur nowhere else, and one sign twice. Under any ordering of its own glyph set the best possible reading of the page's own ring text is −1.520 against −0.640 for real Latin.

What it can still be: an incomplete abecedary, a decorative or ritual ring, or a counting scale (4×18 = 72 = 360/5). **The data cannot choose between those.** The reading the evidence excludes is "this is the key to the manuscript."

### 1.9 What remains blocked

The four non-EVA shapes are not resolved spectrally, because **f57v is not in the 2014 multispectral set** (§3). The one lead that could settle them is a file named `f57v-ring2-0700.png` in Stolfi's Note 075 tree; that directory returns HTTP 403 ("server unable to read htaccess file") on every route tried — https and http, the www host, the `/en/` prefix, the alternate Notes path — while the sibling `4x17-complete/` directory serves its PNGs normally. Wayback has no snapshot. Settling it needs a different route to Stolfi's files, or a targeted MSI/UV pass on f57v alone.

---

## 2. The f1r right margin

### 2.1 What the sources gave before the 2024 re-read

- **Stolfi, Notes/040/html/f1r.htm and the L16 export `f1r.L`**: three right-margin columns — left Roman a..z, middle Voynich, right Roman offset by one row; most rows extrapolated or illegible.
- **Reeds (15 July 1994, quoted there)**: the legible middle-column entries are a→d, c→r, y→g, plus "one of the gallows somewhere near q, r, s", unspecified.
- **voynich.nu (Zandbergen)**: the table is most likely a decipherer's attempt, and a simple substitution of Voynich into Latin will not yield meaningful text in any language.
- **thevoynich.org finding-117 (2026 MSI re-read)**: 7 of 24 rows at medium confidence (b=8/d, c=c/e, f=o, l=9/y, m=4/q, t=4o/qo, y=gallows), the rest low or unread, notation ambiguous.
- **Davis 2024**: Marci's hand, added 1662–1665; she doubts the alphabets help.

No full 24-row machine-readable mapping existed in any reachable source, so the specified key test could not be run on a mapping that did not exist.

### 2.2 The three legible anchors, and why they are not a test

Frequency compatibility, Voynich glyph share against Latin letter share:

| anchor | Voynich share | Latin share |
|---|---|---|
| d → a | 7.641% | 7.604% |
| r → c | 4.218% | 3.523% |
| g → y | 0.047% | 0.115% |

Compatible, and d→a is near exact — but n = 3, so it is worth nothing statistically (Spearman 0.50; even a perfect 1.0 has p = 0.33 at n = 3). A partial decode with the three anchors scores **−1.855 log10 per quadgram over 22 scoreable quadgrams**, 0.02% of positions, 69th percentile of a three-glyph null. **That is not a test**, and it is reported here so nobody reruns it thinking it was.

### 2.3 Are the six key-like sequences one alphabet order?

Pairwise Spearman on shared single-glyph sequences (n = 3–9): f57v band vs f49v −0.09, vs f66r +0.07, vs f69r −0.80, vs f75v +0.50, vs f76r +0.60; f49v vs f66r +0.14, vs f69r −0.40, vs f75v −0.50, vs f76r −0.60; f66r vs f69r +0.50, vs f75v 0.00, vs f76r +0.60; f69r vs f76r +1.00 (4 shared, p = 0.04 by chance at n = 4); f75v vs f76r +0.80. No pair survives a usable sample, and file order of label lines is not necessarily spatial reading order, especially on f69r. **Verdict: no support for the sequences being copies of one alphabet, and the data cannot cleanly refute it either.** Nobody has demonstrated a shared order.

### 2.4 The weirdo-as-abbreviation test

Band positions holding non-EVA shapes (1-indexed) are 10, 13, 14 and 17 — j, m, n, q under a..z. A medieval Latin alphabet lacks j and w, so only position 10 lands on a gap. P(at least one of 4 weirdo positions among 17 hits one of 2 specified gaps) = 1 − C(15,4)/C(17,4) = **0.426**. The j-gap coincidence that F-OBS-2 is built on is a 43% event. Not evidence — and F-OBS-2 is already marked Candidate / LOW / untested in its own register.

### 2.5 The 2024 transcription

Under UV the faded margin letters become legible. The margin carries **three columns, not one**: a Roman alphabet a–z, a column of Voynich characters, and a second Roman alphabet offset by one letter. About **24 rows** (the period's Latin alphabet: i/j merged, no v/w). **Lisa Fagin Davis's preliminary transcription, published in 2024 with the multispectral release, is the first transcription of these columns at all.**

**Hand.** Marci's, added between **1662 and 1665** while he owned the book, in Humanistic bookhand, identified letterform by letterform against Marci's letter to Kircher of **12 September 1640** (APUG 557, f.127r): loopless b/d/f/h/p/q/s/y, open-bowl g, the m whose first stroke is taller than its last, a distinctive z. Grade: **confident** (Davis, with Zandbergen on which Marci letter is autograph). The *purpose* stays **speculative**.

**Her stated limits, repeated because they matter.** `g` and `h` are not legible in the first column and are taken from the third. Some glyphs "cannot be clearly discerned as of yet". The letter under the green blob was recovered only because Bill Endres **subtracted the show-through** (the blob is a leaf showing through from f1v); after subtraction she could see [g] and the Voynich character under it. **Two of the Voynich characters in the column appear nowhere else in the manuscript** (next to y and z), plausibly from one of the 16+ missing leaves. The `[k]` gallows is absent from the column.

### 2.6 What it means, and what it does not

Davis, citing Claire Bowern, states that the Voynich column **does not correspond to the glyph sequences on f49v, f57v or f66r**. So the f57v band is not the source of Marci's alphabet, and Marci's column is not a key to the band. The manuscript holds at least two independent 17th-century glyph inventories of the same script and their orders disagree.

Her conclusion — that these alphabets will likely not help decipher the manuscript, because the text is almost certainly not a simple substitution and the substitutions yield nonsense anyway — is right, and the reason can be stated in our own terms: a 24-glyph one-to-one mapping cannot produce Voynichese's entropy, word-length and positional statistics (see the branch README and wave 3).

**Honest limit:** the transcription is Davis's reading, not ours. Her legibility comes from single UV bands and show-through subtraction, and the full-resolution files sit in a Drive folder that could not be opened. At the resolution available here, the three-column structure, the offset alphabet and individual letters in the bands 01–12 composite were verified (a red "c" near the top, then o, B, a, e descending) — not every row.

### 2.7 Status change against wave 3

Wave 3 recorded the 24-row key as **untestable** because no machine-readable mapping of all 24 rows existed. The 2024 transcription removes that obstacle. It does not make the column a key, for the reasons in §2.6. The one thing that would advance this line is a full-resolution re-read of the middle column — the only place in the manuscript where a Voynich glyph sits next to a Latin letter.

---

## 3. Ink, retouching and the multispectral set

### 3.1 The set

The Lazarus Project imaged MS 408 multispectrally at the Beinecke on **19 August 2014** (Michael Phelps, Gregory Heyworth, Chet Van Duzer, Ken Boydston, Roger Easton) while there for another imaging job, with the library's permission. It was intended for Yale's site and never published (staff turnover, a new image platform, backlogs, COVID). It was released by **Lisa Fagin Davis on 8 September 2024** with Easton's permission, together with a folder of processed derivatives:

- https://manuscriptroadtrip.wordpress.com/2024/09/08/multispectral-imaging-and-the-voynich-manuscript/
- https://www.voynich.ninja/thread-4363.html

It covers exactly **ten folios: 1r, 8r, 17r, 26r, 47r, 70v1, 71r, 93r, 102v1, 116v**. A mirror at `ic.unicamp.br/~stolfi/voynich/VoynichNinja/multispectral/` holds `001r1/`, `017r1/` and `070v1/` with the individual bands (365UV, 450RB, 470LB, 505CN, 535GN, 570AM, 625RD, 700IR, 735IR, 780IR, 870IR, 940IR) plus composites C1–C4. Directory listings load; **the image files return 403** ("server unable to read htaccess file") and Wayback has no copy. The usable public copies are therefore the figures in Davis's release, which is what this lane worked from.

### 3.2 f57v is not in the set

No band, no UV and no IR of f57v exists in the 2014 set. The four band glyphs @169–@172 cannot be resolved spectrally and Stolfi's retracing layers cannot be tested against spectral separation on that page, because there is nothing to separate. A targeted MSI/UV pass on f57v alone would settle them; the 2014 job was a ten-folio pilot, and the same team's Archimedes Palimpsest and Syriac Galen work shows the method does what is needed.

### 3.3 Show-through, the standing trap

- **f70v1**: the pale blue Voynichese that appears between the outer text rings in the MSI is **show-through from f70r1, not hidden text**. Davis proved it by inverting the MSI and matching it to 70r1. Worth having on record before anyone reads those blue letters as new text.
- **f26r**: an MSI-only mirror-image offset from f25v, invisible in visible light. If offsets can be imaged this way elsewhere, they could help recover the original leaf order.

### 3.4 Two-class ink split on f70v1 — consistent with retouching, not proof

Working from the two full-resolution composites held (f70v1, 4507×6985, 22 bands, pseudocolour; f1r, 967×2563, bands 01–12), ink was segmented and split on colour into two classes, then darkness was measured within text only.

The darkest class (mean grey **45** against **86**) does not sit on the text. It sits on the central animal almost entirely, on several tubs, on two nymphs' patterned dresses, and along the page edges as an artefact. The text rings are almost all the lighter class, with the darker class appearing only in the heavier strokes (`ink_classes_70v1.png`: red lighter, blue darker).

That is exactly the pattern Stolfi describes for the Restorer — figure details and a few heavy strokes, not the body of the text. **It is also exactly the pattern a painter produces**, because the animal is pigmented and the tubs and dresses are hatched more heavily than the script; in a pseudocolour composite, darkness tracks pigment density and band weighting, not ink layering. **Grade: speculative.** Consistent with retouching; does not demonstrate it.

### 3.5 Within text there is no second ink population

If a retoucher had gone over individual faded glyphs, plain text should carry two ink densities. It does not.

| region | mean grey | sd | skew |
|---|---:|---:|---:|
| f1r main text | 52.5 | 12.7 | −1.54 |
| f70v1 upper text ring | 89.1 | 27.2 | −0.26 |

f1r shows one dense core with a soft anti-aliased edge and no second peak; f70v1's broader near-symmetric distribution is what show-through and uneven lighting do to a single ink. **Confident that there is no second ink population separable by threshold in these composites** — which is not the same as there being no retracing, because a retrace in the same ink is invisible to this test by construction.

### 3.6 The colour scans do not show the Restorer at all

Stolfi's account gives a testable prediction: retouching starts at Aries and its ink is "darker and greyer". Aries (f70v1) was compared with the preceding Pisces panel (f70v2) on the public full-resolution colour scans, page-interior only, parchment-referenced.

| measure | Pisces (f70v2) | Aries (f70v1) |
|---|---:|---:|
| darkness contrast, mean (0–255) | 113 | 133 |
| sd | 6–7 | 6–7 |
| saturation, mean | 0.318 | 0.328 |
| saturation, median difference | 0.003 | — |
| R−G | 18.2 | 18.3 |
| G−B | 19.9 | 19.9 |

Both pages are unimodal and right-skewed. The apparent Aries "dark tail" is 46 pixels above 150 contrast, of which 30 sit in one page corner — shadow, not ink. The two pages' ink is chromatically the same.

**So the Beinecke colour scans do not show the Restorer.** That is a real constraint rather than a null to shrug at: whatever the retouching is, it is subtle enough that the standard full-resolution colour photography loses it — which is why the multispectral pass was worth doing, and why the raw bands, not the composites, are the only way to confirm it.

Caveat: this compares whole-ink populations across two pages with different content, not paired glyphs of the same shape. A retoucher working on a small fraction of strokes could hide inside these distributions — though at 3–5% of ink pixels it would need to be a very small fraction.

### 3.7 Other observations from the set (single lane)

- **f71r** is the only zodiac page with significant colour. Under MSI the turquoise glows yellow while the green turns light blue — two pigments responding very differently, so probably different compositions. XRF ran on selected pages in 2009 but **f71r was not among them**; that is the cheap next test.
- **f93r**: the stain matches the flower's pigment and the text is written over the stain — **artist before scribe** on that page.
- **f116v**: the clearest demonstration of the gain from visible to processed image.

### 3.8 What would settle the retracing question

The raw single bands for 070v1 and 071r — two pages, about twenty files, no new imaging — compared band by band on the same patch with a parchment reference. That is Stolfi's method in Note 080, and it is the right one. The composites cannot carry the measurement: their per-band normalisation is tuned for legibility and the colour mapping is arbitrary, so any two-ink claim built on them is unfalsifiable.

---

## 4. Provenance and limits of this record

- **Where the numbers come from.** These three results were produced by two lanes on 30 December 2026 and delivered as messages at 07:35, 07:38, 10:56, 10:57, 11:00, 11:02 and 11:04 CET, with the four figures listed at the top of this file. No scripts from these lanes are shipped here; the lanes' working directories were not preserved. Unlike the waves with runnable code, **this file cannot be re-run from the repository** — it records results, and says so.
- **What was independently checked.** The f57v coverage result was recomputed by the verifier (44.7% absent glyph mass, 11.0% spellable, band glyph set and the single `v` occurrence confirmed). The f57v ordering and permutation analysis was **not** reproducible by the verifier, because the quadgram scoring model was not shared. Everything in §2 and §3 is single-lane.
- **What is not claimed.** No reading, translation or decipherment. No claim that the band, the margin table or the ink layers carry meaning. The excluded readings are the ones the measurements exclude, and the surviving possibilities are listed as possibilities.
- **Image rights.** Page images are not redistributed in this repository; the Beinecke IIIF manifest and Davis's 2024 release are cited instead. `f1r_transcription_table.png` reproduces Davis's transcription and is attributed to her above.

---

## 5. Status summary

| finding | grade | section |
|---|---|---|
| f57v band is a 17-sign sequence, five inked passes, 85 cells, columnwise aligned | single lane (native-res clips, Stolfi's grid) | 1.2 |
| the band cannot be a substitution key: 46.3% / 44.7% of glyph tokens outside its set, 9.44% / 11.0% of words spellable | verified (verifier reproduced) | 1.4 |
| best possible ordering of the band's own glyph set reaches −1.520 against −0.640 for Latin | single lane | 1.5 |
| no table structure in the band's order (rho 0.331, p = 0.27) | single lane | 1.6 |
| f1r margin is three columns of ~24 rows in Marci's hand, 1662–1665 | confident (Davis; letterform match to the 1640 letter) | 2.5 |
| the 2024 transcription is the first of these columns, and the Voynich column does not match f49v/f57v/f66r | reported (Davis, citing Bowern) | 2.5–2.6 |
| purpose of the margin table (decryption attempt or Marci's own cipher) | speculative | 2.6 |
| the 2014 multispectral set covers ten folios and excludes f57v | confident | 3.1–3.2 |
| no second ink population is separable in the composites | confident, with the same-ink caveat | 3.5 |
| the darkest ink sits on the drawings, not the text | speculative (painting fits equally) | 3.4 |
| the colour scans do not separate Aries from Pisces | single lane | 3.6 |
| f70v1's blue lettering is show-through from f70r1 | confident (Davis) | 3.3 |
