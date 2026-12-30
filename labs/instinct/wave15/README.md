# Wave 15

| Lane | Folder | Question |
| --- | --- | --- |
| A | [inventory/](inventory/README.md) | Where does the 19 per cent type surplus sit, and does any small-inventory mechanism land it? |
| B | [linelength/](linelength/README.md) | Is the within-page line-length serial correlation a property of the text or of the null? |

## What wave 15 changes

**The type surplus is an instrument artefact in half and one section in the other half.** In frequency every extra type is a word used once: 4,279 hapaxes against 3,288, and every count above one together runs five types *short* of the corpus. In form every extra type is in the length tail: words of six glyphs or fewer come out at 0.98 of the corpus's type count, words of seven at 1.21, words of eight or more at 2.57. The excess is made of forms the corpus never uses, 3,756 of 5,809 generated types novel.

**The manuscript is the least over-produced text in the comparison set, so the surplus is the model's, not the text's.** On 24 real corpora at 23,143 tokens the generated-to-real type ratio runs 1.58 to 5.82, median 2.48. The manuscript is 1.22, the smallest of the 25. The ratio tracks the corpus's own hapax share (r = -0.92) and type count (r = -0.78), not its alphabet (r = -0.03). Held out, the ratio is 1.146, lower than in sample. And the manuscript's inventory is the 61st percentile of the 23 matched corpora: 4,823 types is not low.

**Imposing the corpus's own word-length distribution by rejection removes half of it with no vocabulary mechanism at all.** Types 5,809 to 5,329, hapax 0.737 to 0.703, doubleton 0.103 to 0.109 against the corpus's own 0.109, length sd 2.041 to 1.620 against 1.637.

**What is left is one section, and it replicates.** With the length distribution imposed, sections S, H, T and C land within 6 per cent of their real type counts on both transcriptions; section B stays at 1.50 and 1.55. B's types per token is 0.224 against the model's 0.341. That is a fact about the text.

**Three named candidates for a small inventory all fail, in the same direction.** A restricted working vocabulary lands the type count and crushes the frequency profile; narrower productive morphology overshoots doubletons; section-scale self-citation lands the hapax share and leaves types at 5,398. This confirms wave 13's coupling from the other side: the rate that lands the hapax share is not the rate that lands the type count. The 13-feature verdict cannot rank mechanisms, because at 23,143 tokens its band is a same-text band and every character machine is distinguishable.

**Wave 13's attribution is withdrawn.** The sentence making the type count and hapax share the vocabulary model's own inflation belonging to a word-to-word term is wrong: half is the character model's word-length tail.

**The line-length correlation is real within a page but it is a section mixture, not a serial process.** The pooled 0.344 has a non-zero null; within-page it is 0.111 at z 6.4. It splits by section, positive in B at +0.579 and negative in S at -0.151. Two ordinary facts explain the two halves: the paragraph-final short line accounts for S, a page-position drift accounts for B. Nothing crosses the page boundary, so a source document with its own line breaks is excluded. One new item is open: the page-mean *character* width correlation of 0.260 at z 2.5 on 81 pages.

## What is open after wave 15

1. Section B's repetition rate: 0.224 types per token against a character model's 0.341, unexplained.
2. The page-mean character width correlation, 0.260 at z 2.5 on 81 pages, unexplained.
3. Everything wave 14 left open except the type inventory, which comes off the list as an instrument artefact.
