#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/periods.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_periods.py > "$dest/periods.json"
cmp period_checks.json "$dest/periods.json"
cat "$dest/periods.json"
./lean.sh PeriodHits.lean > "$dest/PeriodHits.log"
cat "$dest/PeriodHits.log"
if grep -E 'warning|error|[s]orryAx' "$dest/PeriodHits.log"; then exit 1; fi
[ "$(grep -Ec "^'PeriodHits\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/PeriodHits.log")" -eq 12 ]
echo 'unrestricted torsion period checks passed'
