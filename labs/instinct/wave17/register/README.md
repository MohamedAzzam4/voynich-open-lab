# Wave 17 lane A: is section B's repetition a register or a grammar?

Wave 16 left one question open. At a fixed 100 tokens per page all 19 of section
B's pages give 0.727 types per token against 0.807 to 0.840 in the other four
sections, and the shape is head concentration rather than a thin vocabulary. The
question was whether any real corpus of B's size shows a 0.62 page-level
types-per-token profile, which would separate "B's register" from "B's grammar".

This lane runs that comparison on every corpus the branch already uses, plus four
registers the branch did not have. The answer is that the measurement cannot
separate the two, and the reason is arithmetic rather than a shortage of corpora:
the page number is a restatement of the unigram, 11 of the 28 real corpora at B's
size sit at or below B's value, and the same number is reached by texts whose
frequency shapes are opposite to B's.

Nothing here is a decipherment. No number here says what a word means.

---

## Bottom line in eight sentences

1. **At B's size, 0.727 is an ordinary number.** Cut to B's 6,259 tokens and
   paginated at B's 329-token page, section B gives 0.734 types per token at 100
   tokens per page (range 0.672 to 0.798); 11 of the 28 real corpora give a value
   at or below it, from a liturgy at 0.547 to a medical manual at 0.721, and
   Austen's *Pride and Prejudice* gives 0.738 (`data/e01_pages.json`).
2. **The registers that produce it are the ones the question named and more.**
   Ten registers are at or below B: liturgy, technical manual, two recipe
   collections, herbal, novel, legal treatise, dictionary, household manual,
   medical manual and devotional treatise (`data/e06_registers.json`). The
   catalogue, the correspondence and the three remaining recipes are above B.
3. **The number is the unigram.** Across the 28 real corpora the page measurement
   is predicted by the expected types in an i.i.d. sample of the text's own
   unigram at R² 0.912, and by its top-10 share at R² 0.834; B's own value is
   0.014 above the unigram prediction (`data/e04_separability.json`). A text with
   B's head gives B's page number whether the head comes from a register or from
   a character grammar.
4. **The same page number comes from opposite frequency shapes.** *Pride and
   Prejudice* and B have the same top-10 share (0.231 and 0.234) and the same
   page number (0.738 and 0.734); the English recipe book reaches 0.676 with a
   *lower* head than its language's mixture (0.72) and a heavy tail (1.72),
   because its pages repeat within themselves rather than drawing on a few common
   types (`data/e02_profile.json`, `data/e03_bands.json`).
5. **The one word-level number that stays outside is the doubleton share.** B's
   is 0.103 against a real minimum of 0.106 (*Naturalis Historia*), the only one
   of the four profile numbers where no real corpus falls below B; its type count
   (1,403), hapax share (0.666) and top-10 share (0.234) are all inside the real
   range, with 7, 19 and 16 of 28 corpora below them (`data/e04_separability.json`).
6. **The head-to-tail contrast is outside, by a small margin.** Against its
   language's own mixture B runs 1.42 in corpus ranks 1 to 10 and 0.68 beyond rank
   400; the highest head any real corpus shows is 1.31 (Augustine) and the lowest
   tail is 0.61 (the Nuttall encyclopaedia), and no real corpus pairs a head above
   1.31 with a tail below 0.69 (`data/e03_bands.json`).
7. **The character-level measurement points the other way.** The mean predictive
   entropy of B's own next-glyph model is 1.63 bits at order 4 and 0.83 at order
   1, against 2.33 to 2.88 and 1.09 to 1.19 in the real corpora, so B is outside
   every real text on the measure that wave 16 used to explain its head
   (`data/e04_separability.json`). The two measurements disagree, and neither
   alone identifies a cause.
8. **So the answer to the question as asked is no.** No real corpus of B's size
   is needed to produce 0.727, and none of them separates "B's register" from
   "B's grammar", because at the word level the two hypotheses predict the same
   number. What the comparison establishes is narrower and still useful: a
   register explanation is available at B's level, the shape is not reproduced,
   and the next measurement has to be one that is not a function of the unigram.

No sentence in waves 4 to 16 is withdrawn. Section 6 names the two that come
closest and why they survive.

---

## 1. What was built

The comparison set is the branch's own: the eight narrative corpora and the
`latin_caesar` control of waves 4, 5 and 6, and the fifteen non-narrative corpora
of wave 7, all built by their own code (`wave6/fingerprint/code/fingerprint.py`
and `wave7/genre/code/genre.py`, imported unchanged). Four registers the branch
did not have are added by this lane (`code/fetch_sources.py`,
`data/PROVENANCE.json`):

| tag | language | register | source |
|---|---|---|---|
| `english_catalogue` | English | bookseller catalogue | Franklin Bookshop, *Nature Books Popular and Scientific* (1910), PG #46543 |
| `english_prayer` | English | liturgy | *The Book of Common Prayer* (Episcopal Church in Scotland), PG #29622 |
| `english_imitation` | English | devotional treatise | Thomas a Kempis, *The Imitation of Christ*, PG #1653 |
| `latin_plin_ep` | Latin | correspondence | Pliny the Younger, *Epistulae*, The Latin Library |

The four close the register list the question names: recipe, herbal and list were
already in the set, and catalogue, devotional and correspondence were not. Their
token streams are committed under `data/sources/`; the raw downloads are not, as
in waves 6 and 7.

**The protocol.** B is 6,259 tokens over 19 pages, 329 tokens a page. Every corpus
is cut to the middle 6,259 tokens of its branch-size (23,143-token) version and
paginated at 329 tokens a page, and every page is measured the way wave 16
measured B's: 200 bootstrap subsamples of 100 tokens, types per token, averaged
over the page (`w16lib.rarefied`, imported). The one difference from wave 16 is
that B is re-paginated to 19 equal pages rather than kept on its own pages, so
that B and the real corpora go through the same paginator. On its own pages B
gives 0.727, exactly wave 16's number; re-paginated it gives 0.734
(`data/e05_sensitivity.json`). The gap of 0.007 is the page-size effect and is
the only thing that changes between the two.

**The page size does not decide anything.** At 200, 282, 329, 400 and 500 tokens
a page B gives 0.724, 0.731, 0.734, 0.733 and 0.739; the liturgy gives 0.532 to
0.562 and *Pride and Prejudice* 0.733 to 0.740 (`data/e05_sensitivity.json`). The
window position does not either: the first, middle and last 6,259-token windows
of the 28 real corpora give means of 0.765, 0.765 and 0.766.

**The manuscript's own sections, on the same protocol** (`data/e01_pages.json`):

| section | tokens | pages | types per token at 100 | range | at 200 |
|---|---|---|---|---|---|
| **B** | 6,259 | 19 | **0.734** | **0.672 - 0.798** | **0.630** |
| S | 6,259 | 19 | 0.825 | 0.724 - 0.899 | 0.738 |
| H | 3,476 | 11 | 0.827 | 0.753 - 0.870 | 0.742 |
| T | 2,081 | 6 | 0.814 | 0.731 - 0.869 | 0.720 |
| C | 438 | 1 | 0.828 | - | 0.746 |
| whole corpus | 6,259 | 19 | 0.802 | 0.697 - 0.871 | 0.709 |

The separation wave 16 found survives the re-pagination: B is 0.08 below the
nearest other section. On IT2a B gives 0.731 (0.725 on its own pages), so the
transcription control holds.

---

## 2. The page measurement against 28 real corpora

`data/e01_pages.json`, `tables/e01_pages.csv`. 6,259 tokens, 19 pages of 329, 100
tokens per page, 200 subsamples. Every real corpus, lowest first:

| corpus | register | types per token at 100 | at 200 | types | top-10 |
|---|---|---|---|---|---|
| `english_prayer` | liturgy | **0.547** | 0.449 | 987 | 0.347 |
| `english_tech` | technical manual | **0.660** | 0.557 | 1,221 | 0.328 |
| `english_recipes` | recipe collection | **0.676** | 0.547 | 931 | 0.235 |
| `english_herbal` | herbal | **0.701** | 0.602 | 1,386 | 0.297 |
| `spanish` | novel | **0.710** | 0.619 | 1,810 | 0.295 |
| `english_law` | legal treatise | **0.717** | 0.620 | 1,532 | 0.281 |
| `english_index` | dictionary / index | **0.717** | 0.642 | 2,140 | 0.310 |
| `german_recipes` | recipe collection | **0.719** | 0.604 | 1,147 | 0.248 |
| `english_recipes2` | household manual | **0.720** | 0.628 | 1,518 | 0.288 |
| `english_med` | medical manual | **0.721** | 0.624 | 1,358 | 0.291 |
| `english_imitation` | devotional treatise | **0.729** | 0.622 | 1,323 | 0.243 |
| *section B* | *Currier B prose* | ***0.734*** | ***0.630*** | *1,403* | *0.234* |
| `english_pp` | novel | 0.738 | 0.631 | 1,444 | 0.231 |
| `latin_recipes` | recipe collection | 0.742 | 0.636 | 1,493 | 0.224 |
| `english_catalogue` | bookseller catalogue | 0.748 | 0.644 | 1,504 | 0.237 |
| `latin_conf` | confession | 0.760 | 0.652 | 1,785 | 0.185 |
| `italian_recipes` | recipe collection | 0.770 | 0.672 | 1,510 | 0.226 |
| `italian` | novel | 0.778 | 0.679 | 1,782 | 0.216 |
| `latin_law` | legal textbook | 0.782 | 0.675 | 1,652 | 0.158 |
| `german_prozess` | novel | 0.791 | 0.691 | 1,783 | 0.181 |
| `german_effi` | novel | 0.797 | 0.700 | 1,891 | 0.181 |
| `german_pharm` | pharmacognosy manual | 0.798 | 0.703 | 2,189 | 0.173 |
| `hebrew` | scripture | 0.800 | 0.706 | 2,342 | 0.147 |
| `latin_arch` | technical manual | 0.827 | 0.748 | 2,510 | 0.174 |
| `arabic` | scripture | 0.873 | 0.803 | 2,727 | 0.124 |
| `latin_caesar` | commentary | 0.890 | 0.827 | 2,748 | 0.130 |
| `latin_agri` | agricultural manual | 0.893 | 0.838 | 3,176 | 0.134 |
| `latin_plin_ep` | correspondence | 0.903 | 0.843 | 3,147 | 0.117 |
| `latin_nat` | natural history | 0.903 | 0.852 | 3,442 | 0.119 |

Eleven of the 28 are at or below B, and the nearest neighbours are an English
medical manual at 0.721 below and *Pride and Prejudice* at 0.738 above. B is not
at the edge of the real range; it is in the lower third of it. At 200 tokens per
page, where wave 16's 0.621 figure comes from, ten corpora are below B's 0.630
and the real range is 0.449 to 0.852 (`data/e01_pages.json`).

**By register** (`data/e06_registers.json`, `tables/e06_registers.csv`): ten of
the eighteen registers in the set have at least one corpus at or below B. The
liturgy is the extreme, at 0.547, and it is a single text, so the bottom of the
envelope rests on one highly formulaic source; the next four are 0.660, 0.676,
0.701 and 0.710, none of them a special case.

---

## 3. The profile behind the number

`data/e02_profile.json`, `tables/e02_profile.csv`. The window's own profile, and
the expected types per token in an i.i.d. sample of 100 drawn from the window's
own unigram, `sum_i (1 - (1 - p_i)^100) / 100`:

| corpus | types | hapax | doubletons | top-10 | top-100 | unigram prediction | observed | local |
|---|---|---|---|---|---|---|---|---|
| **B** | **1,403** | **0.666** | **145 (0.103)** | **0.234** | **0.625** | **0.754** | **0.734** | **-0.020** |
| `english_pp` | 1,444 | 0.567 | 261 (0.181) | 0.231 | 0.597 | 0.753 | 0.738 | -0.016 |
| `english_tech` | 1,221 | 0.513 | 194 (0.159) | 0.328 | 0.619 | 0.696 | 0.660 | -0.036 |
| `english_recipes` | 931 | 0.454 | 139 (0.149) | 0.235 | 0.637 | 0.746 | 0.676 | -0.070 |
| `english_prayer` | 987 | 0.499 | 173 (0.173) | 0.347 | 0.698 | 0.658 | 0.547 | -0.110 |
| `latin_nat` | 3,442 | 0.794 | 366 (0.106) | 0.119 | 0.298 | 0.913 | 0.903 | -0.011 |

The last column is the part of the page number that is not the unigram: the
observed value minus the i.i.d. prediction. It is negative everywhere, because a
contiguous page repeats more than an i.i.d. sample of the same unigram does. B's
-0.020 is small: the recipe book's is -0.070 and the liturgy's -0.110. B's page
number is almost entirely its unigram; the registers that go lower get there
partly by repeating inside the page, which is the one thing wave 16 already ruled
out for B (`data/e02_profile.json`, `local`).

**Where B sits among the 28** (`data/e04_separability.json`, `position`):

| statistic | B | real range | corpora below B |
|---|---|---|---|
| types | 1,403 | 931 - 3,442 | 7 of 28 |
| hapax share | 0.666 | 0.454 - 0.794 | 19 of 28 |
| doubleton share | 0.103 | **0.106** - 0.181 | **0 of 28** |
| top-10 share | 0.234 | 0.117 - 0.347 | 16 of 28 |
| top-100 share | 0.625 | 0.298 - 0.698 | 25 of 28 |
| types per token at 100 | 0.734 | 0.547 - 0.903 | 11 of 28 |
| types per token at 200 | 0.630 | 0.449 - 0.852 | 10 of 28 |

One number is outside, and it is the one wave 7 found outside at corpus level:
the doubleton share. B's 0.103 is below every real corpus, the nearest being
*Naturalis Historia* at 0.106. Everything else in the profile is inside the real
range, including the type count, which is the number wave 13 tried to attribute
to a word-level mechanism.

---

## 4. The shape: head, middle, tail

`data/e03_bands.json`, `tables/e03_bands.csv`. Wave 16 measured B's shape as
observed against expected token mass by corpus-frequency rank band, the reference
being the manuscript's five-section unigram. The same table for a real corpus
needs a reference unigram that is not the corpus itself, so each real corpus is
scored against the pooled unigram of every corpus of its language in the set
(eleven English, eight Latin, four German, two Italian); Spanish, Arabic and
Hebrew have one corpus each, so their bands are a text against itself and carry no
information.

| corpus | reference | ranks 1-10 | beyond rank 400 |
|---|---|---|---|
| **B** | **ZL corpus** | **1.42** | **0.68** |
| `latin_conf` | Latin pool | 1.31 | 1.29 |
| `english_tech` | English pool | 1.28 | 0.98 |
| `latin_recipes` | Latin pool | 1.28 | 1.62 |
| `english_herbal` | English pool | 1.14 | 1.06 |
| `english_med` | English pool | 1.11 | 1.17 |
| `english_index` | English pool | 1.12 | 0.61 |
| `english_pp` | English pool | 0.80 | 0.75 |
| `english_recipes` | English pool | 0.72 | 1.72 |
| `latin_nat` | Latin pool | 0.63 | 1.05 |

B's 1.42 and 0.68 reproduce wave 16 to two decimals, which is the check that the
band code and the reference are the same. No real corpus pairs a head that high
with a tail that low: the highest real head is 1.31 and it comes with a tail of
1.29; the lowest real tail is 0.61 and it comes with a head of 1.12. B's head
exceeds the real maximum by 0.11 and its tail is inside the real range. On the
joint shape, then, B is outside, but by a margin smaller than the spread between
two corpora of the same register in the same language (the recipe
collections run 0.72 to 1.28 on the head).

The instructive case is the English recipe book: it reaches B's page number,
0.676, with a head *below* its language's mixture and a tail at 1.72. Its
repetition is local, not head-driven. Two different frequency shapes produce the
same page-level types per token, which is why the page number cannot be read as
evidence about the shape that produced it.

---

## 5. Can the measurement separate the two?

`data/e04_separability.json`, `tables/e04_separability.csv`. Three regressions
across the 28 real corpora, each with B's value plugged in:

| predictor of types per token at 100 | R² | slope | B predicted | B residual | B inside predictor range |
|---|---|---|---|---|---|
| expected types from the unigram | 0.912 | +1.09 | 0.720 | +0.014 | yes |
| top-10 share | 0.834 | -1.08 | 0.748 | -0.014 | yes |
| type count | 0.794 | +0.0001 | 0.714 | +0.020 | yes |
| hapax share | 0.676 | +0.78 | 0.799 | -0.065 | yes |

The first line is the argument in one number. A text's page-level types per token
is, to 91 per cent of the variance across 28 real corpora in four languages, the
expected number of types in an i.i.d. sample of its own unigram. B's value is
0.014 above that prediction, which is inside the residual spread. The page
measurement therefore reports the unigram and nothing else, and a unigram has no
unique cause: a head-heavy register and a narrow character grammar produce the
same head.

That is why the measurement cannot separate "B's register" from "B's grammar",
and the corpora make the point twice over. B's value is inside the real envelope
(section 2), so a register explanation is available; but the shape that produces
it in B (1.42 head, 0.68 tail) is not the shape that produces the same value in
the lowest real corpora (0.72 head, 1.72 tail), so the envelope does not tell us
which shape B has. The two hypotheses are not distinguished by the number,
because the number is the same for both.

**What does point somewhere else is the character level**, and it points the
opposite way (`data/e04_separability.json`, `breadth`). Mean predictive entropy of
the next glyph under a model fitted on the corpus's own tokens:

| | order 4 | order 1 | alphabet | glyph unigram entropy |
|---|---|---|---|---|
| **B** | **1.63 bits** | **0.83** | 21 | 3.80 |
| real minimum | 2.33 (`german_recipes`) | 1.09 (`italian_recipes`) | - | - |
| real maximum | 2.88 (`arabic`) | 1.19 (`arabic`) | - | - |

B is outside every real corpus at both orders, and the gap survives normalising
by the corpus's own glyph entropy: B's order-4 breadth is 0.43 of its unigram
entropy, where the real corpora run 0.56 to 0.69 (0.26 to 0.28 against B's 0.22 at
order 1). The order-1 comparison is the
control for the obvious confound, since an order-4 model over a 28-letter
alphabet is estimated from far fewer observations per context than one over 21
glyphs, and the gap is just as large at order 1.

So the two measurements disagree. At the word level B is an ordinary repetitive
text; at the character level it is outside every real text in the set. Neither
measurement alone identifies the cause, and the word-level one, which was the
question, cannot.

---

## 6. What this changes in the record

**No sentence in waves 4 to 16 is withdrawn.** The result closes wave 16's open
item 1 and confirms its numbers. The two sentences that come closest to needing
withdrawal, and why they survive:

1. **Wave 16 section 2.1: "No B page reaches any other section's median", and the
   bottom-line claim that every B page is more repetitive than the median page of
   every other section.** Both are statements about the manuscript's sections, and
   both are reproduced here on a different paginator: B 0.734 against S 0.825,
   H 0.827, T 0.814, C 0.828 (`data/e01_pages.json`). Nothing in this lane
   compares B to another section of another text, so nothing here touches them.
2. **Wave 16 section 7, limits: "The lane does not test whether a real text can
   show B's profile; that would be the next measurement."** That is now done, and
   the answer is that real texts can, at the level and not in the shape. The
   sentence was a limit, not a claim, and it is discharged rather than withdrawn.

What the result does change is a reading, not a sentence: **"B is the section that
repeats itself most" is a fact about the manuscript's five sections and not about
text.** B at its own size is an ordinary repetitive text, in the lower third of a
28-corpus range, and the register that matches it best is a medical manual or a
novel rather than anything exotic. Any future sentence that treats B's 0.727 as
evidence about B's language has to survive this table first.

Two smaller things the record gains:

- **Wave 7's doubleton result is confirmed at B's size.** Wave 7 found the
  manuscript's doubleton share outside the non-narrative envelope at 0.109 against
  a minimum of 0.121. At B's size B's is 0.103 against a real minimum of 0.106, the
  one profile number where no real corpus falls below it (`data/e04_separability.json`).
- **Wave 16's head-and-tail shape is not reproduced by any real corpus**, which is
  the one word-level fact in this lane that is not explained by "ordinary text".
  It is a small margin (1.42 against 1.31) and the lane does not claim it as a
  result about B's language, only as the thing left standing.

### Judgement calls

- **Re-paginating B.** The comparison needs one paginator. B's own pages vary in
  size and the real corpora have no pages at all, so every corpus is cut to 6,259
  tokens and paginated at 329. B on its own pages gives 0.727 and re-paginated
  0.734; both are in the data file, and the difference is smaller than the gap to
  any other section.
- **The reference for the band table.** Wave 16's reference was the manuscript's
  five-section unigram. For a real corpus the only analogous reference is the
  pooled unigram of its language in the set, which is a mixture of registers just
  as the manuscript's corpus is a mixture of sections. Languages with one corpus
  in the set get a reference that is the corpus itself and are reported as
  carrying no information.
- **The four added corpora are cut the same way as the branch's**, from the middle
  of the source, by the same readers. They are new to the branch and are marked as
  such in every table.
- **The liturgy is kept although it is an outlier.** 0.547 is 0.11 below the next
  corpus and it is one text. It is reported because a prayer book is a real
  register of exactly the kind the question asks about, and the conclusion does not
  depend on it: without it, ten real corpora are still at or below B.
- **The character-level comparison is reported as a disagreement, not a result.**
  Alphabet size, script and the number of observations per context all differ
  between the manuscript and the real corpora, and the order-1 control addresses
  only the last of them. It is here because the question is whether a measurement
  separates two hypotheses, and the honest answer needs both measurements on the
  table.

---

## 7. Limits

- **One size, one page size.** Everything is measured at 6,259 tokens and 329
  tokens a page, with the sensitivity table at 200 to 500. Nothing here says how
  the ordering behaves at 23,143 tokens, where the branch's other corpora live.
- **The real corpora are samples, not whole texts.** Each is the middle 23,143
  tokens of a longer work, then the middle 6,259 of that. A real text *of* 6,259
  tokens would have a slightly smaller vocabulary, which would lower its page
  number a little; the direction is against B, so the conclusion is not affected.
- **Tokenisation differs by language.** The branch's standard comparison at a
  fixed token count, with the usual caveat that a Voynich word and an English word
  are not the same object.
- **The page is not a physical page for the real corpora.** It is a 329-token
  unit, as in wave 6's 82-page pagination.
- **The added corpora are one text per register.** The catalogue, the liturgy, the
  devotional treatise and the letter collection are single sources; the recipe and
  novel registers are the only ones with more than two.
- **Nothing here is a decipherment.** No number here says what a word means.

---

## 8. Files and reproduction

```
wave17/register/
├── README.md                 this report
├── code/
│   ├── fetch_sources.py      the four added corpora, with provenance
│   ├── w17lib.py             the corpora at B's size, the page measure, the profile
│   └── w17run.py             the experiments
├── data/
│   ├── PROVENANCE.json       URLs and sha256 of the four added sources
│   ├── streams.json          their line and token counts
│   ├── sources/              the four token streams the run reads
│   ├── e01_pages.json        every corpus and every manuscript section, at 100 and 200
│   ├── e02_profile.json      the profile and the unigram's share of the page number
│   ├── e03_bands.json        rank bands against the language mixture
│   ├── e04_separability.json the regressions, B's position, the character level
│   ├── e05_sensitivity.json  page size, window position, n, B's own pages
│   └── e06_registers.json    the register table
└── tables/
    ├── e01_pages.csv
    ├── e02_profile.csv
    ├── e03_bands.csv
    ├── e04_separability.csv
    ├── e05_sensitivity.csv
    └── e06_registers.csv
```

```bash
cd labs/instinct/wave17/register/code
python3 fetch_sources.py    # once, needs the network; the streams are committed
python3 w17run.py e01       # ~22 s, every corpus and section at B's size
python3 w17run.py e02       # ~9 s, the profile and the unigram prediction
python3 w17run.py e03       # ~69 s, the rank bands
python3 w17run.py e04       # ~100 s, the regressions and the character level
python3 w17run.py e05       # ~26 s, the sensitivity table
python3 w17run.py e06       # ~1 s, the register table
```

Python 3.10, numpy and scipy. The parse and the manuscript corpus are imported
from `wave10/linebreak/code/w10lib.py`, the character model from
`wave12/joint/code/w12lib.py`, the instrument and the page budgets from
`wave15/inventory/code/w15lib.py`, the page measurement and the rank bands from
`wave16/repetition/code/w16lib.py`, and the construction of every real corpus from
`wave6/fingerprint/code/fingerprint.py` and `wave7/genre/code/genre.py`. Nothing
is re-implemented except the comparisons above.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi)
and to the Beinecke Rare Book and Manuscript Library, Yale University, which
holds MS 408. The added corpora are public domain: Project Gutenberg and The Latin
Library. Page images are not redistributed here.
