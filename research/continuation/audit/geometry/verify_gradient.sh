#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/gradient.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_gradient.py > "$dest/gradient.json"
cmp "$dest/gradient.json" gradient_checks.json
cat "$dest/gradient.json"
./lean.sh GradientObstruction.lean > "$dest/gradient.log" || { cat "$dest/gradient.log"; exit 1; }
cat "$dest/gradient.log"
if grep -E 'warning|error|[s]orryAx' "$dest/gradient.log"; then exit 1; fi
[ "$(grep -Ec "^'GradientObstruction\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/gradient.log")" -eq 8 ]
echo 'gradient checks passed'
