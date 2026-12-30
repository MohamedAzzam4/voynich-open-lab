# Round 2 — static-layer attempt, and what it costs

Target from the verifier: types 4,831, hapax share 0.681, TTR 0.208, q-initial share
18.0 %, mean word length 5.086 with the decile gradient 5.33 -> 4.43, H2 1.9304,
top-10 share 14.7 %.

## Result (Currier B prose, corrected parse)

| metric | real | round 1 | round 2 | note |
|---|---|---|---|---|
| types | 4,831 | 4,068 | **4,562** | still -6 % |
| hapax share | 0.681 | 0.525 | 0.537 | barely moved |
| TTR | 0.208 | 0.173 | **0.200** | near |
| q-initial share | 18.01 % | 14.44 % | 15.9 % | better, still -12 % |
| mean word length | 5.090 | 4.933 | 4.99 | near |
| decile gradient | 5.33 -> 4.43 | 5.10 -> 4.58 | **5.25 -> 4.52** | fixed |
| H2 | 1.9304 | 1.9926 | 2.003 | unchanged |
| top-10 share | 14.70 % | 16.31 % | 15.7 % | better |
| MPD corpus | 0.7815 | 0.8269 | 0.848 | worse |
| MPD per page | 0.5411 | 0.5023 | 0.485 | worse |
| boundary MI | 0.2489 | 0.2446 | 0.2175 | **degraded** |
| -y before qo- | 78.08 % | 79.63 % | 71.7 % | **degraded** |
| lag-1 repeat | 0.925 % | 0.920 % | 0.869 % | ok |
| line-fill corr | -0.2043 | -0.1401 | -0.159 | better |
| repeated 3-grams | 110 | 103 | 102 | ok |
| repeated 4-grams | 1 | 4 | 1 | ok |

## The diagnostic that matters

Two measurements explain why this round only half-worked.

1. **Stationary resampling cannot reach the type count.** Drawing 23,120 tokens i.i.d.
   from the real unigram gives 3,517 distinct types, not 4,831. The real text carries
   37 % more types than its own frequency profile implies. So types / hapax / TTR
   cannot be fixed by reweighting; they need an explicit novelty channel.
2. **Real hapaxes are isolated, not clustered.** Of the 3,267 real hapax types, only
   17.9 % have a Hamming-1 neighbour on the same page, against 72.4 % for types with
   count >= 3. Rare types sit away from the dense neighbourhoods.

My novelty channel does the opposite of (2): it builds new words by recombining a
real stem with affixes that stem licenses, which lands the new type one edit away
from an existing one. That is exactly why corpus MPD climbs to 0.848 whenever the
channel is switched on, and why per-page MPD falls (the new types arrive isolated
inside pages that already had their neighbours).

With the novelty channel **off** and the positional length term on, the static layer
is nearly exact: types/page 174 vs 177, MPD corpus 0.773 vs 0.7815, MPD per page
0.538 vs 0.5411, H2 1.904 vs 1.9304, decile 5.31 -> 4.41 vs 5.33 -> 4.43. Everything
except types / hapax / TTR, which is the productivity gap above.

## Round 3 plan

* Novelty at the **stem** level, not the affix level: mint new stems from stem-internal
  material so new types land >= 2 edits from existing types, then dress them with real
  affixes. That should raise types and hapax share without inflating MPD corpus.
* Rebalance the sandhi multipliers (`qo_elsewhere` up, `qo_after_y` down) together with
  `lift_exp` so q-share reaches 18 % while boundary MI stays at 0.249 - round 2 shows
  those two move against each other when only one is touched.
* Keep the positional length term (it fixed the decile gradient outright).

Files: `SYNTH2_B_ZL3b-n.txt` (round-2 corpus, same IVTFF layout), `METRICS_R2.json`,
round-1 files unchanged in the same folder.
