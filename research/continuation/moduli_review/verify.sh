#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
a=$PWD
tmp=$(mktemp -d "$a/new.XXXXXXXX")
echo "$tmp"
if test "${1:-}" = --full; then sh replay.sh; fi
sh lean.sh -DwarningAsError=true TypeTransfer.lean > "$tmp/lean.log"
cmp "$tmp/lean.log" transfer2.log
../audit/geometry/local.sh "$a/inputs.py" > "$tmp/inputs.log"
cmp "$tmp/inputs.log" inputs.log
python3 -B endpoint.py > "$tmp/endpoint.json"
cmp "$tmp/endpoint.json" endpoint.json
python3 -B grids.py > "$tmp/grids.json"
cmp "$tmp/grids.json" grids.json
python3 -B - <<'PY'
import json
from fractions import Fraction as F
y=json.load(open('grids.json'))
a=y['sections']
assert len(a)==19 and {i['m'] for i in a}=={3,4,5,6,8,12,16,20,24,32}
assert sum(i['collapsed_pairs'] for i in a)==5529
assert sum(i['proper_pairs'] for i in a)==658113
assert {k for i in a for k in i['parts']}=={'H','L','Q','Q+', "Q'"}
u=json.load(open('endpoint.json'))['562123001']
cost=F(6475,16)+F(1,2)+13
assert min(u['X'][0],u['Z'][0])-cost>323 and u['R']-270-13==618
print('New checks matched including exact-rate margins, translated grids and conditional Lean proof.')
PY
