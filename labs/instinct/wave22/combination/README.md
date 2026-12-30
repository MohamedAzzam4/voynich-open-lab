# Wave 22 lane A: the nine-glyph cap on all fifteen, and the two it cannot reach

Wave 21 left one parameter and one question. Bounding S2 at nine glyphs, section B's own
99.5th percentile of word length, moves the type count from 1,600 to 1,443 and the novel-form
share from 0.187 to 0.157, at a cost in breadth (1.595 to 1.562) and the doubleton share
(0.113 to 0.126). It is added to the line machine rather than replacing it. The question was
whether that one parameter holds all fifteen of the lane's standing measurements at once, and
wave 21 could not answer it because it scored the cap on the two facts it was chosen for and
scored the other thirteen on the arms it was not.

This lane answers it. The cap was built in the two implementations that differ by what happens
to a word that is too long, and both were run at wave 19's three replications on the full
battery, at every bound from seven to sixteen, beside the unbound line machine, beside the
branch's own length law, and beside wave 14's boundary form table. The answer is that the cap
does not hold all fifteen at any bound, that nine is not its best setting, and that the two
measurements it never reaches are one of each kind: the in-line boundary mutual information,
which no length term touches, and the top-ten token mass, which the cap makes worse and the
length law makes right.

**No arm in this lane holds all fifteen. The ceiling is thirteen, and six arms reach it.** The
cap reaches thirteen at bound eleven in both implementations and at ten in the redraw; wave 15's
length law reaches thirteen as wave 21 ran it; and the cap plus wave 14's form table reaches
thirteen at eleven and unbounded. The pass count is not the point and section 6 says why; what the fifteen give that a
score does not is the names.

**At nine the cap holds twelve measurements in the deletion implementation and eleven in the
redraw, not the fifteen the question asks for** (`tables/t04_counts.csv`). The deletion fails the
doubleton by 0.067 of a band width, the top-ten mass by 0.135 and the in-line MI by 0.538; the
redraw fails the same three and breadth as well, by 0.004, the doubleton by 0.219, the top-ten
mass by 0.150 and the in-line MI by 0.675 (`tables/t02_endpoint.csv`).

**Nine is the wrong setting for the battery even though it is the right setting for the type
count.** The cap's gradient is monotone in the type count and in the novel share, and the two
want opposite ends: at nine the types read 1,499 against B's 1,403 (+6.8 per cent) and the novel
share 0.163 against 0.174, which is *more* saturated than the manuscript; at eleven the types
read 1,561 (+11.3 per cent, inside the band by ten types) and the novel share 0.176, on B's
value (`tables/t03_gradient.csv`).

**The frontier is one bound wide: eleven in the deletion, ten and eleven in the redraw**
(`tables/t05_frontier.csv`). Every measurement the cap can move is inside its band at those
settings and at no other. At seven the arm holds seven of fifteen, at eight twelve and ten, at
twelve and above the type count crosses the band's ceiling and stays out.

**The cap does not touch the in-line boundary MI, at any bound.** Across the whole gradient,
seven to sixteen, the measurement moves 0.230 to 0.245 in the deletion and 0.228 to 0.239 in the
redraw, against a band floor of 0.2716 and B's 0.316. The type count moves 250 over the same
range. A parameter that moves one measurement by 250 and another by 0.015 is not the second
measurement's cause (`tables/t03_gradient.csv`).

**The cap makes the top-ten mass worse, and the length law makes it right.** The unbound line
machine reads 0.264 against a ceiling of 0.249; every cap setting reads 0.262 to 0.280; wave
15's length control reads 0.230 and passes with a sixth of the band to spare (`tables/
t02_endpoint.csv`). So the top-ten mass is the parameterisation's failure, not the mechanism's,
and the mechanism that fixes it is the same length mechanism with a different parameter.

**Wave 21's sentence "rejected and redrawn" is not what its code does.** `w21lib.c_s2` deletes a
long word from its line and generates more lines until the token budget is met; the word is not
drawn again. The two implementations differ at nine by one measurement of the fifteen (twelve
against eleven), by 1.4 types, by 0.005 of breadth, by 0.002 of the doubleton share and by 0.007
of the in-line MI, and the deletion is the one that scores higher because deleting long words
leaves the line's word count short and shortens the stream's lines (`tables/t02_endpoint.csv`).

**The redraw is the mechanism the record describes, and it is the one that is worse at nine.**
That is the lane's sharpest result about the record's own number: the arm wave 21 scored is not
the mechanism wave 21 named, and the mechanism it named fails one more measurement than the arm
it ran.

**Wave 21's breadth cost at nine is inside seed noise.** Its two-seed arm read 1.562 against a
band floor of 1.568. At three seeds the deletion reads 1.5716 with a range of 1.5595 to 1.5798,
which straddles the floor, and the redraw reads 1.5666 with a range of 1.5581 to 1.5725, which
also straddles it (`tables/t02_endpoint.csv`, `data/e02_profile.json`). "It costs breadth" is
right in direction and not a reliable failure at nine.

**Wave 14's eighty-one per cent does not carry to B's size.** Wave 14's form table reached 0.211
of the corpus's 0.261 on the 23,143-token stream, 81 per cent. At B's 6,259 tokens the same table,
imported unchanged, reads 0.196 to 0.198 against B's 0.316, 62 per cent, and it reads *lower*
than wave 12's coarser sandhi table at the same size (0.230 to 0.245). The in-line MI is the one
measurement in this lane whose shortfall grows when the protocol is B-sized, and it is the reason
the fifteen cannot be closed by a length term (`tables/t02_endpoint.csv`).

Nothing here is a decipherment. No number here says what a word means.

---

## 1. The instrument, the protocol, and the question

Imported, not re-implemented: wave 21's battery, protocol and candidates (`w21lib`), which is
the single instrument that measures all fifteen and which itself imports wave 10's parse and
corpus, wave 12's character model, width hazard, sandhi table and score battery, wave 15's
instrument, page budgets and length control, wave 16's breadth, wave 17's page measure and the
28 real corpora, wave 19's protocol and wave 20's merge. Wave 14's boundary form table is
imported for the two arms that ask whether the in-line MI belongs to the parameter or to the
line machine. Nothing in those files is edited.

The protocol is wave 19's, unchanged: every object at section B's size, 6,259 tokens, paginated
at 329 tokens a page, 19 pages, even pages train and odd pages generate at their own budgets,
three replications at seeds 15, 116 and 217, wave 12's held-out Jelinek-Mercer weights. Every
arm in this lane is generated at section B's own page and token budgets and then paginated by
the same paginator the manuscript is, so the page measure is comparable.

Two checks that the instrument is the same instrument, both in `data/e00_*.json`:

- The fifteen are wave 21's fifteen, character for character, against the `targets` block of
  `wave21/saturation/data/e05_verdict.json` (`data/e00_check.json`, `identical: true`).
- The four fittable sections re-measured by this lane's own code reproduce wave 21's
  `e01_reference.json` on all fifteen to **5.0e-6**, which is the rounding of the stored file
  (`data/e00_agreement.json`).

The question this lane was given is whether the nine-glyph cap plus the line machine holds all
fifteen at once. Two things had to be settled before it could be asked properly.

**What "the cap" is.** Wave 21's text calls it "every word longer than nine glyphs rejected and
redrawn" and wave 21's code deletes it. A redraw and a deletion are different mechanisms: a
redraw is rejection sampling from the grammar conditioned on length, which leaves the line's
word count and the break decisions untouched, and a deletion removes the word and lets the
stream be made up elsewhere, which shortens the lines. This lane carries both. The deletion is
imported from wave 21 unchanged, so the record's numbers are reproduced; the redraw is written
here because the branch has no bounded model.

**What "the line machine" is.** S2 as wave 12 and wave 15 fit it on section B: three
position-conditioned character vocabularies, the two-parameter width hazard, and wave 12's
eight-class sandhi table. That is the arm wave 21 scored, and it is the arm that carries waves
10 to 14 inside it.

---

## 2. The fifteen, and what their bands can and cannot say

`data/e01_bands.json`, `tables/t01_bands.csv`. The bands are wave 21's, derived by wave 21's
rule from wave 21's reference file: the range the four fittable sections span for a measurement,
widened by 15 per cent of its own width on each side, with the type count banded at B plus or
minus 12 per cent because the sections hold different numbers of tokens. This lane's derivation
reproduces the bands wave 21 published to **4.0e-6**.

One property of those bands has to be stated before any verdict is read off them, and wave 21
did not state it. **Because the band is built from the four sections' range, B sits at one end
of its own band for thirteen of the fifteen measurements.** Where B is the section minimum, the
floor is only 15 per cent of the section range below B and the ceiling is far above it; where B
is the maximum, the reverse.

| measurement | B | band floor | band ceiling | B's position in the band |
|---|---|---|---|---|
| types | 1,403 | 1,235 | 1,571 | 0.50 |
| mean length | 4.997 | 4.811 | 5.284 | 0.39 |
| hapax | 0.666 | 0.659 | 0.719 | 0.12 |
| doubleton | 0.103 | 0.102 | 0.116 | 0.12 |
| top-10 mass | 0.234 | 0.120 | 0.249 | 0.88 |
| top-100 coverage | 0.626 | 0.440 | 0.650 | 0.88 |
| breadth o4 | 1.608 | 1.568 | 1.918 | 0.12 |
| novel share | 0.174 | 0.151 | 0.350 | 0.12 |
| page types per token | 0.734 | 0.719 | 0.848 | 0.12 |
| `-m` law | 0.983 | 0.646 | 1.027 | 0.88 |
| in-line MI | 0.316 | 0.272 | 0.322 | 0.88 |
| cross-break MI | 0.123 | 0.079 | 0.464 | 0.12 |
| length-position ratio | 2.140 | 1.219 | 2.260 | 0.88 |
| line-initial gallows | 0.164 | 0.139 | 0.357 | 0.12 |
| type-discovery slope | 0.673 | 0.565 | 0.821 | 0.42 |

Source: `tables/t01_bands.csv`; B's position is `(B - floor) / (ceiling - floor)`.

So the band forgives movement away from B in the direction the other three sections lie and
punishes movement in the direction B is extreme in, by a 15 per cent margin. The cap's cost in
breadth, in the doubleton share, in the hapax share and in the page measure is punished because
B is already the minimum of each; its gain in the type count is forgiven because the type count
is the one band that is centred on B. Every margin in this lane is therefore reported in band
widths and signed, so a reader can see which side of the band a value is on and how far, and a
pass within one seed range of an edge is called out rather than counted.

---

## 3. The cap at nine, measurement by measurement

`data/e02_profile.json`, `tables/t02_endpoint.csv`. Three replications per arm. The margin
column is the distance to the nearer band edge as a share of the band's width, positive inside.
`drop` is wave 21's implementation (the long word is deleted and the stream is made up), `redraw`
is the mechanism wave 21 describes (the long word is drawn again from the same position
vocabulary).

| measurement | B | band | drop | margin | redraw | margin |
|---|---|---|---|---|---|---|
| types | 1,403 | 1,235 - 1,571 | 1,499 | **+0.22** | 1,497 | **+0.22** |
| mean length | 4.997 | 4.811 - 5.284 | 5.030 | +0.46 | 5.040 | +0.48 |
| hapax | 0.666 | 0.659 - 0.719 | 0.685 | +0.44 | 0.686 | +0.45 |
| doubleton | 0.103 | 0.102 - 0.116 | 0.117 | **-0.07** | 0.119 | **-0.22** |
| top-10 mass | 0.234 | 0.120 - 0.249 | 0.267 | **-0.14** | 0.269 | **-0.15** |
| top-100 coverage | 0.626 | 0.440 - 0.650 | 0.638 | +0.06 | 0.638 | +0.06 |
| breadth o4 | 1.608 | 1.568 - 1.918 | 1.572 | **+0.01** | 1.567 | **-0.004** |
| novel share | 0.174 | 0.151 - 0.350 | 0.163 | +0.06 | 0.166 | +0.08 |
| page types per token | 0.734 | 0.719 - 0.848 | 0.733 | +0.11 | 0.731 | +0.09 |
| `-m` law | 0.983 | 0.646 - 1.027 | 0.980 | +0.12 | 0.988 | +0.10 |
| in-line MI | 0.316 | 0.272 - 0.322 | 0.245 | **-0.54** | 0.238 | **-0.68** |
| cross-break MI | 0.123 | 0.079 - 0.464 | 0.110 | +0.08 | 0.098 | +0.05 |
| length-position ratio | 2.140 | 1.219 - 2.260 | 1.540 | +0.31 | 1.531 | +0.30 |
| line-initial gallows | 0.164 | 0.139 - 0.357 | 0.169 | +0.14 | 0.166 | +0.13 |
| type-discovery slope | 0.673 | 0.565 - 0.821 | 0.693 | +0.50 | 0.706 | +0.45 |

Twelve of fifteen for the deletion, eleven for the redraw.

Four things to read off that table.

**The two failures that are far outside are the same two in the unbound arm and in every cap
arm**: the top-ten mass at 0.264 unbound and the in-line MI at 0.232 unbound. The cap does not
cause either and cannot repair either. Section 6 says what does.

**The breadth failure at nine is not a failure in the redraw's own seed range.** The deletion
reads 1.5716 with a range of 1.5595 to 1.5798; the floor is 1.5681. The redraw reads 1.5666 with
a range of 1.5581 to 1.5725. Both straddle the floor, so the honest statement is that the cap
costs 0.030 to 0.040 of a bit at nine and that the cost lands on the band's edge rather than
across it.

**The novel share at nine is not B's.** Wave 21 reads the move from 0.187 to 0.157 as progress
toward the manuscript. It is progress past it: B's sections read 0.174 and the cap at nine reads
0.163 in the deletion and 0.166 in the redraw, which is more saturated than the manuscript, and
the band is wide enough (0.151 to 0.350) that this is not visible in the pass count.

**The cap holds the type count, the hapax share, the page measure and the type-discovery slope
together, and that is what wave 21 found.** It is a real result about the cap and this lane does
not weaken it. What it does not do is hold the four measurements on the left of the breadth
column and the doubleton at the same time as the type count, which section 5 states as a
frontier.

---

## 4. The parameter's own gradient

`data/e03_gradient.json`, `tables/t03_gradient.csv`. The bound swept from seven to sixteen, both
implementations, three seeds. Sixteen is `w12lib.MAXW`, the longest word the character model can
emit, so the bound cannot bind there: the arm at sixteen is the unbound arm through the same code
path, and it reproduces it to the digit (1,578 types, 1.5848 breadth, 0.1855 novel), which is the
check that the gradient has a right end and that the cap's own cost is the difference between
sixteen and the point in question.

| bound | passed drop / redraw | types drop / redraw | breadth | novel | doubleton | top-10 |
|---|---|---|---|---|---|---|
| 7 | **7 / 7** | 1,328 / 1,311 | 1.555 / 1.541 | 0.141 / 0.140 | 0.123 / 0.132 | 0.280 / 0.281 |
| 8 | **12 / 10** | 1,445 / 1,422 | 1.575 / 1.564 | 0.162 / 0.151 | 0.123 / 0.120 | 0.267 / 0.274 |
| 9 | **12 / 11** | 1,499 / 1,497 | 1.572 / 1.567 | 0.163 / 0.166 | 0.117 / 0.119 | 0.267 / 0.269 |
| 10 | **12 / 13** | 1,528 / 1,545 | 1.578 / 1.577 | 0.174 / 0.173 | 0.118 / 0.112 | 0.264 / 0.264 |
| 11 | **13 / 13** | 1,561 / 1,562 | 1.584 / 1.582 | 0.176 / 0.177 | 0.112 / 0.113 | 0.262 / 0.266 |
| 12 | **12 / 12** | 1,572 / 1,575 | 1.585 / 1.584 | 0.176 / 0.182 | 0.106 / 0.107 | 0.262 / 0.266 |
| 14 | **12 / 12** | 1,578 / 1,579 | 1.583 / 1.584 | 0.183 / 0.182 | 0.110 / 0.109 | 0.265 / 0.265 |
| 16 | **12 / 12** | 1,578 / 1,578 | 1.585 / 1.585 | 0.186 / 0.186 | 0.109 / 0.109 | 0.264 / 0.264 |

The rest of the gradient, both implementations at every bound, in `tables/t03_gradient.csv`. The
shapes that matter:

- **The type count falls 250 as the bound tightens, monotonically.** 1,578 at sixteen, 1,561 at
  eleven, 1,497 at nine, 1,328 at seven. B is 1,403, which the gradient passes between seven and
  eight.
- **Breadth is nearly flat and slightly U-shaped.** 1.585 unbound, 1.572 at nine, 1.555 at seven,
  and the top of the curve is the unbound end. The cap cannot buy breadth; the most it can do is
  cost 0.030 of a bit.
- **The novel share rises monotonically with the bound**, 0.141 to 0.186, and crosses B's 0.174
  between ten and eleven in both implementations. Nine is on the saturated side of B's value and
  eleven is on it.
- **The doubleton share falls with the bound**, 0.123 to 0.109, and crosses the band's ceiling of
  0.116 between ten and eleven in the deletion and between nine and ten in the redraw. The
  doubleton and the type count pull the same way and the novel share and the doubleton pull
  opposite ways, which is why nine cannot hold both.
- **The top-ten mass is flat and always outside.** 0.280 at seven, 0.262 at eleven, 0.264 unbound,
  against a ceiling of 0.249. No bound in the grid comes within 0.013 of the ceiling.
- **The in-line MI is flat and always outside.** 0.230 to 0.245 across the whole grid against a
  floor of 0.272. The cap moves it by less than one seed range.
- **The hapax share, the page measure and the type-discovery slope move with the type count**, as
  wave 21 said, and all three stay inside their bands at every bound from eight up.
- **The length-position ratio is the one non-monotone row**: 1.66 at seven, 1.41 at eleven, 1.47
  unbound, always inside its wide band.

---

## 5. The frontier

`data/e05_frontier.json`, `tables/t05_frontier.csv`. For each measurement, the set of bounds at
which it is inside its band, and the intersection over every measurement the cap can move.

| measurement | bounds that pass, drop | bounds that pass, redraw |
|---|---|---|
| types | 7 - 11 | 7 - 11 |
| breadth o4 | 8 - 16 | 10 - 16 |
| novel share | 8 - 16 | 9 - 16 |
| doubleton | 11 - 16 | 10 - 16 |
| hapax | 8 - 16 | 8 - 16 |
| top-100 coverage | 8 - 16 | 8 - 16 |
| page types per token | 8 - 16 | 8 - 16 |
| mean length, `-m` law, cross-break MI, length-position, line-initial gallows, type-discovery slope | 7 - 16 | 7 - 16 |
| top-10 mass | **none** | **none** |
| in-line MI | **none** | **none** |

**The intersection is bound 11 for the deletion and bounds 10 and 11 for the redraw.** That is
the whole of the cap's room: one value wide in the implementation wave 21 ran and two values wide
in the implementation wave 21 described. Outside it, either the type count crosses its ceiling
(above eleven) or the doubleton crosses its ceiling (below eleven) or breadth crosses its floor
(below ten in the redraw).

Two measurements are absent from every row: the top-ten mass and the in-line MI. The cap cannot
hold them at any bound, and the frontier is therefore not a frontier in fifteen dimensions but in
thirteen, with two measurements that a length parameter cannot reach at all.

---

## 6. Which failure is the parameter's and which is the mechanism's

`data/e02_profile.json`, `tables/t02_endpoint.csv`, `tables/t04_counts.csv`. Five further arms
were run for the attribution alone. They are not candidates and the lane does not score them as
such.

| arm | what it is | passed | fails |
|---|---|---|---|
| `unbound` | S2 + width hazard + sandhi, no length term | 12 | types, top-10, in-line MI |
| `lenlaw_w21` | wave 15's length control, verbatim (no sandhi) | 13 | doubleton, in-line MI |
| `lenlaw` | the same length law with the sandhi restored | 11 | types, doubleton, in-line MI, length-position |
| `cap11_table` | redraw at eleven + wave 14's form table, k = 1 | 13 | types, in-line MI |
| `cap16_table` | the same table, unbounded | 13 | types, in-line MI |

**The in-line MI is the mechanism's.** It is 0.232 in the unbound arm, 0.235 to 0.245 at every
cap setting, 0.196 to 0.198 with wave 14's finer table, and 0.0228 in the length control that
never passes the sandhi table. The measurement is set by which boundary table the line machine
carries and by nothing else in this lane. The finer table does not close it either: at B's size
it reads *lower* than wave 12's coarser one, which is section 7.

**The top-ten mass is the parameterisation's.** The unbound arm reads 0.264 and fails; every cap
setting reads 0.262 to 0.280 and fails, and the cap makes it worse as it tightens; wave 15's
length law reads 0.230 and passes with a seventh of the band to spare, and wave 14's table reads
0.244 to 0.246 and passes by a fortieth. So the concentration of the head is not a property of
the length mechanism but of imposing a ceiling instead of a distribution: a cap leaves the
grammar's own short-word mass untouched and adds nothing at the head, while a length law changes
which lengths are drawn and takes mass out of the head as a side effect.

**The type count is the parameter's, and the length law pays for it.** The cap at eleven holds
the type count by ten types; the length law reads 1,562, which also holds, and 1,632 with the
sandhi restored, which does not. The difference between the two length arms is not the length
mechanism: imposing an exact target length on a word that already carries a sandhi prefix makes
the acceptance test fight the prefix, and the length-position ratio collapses from 1.286 to 0.969
as a result. That is a defect of this lane's implementation of the combination and it is
reported as a limit, not as a finding.

**The doubleton is nobody's, and it is the measurement the record has never had an arm hold.**
The unbound arm passes it by 0.476 of a band width, the cap at eleven by 0.23 to 0.30, and every
length arm fails it by 0.30 to 0.36. It is the one measurement where the cap is better than the
length law and the only one where the two mechanisms pull in opposite directions.

**So the answer to the question as asked is: the combination breaks, on four named measurements
at nine and on two at eleven.** At nine, breadth and the doubleton are the parameter's and the
top-ten mass and the in-line MI are the mechanism's. At eleven the two that remain are the
top-ten mass, which is the parameterisation's, and the in-line MI, which is the mechanism's and
which no length term in this lane moves.

---

## 7. The in-line MI at B's size, and why wave 14's percentage does not carry

`data/e02_profile.json`, `tables/t02_endpoint.csv`. Wave 14 measured the boundary term on the
whole Currier B corpus, 23,143 tokens and 5,514 in-line pairs, where wave 12's eight-class table
gives a generated in-line MI of 0.182 against the corpus's 0.261 and the finer table, output at
the actual first glyph with one glyph of context, gives 0.211, which is 81 per cent.

At B's 6,259 tokens the same three objects read differently, and the ordering of the two tables
reverses:

| object, at B's size | in-line MI | share of B's 0.316 |
|---|---|---|
| section B | 0.316 | - |
| S2 + sandhi table, unbound | 0.232 | 73 per cent |
| S2 + sandhi table, cap 11 | 0.235 | 74 per cent |
| S2 + wave 14's table, cap 11 | 0.198 | 63 per cent |
| S2 + wave 14's table, unbounded | 0.196 | 62 per cent |

Two facts are visible. The estimator at B's size sees a smaller stream and reads a *lower* MI on
generated text while the manuscript's own MI at B's size is *higher* than it is corpus-wide
(0.316 against 0.261), because section B is the section with the strongest boundary structure.
The gap therefore widens at B's size, and wave 14's 81 per cent becomes 62 to 63 per cent. And
the finer table reads below the coarser one here, where it read above it on the corpus stream.
This lane does not explain that reversal. It names it as the open question the fifteen put in
front of wave 14, and it records that the band floor, 0.2716, is 86 per cent of B's own value,
so the closure needed is larger than the one wave 14 measured.

---

## 8. What this changes in the record

**1. Wave 21's "one parameter closes the gap" is withdrawn as a statement about the battery.**
The sentence is true of the type count and the novel share, which is what the lane measured it
on. On the fifteen it is a trade: at nine the cap closes the type count and opens breadth and
the doubleton, and it holds twelve of fifteen in the implementation the lane ran and eleven in
the implementation the lane named. The replacement: **the cap closes the form gap at the cost of
breadth and the doubleton, its best setting is eleven rather than nine, and no setting reaches
the fifteen because the top-ten mass and the in-line MI are not length measurements.**
Source: `tables/t04_counts.csv`, `tables/t05_frontier.csv`.

**2. Wave 21's "nine glyphs" is withdrawn as the setting, not as the mechanism.** Nine is B's
own 99.5th percentile and it is the setting that lands the type count; it is not the setting
that lands the profile. The novel share crosses B at ten and the doubleton crosses its ceiling
between ten and twelve, and eleven is the only bound both implementations hold. The replacement:
**the cap's own frontier is eleven glyphs, one value wide, and nine sits two measurements
outside it.** Source: `tables/t03_gradient.csv`, `tables/t05_frontier.csv`.

**3. Wave 21's description of its own cap is withdrawn.** "Every word longer than nine glyphs
rejected and redrawn" is not what `w21lib.c_s2` does; it deletes the word from its line. The
replacement: **the arm wave 21 scored deletes and the mechanism wave 21 named redraws, they
differ by one measurement at nine, and the deletion scores higher.** Source:
`tables/t02_endpoint.csv`; `wave21/saturation/code/w21lib.py`, the `bound` branch of `c_s2`.

**4. Wave 21's breadth cost at nine is restated as a coin-flip.** Its two seeds read 1.562
against a floor of 1.568; three seeds read 1.572 in the deletion with a range that straddles the
floor and 1.567 in the redraw with a range that straddles it. The replacement: **the cap costs
0.030 to 0.040 of a bit of breadth at nine and the cost lands on the band's edge, not across
it.** Source: `data/e02_profile.json`, `tables/t02_endpoint.csv`.

**5. Wave 14's eighty-one per cent is scoped to the corpus-sized stream.** It is a correct
measurement of what the table does at 23,143 tokens and it does not carry to the 6,259-token
protocol the branch now scores everything on, where the same table reads 62 to 63 per cent and
below wave 12's coarser table. The replacement: **the boundary term closes about four fifths of
the in-line MI at corpus size and about three fifths at B's size, and at B's size the finer
table does not beat the coarser one.** Source: `tables/t02_endpoint.csv`; `wave14/boundary
§1-§3`. Nothing in wave 14's own numbers is withdrawn; its ratio is scoped.

**6. Wave 15's length control is confirmed as S2 minus its boundary term, and the repair does
not work as it stands.** Wave 21's correction is reproduced: the arm reads 0.0228 on the in-line
MI. Restoring the sandhi raises it to 0.247 and collapses the length-position ratio to 0.969,
because an exact length target and a prefix cannot both be imposed by rejection without the
acceptance test failing. The replacement: **wave 15's length arm is S2 minus the boundary term,
and adding the boundary term back needs a generator that draws the length and the prefix
jointly, which the branch does not have.** Source: `tables/t02_endpoint.csv`;
`wave15/inventory/code/w15lib.py` line 414.

**7. Nothing in waves 4 to 14 is withdrawn.** The line layer's `-m` law, cross-break MI and
length-position ratio pass in every arm of this lane, which is wave 12's result confirmed from a
third direction, and the one line measurement that fails everywhere is the boundary MI, which
wave 14 already reported as the branch's open boundary question.

**8. The open item is answered and replaced.** Wave 21's open item 2, "whether the nine-glyph
bound plus the line machine holds all fifteen at once", is answered: it does not, the ceiling is
thirteen at eleven glyphs, and the two it cannot reach are named. What replaces it: **whether a
boundary term fitted at B's size, rather than at the corpus's, closes the in-line MI**, which is
the only measurement in the fifteen that no arm in this lane reaches and no length term moves.

---

## 9. Judgement calls

- **The bands are wave 21's, unchanged, including their one-sidedness.** Section 2 states that B
  sits at 0.12 or 0.88 of its own band for thirteen of the fifteen. This lane did not re-centre
  them, because re-centring would put this lane's judgement inside its own verdict; it reports
  signed margins so a reader can discount the asymmetry.
- **Three replications, wave 19's seeds, instead of wave 21's two.** Every pass within one seed
  range of an edge is called out in section 3 and section 4 rather than counted as a pass.
- **Two implementations of the cap, and the deletion is imported rather than rewritten.** The
  deletion is wave 21's `c_s2(bound=...)`, so the record's numbers are reproduced exactly; the
  redraw is written here because the branch has no bounded model. The arm at bound sixteen
  reproduces the unbound arm to the digit, which is the check that the two paths are one path
  when the bound does not bind.
- **The cap is imposed by rejection on the generated stream.** A grammar re-fitted under a bound
  would be a different arm, and the branch has no such fit. This is the mechanism "a grammar that
  cannot produce a long word" applied to a grammar that can, which is the same choice wave 21
  made.
- **The length-law arms are for attribution, not candidates.** `lenlaw` and `lenlaw_w21` are not
  scored as processes in their own right, and their parameter count is not stated, because their
  purpose is to say which of the cap's failures belong to the mechanism.
- **The form-table arms import wave 14's F1 with k = 1 and its tuned weight 0.8.** The table is
  fitted on section B's in-line pairs and applied inside the line only. Nothing about it is
  re-tuned here.
- **The pass count is reported and is not the verdict.** Fifteen measurements are fifteen
  different questions with bands of different widths and different one-sidedness; an arm that
  passes thirteen by a thousandth is not better than one that passes twelve by a fifth. The
  margins are the result and the count is the summary.

---

## 10. Limits

- **Currier B prose only**, 2,467 lines and 23,143 tokens, and section B at 6,259 tokens for
  every generated arm.
- **The in-line MI is not comparable across sizes**, and section 7 shows that this is not a
  technicality: the measurement moves in opposite directions on the two sides as the stream
  shortens. Any comparison with wave 14's 0.211 has to be made at one size.
- **The length law with the sandhi restored is this lane's implementation and it is defective**,
  for the reason in section 6: an exact length target imposed on a prefixed word makes the
  acceptance test fail, and the length-position ratio collapses. A generator that draws the
  length and the prefix jointly would be a different arm.
- **The cap has no interior**, so the frontier is stated on a grid of eight bounds. A bound of
  10.5 does not exist in this mechanism and the frontier's width in glyphs is therefore one
  integer.
- **The battery's held-out half uses three replications inside each arm**, so the novel share is
  a mean over three generations while the type count is one stream. The seed ranges in
  `data/e02_profile.json` are the arm's own generation seeds and not the battery's.
- **No arm here is a process the branch would defend as a generator of Voynichese.** The cap is
  a parameter on S2, the length law is a control, and the table arms are wave 14's mechanism
  bolted to a length term. The lane answers a question about the record's own instruments.
- Nothing here is a decipherment. No number here says what a word means.

---

## 11. Files and reproduction

```
wave22/combination/
├── README.md                  this report
├── code/
│   ├── w22lib.py              the bands, the four generators, the profile scorer
│   ├── w22run.py              the experiments
│   └── run.sh                 the whole lane
├── data/
│   ├── e00_check.json         the fifteen are wave 21's fifteen
│   ├── e00_reference.json     the four sections, re-measured by this lane
│   ├── e00_agreement.json     agreement with wave 21's reference
│   ├── e01_bands.json         the fifteen bands and B's value for each
│   ├── e02_profile.json       every arm, every measurement, every seed range
│   ├── e03_gradient.json      the cap's gradient, both implementations
│   ├── e04_counts.json        the pass count at every setting
│   ├── e05_frontier.json      which bounds hold which measurement
│   └── parts/                 one file per arm and seed, so a run resumes
└── tables/
    ├── t01_bands.csv          the fifteen bands
    ├── t02_endpoint.csv       the cap at nine, both implementations, with margins
    ├── t03_gradient.csv       every measurement against the bound
    ├── t04_counts.csv         passed and failed, arm by arm
    └── t05_frontier.csv       the bounds that pass, measurement by measurement
```

```bash
cd labs/instinct/wave22/combination/code
python3 w22run.py check          # ~1 s, the fifteen are wave 21's
python3 w22run.py bands          # ~1 s, the bands, from wave 21's reference
python3 w22run.py ref            # ~20 s, the four sections re-measured
python3 w22run.py arms 20        # ~100 s a batch, 69 arm-seeds in all, resumable
python3 w22run.py tables         # ~2 s, every table from the parts
```

Python 3.10, numpy and scipy, one core, no network. Every stage that touches a generated stream
writes one part per arm and seed under `data/parts/`, so `arms 20` runs until twenty are done and
resumes on the next call, and the merge stage rebuilds every table from the parts.

## Cite and licence

Transcriptions belong to their transcribers (Zandbergen and Landini; Takahashi) and to the
Beinecke Rare Book and Manuscript Library, Yale University, which holds MS 408. The 28 real
corpora are public-domain sources named with URL and fetch date in
`wave17/register/data/PROVENANCE.json`. Page images are not redistributed here.
