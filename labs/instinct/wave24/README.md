# Wave 24

| Lane | Folder | Question |
| --- | --- | --- |
| A | [armone/](armone/README.md) | Is there a single arm that holds all fifteen standing measurements, and if not, which one should the branch stop asking for? |
| B | — | Fold wave 23 into [STATE_OF_KNOWLEDGE.md](../STATE_OF_KNOWLEDGE.md) and [CHANGES.md](../CHANGES.md). |

## What wave 24 changes

**No single arm holds all fifteen, and the ceiling is thirteen rather than fourteen.** The surface is the boundary table's weight, 0.85 to 1.00, against the cap's bound, 8 to 14: twenty-four cells at three seeds each, plus a six-cell Dirichlet strip and three deletion cells. A measurement counts as held when all three seeds are inside its band. Eight cells hold thirteen and nothing holds fourteen, so the plateau is real and flat above weight 0.95. The lane's prose says nine and names only eight; the grid shows eight, and that discrepancy is recorded in the front document rather than resolved here.

**Fifteen is reached on one seed, in three different cells, and never twice in the same cell.** That gap is the whole distance between wave 23's fourteen and this wave's thirteen: fourteen is a per-seed reading, thirteen is the all-three-seeds reading, and the branch's own rule that a pass within one seed range of an edge is called out rather than counted gives thirteen. Both counts are reported, so a reader who prefers wave 23's reading gets fourteen back from the grid table.

**The hole is the doubleton share, and it is the only measurement the surface never holds.** Held in one cell of thirty-three, against four for the type count, sixteen for the in-line mutual information and twenty-seven for the top-ten mass. Eight of the fifteen are held in every cell.

**The two requirements do not conflict in their means; they conflict inside the noise.** At bound 8 with weight 0.95 and 1.00 both the type count's and the doubleton's means sit inside their bands. What decides the cell is one seed in three: the doubleton's seed range inside a single cell is 0.44 to 1.82 band widths on a band 0.0143 wide, against 0.03 to 0.63 for the in-line mutual information and 0.02 to 0.09 for the top-ten mass.

**The recommendation: stop scoring the doubleton share.** Four reasons, all sourced. No arm holds it with the type count and one arm in thirty-three holds it at all, so a requirement no cell of a two-parameter surface meets is outside the surface rather than hidden in it. Its band is narrower than the arm's own replication error, whose residual about the type-count relation is 0.57 of a band width. Its band is narrower than the disagreement between the branch's own two transcriptions of the same pages, 0.10335 against 0.11286 at the same size, a difference of 0.66 of a band width. And at the type count's own ceiling the fitted relation puts the doubleton a tenth of a band width inside its ceiling, so an arm using the whole type-count band has nothing left.

**The type count stays.** It is held at bound 8 at every weight, the hapax share, page measure and discovery slope follow it, and it is the only one of the fifteen banded on a different rule, so a later wave can re-derive it without touching the other fourteen.

**Four sentences withdrawn or scoped.** Wave 23's ceiling of fourteen is scoped to a seed. Wave 22's claim that the record has never had an arm hold the doubleton is withdrawn as stated, since one cell holds it, and narrowed to no arm holding it with the type count. Wave 23's "the two mechanisms want opposite things and each fixes what the other breaks" is scoped to the means and overruled inside the noise. And wave 23's "the two measurements pull in opposite directions in every arm" is false at bound 8 and true from bound 9 up.

**Confirmed from the surface.** Wave 22's finding that the cap does not touch the in-line mutual information holds at every bound. Wave 23's weight-0.95 closure and its likelihood-optimum caveat both stand. Eight of the fifteen are held in every cell, so waves 10 to 16 survive the whole surface.

**Worth saying plainly.** Weight 1.00 is the maximum-likelihood table with a held-out information of −0.0309, and it holds thirteen flat. The branch's fifteen measurements are within two of being held by the one estimator its own criterion rejects.

## What is open after wave 24

1. Whether the doubleton share is dropped from the scored profile, which is a decision about the record rather than about the text.
2. A generator that draws length and prefix jointly.
3. The level shift of 0.12 to 0.15 with no covariate.
4. Section B's head concentration, described and unexplained.
5. Whether any arm here is a generator the branch would defend, since none is.
