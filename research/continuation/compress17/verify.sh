#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
shasum -a 256 -c manifest.sha256
python3 generate.py | cmp - Compress.lean
sh check.sh -o Compress.olean Compress.lean >lean.log 2>&1 || { cat lean.log; exit 1; }
cat lean.log
test "$(grep -Fc 'depends on axioms: [propext, Quot.sound]' lean.log)" = 12
ext=$(cd ../../dec13-prize/external && pwd)
export PATH="$ext/lean-4.34.1-darwin_aarch64/bin:$PATH" LEAN_PATH="$PWD:$(cat "$ext/mathpath.txt")" LEAN_NUM_THREADS=2
leanchecker -v Compress > replay.log 2>&1 || { tail replay.log; exit 1; }
tail -4 replay.log
python3 test.py
