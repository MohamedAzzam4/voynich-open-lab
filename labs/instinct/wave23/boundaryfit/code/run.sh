#!/bin/sh
# Wave 23 lane A, the whole lane.  Each stage writes its own file before the
# next starts, so a stopped run leaves what it has.
set -e
cd "$(dirname "$0")"
python3 w23run.py check
python3 w23run.py bdiag
python3 w23run.py fit
python3 w23run.py realize
python3 w23run.py arms
python3 w23run.py lamarms
python3 w23run.py size
python3 w23run.py caps
python3 w23run.py tables
