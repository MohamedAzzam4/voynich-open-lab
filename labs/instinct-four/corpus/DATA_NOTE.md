# Voynich manuscript text corpus: data note

> **Pinned convention, added when this package was committed on branch `instinct-four`.**
> Every number below was computed on `ZL3b-n.txt` with the tokenisation in `corpus/scripts/ivtff.py`. That tokenisation is now the branch's pinned convention: `PARSE_CONVENTION.md` at the root of `labs/instinct-four/` states it in one place and gives the count it yields, **35,075 tokens** on running text only. The figures in this note were re-derived from this repository's own copy of the file and match.

Prepared 30 Dec 2026. Everything below is reproducible from the files in this package
with the parser in `scripts/ivtff.py` (Python 3, standard library only).

---

## 1. What this is, and where it came from

**Primary file: `ZL3b-n.txt`**, the Zandbergen–Landini transliteration, version 3b.

| | |
|---|---|
| URL | http://www.voynich.nu/data/ZL3b-n.txt |
| Retrieved | 2026-12-30 |
| Size | 411,671 bytes |
| SHA-256 | `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc` |
| Server mtime | 2025-06-04 |
| File header | `#=IVTFF Eva- 2.0 M 5` |
| Version line in file | `# Version 3b of 13/05/2025` |

The hosting site is René Zandbergen's voynich.nu (site footer: "Copyright René Zandbergen,
2004–2026"). The file is the "ZL" transliteration, which the site describes as extracted from the
unpublished Landini–Zandbergen "LZ" effort; the `L` in the code acknowledges Gabriel Landini.
The site's own table of transliteration files gives ZL 3b as the current version, and no newer
ZL file exists in the `/data`, `/data/beta` or `/data/temp` directories (checked 2026-12-30).

**Format: IVTFF 2.0.2** (July 2025), specification at
http://www.voynich.nu/software/ivtt/IVTFF_format.pdf (sha256
`7ac9c4a82064763cac8767cca6f661cc4e1b4503ab9342acc03032ddb6939d49`). The format is fully
documented, so every marker in the file has a defined meaning; §6 of this note lists the ones
that matter for analysis.

**Alphabet:** EVA, extended ("Eva-", the four-character code in the header). That means the file
uses high-ASCII codes `@nnn;` for the extended EVA characters, ligature braces `{...}`, and
alternative readings `[a:b]`.

**Licence:** the data directory and its `000_README.txt` carry no licence statement. Cite
Zandbergen & Landini (ZL 3b, voynich.nu) and the IVTFF format definition.

**Other files downloaded for cross-checking** (same directory, same day; checksums in
`MANIFEST.json`): `IT2a-n.txt` (Takahashi, basic EVA), `VT0e-n.txt` (Takahashi as used at
voynichese.com), `RF1b-e.txt` and `RF1b-er.txt` (reference transliteration, merged from GC+ZL),
`GC2a-n.txt` (Claston v101), `CD2a-n.txt` (Currier/D'Imperio), `FG2a-n.txt` (FSG),
`000_README.txt`, `ivtff.xlsx`.

---

## 2. Verification: the file is what the field says it is

I re-derived every count published in the site's own inventory (transliteration page, Table 9 and
the locus-type table) directly from the file. All of them match.

| Check | Published | This file |
|---|---|---|
| Total loci | 5,385 | **5,385** ✓ |
| P / L / C / R loci | 4,130 / 1,029 / 84 / 142 | **4,130 / 1,029 / 84 / 142** ✓ |
| All 20 locus subtypes (P0 3,885 … Ca 1) | each listed | **each matches** ✓ |
| Paragraphs | 740 | **740** (740 `<%>`, 740 `<$>`) ✓ |
| "Long words" (uncertain spaces *not* counted) | 36,278 | **36,278** ✓ |
| Pages in file | 227 | **227** ✓ |
| Folios missing from the MS | 14 | **14** (12, 59–64, 74, 91, 92, 97, 98, 109, 110) ✓ |

The 227 page headers are exactly the 227 pages that Annex 1 of the format spec marks as "use in
file = Y": zero missing, zero extra. The other 28 rows in Annex 1 are foldout placeholders or
panels whose text belongs to another page.

This matters because it is the only cheap way to prove you have the authoritative copy rather than
a copy of a copy: the file reproduces the field's published inventory to the unit.

---

## 3. The counts, with the conventions attached

There is no single "number of words in the Voynich manuscript". The same file gives four
defensible answers depending on two choices: whether you count labels or only running text, and
whether a transcriber's comma (an *uncertain* word space) splits a word.

| Measure | All loci | P loci only (running text) |
|---|---|---|
| Tokens, uncertain space `,` treated as a separator | **39,026** | **35,075** |
| Tokens, uncertain space merged (the field's "long words") | **36,278** | **32,612** |
| Distinct tokens (types) | 8,365 | 7,262 |
| Hapax legomena | 5,865 | 5,011 |
| Type/token ratio | 0.214 | 0.207 |
| Mean token length (characters) | 4.99 | 5.00 |
| Characters (EVA glyph characters) | 194,802 | 175,207 |
| Loci | 5,385 | 4,130 |
| Pages | 227 | 227 |

Two conventions to be explicit about:

* **The comma.** ZL3b contains 2,748 uncertain word spaces. Counting them as separators adds 2,748
  tokens, a 7.6% swing in the headline word count. The field's published 36,278 is the merged
  figure; the frequently quoted "about 35,000 words" is close to the P-only split figure (35,075).
  Neither is wrong. Both must be stated.
* **Characters.** My 194,802 counts EVA glyph characters (a high-ASCII code counts as one
  character, a ligature `{ct}` counts as two). The site publishes 157,304 for the same file,
  counted in STA1 codes, which collapse sequences such as `ch`, `sh`, `cth` into single codes. The
  two numbers describe the same text under different alphabets. If you need to compare a character
  count with a published one, match the alphabet first. (The format spec itself says the number of
  characters in the manuscript is not known: "if four people were asked today to make a count, they
  would come up with five different answers.")

---

## 4. Structure

### 4.1 Sections (page variable `$I`)

| Section | Pages | Loci | Tokens | Types | TTR |
|---|---|---|---|---|---|
| herbal | 129 | 1,640 | 11,588 | 3,427 | 0.296 |
| marginal stars | 25 | 1,164 | 11,646 | 3,339 | 0.287 |
| biological / balneological | 19 | 861 | 6,387 | 1,481 | 0.232 |
| pharmaceutical | 16 | 458 | 2,589 | 1,160 | 0.448 |
| zodiac | 12 | 335 | 1,316 | 784 | 0.596 |
| cosmological | 11 | 401 | 2,255 | 1,124 | 0.498 |
| astronomical | 8 | 240 | 883 | 616 | 0.698 |
| text-only | 7 | 286 | 2,362 | 993 | 0.420 |

The text-only pages are f1r, f66r, f76r, f85r1, f86v5, f86v6 and f116v. Note that "text-only" is a
statement about illustrations, not about running prose: f116v contributes exactly one locus and two
tokens, because its famous marginalia are in Latin characters and the format's rule is that only
text in the Voynichese script goes into loci. Latin and other cleartext goes into comments and is
therefore *not* in any word count.

The astronomical, zodiac and cosmological sections have very high type/token ratios (0.50–0.70)
because they are mostly labels, not prose. Their word statistics are not comparable with the herbal
or balneological sections.

### 4.2 Hands (page variable `$H`, Lisa Fagin Davis's hands)

| Hand | Pages | Loci | Tokens | Types | TTR |
|---|---|---|---|---|---|
| 1 | 113 | 1,754 | 11,065 | 3,313 | 0.299 |
| 2 | 46 | 1,360 | 11,184 | 2,598 | 0.232 |
| 3 | 33 | 1,189 | 11,779 | 3,371 | 0.286 |
| 4 | 27 | 894 | 3,628 | 1,806 | 0.498 |
| 5 | 7 | 145 | 929 | 562 | 0.605 |
| unset | 1 | 43 | 441 | 294 | 0.667 |

The unset page is f115r: its page-level hand is `@` (to be set by in-page tags), but only two loci
on the page carry a hand tag (H=2 and H=3). The other 41 loci on f115r have **no hand assignment in
the file**. If your analysis groups by hand, f115r will silently drop out or land in a "?" bucket.

### 4.3 Currier A vs B — the split that most casual attacks ignore

Page variable `$L` assigns a Currier language per page. 114 pages are A, 83 are B, and **30 pages
are assigned neither**: f57v, f65r, f65v, f67r1, f67r2, f67v1, f67v2, f68r1–f68r3, f68v1–f68v3,
f69r, f69v, f70r1, f70r2, f70v1, f70v2, f71r, f71v, f72r1–f72r3, f72v1–f72v3, f73r, f73v, f116v.
Those are the astronomical foldouts plus f57v and f116v: 755 loci, 3,336 tokens, **8.5% of the
corpus**, almost all of it labels.

| | Currier A | Currier B |
|---|---|---|
| Pages | 114 | 83 |
| Loci (P only) | 1,557 | 2,478 |
| Tokens (P only) | 11,337 | 23,188 |
| Types (P only) | 3,336 | 4,904 |
| TTR | 0.294 | 0.212 |
| Mean token length | 4.80 | 5.09 |
| Hapax | 2,335 | 3,365 |
| Unigram entropy (bits) | 9.80 | 9.83 |
| Tokens beginning with `q` | 9.9% | 18.0% |
| Tokens containing `ch` | 32.8% | 16.0% |
| Frequency of letter `o` | 15.5% | 11.5% |
| Frequency of letter `e` | 6.7% | 12.0% |

Top ten tokens, Currier A: `daiin` 498, `chol` 275, `s` 199, `chor` 177, `dy` 124, `shol` 117,
`chy` 110, `ol` 106, `or` 104, `sho` 103.

Top ten tokens, Currier B: `chedy` 491, `ol` 422, `shedy` 421, `aiin` 367, `qokeedy` 307,
`daiin` 306, `qokedy` 275, `qokain` 275, `ar` 265, `qokeey` 262.

The two vocabularies are largely disjoint: of 3,336 A types and 4,904 B types, only **1,096 are
shared**. 25.6% of A tokens never occur in B; 32.8% of B tokens never occur in A. Any statistic
computed over the whole corpus without splitting A from B is an average over two different
distributions, and the A part is only a third of the data (11,337 of 34,525 P tokens).

The split is not the same as the section split: the herbal section contains both languages, and the
balneological section is almost entirely B. `zl3b_pages.tsv` carries both variables per page so you
can cross them.

---

## 5. How trustworthy is the transcription? (the part to read before building on it)

### 5.1 Two of the field's own files disagree on a third of the lines

Comparing ZL3b against the other EVA-family transcriptions locus by locus, after normalising
notation (alternatives resolved to their first option, ligature braces and high-ASCII codes
stripped, separators removed):

| Comparison | Common loci | Character-identical | Differing by 1–2 characters |
|---|---|---|---|
| ZL3b vs IT2a (Takahashi) | 5,214 | 61.1% | 1,635 loci |
| ZL3b vs VT0e (Takahashi, voynichese.com) | 5,206 | 61.1% | 1,630 loci |
| ZL3b vs RF1b-e (reference, merged from GC+ZL) | 5,385 | 43.9% | 2,115 loci |

So roughly **two lines in five are read differently by two competent transcribers**, and the
differences are mostly small: 1,165 loci differ by exactly one character, 470 by two. On the same
loci, the token count differs in about 24% of cases (usually by one token, i.e. one word boundary
moved).

What this means in practice: any method that depends on exact character strings — n-gram models,
pattern matching, anagram or cipher attacks, index-of-coincidence work — inherits a per-line error
rate of about 1 in 3, and a word-boundary error rate of about 1 in 4. Conclusions that sit near a
threshold are not safe. Conclusions that survive across both transcriptions are worth something.

### 5.2 The "word count" of the manuscript depends on which file you use

Same manuscript, same conventions (uncertain spaces merged), from each file:

| File | Loci | "Long words" |
|---|---|---|
| ZL 3b | 5,385 | 36,278 |
| IT 2a (Takahashi) | 5,215 | 37,919 |
| RF 1b | 5,385 | 37,848 |
| GC 2a (Claston v101) | 5,367 | 38,242 |
| CD 2a (Currier/D'Imperio) | 2,196 | 16,258 |
| FG 2a (FSG) | 4,060 | 33,332 |

A spread of about 2,000 tokens (5.4%) across the three near-complete files, on the same manuscript
with the same counting rule. (My parser reproduces all six published figures exactly, except CD,
where it gives 16,260 because that file has one malformed locus, f42v.16, which begins with a
drawing-intrusion code.)

### 5.3 Defects found in the files themselves

* **ZL3b is not complete.** The README says so: "Some parts of the text inside folds of the pages
  still need to be added." The foldout pages (f67, f68, f70, f72, f85/f86, f89, f90, f95, f101,
  f102) are where this bites.
* **ZL3b has one cosmetic defect:** line 6,076 is a comment with an unclosed `(` and a stray `}`.
  It is inside a comment, so it does not affect any text extraction, but it breaks naive
  bracket-balance checks.
* **VT0e-n.txt and RF1b-e.txt contain zero paragraph markers**, although the directory README says
  all five files in the format include them. If you need paragraph structure, use ZL, IT, GC, CD or
  FG — not VT or RF.
* **CD2a and FG2a do not start locus numbering at 1 on several pages** (9 and 23 pages
  respectively), so locus numbers are not reliable join keys across files without care.
* **IT and GC still include the spurious f89v2 label** that was shown in 2025 to be a word shining
  through from the other side of the folio. ZL and RF have removed it. This is why IT and GC are
  credited with one more locus than they should be.

### 5.4 Transcription conventions that are not findings

These are in the data and will produce spurious "discoveries" if taken at face value:

* **`?` and `???`** — 209 unreadable-character marks (134 single `?` and 25 `???`) in 137 loci across
  71 pages. `?` is one illegible character, `???` an unknown number of them.
* **`[a:b]`** — 817 alternative readings in 728 loci. The first option is the transcriber's
  preference; it is not a reading.
* **`{...}`** — 402 ligatures. `{ct}` is one written glyph covering two EVA characters.
* **`@nnn;`** — 110 high-ASCII characters across 85 loci. These are real distinctions in the
  extended EVA alphabet and are invisible in the basic-EVA files (IT, VT).
* **`<->` / `<~>`** — 627 loci where a drawing intrudes into the line. Both imply a word space.
* **Apostrophes** — 98 occurrences in 95 loci. It follows `h` (34) or `c` (27) most often and is
  followed by `e`, `h`, `y` or `o`; six occurrences end a token. IVTFF does not define the apostrophe
  as a marker, so it belongs to ZL's alphabet, not to the notation. It carries a real distinction that
  basic EVA cannot express: in the 93 loci that can be matched to IT2a, ZL `c'` / `e'` / `h'` correspond
  to plain `c`, `ch`, `s`, `o` or nothing in IT (ZL `c'y` = IT `sy`, ZL `e'a'iin` = IT `saiin`,
  ZL `c'ha` = IT `cshe`). Do not strip it, and do not treat it as punctuation.
* **ZL does not use EVA capitalisation.** The site's description of EVA says a capital letter marks a
  ligature that connects to the next character, but this file contains exactly **one** capital letter in
  5,385 loci (an `I` on f57v.3, inside the Latin key). ZL marks ligatures with braces instead. Any parser
  that assumes the capitalisation convention will mis-read ZL.
* **Alphabet / key sequences.** 68 loci consist entirely of single-character tokens (on f49v,
  f66r, f69r, f75v, f76r), and f57v.2 and f57v.3 are the alphabet-table sequences (54 and 68
  tokens). Counted naively they inflate the vocabulary with letter "words". f57v.3 in particular
  mixes Voynichese with a Latin-alphabet key and includes the only capital letter in the corpus.
* **Labels are not prose.** 1,029 of the 5,385 loci are labels (L types) and 226 are circular or
  radial text. If you want running text, filter to `ltype` beginning with `P`.
* **Line-initial and line-final punctuation.** None: IVTFF forbids a separator at the start or end
  of a locus, and ZL3b observes this. If you see one in another file, it is a defect, not data.

### 5.5 Where the uncertainty is concentrated

Unreadable-character marks cluster on the foldout and densely written pages: f101v (34 marks),
f103r (18), fRos (12), f116r (11), f72r3 (9), f72v3 (8), f86v4 (8). Alternative readings cluster on
fRos (33), f111v (14), f41r (13), f76r (11), f108v (11), f112v (11), f57v (10), f112r (10). Those
four pages alone, f101v, f103r, fRos and f116r, carry 75 of the 209 unreadable marks. Any analysis
sensitive to a handful of characters will be driven by them.

---

## 6. The files in this package

| File | Rows | Contents |
|---|---|---|
| `zl3b_loci.tsv` | 5,385 | One row per locus: page, quire, folio, page-in-quire, bifolio, illustration type, section, Currier language, hand, Currier's hand, extraneous-writing flag, locus number, locator, locus type, generic type, token count, character count, uncertainty counters, resolved text, verbatim text |
| `zl3b_tokens.tsv` | 39,026 | One row per token: page, locus number, locus type, section, Currier, hand, position in locus, global index, token, flags (unreadable, alternative, high-ASCII), character length |
| `zl3b_pages.tsv` | 227 | One row per page: all page variables, loci and token counts (all and P-only), type count, the file's own comment lines for that page |
| `corpora/zl3b_P_all.txt` | 4,130 | Running text only, one locus per line, tokens space-separated |
| `corpora/zl3b_P_currierA.txt` | 1,557 | Same, Currier A pages |
| `corpora/zl3b_P_currierB.txt` | 2,478 | Same, Currier B pages |
| `corpora/zl3b_P_unassigned.txt` | 95 | Same, pages with no Currier assignment |
| `corpora/zl3b_all_loci.txt` | 5,385 | Every locus including labels, one per line |
| `corpora/zl3b_P_keyed.tsv` | 4,130 | `page.locus ⇥ currier ⇥ hand ⇥ tokens` for joining to anything else |
| `stats.json`, `structure.json`, `crosscheck.json`, `agreement.json`, `audit.json` | | Every number in this note, machine-readable |
| `MANIFEST.json` | | Source URLs, checksums and sizes of every downloaded file |
| `SHA256SUMS` | | Checksums of all output files |
| `scripts/` | | The parser and the four analysis scripts that produce the above |

### Tokenisation rules (exactly as implemented)

1. A token ends at `.` (certain word space), `,` (uncertain word space), `<->` or `<~>` (drawing
   intrusion, implies a word space). All four are separators in the primary tokenisation; the
   merged variant treats `,` as part of the word.
2. `[a:b]` resolves to the first option. Braces are dropped and the ligature content kept as
   characters. `@nnn;` is kept verbatim as one character.
3. `?` and `???` are kept as literal markers inside the token so they are never silently lost.
4. In-line comments `<!...>`, text tags `<@X=y>`, paragraph markers `<%>` and `<$>` are removed
   from the text but counted in `zl3b_loci.tsv`.
5. Nothing was dropped. No token was normalised, lowercased, or edited. The verbatim string is in
   the `raw` column of `zl3b_loci.tsv`, so any tokenisation can be re-derived from it.

---

## 7. What this note does not claim

Nothing here is about meaning, language, cipher or content. It says what the transcription
contains and how far it can be trusted. It also does not verify the transcription against the
manuscript images; the disagreements in §5.1 are between transcribers, and I did not adjudicate
them against the parchment. Anyone who needs to adjudicate a specific locus should go to the
images, and the Yale Beinecke facsimile is the authority, not this file.
