#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/cyclotomic.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_cyclotomic.py > "$dest/cyclotomic.json"
cmp cyclotomic_checks.json "$dest/cyclotomic.json"
cat "$dest/cyclotomic.json"
./lean.sh CyclotomicFilters.lean > "$dest/CyclotomicFilters.log"
cat "$dest/CyclotomicFilters.log"
if grep -E 'warning|error|[s]orryAx' "$dest/CyclotomicFilters.log"; then exit 1; fi
[ "$(grep -Ec "^'CyclotomicFilters\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/CyclotomicFilters.log")" -eq 12 ]
echo 'integer relation checks passed'
