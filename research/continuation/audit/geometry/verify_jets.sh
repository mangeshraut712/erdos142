#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/jets.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_jets.py > "$dest/algebra.json"
cmp jet_checks.json "$dest/algebra.json"
cat "$dest/algebra.json"
./lean.sh JetEncoding.lean > "$dest/JetEncoding.log"
cat "$dest/JetEncoding.log"
if grep -E 'warning|error|[s]orryAx' "$dest/JetEncoding.log"; then exit 1; fi
[ "$(grep -Ec "^'JetEncoding\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/JetEncoding.log")" -eq 7 ]
echo 'jet algebra checks passed'
