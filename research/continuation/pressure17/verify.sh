#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
shasum -a 256 -c manifest.sha256
sh check.sh -o Layers.olean Layers.lean >lean.log 2>&1 || { cat lean.log; exit 1; }
cat lean.log
test "$(grep -Fc 'depends on axioms: [propext, Classical.choice, Quot.sound]' lean.log)" = 3
ext=$(cd ../../dec13-prize/external && pwd)
export PATH="$ext/lean-4.34.1-darwin_aarch64/bin:$PATH" LEAN_PATH="$PWD:$(cat "$ext/mathpath.txt")" LEAN_NUM_THREADS=2
"$ext/lean-4.34.1-darwin_aarch64/bin/leanchecker" -v Layers > replay.log 2>&1 || { tail replay.log; exit 1; }
tail -4 replay.log
python3 test.py
