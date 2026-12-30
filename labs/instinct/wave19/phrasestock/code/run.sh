#!/bin/sh
# Wave 19 lane B: the whole lane, in order.  ~4 minutes on one core.
set -e
cd "$(dirname "$0")"
python3 w19brun.py anatomy
W19_REPS=60 python3 w19brun.py control
W19_REPS=30 python3 w19brun.py relined
python3 w19brun.py closed
python3 w19brun.py position
python3 w19brun.py topk
python3 w19brun.py it2a
python3 w19brun.py iid
python3 w19brun.py decomp
python3 w19brun.py withdraw
