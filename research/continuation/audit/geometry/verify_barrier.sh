#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/boxbudget.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_barrier.py > "$dest/barrier.json"
cmp barrier_checks.json "$dest/barrier.json"
cat "$dest/barrier.json"
./lean.sh BoxBudget.lean > "$dest/BoxBudget.log"
cat "$dest/BoxBudget.log"
if grep -E 'warning|error|[s]orryAx' "$dest/BoxBudget.log"; then exit 1; fi
[ "$(grep -Ec "^'BoxBudget\..*' depends on axioms: \[propext, (Classical.choice, )?Quot.sound\]$" "$dest/BoxBudget.log")" -eq 8 ]
echo 'box deletion budget checks passed'
