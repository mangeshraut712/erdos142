#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/verify-signed.XXXXXX")"
export TMPDIR="$dest"
printf '%s\n' "$dest"
./signed_replay.sh > "$dest/integers.log"
tail -n +2 "$dest/integers.log" | cmp - signed_witness.json
echo 'two integer computations agree'
./local.sh verify_signed.py > "$dest/geometry.json"
cmp "$dest/geometry.json" signed_geometry.json
./local.sh - "$dest/geometry.json" <<'PY'
import json,sys
d=json.load(open(sys.argv[1]))
assert sum(d.values())==147
print('147 implications confirmed')
PY
for item in ThirdSupport ThirdMixed Nested NestedMixed HighInput PlaneInput SignedInput; do
    ./lean.sh -o "$item.olean" "$item.lean" >"$dest/$item.log"
    cat "$dest/$item.log"
    if grep -E 'warning|error|[s]orryAx' "$dest/$item.log"; then exit 1; fi
done
cat "$dest/Nested.log" "$dest/NestedMixed.log" > "$dest/axioms.log"
[ "$(grep -Ec "^'Nested\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/axioms.log")" -eq 12 ]
[ "$(grep -Ec "^'HighInput\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/HighInput.log")" -eq 8 ]
[ "$(grep -Ec "^'PlaneInput\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/PlaneInput.log")" -eq 9 ]

[ "$(grep -Ec "^'SignedInput\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/SignedInput.log")" -eq 12 ]
echo 'signed replay OK'
