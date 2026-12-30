#!/bin/sh
# Wave 22 lane A, the whole lane in order, about eight minutes on one core.
# Every stage that generates a stream writes one part per arm and seed, so the
# arm stage resumes where it stopped and the merge stage rebuilds every table.
set -e
cd "$(dirname "$0")"
python3 w22run.py check
python3 w22run.py bands
python3 w22run.py ref
python3 w22run.py arms 20
python3 w22run.py arms 20
python3 w22run.py arms 20
python3 w22run.py arms 20
python3 w22run.py tables
