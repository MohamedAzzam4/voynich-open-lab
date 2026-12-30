# CHANGES: `labs/instinct/STATE_OF_KNOWLEDGE.md`, rewrite after wave 17

Base: branch `Instinct`, head `71fe65ab513298f1b46c02e98487a642146db634`. The document was
compiled after wave 13 and is rewritten in full. Every entry below names the sentence by its
old section and its content, the wave that forced the change, and what the document says now.
Sentences are identified, not quoted verbatim, so nothing here can drift out of sync with the
source text.

Nothing here is a decipherment.

---

## 1. Structural changes

| change | forced by |
|---|---|
| Title and framing: "after wave 13" becomes "after wave 17", with a paragraph saying the document was rewritten and where the corrections live. | waves 14-17 |
| §0.4: the list of nulls grows from four to five (nested composition nulls: section, page, line, edge), and gains the exact-expectation lesson. | waves 15-17 |
| New §1.11, §1.12, §1.13: the type inventory, section B at its own size, the width and line-length mixtures. | waves 15, 16, 17 |
| §3.1: three mechanism rows added, two replaced, one removed. | waves 14, 15, 16 |
| §3.2: two rows added, one replaced, one moved out. | waves 15, 16, 17 |
| §3.3: "three places where the data cannot choose" becomes four. | wave 17 |
| §4: reordered. Wave 17's five open items come first; the older items are kept and marked as carried, not restated. | waves 14-17 |
| §5: split into 5.1 (the record to wave 13, unchanged) and 5.2 (the 19 corrections waves 14-17 forced). | waves 14-17 |
| §6: ten disagreements become fifteen. | waves 14-17 |
| §7: three method rules added, two updated. | waves 13-17 |
| §8: items 1 and 2 replaced, three added, the rest renumbered. | waves 14-17 |
| Appendix A: four rows added. Appendix B: three statistics added. | waves 14-17 |

---

## 2. Sentences removed, corrected, narrowed or reattributed

### §0 and §1

| old section | the sentence, identified | forced by | what it says now |
|---|---|---|---|
| §0.4 | "The branch uses four [nulls] ... the per-page test's floor was wrong for exactly this reason (§5, §6)" | wave 16, wave 17 | Five kinds, including nested composition nulls, and two lessons: the per-page floor (wave 16) and the five-shuffle expectation (wave 17). |
| §1.3 | "This is the branch's most consequential result." (nothing after it) | wave 14 | "and wave 14 closed the open end of it", with three new rows: the finer form table (0.211 generated against 0.261; 0.228 cross-validated against a bias-corrected 0.250), the ceiling (0.250 / 0.229 / 0.283), and the sandhi's line-scope (independent line starts give −0.000 ± 0.042 against 0.054). |
| §1.4 | table row "the break avoids collocations ... wave10/linebreak §5" | wave 14 | Same claim, now citing wave 14 as well: the gradient is real, its role in the sandhi is not. |
| §1.4 | no row for the character cv | wave 16 | New row: words per line and line mean word length correlate at −0.313; breaking the pairing moves the cv from 0.277 to 0.3237. |
| §1.8 | heading "The one non-form signal that survived a null" | wave 17 | "The distributional signal, after the arithmetic was fixed". |
| §1.8 | "Pairs sharing no glyph bigram and no first or last glyph still collocate at 1.68 bits against 0.59 for the rule-built generator." | wave 17 | A five-rung ladder, 1.13 / 1.04 / 1.00 / 0.63 / 0.49, with the generator comparison withdrawn until the rulegen arm is re-measured (§4.1). |
| §1.8 | "the unrelated collocation is 1.68 against 2.69 to 11.20 in real corpora" | wave 17 | 1.13 against 1.53 to 3.60 at the iid rung, 0.63 against 0.64 to 1.68 at the line rung, 0.49 against 0.496 to 1.468 at the edge rung. |
| §1.8 | "the manuscript is last of 25 on every distributional measure (0.1416 against 0.1443 to 0.2524)" | wave 17 | Kept for the neighbourhood concentration, which wave 17 did not re-measure; separated from the pair statistic, which is last of 26 at every rung. |
| §1.8 | the paragraph opening "Built from the text's own co-occurrence ... by +0.0122 bits, on both transcriptions" | wave 17 | Kept, with the explicit note that it is a wave-12 measurement on its own null. |
| §1.10 | "No meaning has been found, and the tests that looked for it were null" | wave 17 | Kept, plus a sentence: the last candidate for a semantic layer is removed; what survives is 0.49 bits of adjacency among frequent words with a list-like lift profile. |

### §2 and §3

| old section | the sentence, identified | forced by | what it says now |
|---|---|---|---|
| §2 | no row for the type surplus, B's grammar, the page-scale width or the 1.68 | waves 15-17 | Four rows added, each with the measurement that kills it. |
| §2 | no row for the collocation rule | wave 14 | Row added: 0.337 to 0.304 against 0.054, and independent line starts reproduce 0.054. |
| §3.1 | row "Why the sandhi looks line-scoped: the break avoids collocations, and `-y` → `qo-` is the strongest collocation ... adding the pair count gives 0.227" | wave 14 | Removed. Replaced by "The sandhi's line-scope": the boundary form term is a property of the in-line joint and stops at the break, 0 free parameters, with the independent-line-start null. |
| §3.1 | row "The boundary form term, coarsely: an 8×8 table ... in-line MI 0.011 to 0.182 (70% of 0.261) ... trigrams unmoved at 44" | wave 14 | Replaced by the exact-first-glyph table: 0.211 of 0.261 generated, 0.228 of 0.250 cross-validated (91%), with the alphabet's own ceiling of 0.229 named. |
| §3.1 | no row for the type inventory, the page's mean width, the character cv or the line-length correlation | waves 15, 16 | Four rows added, each with fit and free predictions. |
| §3.1 | "Two of these deserve a warning" | wave 16 | "Three of these deserve a warning", the third being that the type count was reproduced only once the model was fitted on the section it was scored on. |
| §3.2 | row "The distributional residue: 1.68 bits of form-independent collocation, last of 25" | wave 17 | "0.49 bits of adjacency inside the line among the text's frequent words, last of 26, broad and weak, 82% of it on the phrase stock's 70 words", with the margin inside the null's standard error. |
| §3.2 | row "The serial dependence of line lengths: corr 0.344 against a within-page shuffle null of 0.221 (z 7.8)" | wave 15 | Removed from the described-not-explained list. The statistic is now in §3.1 as explained by paragraph bookkeeping plus a page-position drift, and the corrected numbers (within-page 0.111 at z 6.4, B +0.579, S −0.151, crossing −0.013) are in §1.13. |
| §3.2 | row "The doubleton deficit: ... 17 within-page repeats against a real median of 72" | waves 15, 17 | Kept, with two additions: the model side closed in wave 15, where the length control moves the generated share from 0.103 to 0.109, exactly the corpus's; and wave 17 confirmed B's 0.103 against a real minimum of 0.106. |
| §3.2 | no row for B's head concentration or B's character breadth | waves 16, 17 | Two rows added. |
| §3.3 | "Three places where the data cannot choose" | wave 17 | Four, the fourth being B's register or B's grammar at the page scale. |

### §4

| old section | the sentence, identified | forced by | what it says now |
|---|---|---|---|
| §4.1 | "The finer boundary form table. The nearest thing to closed ... the same MI computed on two-glyph contexts is 0.546 and on three-glyph contexts 1.49 ... Wave 14 lane A is building that table." | waves 14, 17 | Removed as closed. §4.1 is now the rulegen re-measurement with the exact expectation. |
| §4.2 | "The inventory. The largest residual, and it is not a page effect ... 5,612 types against 4,823 (+16%) ... reaching 4,683 types needs a section rate of 0.25, at which hapax is 0.591 and the doubleton 0.164." | waves 15, 16 | Removed as a missing mechanism. §4.2 is now the 1.06 to 1.20 residual of the section-fitted model. |
| §4.3 | "The doubleton deficit itself: 526 doubletons where 583 ... a deficit of 57 types ... a page-local process cannot supply those repeats without taking the clustering to 10.3." | waves 15, 17 | Removed from the open list; the measurement moves to §3.2 with the model side marked closed. |
| §4.5 | "Meaning. Distributional neighbourhood concentration 0.1416 ... form-independent collocation 1.68 bits against 2.69 to 11.20." | wave 17 | Removed as an open item. The concentration stays in §1.8, the collocation is 0.49 bits in §3.2, and the item is not carried because wave 17 answered what could be answered. |
| §4.12 | "The serial dependence of line lengths: corr 0.344 against a within-page shuffle null of 0.221, z 7.8 ... it is the only planning signature that survived the look-ahead tests." | wave 15 | Removed as closed. §4.3 is now the page's mean word length as a quire-level hint (0.369 against 0.134, dies under the quire null at z 1.2). |
| §4 (whole) | items 4.1 to 4.14 in their old order | wave 17 | Reordered: wave 17's five items first, the older items kept as 4.6 to 4.13 and marked as carried forward, since no later wave closed them. |
| §4.11 | "Currier A. Never fitted ... every generator in waves 4 to 13 is a Currier B generator." | wave 16 | Kept, plus the one Currier A measurement since (page width is a layout property of the page). |

### §5, §6, §7, §8, appendices

| old section | the sentence, identified | forced by | what it says now |
|---|---|---|---|
| §5 | one table of withdrawals, all from waves 1 to 13 | waves 14-17 | Split: 5.1 keeps the old table unchanged; 5.2 adds 19 rows, one per correction. |
| §5 (new rows) | no entry | wave 14 | Three rows: wave 13's 0.546 and 1.49; wave 12's "coarse rather than wrong"; wave 10's collocation rule. |
| §5 (new rows) | no entry | wave 15 | Three rows: wave 13's attribution of the type count to a word-to-word term; wave 13's open-item numbers (5,612 / section rate 0.25 / 4,683); wave 15's own attribution of B's 0.224 and 0.666. |
| §5 (new rows) | no entry | wave 16 | Seven rows: wave 15's "one signal that does cross" (mean width), its "one surviving page-scale serial signal", its "only page-scale signal", its open item 2, wave 14's cv open item, wave 15's "B is the one place the character machine cannot follow", and wave 15's pooled 0.344 "line lengths come in runs". |
| §5 (new rows) | no entry | wave 17 | Five rows: the 1.68; english_index 2.69 and the 1.6 ratio; the rulegen 0.59; "the one non-form signal that survived a null"; wave 12 §9's scope sentence. Plus wave 16's open item 1 closed. |
| §6 | "Ten disagreements are on the record" | waves 14-17 | Fifteen, with 6.11 to 6.15 added: the two-glyph MI, the collocation rule, the type count, B's attribution, the 1.68. |
| §6.1-6.10 | unchanged | none | Unchanged. |
| §7 rule 3 | "110 repeated trigrams is matched by a first-order chain that reproduces 5 of the 110 types and gives them 0.30 occurrences each against the real 2.18" | wave 13 | "reproduces 0 or 1 of the 110 types at 0.04 occurrences each", the later and direct measurement of the same question. |
| §7 rule 1 | "The four nulls in §0.4" | waves 15-17 | "The five kinds of null in §0.4". |
| §7 rule 6 | "Narrative prose was the wrong control for phrase repetition (§6.1)" | wave 15 | Plus: 24 real corpora at the same size were the wrong control for a type surplus every one of them also shows. |
| §7 | nine rules | waves 15-17 | Twelve: the exact expectation, the grouping a null must keep, and fitting the instrument where the question is. |
| §8 item 1 | "Finish the boundary form table (wave 14 lane A) ... report how much of the 0.079 remaining bits and the 0.046 remaining sandhi gap it closes ... the two- and three-glyph MI (0.546, 1.49)." | waves 14, 17 | Replaced: re-measure the rule generator with the exact expectation. |
| §8 item 2 | "Attack the inventory at the source, not at the page ... types +16% and hapax +0.025 at the fitted section rate ... without moving the doubleton share off 0.109 or the clustering off 2.56." | waves 15, 16 | Replaced: explain the 1.06 to 1.20 residual of the section-fitted model. |
| §8 items 3-5 | Currier A, the non-EVA witness, "do not rerun the corpus-level language test" | none | Kept as items 6-8. Three items inserted before them: the quire test, the phrase stock's content, the length-position ratio. |
| Appendix A | rows to wave 13 | waves 14-17 | Four rows added. |
| Appendix B | nine statistics | waves 15-17 | Three added: exact `E` and the rungs, head and tail bands, lift. |

---

## 3. Notes for whoever pushes this

1. **A conflict in the brief.** The brief said wave 13 was "withdrawn entirely". The record does
   not support that: wave 14 withdrew two of its numbers (0.546, 1.49) and wave 15/16 withdrew
   its attribution of the type count, while wave 16 states in terms that "what wave 13
   established about the doubletons and the page clustering is untouched" and wave 17 confirms
   the doubleton at B's size. The rewrite follows the record: wave 13's pageprocess and wordterm
   results stand, its two MI numbers and its type-count attribution do not. Every one of those
   corrections is in §5.2 with the wave that forced it.
2. **A stale row in a data file.** `wave14/boundary/data/e07_open.json` still carries
   `unrelated_collocation_bits: 1.68` and the range 2.69 to 11.20. Wave 17 withdrew that row in
   `data/e06_withdraw.json`. The document cites wave 17's files for that item and wave 14's file
   only for the length-position ratio. Nobody edited the wave-14 JSON, because wave 14's file
   records what wave 14 measured.
3. **One number differs between a lane's prose and its data.** Wave 14's open list says the
   length-position ratio is 1.20 under F2; `e07_open.json` records 1.2344 for F2 and notes that
   S4 is at 1.20. The document gives both, with the file named.
4. **Nothing was recomputed.** Every number in the rewrite is quoted from a wave README, a lane
   README or a lane data file. No number was derived, rounded or carried over from the old
   document without a source. Where the old document gave a number that no wave data file
   supports, it was replaced by the wave's own figure or removed.
5. **Length.** The rewrite is about 14,600 words against 9,200. The growth is the four waves'
   results plus the withdrawal ledger they forced. If it needs to be a shorter front document,
   the candidates to cut are §5.1 (the pre-wave-14 ledger, which duplicates the waves' own
   READMEs) and §6.1-6.10; neither should be cut from the branch, only from this file.

---

## 4. Wave 18: the rule generator arm, closed

### 4.1 Structural changes

| change | forced by |
|---|---|
| §4 loses its first item, the rule generator re-measured, and items 4.2 to 4.13 renumber to 4.1 to 4.12. The §4 preamble now says wave 17's list was five items, that four remain, and where the fifth closed. | wave 18 |
| §1.8 gains a closing paragraph, the wave 18 measurement, because §1.8 is where the distributional numbers and their corrections live. | wave 18 |
| §8 loses item 1 and items 2 to 8 renumber to 1 to 7. The open list now leads with the 1.06 to 1.20 residual. | wave 18 |
| Cross-references follow the renumbering: §5.2's wave 13 open-item row now points at §4.1, and §8's items point at 4.1, 4.2, 4.3, 4.4, 4.10 and 4.6. | wave 18 |

### 4.2 Sentences removed, corrected or extended

| old section | the sentence, identified | forced by | what it says now |
|---|---|---|---|
| §4.1 | "The rule generator re-measured with the exact expectation. The last generator comparison. ... the comparison is withdrawn until the generator arm is re-measured with the exact `E` and the composition null subtracted. That measurement is not in wave 17 and it decides whether the last generator comparison in this area is alive or dead." | wave 18 | Removed as an open item. The measurement was made: the generator reads 0.395 against a null of 0.575 and the manuscript 1.13. The numbers are in §1.8, the withdrawal is in §5.2, the disagreement is closed in §6.15. |
| §1.8 | no paragraph on the generator arm; the section stopped at the lift profile | wave 18 | New paragraph: 0.970 raw against a 0.575 null, excess 0.395, 8.0 standard errors above its own floor and never at one; the 0.59 was an excess (0.594 above 0.445) read as a floor; ratio survives at 2.86, gap falls 1.085 to 0.735 bits and holds at every rung 2.43 to 2.93; every real corpus carries 2.00 to 8.49 times its own generator (median 5.85); the manuscript is rank 2 of 25 at z −1.70; its generator keeps 35.0% of its excess against a real median of 17.1%, a larger share than 23 of the 24; seed width 0.330 to 0.519; the surviving difference is in kind (0.484 related against 0.395 unrelated for the generator, 0.890 against 1.130 for the manuscript); and the limit, that the generator scored on the manuscript is built from the manuscript's own laws, so the arm compares a model fitted to its target with models fitted to other texts. Source: `wave18/rulegen §2-§6`. |
| §5.2 | row "Wave 12, §8 verdict row 4: the form generator sits at the shuffle floor, 0.59 against the manuscript's 1.68", whose "what killed it" cell said the arm had not been re-measured | wave 18 | The arm has been re-measured and the row now carries the outcome: 0.395 against a 0.575 null, 8.0 standard errors above its floor, the 0.59 an excess read as a floor; the ratio survives at 2.86 with the gap at 0.735 bits, and the arm does not separate the manuscript from a real text. Source: `wave18/rulegen §2-§4`; `data/e01_reproduce.json`, `data/e02_chain.json`, `data/e03_cross.json`. |
| §6.15 | the disagreement ended at wave 17's correction of the 1.68, leaving the 0.59 as an unexamined half | wave 18 | Extended with a second paragraph: the generator half is closed by wave 18, wave 12's sentence is wrong on both numbers and wrong in what it called a floor, and the arm cannot carry an inference about the manuscript. Adds a lesson: a floor is a null, not the smaller of two excesses, and a null fitted to the text it is scored on flatters that text. |
| §8 item 1 | "Re-measure the rule generator with the exact expectation. Until that is done the last generator comparison ... is withdrawn, and 0.59 against 1.68 must not be quoted." | wave 18 | Removed. The list renumbers and leads with the 1.06 to 1.20 residual of the section-fitted model. |

### 4.3 Notes for whoever pushes this

1. **The title and the second paragraph were bumped by the push.** The lane left the document
   headed "after wave 17" and its second paragraph saying it was rewritten in full after wave
   17, and flagged that retitling was a branch decision. It was taken: the heading now reads
   "after wave 18" and the paragraph says it was rewritten in full after wave 17 and updated
   after wave 18, which closed the rule generator arm. That is the only edit made outside the
   blocks listed in 4.1 and 4.2.
2. **Nothing else was touched.** The wave 18 numbers appear in four places, §1.8, §5.2, §6.15 and
   the renumbered §4 and §8, and nowhere else. §2's falsified row for the distributional signal,
   §3.2's described-not-explained row and §1.8's ladder are wave 17's and stand unchanged: wave 18
   did not re-measure the manuscript arm.
3. **Every number is quoted from a wave 18 data file**, not derived here: `data/e01_reproduce.json`
   (0.970, 0.575, 0.395, 8.0 standard errors, 1.130, ratio 2.86, gap 0.735), `data/e02_chain.json`
   (the rung ladder and the 2.43 to 2.93 ratio band), `data/e03_cross.json` (2.00 to 8.49, median
   5.85, rank 2 of 25, z −1.70, retention 35.0% against 17.1%), `data/e04_seeds.json` (0.330 to
   0.519) and `data/e05_controls.json` (0.484, 0.395, 0.890, 1.130).
4. **The wave 18 lane is `labs/instinct/wave18/rulegen/`.** The citation form used here,
   `wave18/rulegen §3-§4`, follows the document's own convention.
