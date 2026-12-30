# gen — generator and nulls (EXP-44)

Read `PRE_REGISTRATION.md` first (frozen before the first build), then `REPORT.md`.

```bash
# from the repository root
python3 labs/instinct-two/gen/final.py            # the pre-registered run (~2.5 min)
python3 labs/instinct-two/gen/score.py labs/instinct-two/gen/corpora/SYNTH44_final_s21.txt
python3 labs/instinct-two/gen/run.py --seeds 11 12 13 --params '{"zipf": 0.92}'
```

Nothing here pushes to the remote. `corpora/` holds one delivered corpus; the rest are
reproducible from `build.py --seed N`.
