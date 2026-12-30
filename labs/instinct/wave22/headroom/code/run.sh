#!/bin/sh
# The whole lane.  ~1 minute on one core, Python 3.10, numpy and scipy, no network.
set -e
cd "$(dirname "$0")"
python3 w22run.py e01     # the 33-object table and the reproduction check
python3 w22run.py e02     # the forms, out of sample, and the extrapolation
python3 w22run.py e03     # the tilt on every object, with its null
python3 w22run.py e04     # the six generators against the tilt
