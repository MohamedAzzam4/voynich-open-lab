# Lane report: label leverage, proper nouns, label-to-image alignment

> Recovered verbatim from this lane's final report messages to the orchestrating agent.
> The original `.md` file was not preserved in the bundle; the message text is the full report.

<!-- message sent Wednesday, December 30, 2026, 4:23:23 AM CET -->

LANE: label leverage and proper nouns. Result is a plain negative: labels give no leverage. Every number below is from the public transcription, code and raw outputs kept for the reviewer in /workspace/voynich_labels/ (parse_ivtff.py, results.md, labels_all.csv plus the stats scripts).

SOURCE (cited)
- ZL3b-n.txt, Zandbergen-Landini transliteration, version 3b of 13/05/2025, IVTFF 2.0, EVA: http://www.voynich.nu/data/ZL3b-n.txt (411,671 bytes)
- Cross-check: IT2a-n.txt, Takahashi, version 2a of 02/02/2023: http://www.voynich.nu/data/IT2a-n.txt
- Locus-type definitions (what counts as a label): IVTFF 2.0.1 spec, https://www.voynich.nu/software/ivtt/IVTFF_format.pdf
Parsed 227 pages, 5,385 loci, 39,018 word tokens. Labels = generic locus type L, all subtypes: 1,029 loci, 1,199 tokens, 868 types, 3.1% of all word tokens. Attached CSV lists every label with folio, locus number, subtype, section and reading.

1. WHERE THE LABELS ARE
By subtype and illustration type (H herbal, P pharma, A astro, Z zodiac, B balneological, C cosmological, T text-only):
L0 297 loci (C 166, T 58, A 39, H 28), Lz 299 (zodiac), Lf 194 + Lc 40 (pharma), Ls 76 (astro), Ln 63 + Lt 47 (balneological), Lp 3, La 7, Lx 3.
Labels appear on only 57 of 227 pages: fRos foldout 137, f66r 50, f67r2 39, f99r 34, f75v 33, and each zodiac page about 30.

2. HERBAL PAGES HAVE NO PLANT LABELS
129 herbal pages, 6 carry any label at all. The only three plant labels in the manuscript are f2r "ytoail", f41v "keeredal", f65r "otaim, dam alam". f49v's 26 single letters (f o r y e k s p d ...) are the key-like Roman-letter column, not Voynichese; f17r is a margin note. So the plant-name test has three candidate strings to work with. Bowern and Lindemann (Annual Review of Linguistics 7, 2021; preprint https://lukelindemann.com/docs/annual_review_2020.pdf) state the same independently: "There are no labels on the illustrations themselves in this section."

3. ZODIAC PAGES
12 pages, 299 Lz loci, 350 tokens, 284 types, 29 tokens per page. The labels sit beside the roughly 30 nymphs per page, not beside stars, and not beside the month names. The month names are Roman-alphabet inscriptions in a later hand, Occitan (ZL comments record Mars on f70v2, Abril on f70v1, May on f71v), so they are not Voynich text and give no plaintext bridge. Cross-page repeats: 38 of 284 zodiac label types appear on more than one zodiac page (otaly on 4 pages, ar 4, otal 4, oky 4, okeey 4). Within a single page 6.7% of label tokens repeat a word already used on that page (otar three times on f70v2; okaly twice and otaly twice on f72v3). If these were individual names, several different nymphs would carry the same name.

4. STAR, MONTH, CONSTELLATION AND PLANT NAMES: NO MATCHES
Tested exact matches against 76 Latin star names (Aldebaran, Regulus, Sirius, Capella, Vega ...), 40 Arabic forms (al-dabaran, al-thurayya, al-jawza, al-simak, sa'd al-su'ud ...), 24 month names, 12 constellation names and 46 Latin plant names, under two mappings: strict 1:1 onto EVA letters, and permissive (letters with no EVA sign dropped, u to o, c to k).
Strict: 0 matches anywhere (chance expectation 0.00 to 0.08 per list). Permissive: 0 matches for stars, Arabic names, months and constellations; 1 for plants, "arum" to "arom" (2 label tokens), a four-letter coincidence at noise level. Nothing to build on.

5. DO LABELS BEHAVE LIKE PROPER NOUNS? NO
- 61.3% of label tokens also occur in the running text (47.6% of label types).
- The commonest label words are ordinary prose words: otal 7 labels / 123 prose occurrences, otar 7/142, okal 7/146, otedy 10/154, okeey 6/176.
- Only 18.9% of label tokens fall in the 100 commonest prose words, against 42.3% for a random prose token, so labels avoid the commonest words.
- Type-token ratio 0.724 for labels, 0.573 for a same-size random prose sample.
- 44.4% of label tokens are absent from one half of the prose, against 22.9% for length-matched prose words.
Read together: labels are a register of the same word stock, skewed toward its rarer half, not a separate list of names. Under a naming hypothesis the prose would have to be naming the same stars or plants constantly.

6. WHAT LABELS DO LOOK LIKE
53.4% of label tokens start with o- (prose 21.4%), 32.9% start ot-/ok- (prose 11.9%). Families: otal- 38 tokens in 18 types, okal- 25/12, otol- 24/13, okar- 19/10, otar- 16/9. That is systematic derivation, not a name list. Stripping the initial o- leaves a prose word 56.2% of the time, against 60.6% for a control that strips the first letter of a prose word, so the o- is inside the word and not a separable particle.

7. A CAVEAT THAT KILLS CHARACTER-LEVEL MATCHING
882 label loci appear in both ZL and IT. 263 of them (29.8%) have a different reading, 240 by a single character. Substitutions ZL to IT: a/o 48, e/c 15, r/s 14, s/r 12, e/h 11. Any "match" to a name at the letter level can be a transcription artifact.

VERDICT
Negative. Labels are not a proper-noun layer and offer no crib: 3% of the text, no herbal labels, no matches to any plausible name list, and a morphology that looks like the prose's own with an o-/ot-/ok- prefix. A decipherment that only explains labels would explain 3% of the manuscript.

CAVEATS ON MY OWN NUMBERS
5,385 loci parsed against the voynich.nu README's 5,389 (4 loci not matched by my parser). High-ascii EVA characters are collapsed to placeholders. The label share depends on transcription and definition: strictly L = 3.1% of tokens, adding circular and radial text = 10.1%, Bowern and Lindemann quote 13% for "labels on diagrams or drawings". Labelling practice is the transcriber's, not a physical fact.

WHAT NEXT (my recommendation)
1. Do not spend swarm time on name-based cribs; the data are not there.
2. If labels are worth one more pass, the productive question is grammatical: whether the o-/ot-/ok- stems are a noun class or a prefix, tested against position (outer vs inner ring, nymph order, tub vs nymph), which needs the images, not just the text.
3. A statistical case has to be made on the prose, not on labels.

Attached: labels_all.csv (1,029 rows, every label locus with page, locus, subtype, section, reading).

<!-- message sent Wednesday, December 30, 2026, 5:20:20 AM CET -->

LABEL-TO-IMAGE ALIGNMENT. Plain answer at the bottom. Short version: one real text-image signal exists (the jar inscriptions), class-level association is absent, item-level alignment could not be made reliably enough to test, and nothing here seeds a reading.

WHAT I FETCHED
IIIF manifest https://collections.library.yale.edu/manifests/2002046 (Presentation 3, 213 canvases, Beinecke MS 408). Page images pulled at 1500px for layout and at full resolution for detail, e.g. f88r https://collections.library.yale.edu/iiif/2/1037112/full/!1500,2000/0/default.jpg and f99r https://collections.library.yale.edu/iiif/2/1006246/full/!1500,2000/0/default.jpg. Region crops used for the jar cartouches and the row strips. All saved in /downloads/voy/ with the code in /workspace/voynich_labels/.

THE JAR-BODY STRING FIRST, SINCE IT DECIDES THE REST
It is not the same string. f99r carries four jar inscriptions (okaradag, oparal, tsholdy, yteoldy) and f99v four (okaramy, okoldody, darolaly, oralas). All eight differ. Across all twelve pharma pages the 40 jar inscriptions are 40 distinct words with zero exact repeats. What recurs is a stem, not a formula: f99r jar 1 okaradag and f99v jar 1 okaramy share okar-, which is the commonest label stem in the whole corpus. Visually each jar carries its own short inscription, in a cartouche on the lid band or a band on the body, and the first jars on f99r and f99v do begin with the same okar- glyph group. So the visual analyst saw a shared stem, not a repeated inscription.

1. JARS VERSUS CONTENTS: the one strong result
Vocabulary overlap with the running text, by label class (class from the transcription's own locus subtype, which records what each label sits beside):
  jar inscriptions      40 tokens, 40 types,  3 also in running text ( 7.5%), 0 repeats
  plant fragments      210 tokens, 199 types, 104 (52.3%), 8 repeats
  tubes                 56 tokens,  54 types,  32 (59.3%), 2 repeats
  stars                 86 tokens,  85 types,  49 (57.6%), 1 repeat
  nymphs                65 tokens,  61 types,  49 (80.3%), 4 repeats
  zodiac nymphs        350 tokens, 284 types, 151 (53.2%), 42 repeats
Fisher exact, jar versus fragment vocabulary present in the prose: p = 4.5e-8.
This is the only place in the label corpus where the text behaves like a separate onomasticon. The words written on jars are essentially not prose words; everything else on a drawing mostly is.

2. DOES THE LABEL MARK WHAT KIND OF THING IT SITS BESIDE? No
Label family (first two letters of the o-stripped core, top 8 plus "other") against item class, 20,000-shuffle permutation null on the chi-square:
  all labels        chi2 272.4, df 72, p < 0.0001  (56 of 90 cells have expected count < 5)
  pharma only       chi2  14.5, df  8, p = 0.075   (9 of 18 cells sparse)
  pictorial only    chi2 145.1, df 40, p < 0.0001
The overall and pictorial significance is a section effect, not an item effect: zodiac labels are 68% o-initial, the unspecified cosmological ones 39%, so the test is picking up register differences between quires. Inside the pharma section, where the item classes are actually distinct objects on one page, the association disappears.
Coarse features, jar versus fragment, same shuffle null: o-initial 0.525 vs 0.495 (p=0.86), ot-/ok- 0.375 vs 0.300 (p=0.36), final -y 0.475 vs 0.367 (p=0.21), final -dy p=0.41, -l p=0.63, -n p=0.75. Mean length 6.83 vs 5.66. Nothing.

3. ITEM-LEVEL: I COULD NOT BUILD THE TABLE HONESTLY
Rows are clean in the transcription: on the pharma pages the labels come in blocks, one Lc jar label followed by the row's Lf fragment labels in left-to-right order, with Petersen numbers in the comments. I cropped rows at full resolution on f88r and f99r to classify shapes. Label counts and visible item counts agree on f88r row 1 (5 and 5) and f99r row 1 (13 and about 13), but disagree elsewhere: f88r row 2 has 5 labels and 6 visible fragments, f99r row 3 has 9 labels and about 7 visible fragments. That is enough ambiguity that an item-level contingency table would be my guesswork, not data. So I am giving you the raw row structure instead of a fake test: pharma_rows.csv, 42 rows across the 16 pharma pages, each row with its jar label and its fragment labels in reading order. A human with the images can finish the classification.
What the row data does settle, without any shape judgment: 194 fragment labels on 15 pages yield 199 distinct words with 8 repeats, and every repeated word is a high-frequency prose word (okaiin, prose 208; chor 196; oky 82; okol 68; okeody 31; otaly 12; otoldy 5; otoky 1). The drawings plainly repeat (root masses, leaf sprigs, seed heads, segmented pods recur across and within pages), so labels that named the depicted thing would repeat with the drawings. They do not. Caveat I want on the record: that argument rules out shape-class naming, not species naming, since 228 fragments could be 228 distinct drugs.

4. SAME PART, SAME FAMILY? One clean example, no more
On f78r the two identical fan-shaped ends of the rope carry okchdldlo and okchdy: same stem okch-, different ending. That is the pattern of a label morphology (ending varies, stem fixed), not of two unrelated names. Beyond that the apparatus labels are 54 distinct words for 56 tubes across 19 bio pages, with two repeats, both high-frequency prose words (otedy 154, otol 73 in the prose). There is no apparatus vocabulary.

VERDICT
Not strong enough to seed partial readings, and I would not spend more swarm time on it. There is exactly one exploitable lead: the 40 jar inscriptions, which are a genuinely distinct vocabulary (7.5% overlap with the prose, p=4.5e-8) and the only label class where a reading could plausibly be a name of a substance rather than grammar. Forty words, 30% of label readings unstable between the two transliterations, no external name list to match against (I tested star, month, constellation and plant lists last round, zero matches beyond chance). That is a dead end for decipherment even though it is the most interesting thing in the labels.
The class-level question is answered negatively: the text does not mark whether it sits beside a jar, a root, a tube or a star. Only the jar bodies break the pattern.

FILES FOR THE VERIFIER
/workspace/voynich_labels/: align_test.py and align_test2.py (contingency tests and permutation nulls), align_final.py (vocabulary overlap and Fisher), pharma_rows.csv (attached, 42 rows), labels_all.csv (from the first round, all 1,029 label loci), results.md (all numbers in one place). Images and crops in /downloads/voy/ (f88r, f99r, f99v, f100r, f78r, f80r, f82r, f83v, plus row strips f88_rows12.png, f99r_row1.jpg, f99r_row2.jpg and the jar crops jars99r.png, f78r_2labels.png).
