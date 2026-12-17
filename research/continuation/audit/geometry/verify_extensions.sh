#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/extensions.XXXXXX")"
export TMPDIR="$dest"
printf '%s\n' "$dest"
for item in gate_audit ceiling_replay; do
    "./$item.sh" > "$dest/$item.log"
    echo "$item integer comparison OK"
done
tail -n +2 "$dest/gate_audit.log" | cmp - gate_audit.json
tail -n +2 "$dest/ceiling_replay.log" | cmp - ceiling_witness.json
./local.sh verify_ceiling.py > "$dest/ceiling.json"
cmp "$dest/ceiling.json" ceiling_geometry.json
echo 'ceiling geometry OK'
./local.sh check_quartet.py > "$dest/quartet.json"
cmp "$dest/quartet.json" quartet_checks.json
echo 'quartet checks OK'
for item in ThirdSupport ThirdMixed Ceiling; do
    ./lean.sh -o "$item.olean" "$item.lean" >"$dest/$item.log"
    cat "$dest/$item.log"
    if grep -E 'warning|error|[s]orryAx' "$dest/$item.log"; then exit 1; fi
done
[ "$(grep -Ec "^'Ceiling\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/Ceiling.log")" -eq 9 ]
echo 'extensions replay OK'
