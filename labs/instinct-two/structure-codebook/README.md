# Lane: structure (the arrangement layer, formalised)

Question this lane owns: what mechanism produces the arrangement layer, and which formal
model survives it?

- `EXP-45` sandhi mechanism, concentration of the boundary MI, residual word-order information.
- `EXP-46` type inventory: which channel supplies the 37% excess, and is it page-local?
- `EXP-49` formal model comparison: verbose cipher, codebook with a key, constrained grammar,
  hoax, Markov words.
- `EXP-50` post hoc, exploratory: closed position-conditioned word table + junction rule +
  repeat rate.

Read `REPORT.md` for the findings and `PREREGISTRATION.md` for the thresholds that were fixed
before any run. Results are written through `lib.stats.write_result` to `results/`.

Run from this directory:

    python3 exp45.py && python3 exp46.py && python3 exp49.py

Everything imports from `labs/instinct-two/lib`; this lane adds only `lanemetrics.py` (four
measures the shared lib does not own) and `models.py` (the generators). No parser here.
