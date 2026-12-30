# Wave 11

One lane, 30 December 2026, with its own report, runnable script and raw JSON.

| Lane | Folder | Question |
| --- | --- | --- |
| A | [lookahead/](lookahead/README.md) | If the break was chosen with the line in view, what did the choosing? |

## What wave 11 changes

**Wave 10's headline number is wrong and is withdrawn.** "446 of 481 lines, 93
per cent" divides the corpus's line-final `-m` tokens by the number of lines
holding exactly one `-m` word. The rate is 418 of 481, **86.9 per cent**, and
P(line-final | `-m`) is **0.808**, which replicates at 0.808 on IT2a.

**A memoryless hazard gets three quarters of the way to the `-m` law, not none of
the way.** The feature it needs is the right word's final glyph — do not break
before a `-m` word — which wave 10's model did not carry. With it, P(line-final |
`-m`) is 0.602 against the corpus's 0.808; without it, 0.555; the exchangeable
null is 0.124.

**The look-ahead procedures reproduce the law and break the width.** Anchor-first
with a minimum of nine words gives 0.186 line-final `-m` share, 0.818 `-am`, 0.819
P(line-final | `-m`) and 0.873 single-`-m` rate against 0.181 / 0.803 / 0.808 /
0.869, from two parameters, and then gives a token sd of 1.83 against 2.68, a
line-initial gallows rate of 0.110 against 0.241 and a cross-break MI of 0.317
against 0.071.

**The `-m` word is a line-end form, not an anchor.** Its joint with its
predecessor is identical whether it ends a line or not (within-type permutation,
z = −0.49), it is no more predictable from its own line than an ordinary word is,
and an interior `-m` is followed by `ch-`/`o-` text and not by anything resembling
a line start. The line end selects the form; the form does not select the line
end.

**The unit larger than a word is the line.** No clause structure at `-m`, no
metrical quantisation of the lengths, no parallelism between consecutive lines.
One planning signature survives: within a page, corr(length[i], length[i+1]) is
0.344 against a within-page shuffle null of 0.221 (z = 7.8).

Nothing in this wave identifies the manuscript's language, meaning or mechanism.
