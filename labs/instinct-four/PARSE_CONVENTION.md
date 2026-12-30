# Pinned parse convention

One convention for every number on this branch. Where a package's own report was computed under a different one, the report says so in its first line and the difference is listed in section 4 below.

## 1. The rule

**File: `data/ZL3b-n.txt`** (Zandbergen-Landini v3b, 2025-06-13, 411,671 bytes, sha256 `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`).

**Corpus: running text only.** Loci whose locus type begins with `P`. Labels (`L*`), circular and radial text (`C*`, `R*`) are excluded, because they are a different register: the astronomical and zodiac pages run a type/token ratio of 0.50 to 0.70 against 0.21 to 0.30 for running prose, and pooling them makes any word statistic an average over two distributions.

**Tokenisation:**

1. A token ends at `.` (certain word space), `,` (uncertain word space), `<->` or `<~>` (drawing intrusion, which implies a word space). All four separate.
2. `[a:b]` resolves to the first option.
3. Braces are dropped and their content kept as characters, so `{ct}` is two characters.
4. `@nnn;` is kept verbatim as one character.
5. `?` and `???` are kept as literal markers inside the token, so nothing is silently lost.
6. In-line comments `<!…>`, tags `<@X=y>`, and the paragraph markers `<%>` / `<$>` are removed from the text.
7. Nothing is lowercased, normalised or edited. The verbatim string is in the `raw` column of `zl3b_loci.tsv`, so any other tokenisation can be re-derived from it.

This is the tokenisation implemented in `corpus/scripts/ivtff.py`, and it is the one both packages are being quoted under.

## 2. What it yields

**35,075 tokens.** Re-derived here by running the corpus package's own parser against this repository's `data/ZL3b-n.txt`, not against the packaged copy:

| measure | tokens | re-derived here |
|---|---|---|
| all loci, comma as separator | 39,026 | yes |
| **running text only (P), comma as separator** | **35,075** | yes |
| all loci, comma merged (the field's "long words") | 36,278 | no, from `corpus/DATA_NOTE.md` §3 |
| running text only (P), comma merged | 32,612 | no, from `corpus/DATA_NOTE.md` §3 |

The two comma-merged figures come from the package's own table and are not in this run: the shipped `parse()` splits on the comma unconditionally, so the merged variant needs a flag the package documents but does not wire into that entry point. They differ from the split figures by 2,748 tokens, which is exactly the number of uncertain spaces the file contains, so the pair is internally consistent.

Re-derived in the same run: 227 pages, 5,385 loci, and the locus-type split 4,130 P / 1,029 L / 84 C / 142 R, which is every figure voynich.nu publishes for this file. That is the reason to trust the parser: it reproduces the field's own inventory to the unit.

The same parser on `data/IT2a-n.txt` gives 5,215 loci, 37,919 tokens at all loci, and **34,491** on running text.

## 3. Why this convention

- **ZL3b, not IT2a**, because ZL3b is the file that reproduces the site's published inventory exactly, it carries the extended-EVA characters that the basic-EVA files cannot express, and it is the file that has had the spurious f89v2 label removed. IT2a is the cross-check, not the base.
- **Running text only**, because the labels are a different register and every statistic in both packages is about prose.
- **The comma as a separator**, because an uncertain space is still a space the transcriber marked, and this manuscript's most interesting structure lives exactly at word boundaries. Merging `,` silently fuses words across a boundary the whole boundary analysis depends on. Anyone who needs the field's published 36,278 can take it from the table above; the difference is 2,748 tokens, 7.6%.

## 4. What this does not fix, and where the packages differ

**The two packages were not computed on the same corpus.** This is stated rather than tidied:

| package | file | corpus | tokens |
|---|---|---|---|
| `corpus/` | ZL3b | running text, comma split | **35,075** (pinned) |
| `stats/` | IT2a | body text, own parser | **36,589** |

The statistics package is therefore 2,098 tokens, 6.1%, above what the pinned convention gives on its own file (IT2a P-only, 34,491). Its own report also compares itself to a third-party copy at 33,111 tokens, a 9.5% gap it flags as a segmentation difference rather than a data difference. All three are defensible and none is comparable with the others without saying which is which.

**Consequence: no absolute count from `stats/` may be quoted on this branch until it is re-run on ZL3b under the convention above.** Until then every number in `stats/REPORT.md` carries its file with it, and the report says so in its first line. What a re-run would move: every token total, the type and hapax totals, the Currier A/B splits (A is 10,845 of 36,589 there against 11,337 of 35,075 here, so the shares differ by more than the totals do), and any statistic computed at a fixed token budget by the size of the change. What it would not be expected to move is the direction or the order of magnitude of the control comparisons, since those are ratios computed inside a fixed budget. That expectation is not a result; it needs the run.

**A caveat the convention cannot reach.** ZL3b and IT2a are character-identical on 61.1% of common loci, and ZL3b against the reference transliteration on 43.9%. Two competent transcribers disagree on roughly two lines in five, and the word count of the manuscript moves 5.4% depending on which file is opened. Any finding that sits near a threshold inherits that, and any finding that survives on both files is worth more than one that does not.
