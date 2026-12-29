#!/bin/sh
# Reproduce the finite checks. Extended cardinality tables are inputs here.
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
: "${LEAN:=lean}" "${CXX:=c++}" "${PYTHON:=python3}"
"$LEAN" --version
for id in 'Occupancy o' 'Trace t' 'Thresholds s' 'Local locallean' 'Heights heights'; do
  set -- $id
  "$LEAN" "$1.lean" > "$work/$2.log"
  if grep -E 'warning:|error:|sorryAx' "$work/$2.log"; then exit 1; fi
  cmp "$work/$2.log" "$2.log"
  echo "$1.lean passed"
done
for id in 'verify23 v23' 'parity parity' 'symmetric symmetric'; do
  set -- $id
  "$CXX" -O2 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all "$1.cpp" -o "$work/$1"
  "$work/$1" < base3 > "$work/$2.log"
  cmp "$work/$2.log" "$2.log"
  echo "$1.cpp passed"
done
for id in 'local_checks local' 'partitions partitions' 'lifts lifts' 'reflected reflected' 'residues residues' 'joint joint' 'scaling scaling' 'price_check price'; do
  set -- $id
  "$PYTHON" "$1.py" --extended > "$work/$2.log"
  cmp "$work/$2.log" "$2.log"
  echo "$1.py passed"
done
