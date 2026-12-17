#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/profile-shears.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_profile_shears.py > "$dest/shears.json"
cmp profile_shear_checks.json "$dest/shears.json"
cat "$dest/shears.json"
./lean.sh ProfileShears.lean > "$dest/ProfileShears.log"
cat "$dest/ProfileShears.log"
if grep -E 'warning|error\(|error:|[s]orryAx' "$dest/ProfileShears.log"; then exit 1; fi
[ "$(grep -Ec "^'ProfileShears\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/ProfileShears.log")" -eq 10 ]
[ "$(grep -Ec "^'ProfileShears\.forbidden_sum' depends on axioms: \[propext\]$" "$dest/ProfileShears.log")" -eq 1 ]
echo 'offset and residue checks passed'
