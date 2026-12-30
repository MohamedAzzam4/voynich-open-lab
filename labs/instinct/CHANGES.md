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

---

## 5. Waves 19 and 20: the residual, the phrase stock, the transcription and the quire item

Base: branch `Instinct`, head `6cc8432f8cbdbe9619ad1a4693f52cac0639bac1`. The document was headed
"after wave 18" and is now headed "after wave 20". Every entry below names the sentence by its
old section and its content, the wave that forced the change, and what the document says now.
Sentences are identified, not quoted verbatim, so nothing here can drift out of sync with the
source text.

Nothing here is a decipherment.

---

### 5.1 Structural changes

| change | forced by |
|---|---|
| Title "after wave 18" becomes "after wave 20", and the second paragraph now says the document was updated after waves 19 and 20, which closed the section-fitted residual, the character-level transcription question, the quire-scale word-length item and the length-position ratio. | waves 19, 20 |
| Four sections added: §1.14 (the residual is the novel-form share, and the breadth is the corpus's), §1.15 (the character level is not a transcription measurement), §1.16 (the phrase stock is the frequency head recombined), §1.17 (quires differ in mean word length; the length-position ratio is a cost of the prefix). | waves 19, 20 |
| §1.11 gains a closing paragraph, the 28-corpus null on the residual, because §1.11 is where the type ratio and its attribution live. | wave 19 |
| §1.12's character-level paragraph gains a scope correction; §1.13's closing paragraph now says the word-length item closed as a bound. | waves 19, 20 |
| §2 gains four rows: the residual as over-production, the transcription explanation, the stock as information beyond the frequency head, and the length-position drop as the table's cost. | waves 19, 20 |
| §3.1's boundary-table row gains the prefix cost; §3.2's phrase-stock row is rewritten, its distributional-residue row is rescoped and its "B's character breadth" row becomes "the manuscript's character breadth"; §3.3 item 4 is rescoped. | waves 19, 20 |
| §4 loses three items (the 1.06 to 1.20 residual, the quire-level word-length hint, the length-position ratio), gains five, and items 4.5 to 4.12 renumber to 4.6 to 4.13. The preamble now says what each wave closed. | waves 19, 20 |
| §5 gains a third table, §5.3, with sixteen rows; the section preamble now names three tables instead of two. | waves 19, 20 |
| §6: fifteen disagreements become nineteen. 6.13 and 6.14 gain closing paragraphs, and 6.16 to 6.19 are new. | waves 19, 20 |
| §8: seven items become eight. Items 1 to 5 are replaced, Currier A and the non-EVA witness are kept as 6 and 7 with the EVA item narrowed, and the language-test warning is kept as 8. | waves 19, 20 |
| Appendix A gains two rows (waves 19 and 20). Appendix B gains three statistics: novel-form share, next-glyph breadth, absorbed share. | waves 19, 20 |
| §0, §7 and the appendices' existing rows are untouched. | none |

---

### 5.2 Sentences removed, corrected, narrowed or reattributed

| old section | the sentence, identified | forced by | what it says now |
|---|---|---|---|
| §1.8 | "82% of it sits on pairs of the 70 words wave 13 already carries as its phrase stock ... The stock is where the signal is located, not what it means" | wave 19 lane B, §8 and §10 | 82% sits on pairs of the corpus's 70 most frequent words, at 88% of the attested mass; the stock's words are 56 of the top 70 and the two slices differ by 0.002 bits at the iid rung and 0.032 at the line rung; the concentration on the head is real (0.32 to 0.60 of the bits in real corpora) and the attribution to the stock adds nothing. Source: `wave19/phrasestock §8`; `data/e07_decomp.json`. |
| §1.11 | the closing paragraph, which ended at the section-fitted band B 1.11, S 1.14, H 1.06, T 1.20 | wave 19 lane A, §3 and §4 | Extended: the same protocol on 28 real corpora gives 1.24 to 3.13 (mean 1.75), the manuscript's sections 1.05 to 1.26, no real corpus at or below B, S or H, and the manuscript's ratio the smallest of 29 objects; at a matched held-out inventory the real range is 1.82 to 2.82 against B's 1.11 and H's 1.05. Source: `wave19/residual §3-§4`; `data/e03_real.json`, `tables/t04_matched.csv`. |
| §1.12 | "B's next-glyph breadth ... outside at both orders ... neither alone identifies a cause" | wave 19 lane A, §5 and §9 | Every number kept, plus the scope correction: all five sections are outside every real corpus, C is the extreme at 1.53 and B only third, so the sentence is about the manuscript's character grammar and not about section B. |
| §1.13 | "It does not survive the quire null ... so it is a hint about quire-level register and not a result" | wave 20 lane B, §5 and §9 | The quire null's numbers stand; the item closed as a bound: quires differ in level (0.397 of the page variance against 0.099 expected, F 6.01) and no page-scale serial process in mean word length is demonstrated, with one above about 0.16 excluded. |
| new §1.14 | no section | wave 19 lane A, §5 to §8 | The residual is the novel-form share, 0.17 to 0.33 against 0.42 to 0.77, predicted by the generated type count at R² 0.825; the breadth belongs to the corpus (C 1.527, B 1.608, T 1.818, S 1.839, H 1.878 against a real 2.332 to 2.778); the two move in opposite directions across real texts at R² 0.645, slope −3.30, Spearman −0.87; the alphabet control moves neither; eight streams fitted at B's budgets give 0.841 to 0.855 types per token inside the real range and 1.835 to 1.867 bits of breadth outside it. Source: `wave19/residual §5-§8`; `data/e01_sections.json`, `data/e03_real.json`, `data/e04_alphabet.json`. |
| new §1.15 | no section | wave 20 lane A, §2 to §6 | The merge is a matched operation: EVA's six rules absorb 9.42% of B's symbol positions and the mass-matched count over the 28 corpora is 3 to 7 (mean 5.1); merging raises the manuscript's breadth 1.608 to 1.699 on B and the real corpora's by 0.041 to 0.121 (mean 0.088); the gap is 0.931 bits before and 0.935 after; the slope is 0.80 bits per unit of absorbed share across the 28 and 0.96 in the manuscript; no merge count reaches the manuscript's pair, and the mirror sweep needs twelve to sixteen merges absorbing 39 to 44%. Plus the two corrections: the branch measures EVA letters (B's inventory 21 letters, 27 glyphs after the six rules, mean word length 5.00 to 4.53) and its map has no `ct` (0.006 bits); and the estimator's own control, breadth climbing 0.146 to 0.331 bits per decade in every real corpus and flat in B at 0.015. Source: `wave20/transcription §2-§6`; `data/e01_degree.json`, `data/e07_estimator.json`. |
| new §1.16 | no section | wave 19 lane B, §2 to §9 | The 70 words are 56 of the corpus's top 70, cover 40.7% of tokens, median rank 35.5, 34 stem families; glyph profile the top 70's to within 0.01; 86.7% interior and the most depleted of 26 at line starts; not a closed class, right-neighbour entropy 0.043 bits below its frequency prediction inside a real −0.075 to +0.162; identical on both transcriptions. Control: six of nine measures inside the real range, three outside (median component rank 35.5 against 155 to 673.5, size 110 types from 70 words against 107 to 1,790 from 182 to 1,010, third-word fixity 0.382 against 0.484 to 0.746). Frequency alone gives 7 to 18 repeated types from 15 to 28 words and at most 1 of the 110; I(w1;w3\|w2) reads 0.0045 bits against a real 0.0071 to 0.399 and an i.i.d. floor of 0.0003. Source: `wave19/phrasestock §2-§9`; `data/e01_anatomy.json`, `data/e02_control.json`, `data/e05_it2a.json`. |
| new §1.17 | no section | wave 20 lane B, §2 to §7 | Quires differ in mean word length: 0.397 of the page variance between quires (0.381 on IT2a) against 0.099 expected, F 6.01 and 5.63, and 0.266 and 0.173 of the within-section variance still between quires. The within-quire positive is quire M alone, which is all of section B; the wider sixteen-quire design gives 0.488 and 0.426 pooled and 0.020 and 0.046 on its labelled pages; power needs 0.35 and 0.26 for 80%, and the bound is 0.16. The length-position ratio is 1.664 on ZL3b and 1.524 on IT2a; the six form-table arms run 1.202 to 1.251 with F2 at 1.234; the prefix costs 0.39 and 0.47 where substitution at the same MI costs 0.05 and 0.05; the oracle collapses to 1.056. Source: `wave20/wordlength §2-§7`; `data/e01_instrument.json`, `data/e02_wider.json`, `data/e03_within.json`, `data/e04_ratio.json`. |
| §2 | no row for the residual, the transcription, the stock's content or the length-position cost | waves 19, 20 | Four rows added, each with the measurement that kills the hypothesis. |
| §3.1 | the boundary-table row's predictions column, which ended at the two- and three-glyph context result | wave 20 lane B, §7 | Extended: the length-position ratio the prefixed arms pay, 1.213 against the corpus's 1.664, is the prefix's cost and not the table's, since substitution at the same in-line MI of 0.21 reads 1.553. |
| §3.2 | row "The phrase stock's content ... any process starting from frequencies. The stock is second-order information and must be carried" | wave 19 lane B, §10 | Rewritten: the content is the frequency head recombined, with the second-order excess the lowest of 26; what is unexplained is the stock's smallness and head-boundedness (110 types from 70 words against 107 to 1,790 from 182 to 1,010; fixity 0.382 against 0.484 to 0.746). |
| §3.2 | row "The distributional residue ... 82% of it on the phrase stock's 70 words" | wave 19 lane B, §8 | Rescoped: 82% on pairs of the corpus's 70 most frequent words, which are 56 of the stock's 70, citing `wave19/phrasestock §8` and `data/e07_decomp.json`. |
| §3.2 | row "B's character breadth" | waves 19, 20 | Becomes "The manuscript's character breadth": 1.53 to 1.88 at order four across the five sections and 0.82 to 0.88 at order one, outside every real corpus and not section B's, since C is the extreme at 1.53; and not the transcription, since the merge is matched at +0.09 bits on both sides. |
| §3.3 | item 4, "B's register or B's grammar ... the character measure says B is outside every real text" | wave 19 lane A, §5 | Rescoped: the character measure is not B's at all, since every section is outside every real corpus, so it is a fact about the manuscript's character grammar and does not say why either. |
| §4 | items 4.1, 4.2 and 4.4: the 1.06 to 1.20 residual, the quire-level word-length hint, the length-position ratio | waves 19, 20 | Removed as closed. §4.1 is now a generator that holds both the ratio and the onset condition, §4.2 what produces a saturated form space, §4.3 the stock's size and head-boundedness, §4.4 the breadth estimator's behaviour with sample size, §4.5 B's head concentration across the five sections. |
| §4 | item 4.3, the phrase stock's content, with the 240-against-35.5 chain ratio and "the stock is information a process must hold" | wave 19 lane B, §9 and §10 | Narrowed and renumbered to §4.3: the content question is answered as the frequency head recombined; what is left open is the stock's size and head-boundedness. The chain ratio is withdrawn as a headline because an i.i.d. text reads 17 to 33 on it. |
| §4 | items 4.5 to 4.12 | waves 19, 20 | Renumbered 4.6 to 4.13, unchanged in content. The preamble says what each wave closed and that everything from 4.6 down is carried, not restated. |
| §5.3 | no table | waves 19, 20 | Sixteen rows, one per correction, in the §5.2 format. |
| §6 | "Fifteen disagreements are on the record" | waves 19, 20 | Nineteen. |
| §6.13 | the type-count disagreement, which ended with waves 15 and 16 | wave 19 lane A, §3 and §9 | Extended: the one part still standing, the residual as the character model's over-production, is closed by the 28-corpus null, and the inventory item is closed on both halves with the novel-form share in its place. |
| §6.14 | B's attribution, which ended with wave 16's fit | wave 19 lane A, §9 | Extended: wave 19 re-read the pooled number rather than withdrawing it, since the pooled arm on 25 real corpora gives 1.20 to 3.10 and five are at or below B's 1.52. |
| §6.16 | no entry | waves 19, 20 | The character level: wave 17's numbers stand, its subject was wrong, and the transcription is not the explanation. Lesson: a scope is a claim and needs the same measurement as the number. |
| §6.17 | no entry | wave 19 | The phrase stock: wave 13's "information a process must hold" and wave 17's 82 per cent both withdrawn, wave 19 stands. Lesson: a statistic a sparse count inflates can look like structure for a whole wave, and the fix is a null that keeps the conditionals. |
| §6.18 | no entry | wave 20 | The length-position ratio: 1.2344 is F2's and 1.20 is S4's, and the drop is the prefix's. Lesson: quoting a family's floor as the family understates the headline arm, and a cost that survives as a number can still be wrong as an attribution. |
| §6.19 | no entry | wave 20 | The quire null: it was buying a real level fact, the design could not have seen a 0.2 process, and the item closes as a bound of 0.16. Lesson: a null that fails to reject is not evidence for the alternative, and power belongs beside the null. |
| §8 items 1 and 2 | "Explain the 1.06 to 1.20 residual of the section-fitted model"; "Test the page's mean word length at the quire scale" | waves 19, 20 | Replaced by the saturated form space (§4.2) and the generator that holds both the ratio and the onset condition (§4.1). |
| §8 item 3 | "Attack the phrase stock's content ... any account has to produce the material, not the count" | wave 19 | Replaced: attack the stock's size and head-boundedness, since the content question is answered. |
| §8 item 4 | "Recover the length-position ratio under the form table ... no arm has both" | wave 20 | Replaced by the breadth estimator's sample-size sweep (§4.4). The ratio item's replacement lives in §4.1. |
| §8 | no item for B's head concentration; items 5 to 7 kept | waves 17, 20 | One item added (§4.5), Currier A and the non-EVA witness kept as items 6 and 7, the language-test warning kept as item 8. The EVA item now says it is narrower than it was, because the character level has been tested against the merge. |
| Appendix A | rows to wave 17 | waves 19, 20 | Two rows added, one per wave. |
| Appendix B | the statistics to lift | waves 19, 20 | Three added: novel-form share, next-glyph breadth, absorbed share. |

---

### 5.3 Notes for whoever pushes this

1. **"Narrowed" against "withdrawn", in three places.** The brief calls wave 19 lane A's move on
   wave 17's character sentence a narrowing from section B to the whole corpus; the lane's own
   word is that the sentence is withdrawn *as scoped to B* and that every number in it stands.
   The document says the same thing in its own voice: the numbers are wave 17's, the subject is
   the corpus's, and §5.3 records it as a scope withdrawal. Wave 19 lane B likewise says
   "narrowed" of wave 13's "information a process must hold", and §5.3 follows the lane, because
   the count sentence is still true of every corpus and only false as a discriminator. Where a
   lane withdrew outright (the residual as over-production, the 1.20 as the family's value) the
   document withdraws outright.
2. **The 1.2344 against 1.20 is settled in favour of the data file.** Wave 14's prose quoted the
   family's floor as if it were every arm; F2's own value is 1.2344 and the six arms run 1.202 to
   1.251. The document's §1.17, §3.1 and §5.3 all give the range and F2, and §6.18 carries the
   lesson. Wave 14's JSON was not edited, because it records what wave 14 measured.
3. **Two medians, not a disagreement.** Wave 13 quotes the stock's median component rank as 9 and
   wave 19 quotes 35.5. They are different denominators and wave 19 says so: 9 is
   occurrence-weighted over the 330 component slots, where 54.8% of slots are top-10 words, and
   35.5 is over the 70 distinct words, because fourteen of them sit at ranks 71 to 313. The
   document gives both in §1.16 and §3.2 rather than choosing, and the open item in §4.3 quotes
   the distinct-word median because that is the one the 28-corpus control compares.

4. **One number the branch had not been quoting.** The corpus's own length-position ratio is
   1.524 on IT2a against 1.664 on ZL3b, a third of the gap the item was about. It is in
   `wave14/boundary/data/e06_it2a.json` and no lane's prose had mentioned it; §1.17 and §5.3 now
   give both.
5. **§0.4 is one null short and was left alone.** Wave 19's second-order statistic uses a null
   that permutes the outer words inside each middle word's own group, which is a sixth
   construction and not one of the five §0.4 lists. §0 was outside the blocks this wave was asked
   to change, so it still says five; the next wave should add the sixth rather than let the count
   drift.
6. **Every number is quoted from a wave 19 or wave 20 lane README or its data file**, not derived
   here. Spot-checked against the files: the 28-corpus ratio range and mean (`1.23731` to
   `3.13263`, mean 1.75062) and the novel-share range (`0.41664` to `0.76957`) in
   `wave19/residual/data/e03_real.json`; section B's held-out breadth `1.60849` at alphabet 21 and
   mean word length `4.99664` in `wave19/residual/data/e01_sections.json` and
   `wave20/transcription/data/e01_degree.json`; the six arms' ratios in
   `wave20/wordlength/data/e04_ratio.json`; and B's 0.397 quire variance share in
   `wave20/wordlength/data/e01_instrument.json`.
7. **Length.** The document is about 20,150 words against 15,086. The growth is four waves of results
   and a sixteen-row ledger. Cutting §5.1 (the pre-wave-14 ledger, 1,405 words, which duplicates
   the waves' own READMEs) takes it to about 18,700; cutting §5.1 and §6.1 to 6.10 (1,183 words, kept
   only because the branch keeps its correction trail) takes it to about 17,500; adding Appendix A
   (283 words) to that takes it to about 17,200. None of those should be removed from the branch, only
   from this file.

---

## 6. Wave 21: the two facts become one fitted grammar

Base: branch `Instinct`, head `dbd2cc751b54f1e6475fc3c783e962d943626763`. The document was headed
"after wave 20" and is now headed "after wave 21". Every entry below names the sentence by its old
section and its content, the wave that forced the change, and what the document says now.
Sentences are identified, not quoted verbatim, so nothing here can drift out of sync with the
source text.

Nothing here is a decipherment.

---

### 6.1 Structural changes

| change | forced by |
|---|---|
| Title "after wave 20" becomes "after wave 21", and the second paragraph now says the document was updated after wave 21, which folded the branch's two remaining facts into one fitted grammar and left the open list a residual and a one-parameter test. | wave 21 |
| New §1.18: the two remaining facts are two readings of one fitted grammar, and the form space is not exhausted. It carries the headroom regression, the manuscript's headrooms, the residual, type discovery, the eight candidates on fifteen measurements, what the pair constrains, and the nine-glyph bound. | wave 21 |
| §1.4 gains a row: the `-m` law at a B-sized object, 0.983 on 59 tokens against the corpus-wide 0.808. | wave 21 |
| §1.12's character-level paragraph: the order-one value stops being quoted as a conditional entropy and is given normalised. | wave 21 |
| §1.14's opening and its "two facts, not one" paragraph are rescoped: the R² 0.645 stands and the reading goes. | wave 21 |
| §2 gains three rows: the novel share as a property of the form space, the saturated space as an exhausted space, and a form-space process that reaches both facts while keeping the profile. | wave 21 |
| §3.2's character-breadth row is rewritten around the headroom, and a row is added for the headroom residual. | wave 21 |
| §4: item 4.2, what produces a saturated form space, is replaced by two items, 4.2 the headroom residual and 4.3 the fifteen-at-once test; items 4.3 to 4.13 renumber to 4.4 to 4.14; the preamble says what wave 21 replaced. | wave 21 |
| §5 gains a fourth table, §5.4, with five rows; the section preamble now names four tables instead of three. | wave 21 |
| §6: nineteen disagreements become twenty-three, and 6.20 to 6.23 are new. | wave 21 |
| §8: eight items become nine. The old item 1 is removed, two items are inserted at the top, and the old items 2 to 8 become 3 to 9. | wave 21 |
| Appendix A gains one row (wave 21). Appendix B gains two statistics: headroom and type-discovery slope. | wave 21 |
| §0, §7, §5.1 to §5.3 and the appendices' existing rows are untouched. | none |

---

### 6.2 Sentences removed, corrected, narrowed or reattributed

| old section | the sentence, identified | forced by | what it says now |
|---|---|---|---|
| §1.14 | "Wave 19 ran both through the same instrument and they are two facts, not one", and "They are not one phenomenon because across real texts they move in opposite directions ... which no monotone extension of the real relation reaches" | wave 21 lane A, §3 and §9 | Rescoped: wave 19 read them as two facts, wave 21 finds them two readings of one fitted grammar at R² 0.876 on a headroom that includes the inventory. The R² 0.645, slope −3.30 and Spearman −0.87 stand as measured and are withdrawn as the reading, and the manuscript's position is the floor of a relation rather than outside a monotone extension of it. Source: `wave21/saturation §3, §9`; `data/e02_decompose.json`. |
| §1.12 | "B's next-glyph breadth is 1.63 bits at order four and 0.83 at order one, against 2.33 to 2.88 and 1.09 to 1.19 in every real corpus" | wave 21 lane A, §9 | Order four kept. Order one: the estimator mixes 0.2 of the probability mass, so 0.83 is not a conditional entropy; the branch quotes it normalised at 1.78 against 3.09 to 3.61, and every comparison drawn at order one stands. Source: `tables/t01_reference.csv`, columns `breadth1.heldout.breadth` and `breadth1_norm.heldout.breadth`. |
| new §1.18 | no section | wave 21 lane A, §2 to §9 | The novel share is predicted by breadth times mean length minus log2 of the inventory at R² 0.876 across 33 objects, against 0.665 for breadth alone, 0.816 for breadth times length and 0.133 for the inventory; the manuscript's headrooms are B −2.42, S −1.98, H −1.24, T −0.73 against a real −0.87 to +5.29 with `english_prayer` and `hebrew` the only negatives; every section sits 0.07 to 0.10 of token share below the line; type discovery gives B 0.673 inside the real 0.489 to 0.953; eight candidates on fifteen measurements, two in the corner and neither usable; the pair constrains branching, the length tail and the inventory, not the space; the nine-glyph bound closes the gap at one parameter and is added to the line machine. Source: `wave21/saturation §2-§9`; `data/e0*.json`, `tables/t0*.csv`. |
| §2 | no rows for the novel share's origin, the exhausted space or the candidate set | wave 21 lane A, §3, §5, §6, §8 | Three rows added, each with the measurement that kills the hypothesis. |
| §3.2 | row "The manuscript's character breadth ... how a text with an ordinary word-level profile has an unordinary character-level one. Not the transcription" | wave 21 lane A, §3 to §8 | Rewritten: the description keeps the breadth and adds the order-one caveat, the headroom that predicts the novel share at R² 0.876, and the three properties the pair constrains. What is missing is the identity of the process, with the transcription and an exhausted space both excluded and the residual named. |
| §3.2 | no row for the residual | wave 21 lane A, §3 and §5 | New row: every section 0.07 to 0.10 of token share below the line, in the direction of more saturation than the grammar's reach predicts, where the two negative real corpora sit above it; every arm that supplies it breaks something else. |
| §4 | item 4.2, "What produces a saturated form space", with "the two numbers move in opposite directions across real texts, so no monotone extension of the real relation reaches the manuscript's pair, and the branch has no candidate mechanism" | wave 21 lane A, §3 to §8 | Replaced by 4.2, the headroom residual, 0.07 to 0.10 of token share with its direction, and 4.3, whether the nine-glyph bound holds the battery at once, which scores 11 of 15 and is now a one-parameter sweep. Source: `wave21/saturation §3, §5, §7`; `data/e06_constraint.json`, `tables/t04_sweeps.csv`, `tables/t05_verdict.csv`. |
| §4 | items 4.3 to 4.13 | wave 21 | Renumbered 4.4 to 4.14, unchanged in content. The preamble says wave 21 replaced the largest item with two narrower ones and that items 4.1 to 4.6 are what the recent waves left. |
| §4.5 | the breadth estimator's item, which ended at "which is what a bounded grammar predicts" | wave 21 | Extended: type discovery reads 0.673, a real text's, so the flat breadth and the open form space disagree, and which of the two instruments is measuring the grammar is open (§1.18). Source: `tables/t01_reference.csv`. |
| §5.4 | no table | wave 21 lane A, §9 | Five rows, one per correction: wave 19's separation sentence, wave 17's order-one figure, wave 17's "outside every real corpus", wave 15's length control, and the `-m` law's denominator at B's size. |
| §6 | "Nineteen disagreements are on the record" | wave 21 | Twenty-three. |
| §6.20 | no entry | wave 21 lane A, §3 and §9 | The two facts: wave 19's numbers stand, its interpretation does not, and the relation it measured is confounded by inventory size. Lesson: a two-variable relation can order its objects correctly and still be the wrong relation. |
| §6.21 | no entry | wave 21 lane A, §9 | The order-one breadth: 0.83 is not a conditional entropy and is about 2.3 bits low; the label is withdrawn and every comparison stands. Lesson: a number can be right for every comparison it was used in and still be the wrong name for what it measures. |
| §6.22 | no entry | wave 21 lane A, §9 | "Outside every real corpus": true of breadth, false of predictability, with B and S below the real minimum of held-out cross-entropy and H and T inside it. Lesson: a narrow grammar is a claim about the model's distribution, and predictability is a different measurement. |
| §6.23 | no entry | wave 21 lane A, §7 and §9 | The length control: `gen_len_controlled` never passes the sandhi table, so the arm is S2 minus its boundary term, at an in-line MI of 0.023 against S2's 0.238. Lesson: an arm is named for what its author changed, and the name is a hypothesis about what the code does. |
| §8 item 1 | "Explain the saturated form space ... what kind of generator leaves a form space saturated in this way?" | wave 21 | Removed as posed: the question is answered to a residual and a one-parameter test. Replaced by two items, the fifteen-at-once test (§4.3) and the headroom residual (§4.2). |
| §8 items 2 to 8 | the generator that holds the ratio and the onset, the stock's size, the estimator's sweep, B's head concentration, Currier A, the non-EVA witness, the language-test warning | wave 21 | Renumbered 3 to 9. The estimator item gains wave 21's second instrument, type discovery at 0.673 inside the real range. The cross-references follow the §4 renumbering: the stock to 4.4, the estimator to 4.5, B's head concentration to 4.6, Currier A to 4.12, the non-EVA witness to 4.8. |
| Appendix A | rows to wave 20 | wave 21 | One row added. |
| Appendix B | the statistics to lift | wave 21 | Two added: headroom, type-discovery slope. |

---

### 6.3 Notes for whoever pushes this

1. **Three places where wave 21's prose and its own data disagree, and the document follows the
   data**, as §0's rule requires. First, "the four most negative headrooms": section T reads
   −0.73, which is above `english_prayer` at −0.87, so three of the four sections are below every
   real corpus and T sits between the two negatives and the rest. Second, "B alone is outside on
   predictability": section S reads 1.843 on held-out cross-entropy against a real minimum of
   1.895, so two sections are below it, B and S, and H and T are inside the range. Third, the
   lane's §11 limits call `arabic` the only negative real headroom, while `arabic` reads +0.09 and
   the negatives are `english_prayer` and `hebrew`, as the lane's §3 says. §1.18, §5.4 and §6.22
   give the readings the tables support.
2. **S2's pass count is 12 of 15, not 13.** The wave summary says "S2 scores highest at thirteen
   of fifteen", and the lane's own verdict table gives S2 12 and its length-controlled form 13.
   The lane report is the source and the wave summary is the digest, so §1.18 and §4.3 give 12 for
   S2 and 13 for `s2_lenctrl`. The summary's sentence also collapses the two arms.
3. **The headroom is not a mechanism and is not presented as one.** It is a regression with an
   intercept of 0.451 and one predictor built from three measured quantities, and the lane says so
   in its own judgement calls. §1.18, §3.2 and Appendix B repeat the caveat, and the residual is
   carried as the limit rather than absorbed into the claim.
4. **One citation in the lane does not resolve.** `wave21/saturation §9` cites
   `tables/t01_reference.csv` columns `line.m_law` and `line.m_tokens`; the second column does not
   exist in that file. The document cites `line.m_law` and the lane's §9 for the 59 tokens and 58
   line-final, and §5.4 records the correction.
5. **The residual's magnitude is not unique to the manuscript.** The lane reports that every
   section sits 0.07 to 0.10 below the line and that the two negative real corpora sit above it,
   which is what the document says. The same regression's residuals run to −0.106 on `latin_arch`,
   so "below the line" is not by itself a separation; the document does not claim one, and no
   sentence in §1.18 or §4.2 says the manuscript is the furthest below.
6. **Every number is quoted from a wave 21 lane README or its data file**, not derived here.
   Spot-checked against the files: `data/e02_decompose.json` (R² 0.87645, slope 0.07313,
   intercept 0.45122; 0.66528 for breadth; 0.81569 for breadth times length; 0.1326 for the
   inventory; 0.58913 for the long-word share), `data/e06_constraint.json` (the four headrooms,
   `real_lo` −0.86579 and `real_hi` 5.28747, the corner 0.17427 to 0.32702 and 1.60849 to
   1.87791), `tables/t05_verdict.csv` and `data/e05_verdict.json` (the eight pass counts),
   `tables/t04_sweeps.csv` (the bound sweep and the bounded candidates' slopes),
   `tables/t03_arms.csv` (hapax 0.391 and 0.214, page measure 0.857, `-m` law 0.118, 865 types)
   and `tables/t01_reference.csv` (B's row: 1,403 types, mean length 4.9966, breadth 1.6085,
   breadth1_norm 1.7816, `xent4` 1.6874, novel 0.1743, page measure 0.7340, `heaps.beta` 0.6730,
   `line.m_law` 0.9830).
7. **Length.** The document is 23,405 words against 20,129. The growth is one new section of about
   800 words, a five-row ledger, four disagreements and two open items. Nothing was cut, because
   the length question is with the user; the options in the previous note stand if it is reopened.
8. **§0.4 is still one null short**, carried from the wave 19 and 20 note: the sixth construction
   (the outer words permuted inside each middle word's group) is not in the list, and §0 was
   outside this wave's blocks again.

---

## 7. Wave 22: the cap on the fifteen, and the residual as a level shift

Base: branch `Instinct`, head `b80267e4d83a498d9a66b46885cecbe31daab2a0`. The document was headed
"after wave 21" and is now headed "after wave 22". Every entry below names the sentence by its old
section and its content, the wave that forced the change, and what the document says now.
Sentences are identified, not quoted verbatim, so nothing here can drift out of sync with the
source text.

Nothing here is a decipherment.

---

### 7.1 Structural changes

| change | forced by |
|---|---|
| Title "after wave 21" becomes "after wave 22", and the second paragraph now says the document was updated after wave 22, which put the nine-glyph cap on all fifteen measurements at once, replaced that one-parameter test with an answer and a boundary term, and reduced the residual to a level shift shared by every manuscript object. | wave 22 |
| Two sections added: §1.19 (the nine-glyph cap does not hold the fifteen, and its frontier is eleven) and §1.20 (the headroom residual is the relation's form and then a level shift, and B's tilt is B's alone). | waves 22 lane A, 22 lane B |
| §1.12's head-and-tail paragraph gains one sentence pointing at §1.20, where the same shape is measured on all five sections and on the second transcription with a null. | wave 22 lane B |
| §1.18's "one parameter closes the gap" paragraph is corrected in place and its residual paragraph now points at §1.20. | waves 22 lane A, 22 lane B |
| §2 gains three rows: the cap on the fifteen, the residual as a form-space mechanism's to supply, and the residual as B's head concentration. | waves 22 lane A, 22 lane B |
| §3.2's B's-head-concentration row is rewritten five sections wide, with the null, the breadth relation and the generator result; the headroom-residual row is rewritten around the form problem and the level shift. | wave 22 lane B |
| §3.3 gains a fifth item: a curvature in the headroom relation, or a language offset, which 28 objects in seven groups cannot separate. | wave 22 lane B |
| §4: item 4.3 is replaced by the boundary term at B's size, item 4.2 is rewritten as the level shift, item 4.1 gains wave 22's failed repair, item 4.6 (B's head concentration) is removed as answered, items 4.7 to 4.14 renumber to 4.6 to 4.13, and the preamble says what wave 22 answered and what left the list. | wave 22 |
| §5 gains a fifth table, §5.5, with eleven rows; the section preamble now names five tables instead of four. | wave 22 |
| §6: twenty-three disagreements become twenty-five, and 6.24 and 6.25 are new. | wave 22 |
| §8: nine items become eight. Items 1 and 2 are replaced, item 3 gains the joint draw, the B's-head-concentration item is removed as answered, and the remaining items renumber with their cross-references (Currier A to §4.11, the non-EVA witness to §4.7). | wave 22 |
| Appendix A gains one row (wave 22). Appendix B's head-and-tail entry gains the resampling null the tilt is read against. | wave 22 lane B |
| §0, §7, §5.1 to §5.4 and the appendices' other rows are untouched. | none |

---

### 7.2 Sentences removed, corrected, narrowed or reattributed

| old section | the sentence, identified | forced by | what it says now |
|---|---|---|---|
| §1.18 | "**One parameter closes the gap.** Bounding S2 at nine glyphs ... moves its types from 1,600 to 1,443 and its novel share from 0.187 to 0.157" | wave 22 lane A, §8 | The numbers stand and the heading becomes "One parameter closes the form gap, and it does not close the battery": the sentence is true of the type count and the novel share, which is what it was measured on, and on the fifteen it is a trade. Added: the ceiling is thirteen, nine holds twelve in the implementation wave 21 ran and eleven in the one it named, the frontier is eleven, and the top-ten mass and the in-line MI sit outside their bands at every bound. Source: `wave22/combination §8`; `tables/t04_counts.csv`, `tables/t05_frontier.csv`. |
| §1.18 | the paragraph ending "That residual is what §4.2 carries" | wave 22 lane B, §6 | Extended: wave 22 took the residual apart, most of it is the relation's own form, and what survives is a level shift shared by all five manuscript objects (§1.20). |
| new §1.19 | no section | wave 22 lane A, §2 to §9 | The cap on the fifteen: the ceiling is thirteen, nine reads twelve in the deletion and eleven in the redraw, the frontier is bound eleven in the deletion and ten and eleven in the redraw, and no bound reaches the top-ten mass or the in-line MI. The gradient: types 1,578 to 1,328, novel 0.186 to 0.141 crossing B's 0.174 between ten and eleven, doubleton 0.109 to 0.123, breadth 1.585 unbound and 1.555 at seven, top-ten mass 0.262 to 0.280 against a ceiling of 0.249, in-line MI 0.230 to 0.245 against a floor of 0.2716. Attribution: the top-ten mass is the parameter's, since the cap makes it worse as it tightens where wave 15's length control reads 0.230 and passes with a seventh of the band to spare; the in-line MI is the mechanism's, since it moves less than one seed range across the whole grid and reads 0.196 to 0.198 with wave 14's finer table. The two implementations, the doubleton as the one measurement nobody holds, the failed repair of the length control, and the breadth cost at nine as a coin flip. Source: `wave22/combination §2-§9`; `data/e0*.json`, `tables/t0*.csv`. |
| new §1.20 | no section | wave 22 lane B, §2 to §6 | The residual form by form: linear R² 0.8764 and LOO 0.0613 with the manuscript at −0.090, quadratic 0.9516 and 0.0384 at −0.031, cubic 0.9553, free logistic 0.9475 and 0.0405 at −0.034, token-weighted reach 0.5425 at −0.130, headroom plus the long-word share 0.9305 at −0.037, and a manuscript indicator 0.9711. The line's residual is a function of its own predictor at Spearman −0.798 inside the real corpora; the equal and opposite weights are not rejected (F 1.40, p 0.246). Fitted on the real corpora alone every form over-predicts by 0.12 to 0.20, the manuscript's five objects carry 25.2 per cent of the leverage, and what survives is a level shift of 0.12 to 0.15 or 0.09, shared by five objects at a within-manuscript sd of 0.013. The constraint that a residual below the line is not a separation, since real residuals run to −0.106. The tilt on five sections and the second transcription, its null (1.003 ± 0.033, z +12.8 and −15.5), its tracking of breadth at −0.726 and +0.812 per bit, its independence of the residual (R² 0.005), and six generators that do not reach it. Source: `wave22/headroom §2-§6`; `data/e0*.json`, `tables/t0*.csv`. |
| §2 | no rows for the cap on the fifteen, the residual's supply or the residual's identity with B's tilt | waves 22 lane A, 22 lane B | Three rows added, each with the measurement that kills the hypothesis. |
| §3.2 | row "B's head concentration ... 0.68× beyond rank 400 ... what makes a section concentrate its head. It is not phrase copying, not a thin vocabulary, and not data volume" | wave 22 lane B, §4 and §5 | Rewritten: 1.42 / 0.70 with the other four sections at 0.85 / 1.13, 0.81 / 1.11, 0.87 / 1.01 and 0.93 / 1.14 and IT2a's B at 1.50 / 0.69, the resampling null at B's size, the breadth relation at −0.726 and +0.812 per bit, and the generator result: the head half is the fitted lexicon restated and the tail half is reached only by copying B's frequencies. |
| §3.2 | row "The headroom residual ... what makes the text more saturated than its own grammar's reach. Every arm in the set that supplies it breaks the inventory, the profile, the `-m` law or type discovery" | wave 22 lane B, §2, §3 and §6 | Rewritten: most of the shortfall is the relation's own form (quadratic −0.031, long-word share −0.037), and what survives is a level shift of 0.12 to 0.15 fitted on the real corpora alone or 0.09 across all 33, shared to within 0.013, with no covariate. What is missing is what makes one text sit below the relation, and a residual below the line is not by itself a separation since real residuals run to −0.106. |
| §3.3 | four places where the data cannot choose | wave 22 lane B, §8 | Five. The fifth is the curvature in the headroom relation against a language offset, which 28 objects in seven language groups cannot separate. |
| §4.3 | "**Whether the nine-glyph bound holds the battery at once** ... it scores 11 of 15, failing the type count, the breadth band, the top-ten mass and the doubleton band. Whether one parameter set holds all fifteen is now a sweep and not an open search" | wave 22 lane A, §6 to §8 | Answered and replaced by "A boundary term fitted at B's size": the cap does not hold the fifteen at any bound, and the in-line MI is the one measurement in the fifteen with no arm inside its band, at 0.196 to 0.198 against a floor of 0.2716 and B's 0.316. Source: `wave22/combination §6-§8`; `tables/t02_endpoint.csv`, `tables/t05_frontier.csv`. |
| §4.2 | "**The headroom residual.** ... The residual has a direction, which is the whole of what is open" | wave 22 lane B, §2, §3 and §6 | Rewritten as "The level shift under the headroom relation": most of the shortfall is the relation's form, what survives is 0.12 to 0.15 or 0.09 shared by five objects, and what is open is that no measured quantity covaries with it. The constraint on quoting a residual below the line is added. |
| §4.1 | "Whether one coherent generator holds both is untested, and wave 13's word-table machine is where to try it" | wave 22 lane A, §6 | Extended: wave 22 tried the cheapest repair and it fails, since restoring the boundary term raises the in-line MI to 0.247 and collapses the ratio from 1.286 to 0.969, so the item now needs a generator that draws the length and the prefix jointly. |
| §4.6 | "**B's head concentration as a fact about the five sections** ... Whether that is B's or the manuscript's is not measured on the other four sections" | wave 22 lane B, §4 and §6 | Removed as answered: it is B's, measured on all five sections with a null, and the item leaves §4 for §3.2 as described and not explained. Items 4.7 to 4.14 renumber to 4.6 to 4.13, and §5.3's cross-reference follows (the non-EVA item is now §4.7). |
| §5.5 | no table | waves 22 lane A, 22 lane B | Eleven rows, one per correction: the cap as closing the battery, nine as the setting, "rejected and redrawn", the breadth cost at nine, wave 14's 81 per cent, wave 15's length control, "what a form-space mechanism would have to supply", "at the bottom of a real continuum", "0.07 to 0.10 below the line", the cap's open item, and B's head concentration's open item. |
| §6 | "Twenty-three disagreements are on the record" | wave 22 | Twenty-five. |
| §6.24 | no entry | wave 22 lane A, §3 to §8 | The nine-glyph cap: wave 21 scored a parameter on the two facts it was chosen for, wave 22 scored it on the fifteen, and the ceiling is thirteen with two measurements no bound reaches. Lesson: a pass count is a summary of margins that differ by an order of magnitude. |
| §6.25 | no entry | wave 22 lane B, §2, §3 and §6 | The headroom residual: the line's residual is a function of its own predictor, the quadratic halves the manuscript's residual, and what survives is a level shift. Wave 21's R² stands. Lesson: a residual that is a function of its own predictor belongs to the form, and the way to tell is to fit the form without the objects whose position is in question. |
| §8 item 1 | "**Hold all fifteen measurements at once under the nine-glyph bound** ... A one-parameter sweep is all that is left of the branch's largest question" | wave 22 lane A | Replaced: fit a boundary term at B's size (§4.3), the one measurement no arm reaches and no length term moves. |
| §8 item 2 | "**Supply the headroom residual** ... nothing in the set supplies it without breaking the profile" | wave 22 lane B | Replaced: say what the level shift is (§4.2), 0.12 to 0.15 or 0.09 with no covariate. |
| §8 item 3 | "**Build one generator that holds both the length-position ratio and the onset condition**" | wave 22 lane A, §6 | Extended with the joint draw: wave 22's cheap repair collapses the ratio to 0.969. |
| §8 item 6 | "**Measure B's head concentration on the other four sections** ... nothing measured says which" | wave 22 lane B, §4 | Removed as answered, and the remaining items renumber: Currier A becomes 6 (§4.11) and the non-EVA witness 7 (§4.7). |
| Appendix A | rows to wave 21 | wave 22 | One row added. |
| Appendix B | the head-and-tail entry, which ended at "divided by the same share for the corpus" | wave 22 lane B | Extended with the null: resampling the reference unigram at 6,259 tokens gives 1.003 ± 0.033 on the head and 0.999 ± 0.019 on the tail, and that is what a tilt is read against. |

---

### 7.3 Notes for whoever pushes this

1. **The pass count at nine is two numbers and they are not the same run.** Wave 21 scored its
   bounded arm at 11 of 15 on two seeds, with 1,443 types and breadth 1.562; wave 22 re-ran the
   same code at three seeds and reads 12, with 1,499 types and 1.5716. Wave 22's prose says the
   deletion is imported unchanged and the record's numbers reproduced, which is true of the code
   and not of the pass count. The document quotes wave 21's 11 in §1.18's table and wave 22's 12
   in §1.19, and §1.19 says in as many words that the two are not the same measurement. No cause is
   asserted for the difference.
2. **Two tail figures, left unresolved.** Wave 16 and wave 17 record B's tail as 0.68 beyond rank
   400 against a real minimum of 0.61; wave 22's instrument reads 0.70 cumulated beyond rank 400,
   0.68 for ranks 401 to 800, and 0.76 for the real minimum. §1.20 gives both readings and says the
   0.02 is not resolved, because the lane does not reconcile them and both put B below every real
   corpus. Nothing was chosen to make the two agree.
3. **"A sixth" or "a seventh".** Wave 22 lane A's summary says the length control passes the
   top-ten mass "with a sixth of the band to spare" and its §6 says "a seventh". The arithmetic
   settles it: 0.230 against a ceiling of 0.249 on a band of 0.120 to 0.249 is 0.146 of the band's
   width. The document says a seventh.
4. **No withdrawal was softened.** "One parameter closes the gap" is withdrawn as a statement about
   the battery and kept as a statement about the type count and the novel share, which is what the
   lane says; "nine" is withdrawn as the setting and kept as the mechanism's own setting, which is
   also what the lane says; wave 21's description of its own cap is withdrawn outright, because the
   code deletes; and wave 21's "what a form-space mechanism would have to supply" is withdrawn
   outright, because five objects with four different form spaces share the residual. The cap's
   positive results are kept where they are measured, including the type count, the hapax share,
   the page measure and the type-discovery slope.
5. **The redraw arm is wave 22's code, not wave 21's.** The lane writes it because the branch had no
   bounded model; the deletion is wave 21's `c_s2(bound=...)` imported. §1.19, §5.5 and §6.24 all
   say which implementation the record's number came from, and that the arm wave 21 scored is not
   the mechanism wave 21 named.
6. **Every number is quoted from a wave 22 lane README or its data file**, not derived here.
   Spot-checked against the files: `combination/tables/t02_endpoint.csv` (cap9 deletion 1,498.7
   types, breadth 1.5716, in-line MI 0.2445, top-ten 0.2667; redraw 1,497.3, 1.5666, 0.2377,
   0.2686; length control top-ten 0.2302 at margin +0.146; wave 14's table 0.196 and 0.198),
   `tables/t03_gradient.csv` (1,578 at sixteen, 1,328 at seven, 0.280 to 0.262 on the top ten),
   `tables/t04_counts.csv` and `tables/t05_frontier.csv` (the pass counts and the frontier),
   `headroom/tables/t02_forms.csv` (R² and LOO for all nine forms, the manuscript's residual under
   each), `data/e02_form.json` (`real_resid_min` −0.1061, `real_resid_max` 0.0749,
   `man_resid_sd` 0.01298, `hat_man_share` 0.25249, `hat_max` 0.1448, Spearman −0.798 on the real
   corpora and −0.157 on all 33), `headroom/tables/t03_tilt.csv` (B 1.41745 / 0.698843, IT:B
   1.49511 / 0.687871, S 0.849142 / 1.12819, H 0.805064 / 1.1148, T 0.87359 / 1.01393, C 0.93 /
   1.14) and `headroom/tables/t04_mechanism.csv` (1.47728 / 0.906998, 1.56933 / 0.812576, 1.25536 /
   0.89148, 1.41419 / 0.67958, 1.43921 / 0.698308, 0 / 3.3492).
7. **Length.** The document is 28,600 words against 23,405. The growth is two new sections of about
   1,900 words, an eleven-row ledger, two disagreements and the §4 and §8 rework. Nothing was cut,
   because the length question is with the user; the options in the earlier notes stand if it is
   reopened.
8. **§0.4 is still one null short**, carried from the wave 19, 20 and 21 notes: the sixth
   construction (the outer words permuted inside each middle word's group) is not in the list, and
   §0 was outside this wave's blocks again. Wave 22 adds a resampling null for the tilt, which is
   also not in §0.4's list, and it is named where it is used (§1.20, Appendix B) rather than
   counted there.

---

## 8. Wave 23: the boundary term at B's own size, and the seven withdrawals

Base: branch `Instinct`, head `e05f7bb6342b7907faac0d0cd112b849e7c5c8e1`. The document was headed
"after wave 22" and is now headed "after wave 23". Every entry below names the sentence by its old
section and its content, the wave that forced the change, and what the document says now.
Sentences are identified, not quoted verbatim, so nothing here can drift out of sync with the
source text.

Amended twice. At base `87787e8411f0f6a6accd161b25759a600f34c97b`, which pushed this section, to
add the three changes the first pass left out: the Appendix A row, the count of null kinds in §0.4
and its lessons, and a thirteenth method rule. At base `a702319b`, to add the wave 18 row the
appendix was also missing. Those are §8.1's last four rows, §8.2's last two, and notes 8 and 10.

Nothing here is a decipherment.

---

### 8.1 Structural changes

| change | forced by |
|---|---|
| Title "after wave 22" becomes "after wave 23", and the second paragraph now says the document was updated after wave 23, which fitted the boundary term at section B's own size, closed the in-line boundary mutual information at fourteen of fifteen, and found the closing to be a smoothing effect rather than a structural fact about the text. | wave 23 |
| New §1.21 (the in-line boundary MI closes at B's own size, and the closing is smoothing), with a nine-row table and paragraphs on the population quantity, the weight the criterion does not pick, the Dirichlet family, the size control, context width, the fifteen, the assertion against the held-out information, and what does not move. | wave 23 lane A, §2-§8 |
| §1.3's table gains three rows: the boundary term fitted at B's own size, where the floor sits at that size, and context width at that size. The paragraph under the table gains one sentence pointing at §1.21. | wave 23 lane A, §2, §3, §5 |
| §1.18's closing paragraph: "the ceiling is thirteen" becomes "the cap's own ceiling is thirteen", and one sentence is added for wave 23's fourteen. | wave 23 lane A, §7 |
| §1.19's ceiling row now reads thirteen for the cap alone and fourteen once a boundary term fitted at B's size is added, and the paragraph on the six arms says none of them is that arm. | wave 23 lane A, §7 |
| §2 gains six rows: the pairs are too few, the shortfall is the stream's size, wave 14's smoothing family was adequate, context width does not pay at B's size, the ceiling is thirteen, and the closure is identified by the branch's criterion. The existing nine-glyph-cap row is scoped to "the cap's ceiling". | wave 23 lane A, §3-§8 |
| §3.1's boundary form term row gains the B-size arm, the two-glyph result and the Dirichlet family, with wave 23's files named as sources. | wave 23 lane A, §3-§5 |
| §3.2 gains one row: the weight at which the in-line MI closes. | wave 23 lane A, §4, §5, §9 |
| §3.3: five places where the data cannot choose become six, the sixth being a Jelinek-Mercer weight above the likelihood optimum or a Dirichlet prior at it. | wave 23 lane A, §4, §9 |
| §4: the preamble says what wave 23 answered and what replaced it; §4.3 is replaced by an arm that holds all fifteen at once; §4.1 gains wave 23's length-position ratio under the table arms; §4.5 gains the answer for the boundary table. | wave 23 |
| §5 gains a sixth table, §5.6, with seven rows and a closing sentence that nothing in waves 4 to 14 is withdrawn; the section preamble names six tables. Two rows of §5.5 gain pointers to it. | wave 23 lane A, §6, §8 |
| §6: twenty-five disagreements become twenty-seven, and 6.26 and 6.27 are new. 6.24 gains one sentence saying wave 23's fourteen and wave 22's thirteen are not in conflict. | wave 23 |
| §8: eight items become nine. Item 1 is replaced by the arm that holds all fifteen, a new item 2 is the overrule of the closure's weight, items 2 to 8 renumber to 3 to 9, and item 6 gains the boundary table's answer. | wave 23 |
| Appendix A gains two rows: the wave 23 lane, naming `wave23/` and `boundaryfit/data/e0*.json` with `boundaryfit/tables/t0*.csv`, and the wave 18 lane, naming `wave18/rulegen/` with its data and table files and saying that the wave's other lane was the front-document rewrite and has no folder. | wave 23 lane A, §2-§8; wave 18 rulegen |
| §0.4's count of null kinds goes from five to six, with the sixth being a permutation or resampling at the object's own size, and the composition list gains the trigram's middle word. The lessons paragraph goes from two to three. | waves 19, 22, 23 |
| §7 gains a thirteenth rule, that a number which moves with the fit's form or an estimator's setting is quoted with both. | waves 22, 23 |
| The other rows of §5.1 to §5.5 are untouched. | none |

---

### 8.2 Sentences removed, corrected, narrowed or reattributed

| old section | the sentence, identified | forced by | what it says now |
|---|---|---|---|
| §1.18 | "the ceiling is thirteen" in the paragraph withdrawing "one parameter closes the gap" | wave 23 lane A, §7 | "the cap's own ceiling is thirteen", and one sentence added: wave 23 put a boundary term fitted at B's size beside the cap, closed the in-line MI and raised the ceiling to fourteen at the cost of the type count. Source: `wave23/boundaryfit §7`; `tables/t05_counts.csv`. |
| §1.19 | table row "the ceiling on the fifteen: thirteen, reached by six arms" | wave 23 lane A, §7, §8 | Thirteen for the cap alone, fourteen once a boundary term fitted at B's size is added, and the paragraph on the six arms says none of them is that arm. Source: `tables/t05_counts.csv`, `tables/t04_profile.csv`. |
| §1.19 | the paragraph on the six arms, ending "a pass count is a summary and not the verdict" | wave 23 lane A, §7 | Extended with the sentence above; the six arms and their pass counts are unchanged. |
| §2 | no rows for the six wave 23 measurements | wave 23 lane A, §3-§8 | Six rows added, each with the number that kills the hypothesis. |
| §2 | row "The nine-glyph cap holds the fifteen standing measurements at once: the ceiling is thirteen of fifteen at any bound" | wave 23 lane A, §7 | Scoped: "the cap's ceiling is thirteen of fifteen at any bound". Wave 23's fourteen is not the cap's. |
| §3.1 | row "The boundary form term ... two and three glyphs of context add information (0.240, 0.244) but generate less MI" | wave 23 lane A, §3-§5 | Extended: fitted at B's own size at a weight of 0.95 the table generates 0.2748 to 0.2873 against a floor of 0.2716 where the imported one-glyph table read 0.196 to 0.198; two glyphs of context at that size read higher again, 0.2385 against 0.1963; a Dirichlet prior crosses the same floor at a better held-out cross-entropy than the best weight of wave 14's family. Source: `wave23/boundaryfit §3-§5`; `data/e05_lamarms.json`, `data/e06_size.json`. |
| §3.2 | no row for the weight the closure needs | wave 23 lane A, §4, §5, §9 | Row added: the floor is crossed between 0.90, where the table reads 0.2524 and fails, and 0.95, where it reads 0.2786 at a cost of 0.0053 bits per pair; two defensible estimators differ by 0.027 against a 0.02 gap, and what is missing is an estimator whose criterion and assertion agree. |
| §3.3 | "Five places where the data cannot choose" | wave 23 lane A, §4, §9 | Six. The sixth is a Jelinek-Mercer weight above the likelihood optimum or a Dirichlet prior at it: 0.2786 generated against 0.2625, the Dirichlet 0.0136 bits better on held-out cross-entropy with one seed over the floor against two. |
| §4 | the preamble ending "Items 4.1 to 4.5 are what those waves left" | wave 23 | Extended: wave 23 answered §4.3, so the boundary term leaves the list with the ceiling at fourteen, and the item it leaves in its place is which of the type count and the doubleton the record keeps; §4.5 moved from a statement about the stream to a statement about the smoothing. |
| §4.3 | "**A boundary term fitted at B's size.** ... What is open is whether a table fitted at B's size, rather than at the corpus's, closes it" | wave 23 lane A, §7, §8 | Answered and replaced by "**An arm that holds all fifteen at once**": the arm at 0.95 holds fourteen on two seeds and thirteen on the third, the type count is 1,633 against a ceiling of 1,571, the cap at nine buys the types back at 1,520 to 1,577 and opens the doubleton at 0.1048 to 0.1309, and the closure is not settled because it sits at a weight the criterion does not pick. Source: `wave23/boundaryfit §7, §8`; `tables/t04_profile.csv`, `tables/t05_counts.csv`, `data/e07_caps.json`. |
| §4.1 | the paragraph ending "which the branch does not have (§1.19, §5.5)" | wave 23 lane A, §7 | Extended: wave 23's boundary arms pay the same price from the other side, 1.533 at weight 0.95 and 1.651 with the cap at nine, against B's 2.140 and inside the band. |
| §4.5 | "The estimator's sweep is written and partly run" | wave 23 lane A, §6 | Extended: wave 23 answered it for the boundary table and for that table only, since four times the data makes a worse model of B (0.1956 to 0.2108 against 0.2524 to 0.2786). |
| §5.5 | the row replacing wave 14's 81 per cent, which ended "at B's size the finer table does not beat the coarser one" | wave 23 lane A, §5, §6 | Kept as wave 22's record and both halves withdrawn: fitted at B's size the table reads 88 per cent at a weight of 0.95, and two glyphs of context beat one. Pointer to §5.6. |
| §5.5 | the row closing wave 21's open item 2, which replaced it with the boundary term at B's size | wave 23 lane A, §7, §8 | Kept, with a pointer: wave 23 answered that one too, and §4.3 now carries the arm that would hold all fifteen. |
| new §1.21 | no section | wave 23 lane A, §2-§8 | The full result: B's 0.3161 raw and 0.2911 corrected against a floor of 0.2716 that is 93 per cent of the corrected value; the arm at 0.95 reading 0.2748, 0.2873 and 0.2737; the same table at the criterion's weight reading a mean of 0.2524; the Dirichlet family at 2.8176 held-out cross-entropy and 0.2633 asserted; the corpus-fitted table at 0.1956 to 0.2108; two glyphs of context at 0.2470 held-out and 0.2385 generated; and fourteen of fifteen with the type count as the cost. Source: `wave23/boundaryfit §2-§8`; `data/e0*.json`, `tables/t0*.csv`. |
| §5.6 | no table | wave 23 lane A, §8 | Seven rows, one per withdrawal: the ceiling of thirteen becomes fourteen; wave 22's open item 1 is answered and the measurement is not identified; the finer-table claim is scoped to the one-glyph import; the 62 per cent figure is withdrawn as a statement about the fit; the top-ten attribution is widened; wave 14's "mutual information on generated text is a property of the model" stands with its warning scoped to weight 1.00; and the sample size is withdrawn as the reason, since the corpus-fitted table is worse at B's size. Closing sentence: nothing in waves 4 to 14 is withdrawn. |
| §6 | "Twenty-five disagreements are on the record" | wave 23 | Twenty-seven. |
| §6.24 | the paragraph ending "Wave 22 stands." | wave 23 lane A, §7 | One sentence added: wave 23 raised the ceiling to fourteen with a boundary term beside the cap and left the cap's own count where wave 22 put it, so the two numbers are not in conflict and both are current. |
| §6.26 | no entry | wave 23 lane A, §4, §5, §9 | The weight that closes the in-line MI: the criterion peaks at 0.90 and the floor is crossed at 0.95; both numbers stand, neither is withdrawn, and the measurement is recorded as unidentified. The Dirichlet arm shows it is not one family's quirk. Lesson: a closure the fit does not choose is a statement about the estimator until a second family reaches the same place at a better likelihood. |
| §6.27 | no entry | wave 23 lane A, §3, §6 | Context width: wave 14 stands at corpus size, where one glyph was the better arm, and wave 23 stands at B's size, where two are; what is withdrawn is wave 22's inference that the smaller sample is what costs the information. Lesson: an import carries the fitted table and not the fit's context distribution. |
| §8 item 1 | "**Fit a boundary term at B's size** ... whether a table fitted where the protocol is scored, rather than at 23,143 tokens, closes it" | wave 23 lane A, §7, §8 | Replaced by "**Hold all fifteen at once, or say which of the two measurements the record keeps**", with the type count 1,633 against 1,571, the cap at 1,520 to 1,577 opening the doubleton at 0.1048 to 0.1309, and no arm in either wave holding both. |
| §8 | no item for the closure's weight | wave 23 lane A, §4, §9 | New item 2, "**Overrule the weight the in-line closure sits at**", and the remaining items renumber 3 to 9. |
| §8 item 5 | "**Run the breadth estimator's sample-size sweep**" | wave 23 lane A, §6 | Extended: wave 23 answers it for the boundary table and not for the breadth estimator, where four times the data is worse. |
| §0.4 | "The branch now uses five kinds [of null]" | waves 19, 22, 23 | Six kinds. The sixth is a permutation or resampling at the object's own size, which corrects an estimate rather than testing a text: the 1.003 ± 0.033 and 0.999 ± 0.019 that B's head and tail tilt is read against at 6,259 tokens, and the 0.0250 subtracted from B's own in-line MI at 5,514 pairs. The composition list gains the trigram's middle word, in use since wave 19. The paragraph says the count was five until wave 23 and that the construction making it six was in use before the list said so. Source: `wave19/phrasestock §9`; `wave22/headroom §4`; `wave23/boundaryfit §2`. |
| §0.4 | "Two lessons were paid for" | wave 23 lane A, §10 | Three. The third is that a threshold set against a corrected estimate inherits that estimate's own error: the in-line floor of 0.2716 is 93 per cent of B's corrected 0.2911 and the 0.0195 between them is four fifths of the plug-in bias the correction removes. |
| §7 | the rule list ended at twelve | waves 22 lane B, 23 lane A | Rule 13 added: quote the form and the setting with the number, since the residual is 0.031 under the quadratic, 0.037 with the length tail in, 0.090 under the line and 0.12 to 0.20 under a form fitted on the real corpora alone, and the closure is 0.279 at a smoothing weight of 0.95 and 0.2524 at the weight the criterion picks. |

---

### 8.3 Notes for whoever pushes this

1. **The lane's two type-count ranges do not agree, and the document quotes neither.** Wave 23's
   summary says the table arms read "1,606 to 1,655" types against a band ceiling of 1,571; the
   lane's §7 says "1,606 to 1,687". The document quotes the per-arm values from the lane's own
   table instead, 1,633 at weight 0.95, 1,641 at 0.90 and 1,636 for the Dirichlet arm, so the
   disagreement does not enter the text. No cause is asserted for the difference.
2. **Seven withdrawals, and four of them correct wave 22's own prose.** The ceiling of thirteen
   (§5.6 row 1), the finer-table claim at B's size (row 3), the 62 per cent figure (row 4) and the
   attribution of the top-ten mass (row 5) are wave 22 sentences. Row 2 answers wave 22's open item
   rather than correcting a sentence, row 6 scopes wave 14's warning, and row 7 withdraws wave 22's
   named cause rather than a sentence of its prose. That is the count the wave summary reports and
   the document keeps it in that shape.
3. **Nothing was softened.** "The ceiling is thirteen" is kept as the cap's own number and raised
   to fourteen only for the arm that carries the boundary term, which is what the lane says; the
   finer-table sentence is kept as true of the import and withdrawn as a statement about context
   width; the 62 per cent figure is kept as a correct measurement of a table fitted at corpus size
   and withdrawn as a statement about the fit; wave 14's sentence about generated MI is kept and its
   warning scoped. The cap's positive results, the type count, the hapax share, the page measure and
   the type-discovery slope, are untouched.
4. **The closure's weight is the lane's central judgement and the document does not present it as
   settled.** §1.21 gives 0.95 as the weight that crosses the floor with the 0.90 failure beside it,
   §3.2, §3.3, §5.6 and §6.26 all record that the measurement is not identified, §4.3 repeats it,
   and §8 item 2 makes overruling it the branch's second task. A reader who requires the likelihood
   optimum will read the measurement as failing at 0.2524, which is what the lane says.
5. **The 0.027 and the arithmetic.** The lane states that two defensible estimators differ by 0.027
   and the document quotes it. The three-seed means are 0.2786 and 0.2524, a difference of 0.0262,
   and the asserted values at the two weights are 0.2812 and 0.2499, a difference of 0.0313. Either
   figure is larger than the 0.02 gap, so the document keeps the lane's number and the conclusion
   does not depend on which of the three is used.
6. **Every number is quoted from a wave 23 lane README or its data file**, not derived here.
   Spot-checked against the tables: `boundaryfit/tables/t02_smoothing_B.csv` (0.90 held-out MI
   0.2341, cross-entropy 2.8312, asserted 0.2499; 0.95 at 0.2288, 2.8365, 0.2812; 1.00 at −0.0309,
   3.0962, 0.3161), `t02b_width_B.csv` (0.2310 / 2.8343 / 0.1950 at k=1, 0.2470 / 2.8183 / 0.2372
   at k=2), `t04_profile.csv` (in-line MI 0.279, top-ten 0.240, types 1,633, doubleton 0.111,
   length-position 1.533 at weight 0.95), `t05_counts.csv` (14 / 14 / 13 at 0.95, 14 / 13 / 14 at
   cap 9, 14 / 13 / 12 for the Dirichlet), `t06_size.csv` (corpus fit at 2.8702 / 0.1726 / 0.1956
   and 2.8627 / 0.1936 / 0.2108, B fit at 2.8312 / 0.2499 / 0.2524 and 2.8365 / 0.2812 / 0.2786,
   Dirichlet at 2.8176 / 0.2633 / 0.2625), `data/e05_lamarms.json` (0.2748, 0.2873, 0.2737 and
   0.2334, 0.2626, 0.2612), `data/e01_bdiag.json` (0.3161, 0.2911, null 0.0250, z 138.2).
7. **Length.** The document is 32,643 words against 28,600. The growth is the new §1.21 of about
   900 words, six falsified rows, the seven-row ledger, two disagreements, a §4 and §8 rework and
   the pointers in §1.3, §1.18, §1.19, §3.1, §3.2 and §5.5. Nothing was cut, because the length
   question is with the user; the options in the earlier notes stand if it is reopened.
8. **The appendix, §0 and §7, corrected in the second pass.** The wave's blocks were the title and
   opening, §1 to §6 and §8, so the first pass left §0, §7 and the appendices alone and said so.
   The second pass added the wave 23 row to Appendix A and corrected two counts in §0.4, the kinds
   of null (five to six) and the lessons (two to three), and added §7's rule 13. The third pass
   added the wave 18 row, and with it every wave folder on the branch that has a lane now has a row:
   the folders were checked one by one against the table. Appendix A is still short of wave 24,
   whose lane report did not exist at any of these bases, and the row is left for the wave 24 fold
   rather than written against a folder name nothing supports.
9. **One check the lane did not run and the document does not claim.** Wave 14 verified its
   corpus-level statements on IT2a and found the fraction closed the same, 81 against 80 per cent.
   Wave 23 generates on ZL only and does not repeat that check at B's size, so no sentence here says
   the B-size closure holds on the second transcription.

10. **The wave 24 row is the only row still missing, and the reason is that wave 24 has no lane
    report yet.** No `labs/instinct/wave24/` path exists on `Instinct` or on any other branch at
    these bases, so a row naming its folder and files would be an invented path. Wave 24 lane A's
    folder will be `labs/instinct/wave24/singlearm` unless its own report names something else, and
    the row belongs in the wave 24 fold with the rest of that wave's content. The wave 18 row, the
    other gap, is closed: `wave18/rulegen/` is on the branch with `data/e01_reproduce.json` to
    `e06_withdraw.json` and `tables/t01_reproduce.csv` to `t05_controls.csv`, and its second lane,
    the front-document rewrite, has no folder, which the row says rather than inventing a path.

---

## 9. Wave 24: the surface, the ceiling of thirteen, and the doubleton

Base: branch `Instinct`, head `000ca568`. The document was headed "after wave 23" and is now headed
"after wave 24". Every entry below names the sentence by its old section and its content, the wave
that forced the change, and what the document says now. Sentences are identified, not quoted
verbatim, so nothing here can drift out of sync with the source text.

Nothing here is a decipherment.

---

### 9.1 Structural changes

| change | forced by |
|---|---|
| Title "after wave 23" becomes "after wave 24", and the second paragraph now says the document was updated after wave 24, which put the table's weight and the cap's bound on one surface of ninety-nine arms, found that no single arm holds the fifteen, that the ceiling is thirteen once a measurement has to hold on all three seeds, and that the doubleton share is the one measurement no arm holds. | wave 24 |
| New §1.22 (no single arm holds the fifteen, and the doubleton share is the measurement that binds), with a nine-row table and paragraphs on the plateau, the hole, the conflict inside the noise, the recommendation, the type count, what the surface confirms and the weight-1.00 observation. | wave 24 lane A, §2-§9 |
| §1.18's closing sentence no longer says wave 23 raised the ceiling to fourteen; it says wave 23 read fourteen and wave 24 reads thirteen on the all-three-seeds rule, pointing at §1.21, §1.22, §5.6 and §5.7. | wave 24 lane A, §2, §5 |
| §1.19's ceiling row reads thirteen for the cap alone and thirteen for the cap and the table together on the all-three-seeds rule, with fourteen as a per-seed reading; its paragraph on the six arms says wave 24 holds no cell at fourteen. | wave 24 lane A, §2, §5 |
| §1.21's table row for the fifteen names thirteen on the all-three-seeds rule beside the 14 / 14 / 13 seeds, and its closing sentence says the lane's fourteen is a per-seed count that wave 24 re-reads as thirteen. | wave 24 lane A, §2, §5 |
| §2: three rows added (a single arm holds the fifteen, the doubleton is a requirement no arm can meet or has ever met, the two mechanisms want opposite things in every arm) and the ceiling row rewritten to carry both counts and the rule that separates them. | wave 24 lane A, §2-§7 |
| §3.2's doubleton-deficit row gains the surface result, the band's width against the transcription difference, and the re-derivation question as what is missing. | wave 24 lane A, §3, §6 |
| §4: the preamble says what wave 24 answered; §4.3 is replaced by the doubleton's band and whether the record keeps scoring it; §4.1 gains the sentence that no cell of the surface is a generator the branch would defend. | wave 24 |
| §5 gains a seventh table, §5.7, with four rows and a closing sentence that nothing in waves 4 to 16 is withdrawn; the section preamble names seven tables, and §5.6's first row gains a pointer to §5.7. | wave 24 lane A, §7 |
| §6: twenty-seven disagreements become thirty, and 6.28, 6.29 and 6.30 are new. | wave 24 |
| §7 gains rule 14: name the rule a pass count is counted under, and hold a band against the instrument's own replication error before calling a miss a finding. | waves 24 lane A, 22, 23 |
| §8: item 1 is replaced by the doubleton's band and the scoring decision, item 2 gains the weight-1.00 plateau, and items 3 to 9 are unchanged. | wave 24 |
| Appendix A gains the wave 24 row, naming `wave24/` with `armone/data/e0*.json` and `armone/tables/t0*.csv`. | wave 24 lane A, §2-§9 |
| §0, §5.1 to §5.5 and Appendix B are untouched. | none |

---

### 9.2 Sentences removed, corrected, narrowed or reattributed

| old section | the sentence, identified | forced by | what it says now |
|---|---|---|---|
| §1.18 | the sentence added at wave 23, that the boundary term "closed the in-line MI and raised the ceiling to fourteen" | wave 24 lane A, §2, §5 | Wave 23 read fourteen and wave 24 reads thirteen on the rule that a measurement must hold on all three seeds, with the four cross-references. |
| §1.19 | table row "the ceiling on the fifteen: thirteen for the cap alone ... fourteen once a boundary term fitted at B's size is added" | wave 24 lane A, §2, §5 | Thirteen for the cap alone, thirteen for the cap and the table together on the all-three-seeds rule, and fourteen named as a per-seed reading of the same arms. Source: `wave24/armone §2, §5`; `tables/t01_grid.csv`. |
| §1.19 | the paragraph ending "none of the six arms here is that arm" | wave 24 lane A, §2 | Rewritten: wave 23 added the boundary term beside the line machine and read fourteen, wave 24 holds no cell at fourteen, and the ceiling stays thirteen with wave 23's count scoped to a single seed. |
| §1.21 | table row "on the fifteen at weight 0.95: fourteen, fourteen and thirteen on the three seeds" | wave 24 lane A, §5 | The same three numbers, with thirteen named as the all-three-seeds reading and a pointer to §1.22. |
| §1.21 | the closing sentence "the ceiling is fourteen, up from wave 22's thirteen" | wave 24 lane A, §2, §5 | Kept as wave 23's reading, scoped: it is a count that lets a measurement pass on two seeds of three, wave 24 reads thirteen on the all-three-seeds rule, and fourteen is reached on a single seed. |
| §2 | row "The ceiling on the fifteen is thirteen" | wave 24 lane A, §2, §5 | Rewritten: the per-seed ceiling is fourteen and the all-three-seeds ceiling is thirteen, and wave 24's surface of ninety-nine arms reaches fourteen in no cell. |
| §3.2 | row "The doubleton deficit ... confirmed at B's size, where 0.103 is below every real corpus's minimum of 0.106" | wave 24 lane A, §3, §6 | Extended: on wave 24's surface it is the one measurement no arm of thirty-three holds, its band of 0.0143 is narrower than the 0.0095 that separates the two transcriptions of the same pages, and what is missing now includes whether that band survives re-derivation from the branch's own objects. |
| §4 | the preamble ending "the item it leaves in its place is which of the two measurements ... the record should keep" | wave 24 | Extended: wave 24 answered §4.3 in turn, no arm holds the fifteen, the ceiling is thirteen on the all-three-seeds rule, and the doubleton is what stops it, so the item left is the doubleton's band and whether the record keeps scoring it. |
| §4.1 | the paragraph ending "no cell on the surface is a process the branch would defend as a generator" (added at this wave to the generator item) | wave 24 lane A, §9 | New sentence in an existing item: the thirty-three cells are not candidates either, since the table arms are wave 14's mechanism with a weight and the cap is wave 21's parameter. |
| §4.3 | "**An arm that holds all fifteen at once.** ... the closure is not settled either: it sits at a weight the branch's own criterion does not pick" | wave 24 lane A, §3, §6, §7, §9 | Answered and replaced by "**The doubleton's band, and whether the record keeps scoring it**": no cell holds the fifteen, the ceiling is thirteen, the doubleton is held in one cell of thirty-three, and the two questions left are whether its band survives re-derivation and whether the record keeps scoring it. |
| §5.6 | row 1's replacement, "the ceiling is fourteen" | wave 24 lane A, §7 | Kept as wave 23's record, with a pointer: on a per-seed count, which wave 24 scopes to a single seed and re-reads as thirteen (§5.7). |
| §6 | "Twenty-seven disagreements are on the record" | wave 24 | Thirty. |
| new §1.22 | no section | wave 24 lane A, §2-§9 | The surface: thirty-three cells and ninety-nine arm-seeds on two axes; the plateau at thirteen, the eight grid cells that reach it and the summary's count of nine; fifteen reached on one seed in three cells and never twice in one; the doubleton held in one cell against four, sixteen and twenty-seven; the conflict inside the noise with its seed ranges; the recommendation to stop scoring the doubleton with its four reasons; the type count kept and why; the cap's flatness in the bound on the in-line MI; and weight 1.00 holding thirteen at every bound with a held-out information of −0.0309. |
| new §5.7 | no table | wave 24 lane A, §7 | Four rows: wave 23's ceiling scoped to a seed, wave 22's "the doubleton is nobody's" withdrawn as stated and narrowed, wave 23's "opposite things" scoped to the means, and wave 23's "in every arm" withdrawn for bound eight. Closing sentence: nothing in waves 4 to 16 is withdrawn. |
| §6.28 | no entry | wave 24 lane A, §2, §5 | The pass count: fourteen per seed against thirteen on all three, both numbers kept, and the branch's own near-edge rule deciding. Lesson: a pass count is a count under a rule, and a count that lets a measurement pass on one seed of three measures the seed. |
| §6.29 | no entry | wave 24 lane A, §7 | The doubleton: wave 22 and wave 23 said nobody holds it, wave 24 holds it in one cell, so the claim is false as stated and true as narrowed. Lesson: "no arm holds it" is a claim about a surface. |
| §6.30 | no entry | wave 24 lane A, §4, §7 | The opposition: real in the means, smaller than the replication error, and wave 23's sentence survives as a statement about the means. Lesson: two mechanisms measured apart cannot be said to conflict until they share a cell. |
| §7 | the rule list ended at thirteen | waves 24 lane A, 22, 23 | Rule 14 added, on naming the rule a pass count is counted under and holding a band against the instrument's own replication error. |
| §8 item 1 | "**Hold all fifteen at once, or say which of the two measurements the record keeps**" | wave 24 lane A, §6, §7, §9 | Replaced by "**Re-derive the doubleton's band, and decide whether the record keeps scoring it**", with the surface's counts, the band's width against the transcriber and the instrument, and the recommendation recorded as a recommendation. |
| §8 item 2 | the item on overruling the closure's weight | wave 24 lane A, §2 | Extended: the maximum-likelihood table, weight 1.00 with a held-out information of −0.0309, holds thirteen at every bound, so the fifteen are within two of being held by the estimator the criterion rejects. |
| Appendix A | rows to wave 23 | wave 24 | One row added. |

---

### 9.3 Notes for whoever pushes this

1. **The lane's own count of the plateau is nine cells and its enumeration names eight.** Wave 24's
   summary and its §1 both say nine cells hold thirteen on all three seeds, and the list that
   follows is (0.95, 9), (0.95, 14) and every bound from eight to fourteen at weight 1.00, which is
   eight cells of the grid, and `tables/t01_grid.csv` shows `holds` at thirteen in those eight and
   in no others. The ninth is not named. The document names the eight, records that the lane's
   summary counts nine, and asserts no cause for the difference.
2. **Both pass counts are in the document and neither is withdrawn.** Thirteen is the
   all-three-seeds reading, fourteen the per-seed one, and the document says which rule gives which
   wherever the number appears: §1.18, §1.19, §1.21, §2, §4.3, §5.6, §5.7 and §6.28. §5.6's "the
   ceiling is fourteen" is kept as wave 23's record with a pointer, because the withdrawal is of the
   property, not of the reading.
3. **The recommendation to stop scoring the doubleton is recorded as a recommendation.** §1.22 gives
   it with its four reasons and says the measurement stays a description of B; §4.3 makes the
   decision open; §8 item 1 asks for the band to be re-derived before anything is dropped. No
   sentence says the doubleton has been dropped or that the fifteen have become fourteen.
4. **The lane's section 7 is where the four scopings are.** The brief named sections 8 and 9, which
   are the judgement calls and the limits; the withdrawals are §7 and all of §7 was read. The
   judgement calls include the two that matter for the record: the all-three-seeds rule is the
   lane's own, and weight 1.00 is carried as an edge row and not as a candidate.
5. **Every number is quoted from a wave 24 lane README or its data file.** Spot-checked:
   `armone/tables/t01_grid.csv` (0.95 at 9 holds 13 with types −0.02 and doubleton −1.04; 0.95 at 14
   holds 13 with 14/14/13; 1.00 at 8 to 14 all hold 13; `jm100_b8` per-seed 15/13/14),
   `t03_per_measure.csv` (types 4, doubleton 1, in-line MI 16, top-10 27, eight at 33),
   `t02_holds.csv` (the single cell holding the doubleton), `t05_relation.csv` (0.0082 residual,
   0.1146 at the type count's ceiling), `data/e00_instrument.json` (weights' held-out information
   0.2340, 0.2341, 0.2288, 0.2183, −0.0309; B in ZL 0.10335 and in IT2a 0.11286),
   `data/e05_surface.json` (the three single-seed fifteens).
6. **Length.** The document is 36,014 words against 33,002. The growth is §1.22 of about 1,000
   words, three falsified rows, the four-row ledger, three disagreements, rule 14, the §4.3 rewrite
   and the scoping sentences in §1.18, §1.19, §1.21 and §2. Nothing was cut.
7. **Wave 24's open list has five items and the document carries four of them.** The doubleton
   decision is §4.3; the joint generator is §4.1; the level shift is §4.2; B's head concentration
   stays in §3.2 as described and not explained, where wave 22 put it. The fifth, whether any arm
   on the surface is a generator the branch would defend, is answered in the negative by the lane's
   own limits and is recorded in §4.1 rather than opened as an item, since no measurement would
   close it.
8. **§0 and Appendix B were not touched this wave.** §0.4's count of null kinds was corrected at
   wave 23's second pass and no new construction appears in wave 24; the surface uses the same
   nulls and the same bands. Appendix B's entries are unchanged, since the surface introduces no
   statistic that is not already named there.
