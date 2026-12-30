#!/bin/sh
# Wave 21 lane A, the whole lane in order, about six minutes on one core.
set -e
cd "$(dirname "$0")"
python3 w21run.py e01
python3 w21run.py e01 real 10
python3 w21run.py e01 real 10
python3 w21run.py e01 real 10
python3 w21run.py e01m
python3 w21run.py e02
python3 w21run.py e03
python3 w21run.py e03m
python3 w21run.py e04
python3 w21run.py e04m
python3 w21run.py e05
python3 w21run.py e06
