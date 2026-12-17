#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/fold.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_fold.py > "$dest/fold.json"
cmp "$dest/fold.json" fold_checks.json
echo '42 finite mesh tests passed'
./lean.sh FoldRate.lean > "$dest/fold.log" || { cat "$dest/fold.log"; exit 1; }
cat "$dest/fold.log"
if grep -E 'warning|error|[s]orryAx' "$dest/fold.log"; then exit 1; fi
[ "$(grep -Ec "^'FoldRate\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/fold.log")" -eq 6 ]
echo 'folding tests passed'
