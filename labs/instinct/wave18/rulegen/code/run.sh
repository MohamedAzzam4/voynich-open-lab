#!/bin/sh
# Wave 18 lane A, in order. Every experiment resumes: a corpus already in its
# data file is skipped, so this can be re-run and interrupted freely.
set -e
cd "$(dirname "$0")"
python3 w18arun.py e01          # published against exact E, both arms
python3 w18arun.py e02          # the five rungs, both arms
python3 w18arun.py e03 0 26     # every corpus's own generator
python3 w18arun.py e03s         # the ratio summary
python3 w18arun.py e04          # the generator's seed spread
python3 w18arun.py e05          # the controls
python3 w18arun.py e06          # the withdrawal list
python3 w18arun.py t            # every CSV table
