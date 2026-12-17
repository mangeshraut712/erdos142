#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
shasum -a 256 -c manifest.sha256
python3 test.py >replay.log
diff -u tests.log replay.log
python3 inputs.py >replay.in
diff -u in.txt replay.in
c++ -O3 -std=c++17 search.cpp -o search
./search <in.txt >search-replay.log
diff -u search.log search-replay.log
python3 validate.py
