#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/folding.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_jet_folding.py > "$dest/folding.json"
cmp jet_folding_checks.json "$dest/folding.json"
cat "$dest/folding.json"
./lean.sh JetFolding.lean > "$dest/JetFolding.log"
cat "$dest/JetFolding.log"
if grep -E 'warning|error|[s]orryAx' "$dest/JetFolding.log"; then exit 1; fi
[ "$(grep -Ec "^'JetFolding\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/JetFolding.log")" -eq 5 ]
[ "$(grep -Ec "^'JetFolding\..*' depends on axioms: \[propext, Quot.sound\]$" "$dest/JetFolding.log")" -eq 3 ]
echo 'common fold checks passed'
