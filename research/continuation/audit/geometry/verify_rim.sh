#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/verify-rim.XXXXXX")"
export TMPDIR="$dest"
printf '%s\n' "$dest"
./rim_replay.sh > "$dest/integers.log"
tail -n +2 "$dest/integers.log" | cmp - rim_witness.json
./local.sh rim_summary.py | cmp - rim_summary.tex
echo 'two integer computations agree'
./local.sh verify_rim.py > "$dest/geometry.json"
cmp "$dest/geometry.json" rim_geometry.json
./local.sh verify_rim_terminal.py > "$dest/terminal.json"
cmp "$dest/terminal.json" rim_terminal.json
./local.sh - "$dest" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1])
for file,n in zip(['geometry','terminal'],[153,45]):
    data=json.loads((p/(file+'.json')).read_text())
    assert sum(data.values())==n
    print(n,file,'implications confirmed')
PY
./lean.sh RimInput.lean >"$dest/RimInput.log" || { cat "$dest/RimInput.log"; exit 1; }
cat "$dest/RimInput.log"
if grep -E 'warning|error|[s]orryAx' "$dest/RimInput.log"; then exit 1; fi
[ "$(grep -Ec "^'RimInput\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/RimInput.log")" -eq 27 ]
echo 'rim replay OK'
