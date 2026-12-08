#!/bin/sh
# a month's true-up: the tests first, then the pipeline
set -e
python -m pytest -q
python -m trueup --month "$1"
