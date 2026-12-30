# Meaning layer — scoping note (round 0)

Goal set for this lane: structurally match the ~40 jar inscriptions and the f75v/f84r twin
phrase against real plant names from 15th-century herbals.

## What the labels actually are (measured on ZL3b, corrected parse)

* Pharma section: 16 folios (f88r–f102v), 225 label loci, 241 label tokens, 225 types.
  Almost every jar label is a different word: 225 types over 241 tokens.
* Whole manuscript: 1,169 label tokens, 842 types. 59.8 % of label tokens also occur in
  prose, but only 150 of the 842 label types occur in *pharma prose*.
* Label words are longer than prose words: mean 5.29 vs 4.99 characters.
* Labels are strongly o-initial: 631 of 1,169 label tokens start with o (54 %), against a
  prose share near 28 %.

## The finding that matters for the matching plan

The jar names read off the jars in the round-6 visual work — okaramy (f99v.1), okoldody
(f99v.14), darolaly (f99v.25), oralas (f99v.36), porshols (f102v2.1), soaimy (f102v2.2),
okolky (f102v2.24), otorchety (f88r.1) — have **global count 0**: they occur nowhere in the
running text. They exist only as jar labels.

So the jar inscriptions are not drawn from the recipe vocabulary. They are a separate,
unique, mostly o-initial, longer word set. That is what a list of *names* looks like, and
it is exactly how 15th-century herbals label jars: each jar carries its own simple name,
usually once, usually abbreviated.

Contrast: label words that do recur in prose (okol 64, otoldy 6) behave like ordinary text
words. So the label layer is mixed: some labels are text words, the jar names are not.

## Next steps (in order)

1. Build the comparison corpus: plant-name lists from 15th-century herbals —
   Circa Instans, Antidotarium Nicolai, Gart der Gesundheit, Hortus Sanitatis, plus the
   Arabic-Latin simples lists (e.g. the synonym lists in the Dioscorides tradition). These
   are public-domain texts; the point is a name inventory, not a translation.
2. Test the structural prediction: a jar-name inventory should be mostly unique, longer
   than prose words, and concentrated in a small set of initial letters. Check whether the
   Voynich jar names match that profile better than they match the prose vocabulary.
3. Test the twin phrase: "ol shedy qokedy qokeedy" (f75v and f84r, the only repeated
   4-gram outside the f57v key page). Two occurrences, same section, same 4-word string.
   If it is a name, the herbal-name inventory should contain repeated name pairs (the same
   simple named twice); if it is a formula, the phrase should look like the line-opening
   formulas elsewhere.
4. Only after 1-3: try specific correspondences. The structural route is the honest one —
   an inventory match on length, initial-letter and uniqueness profiles, then any
   letter-level crib that survives.

## What this lane cannot do

Without a decipherment, matching a label to a plant name is an inventory test, not a
translation. The deliverable will be a ranked structural correspondence with its null
model, not a claim that a jar holds a specific herb.
