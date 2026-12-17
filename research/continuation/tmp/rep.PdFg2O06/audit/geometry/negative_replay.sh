#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
base="$(pwd)"
dest="$(mktemp -d "$base/replay/negative.XXXXXX")"
export TMPDIR="$dest"
printf '%s\n' "$dest"
./local.sh negative_cert.py --write-cpp "$dest/h.cpp"
"${CXX:-clang++}" -O3 -std=c++17 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all "$dest/h.cpp" -o "$dest/h"
"$dest/h" > "$dest/cpp.json"
./local.sh negative_cert.py > "$dest/python.json" 2> "$dest/analytic.json" || { cat "$dest/analytic.json"; exit 1; }
./local.sh - "$dest" <<'PY'
import json,sys
from pathlib import Path
d=Path(sys.argv[1])
p,c,a=[json.loads((d/k).read_text()) for k in ('python.json','cpp.json','analytic.json')]
assert p==c
out={'algebra':a,'witness':p}
saved=Path('negative_witness.json')
if saved.is_file(): assert json.loads(saved.read_text())==out
print(json.dumps(out,sort_keys=True,indent=2))
PY
