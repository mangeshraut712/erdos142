#!/bin/sh
set -eu
umask 077
P=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
R=$(CDPATH= cd -- "$P/../../../.." && pwd)
S="$R/output/erdos142_sparse_counts"
D="${LEAN_HOME142:-$R/.verification-runs/dec13-prize/external}"
export LEAN_PATH=$(cat "$D/mathpath.txt")
export LEAN_NUM_THREADS=2
cd "$P"
python3 -B "$S/check_small_sets.py" >replay.json
cmp "$S/checks.json" replay.json
"$D/lean-4.34.1-darwin_aarch64/bin/lean" -DautoImplicit=false "$S/Stopping.lean" >stopping.log
test "$(grep -F -c 'depends on axioms: [propext, Classical.choice, Quot.sound]' stopping.log)" = 3
shasum -a 256 "$S"/small_sets.tex "$S"/Stopping.lean "$S"/check_small_sets.py replay.json stopping.log
