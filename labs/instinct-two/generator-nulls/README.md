# gen — generator and nulls (EXP-44)

Read `PRE_REGISTRATION.md` first (frozen before the first build), then `REPORT.md`.

```bash
# from the repository root
python3 labs/instinct-two/generator-nullserator-nulls/final.py            # the pre-registered run (~2.5 min)
python3 labs/instinct-two/generator-nullserator-nulls/score.py labs/instinct-two/generator-nullserator-nulls/corpora/SYNTH44_final_s21.txt
python3 labs/instinct-two/generator-nullserator-nulls/run.py --seeds 11 12 13 --params '{"zipf": 0.92}'
```

Nothing here pushes to the remote. `corpora/` holds one delivered corpus; the rest are
reproducible from `build.py --seed N`.
