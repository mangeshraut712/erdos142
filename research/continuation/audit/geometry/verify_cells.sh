#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/verify-cells.XXXXXX")"
export TMPDIR="$dest"
printf '%s\n' "$dest"
./cells_replay.sh > "$dest/integers.log"
tail -n +2 "$dest/integers.log" | cmp - cells_witness.json
./local.sh cells_summary.py | cmp - cells_summary.tex
echo 'two integer computations agree'
./local.sh verify_cells.py > "$dest/geometry.json"
cmp "$dest/geometry.json" cells_geometry.json
./local.sh verify_cells_terminal.py > "$dest/terminal.json"
cmp "$dest/terminal.json" cells_terminal.json
./local.sh - "$dest" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1])
for file,n in zip(['geometry','terminal'],[140,45]):
    data=json.loads((p/(file+'.json')).read_text())
    assert sum(data.values())==n
    print(n,file,'implications confirmed')
PY
./lean.sh CellsInput.lean >"$dest/CellsInput.log" || { cat "$dest/CellsInput.log"; exit 1; }
cat "$dest/CellsInput.log"
if grep -E 'warning|error|[s]orryAx' "$dest/CellsInput.log"; then exit 1; fi
[ "$(grep -Ec "^'CellsInput\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/CellsInput.log")" -eq 25 ]
echo 'cells replay OK'
