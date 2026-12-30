# Wave 10

Two lanes, 30 December 2026, each with its own report, runnable script and raw JSON.

| Lane | Folder | Question |
| --- | --- | --- |
| A | [linebreak/](linebreak/README.md) | The break was chosen. What chose it? |

## What wave 10 changes

**The break is a position hazard in words, decided by the form of the two words at
the boundary, and filtered by collocation.** A page-held-out model on the position
in the line takes the break log-loss from 0.333 to 0.243; adding the left word's
final glyph and the right word's onset takes it to 0.188; adding the pair's count
takes it to 0.186. Characters-so-far predict no better than words-so-far (0.2427
against 0.2426), so the budget is counted in words, though the two are 0.95
correlated and the test is weak. Filling and fixed-count procedures are excluded by
the width distribution: a typesetter fill gives a character cv of 0.103 and a
last-word-on-space slope of -0.42 against the corpus's 0.277 and -0.029.

**The line is organised around its `-m` word.** 481 lines contain exactly one `-m`
word and 446 of them end at it, 93 per cent. The last word differs from its own
line's earlier words on `-m` (0.182 against 0.014) and on length, and the first
word differs from its own line's later words on gallows (0.243 against 0.050) and
on `ch-` (0.026 against 0.182). No memoryless boundary model reproduces that: the
best gets 0.29 class coverage against 0.518 and 0.22 cross-break MI against 0.071.

**The sandhi's line-scoping has a mechanism.** The break avoids collocations — the
rate falls 0.124, 0.052, 0.037, 0.015, 0.000 across pair-count bands, and the
gradient survives holding both words' frequencies fixed. The `-y` to `qo-` pair is
the strongest collocation in the text, so it almost never spans a break. Form
selection alone does not produce the collapse (generated breaks carry 0.249 bits
against the observed 0.071); the collocation rule does most of it. Wave 4's open
item, that the sandhi is a description with no mechanism, now has a candidate, and
it is a statement about where the break went.

**The `-m` law is a line rule, not a sentence rule.** It switches off at a
paragraph end (0.082 against 0.204), and it is not derived from the gallows law:
breaking before gallows words predicts a line-final `-m` share of 0.003 against
0.181 observed.

Nothing in this wave identifies the manuscript's language, meaning or mechanism.
