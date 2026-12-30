# Wave 21

| Lane | Folder | Question |
| --- | --- | --- |
| A | [saturation/](saturation/README.md) | What kind of generating process produces a saturated form space, and does any candidate reach both of the branch's two remaining facts while keeping the rest? |
| B | — | Fold waves 19 and 20 into [STATE_OF_KNOWLEDGE.md](../STATE_OF_KNOWLEDGE.md) and [CHANGES.md](../CHANGES.md). |

## What wave 21 changes

**No independent process reaches both facts and keeps the rest, and the reason is the result.** The novel-form share is not a property of the text's form space. It is a property of the ratio between the fitted grammar's reach and the text's inventory. Measured as a headroom, breadth times mean length minus log-two inventory, that ratio predicts the novel share across all 33 objects at R-squared 0.876, against 0.665 for breadth alone and 0.133 for the inventory alone. The two facts are nearly one fact: two readings of one fitted grammar.

**The manuscript sits at the floor of that relation.** It has the four most negative headrooms in the set: B −2.42, S −1.98, H −1.24, T −0.73, against a real range of −0.87 to +5.29, where english_prayer at −0.87 and hebrew at −0.78 are the only negative real corpora. The fit leaves the manuscript 0.07 to 0.10 of token share below the line, in the direction of more saturation than its grammar's reach predicts, and that residual is the lane's honest limit.

**The saturation is not an exhausted space.** Type discovery, which the branch had never run on this question, gives B a slope of 0.673 between 1,000 and 6,259 tokens, inside the real range of 0.489 to 0.953 and 0.036 below the real mean. Every candidate that builds a bounded form space flattens that slope: the slot grammar reads 0.051 to 0.463 and the closed inventory 0.466. A text that has exhausted its form space stops finding new forms, and the manuscript does not.

**Eight candidates, scored on fifteen standing measurements.** The branch's own S2 scores highest at thirteen of fifteen, and its passing both facts is a restatement rather than an explanation, since it is fitted on B; it still misses the in-line boundary mutual information and the top-ten mass. Two non-branch candidates land inside the manuscript's corner on both axes and buy the pair by breaking the profile: a closed inventory with position vocabularies reads 1,041 types against 1,403 with a hapax share of 0.391 against 0.666, and a bounded slot grammar reads a hapax share of 0.214 and an `-m` law of 0.118 because a template cannot make `-m` a marked class. The slot grammar also realizes 865 of its 1,024 reachable forms, 84 per cent, which is saturation measured from the inside and is exactly what the manuscript does not do. The syllabary is out on breadth alone at 2.673 and 2.882, above every real corpus. The copying process is out on the inventory, at 219 to 522 types against 1,403.

**One parameter closes the gap and is compatible with the line layer.** Bounding S2 at nine glyphs, B's own 99.5th percentile, moves types from 1,600 to 1,443 and the novel share from 0.187 to 0.157, at a cost in breadth and the doubleton share. It is one parameter wide and it is added to the line machine rather than replacing it.

**What the two facts together constrain.** A per-glyph branching of about three, 2.9 to 3.7 continuations against 5.0 to 6.9 real; a word-length tail that stops early, since reach is branching to the power of length, so at 3.0 per glyph the reach at nine glyphs is 81 times the reach at five, and B's share of tokens at ten or more glyphs is 0.005 against 0.019 to 0.15 real; and an inventory ordinary at its size, 1,403 types and a page types-per-token of 0.734 with eleven of 28 real corpora at or below. Not a bounded form space. The line layer is untouched by all of it.

**Five corrections.** Wave 19's interpretation that the two numbers are not one phenomenon is withdrawn as an interpretation while its R-squared of 0.645 stands, because that relation omits the inventory and with the inventory in it the R-squared is 0.876. Wave 17's order-one figure of 0.83, repeated in waves 19 and 20, is withdrawn as a conditional entropy: the estimator mixes 0.2 of the probability mass, so the value is about 2.3 bits low, and normalised the manuscript reads 1.78 to 2.10 against a real 3.09 to 3.61, with every comparison standing and the label not. Wave 17's "outside every real corpus" holds for breadth, the model's own uncertainty, and fails for predictability: held-out cross-entropy is 1.67 to 2.04 in the manuscript's sections against a real minimum of 1.895, so B is the most predictable object in the set while H and T are inside the real range. Wave 15's length control is not S2 plus a length control, because gen_len_controlled never passes the sandhi table, so wave 19's own_held_len arm is S2 minus its boundary term. And the `-m` law's denominator at B's size is 0.983 rather than the record's corpus-wide 0.808 on 552 tokens.

## What is open after wave 21

1. The residual 0.07 to 0.10 of token share by which the manuscript sits below the headroom relation.
2. Whether the nine-glyph bound plus the line machine holds all fifteen measurements at once, which is now a one-parameter question rather than an open search.
3. Section B's head concentration as a fact about the five sections rather than about text.
4. The estimator's sample-size behaviour, now partly measured.
