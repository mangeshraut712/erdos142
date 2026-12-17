#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
python3 comparisons.py
python3 deletions.py
python3 endpoints.py
