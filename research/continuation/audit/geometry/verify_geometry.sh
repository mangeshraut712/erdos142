#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
base="$(pwd)"
mkdir -p "$base/replay"
dest="$(mktemp -d "$base/replay/geometry.XXXXXX")"
export TMPDIR="$dest"
printf '%s\n' "$dest"
for item in high outer third negative; do
    "./${item}_replay.sh" >"$dest/$item.log"
    tail -n +2 "$dest/$item.log" | cmp - "${item}_witness.json"
    echo "$item integer comparison OK"
done
for item in outer third negative; do
    "./local.sh" "verify_$item.py" >"$dest/${item}_geometry.json"
    cmp "$dest/${item}_geometry.json" "${item}_geometry.json"
    echo "$item linear implications OK"
done
./local.sh verify_bottom.py >"$dest/bottom.log"
./local.sh pullback_check.py >"$dest/pullback.json"
cmp "$dest/pullback.json" pullback_check.json
./local.sh check_adaptive.py >"$dest/adaptive.json"
cmp "$dest/adaptive.json" adaptive_checks.json
./local.sh check_direct.py >"$dest/direct.json"
cmp "$dest/direct.json" direct_checks.json
echo 'auxiliary checks OK' 
for item in GeometryRigidity ThirdSupport ThirdMixed NegativeStrip; do
    ./lean.sh -o "$item.olean" "$item.lean" >"$dest/$item.log"
    cat "$dest/$item.log"
    if grep -E 'warning|error|[s]orryAx' "$dest/$item.log"; then exit 1; fi
done
./arc_replay.sh
echo 'geometry replay OK'
