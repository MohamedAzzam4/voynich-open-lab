#!/bin/sh
# Wave 20 lane A: the whole lane, in order.  About 40 minutes on one core.
# Each `go` stage runs until its time budget is spent and resumes on the next
# call, so the lane can be run in pieces; every stage writes one part per corpus.
set -e
cd "$(dirname "$0")"
python3 w20arun.py e01
python3 w20arun.py e02
python3 w20arun.py go e03 100;  python3 w20arun.py go e03 100
python3 w20arun.py go e03 100;  python3 w20arun.py go e03 100
python3 w20arun.py go e03 100;  python3 w20arun.py go e03 100
python3 w20arun.py go e03 100
python3 w20arun.py go e03m 100; python3 w20arun.py go e03m 100
python3 w20arun.py go e03m 100; python3 w20arun.py go e03m 100
python3 w20arun.py go e04 100;  python3 w20arun.py go e04 100
python3 w20arun.py go e04 100;  python3 w20arun.py go e04 100
python3 w20arun.py go e05 100;  python3 w20arun.py go e05 100
python3 w20arun.py go e06 100;  python3 w20arun.py go e06 100
python3 w20arun.py e07
python3 w20arun.py e09
python3 w20arun.py e08
