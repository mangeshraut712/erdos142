#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/resistance.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_resistance.py > "$dest/resistance.json"
cmp resistance_checks.json "$dest/resistance.json"
cat "$dest/resistance.json"
./lean.sh Resistance.lean > "$dest/Resistance.log"
cat "$dest/Resistance.log"
if grep -E 'warning|error|[s]orryAx' "$dest/Resistance.log"; then exit 1; fi
[ "$(grep -Ec "^'Resistance\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/Resistance.log")" -eq 8 ]
echo 'effective resistance checks passed'
