#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
export TMPDIR="$PWD/replay"
./local.sh build_seven_scan.py
clang++ -O3 -std=c++17 seven_expl.cpp -o replay/seven_expl
exec ./replay/seven_expl "$@" < "$(ls replay/plane.*/parameters | tail -1)"
