#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/time.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_jet_time.py > "$dest/time.json"
cmp jet_time_checks.json "$dest/time.json"
cat "$dest/time.json"
./lean.sh JetTime.lean > "$dest/JetTime.log"
cat "$dest/JetTime.log"
if grep -E 'warning|error|[s]orryAx' "$dest/JetTime.log"; then exit 1; fi
[ "$(grep -Ec "^'JetTime\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/JetTime.log")" -eq 6 ]
[ "$(grep -Ec "^'JetTime.ten_sites' depends on axioms: \[propext, Quot.sound\]$" "$dest/JetTime.log")" -eq 1 ]
echo 'changed time checks passed'
