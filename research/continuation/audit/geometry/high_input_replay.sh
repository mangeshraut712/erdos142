#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
dest="$(mktemp -d "$PWD/replay/high_input.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh high_input_cert.py --parameters > "$dest/parameters"
clang++ -O3 -std=c++17 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all high_input_state.cpp -o "$dest/cpp"
"$dest/cpp" < "$dest/parameters" > "$dest/cpp.txt"
./local.sh high_input_cert.py > "$dest/python.json"
./local.sh - "$dest" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1])
data=json.loads((p/'python.json').read_text())
result={}
for row in (p/'cpp.txt').read_text().splitlines():
    key,*values=row.split()
    assert key not in result
    result[key]=int(values[0]) if len(values)==1 else list(map(int,values))
assert result==data['witness'],{k:(result.get(k),data['witness'].get(k)) for k in result.keys()|data['witness'].keys() if result.get(k)!=data['witness'].get(k)}
saved=Path('high_input_witness.json')
if saved.is_file():assert data==json.loads(saved.read_text())
print(json.dumps(data,indent=2,sort_keys=True))
PY
