#!/bin/sh
# Temporary instrumentation to obtain all coordinates, not only the summaries.
set -eu
umask 077
cd "$(dirname "$0")/.."
a="$PWD"
g="$a/../audit/geometry"
tmp="$(mktemp -d "$a/replay/export.XXXXXX")"
export TMPDIR="$tmp"
cd "$g"
./local.sh rim_cert.py --parameters >"$tmp/params.txt"
python3 -B - "$tmp" <<'PY'
from pathlib import Path
from sys import argv
p=Path('rim_state.cpp').read_text()
key='report(x,M,"X"); report(z,M,"Z");'
assert p.count(key)==1
code=r'''
            for (auto z0 : {&x,&z}) {
                for(int r=-100;r<=100;r++){
                    for(int j=0;j<width;j++) std::cerr << z0->at(index(r,j)) << (j==width-1?'\n':' ');
                }
            }
'''
Path(argv[1],'instrumented.cpp').write_text(p.replace(key,key+code))
PY
clang++ -std=c++17 -Wall -Wextra -Werror -O3 -I. -fsanitize=undefined -fno-sanitize-recover=all "$tmp/instrumented.cpp" -o "$tmp/print"
"$tmp/print" <"$tmp/params.txt" >"$tmp/summary" 2>"$tmp/grids"
python3 -B - "$tmp" <<'PY'
from pathlib import Path
import sys,json,hashlib
d=Path(sys.argv[1])
w=json.loads(Path('rim_witness.json').read_text())['witness']
keys={}
for row in (d/'summary').read_text().splitlines():
    k,*a=row.split()
    assert k not in keys
    keys[k]=int(a[0]) if len(a)==1 else list(map(int,a))
assert keys==w
data=(d/'grids').read_bytes()
assert data.count(b'\n')==402
print(hashlib.sha256(data).hexdigest(),len(data))
PY
cp "$tmp/grids" "$a/replay/profile.txt"
