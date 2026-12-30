#!/bin/sh
# Reproduce the whole battery. Needs python3 (stdlib only) and the files in data/.
set -e
cd "$(dirname "$0")"
python3 parse_vms.py data/IT2a-n.txt vms
python3 battery.py      # out/results.json
python3 battery2.py     # out/heldout_equal.json, out/wordlen_glyph.json
python3 battery3.py     # out/part3.json
python3 battery4.py     # out/part4.json
python3 battery5.py     # out/part5.json
python3 scorecard.py    # out/part6.json, out/scorecard.json
python3 make_report.py  # REPORT.md
