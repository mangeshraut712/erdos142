#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
export LC_ALL=C
shasum -a 256 -c manifest.sha256
c++ -std=c++17 -O3 bounds.cpp -o bounds
c++ -std=c++17 -O3 certify.cpp -o certify
./bounds <ranges >bounds.replay
diff -u bounds.log bounds.replay
python3 create.py >unsorted.replay
sort -nk2 unsorted.replay >targets.replay
diff -u targets targets.replay
./certify <targets >results.replay
diff -u results results.replay
python3 check.py
