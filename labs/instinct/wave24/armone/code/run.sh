#!/bin/sh
# Wave 24 lane A: the whole lane, one stage at a time.  Each stage writes its own
# data file before the next starts, and every arm and seed writes its own part
# under data/parts/, so a stopped run leaves what it has and resumes.
set -e
cd "$(dirname "$0")"
python3 w24run.py check
python3 w24run.py repro
for i in 1 2 3 4 5 6 7 8; do python3 w24run.py grid --budget 300; done
for i in 1 2 3; do python3 w24run.py dir --budget 300; done
python3 w24run.py drop --budget 300
python3 w24surface.py
