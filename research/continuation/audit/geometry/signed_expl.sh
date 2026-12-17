#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
export TMPDIR="$PWD/replay"
./local.sh build_signed_scan.py
clang++ -O3 -std=c++17 signed_expl.cpp -o replay/signed_expl
exec ./replay/signed_expl "$@" < "$(ls replay/plane.*/parameters | tail -1)"
