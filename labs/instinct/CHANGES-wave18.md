# CHANGES, wave 18: the rule generator arm, closed

For `labs/instinct/CHANGES.md`. Append as section 4.

Base: branch `Instinct`, head `3003cb91` (lane B's rewrite at `641658f5`, wave 18 lane A at
`3003cb91`). Only the blocks listed below were touched; the rest of the document is byte for byte
as lane B left it. Sentences are identified, not quoted verbatim, so nothing here can drift out
of sync with the source text.

Nothing here is a decipherment.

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
