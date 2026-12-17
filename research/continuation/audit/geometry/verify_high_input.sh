#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/verify-high-input.XXXXXX")"
export TMPDIR="$dest"
printf '%s\n' "$dest"
./high_input_replay.sh > "$dest/integers.log"
tail -n +2 "$dest/integers.log" | cmp - high_input_witness.json
echo 'two integer computations agree'
./local.sh verify_high_input.py > "$dest/geometry.json"
cmp "$dest/geometry.json" high_input_geometry.json
./local.sh - "$dest/geometry.json" <<'PY'
import json,sys
d=json.load(open(sys.argv[1]))
assert sum(d.values())-d['empty']-d['possible']==203
print('203 implications confirmed')
PY
for item in ThirdSupport ThirdMixed Nested NestedMixed HighInput; do
    ./lean.sh -o "$item.olean" "$item.lean" >"$dest/$item.log"
    cat "$dest/$item.log"
    if grep -E 'warning|error|[s]orryAx' "$dest/$item.log"; then exit 1; fi
done
cat "$dest/Nested.log" "$dest/NestedMixed.log" > "$dest/axioms.log"
[ "$(grep -Ec "^'Nested\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/axioms.log")" -eq 12 ]
[ "$(grep -Ec "^'HighInput\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/HighInput.log")" -eq 8 ]
echo 'high input replay OK'
