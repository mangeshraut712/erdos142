#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
stage=$(mktemp -d ../replay.XXXXXXXX)
trap 'rm -rf "$stage"' EXIT
cp ../fresh_certificate/*.py ../fresh_certificate/*.sh ../fresh_certificate/*.cpp "$stage/"
sh "$stage/run.sh" > "$stage/cert.log"
cmp "$stage/cert.log" ../fresh_certificate/run.log
(cd "$stage" && python3 oracle_check.py > oracle.log)
cmp "$stage/oracle.log" ../fresh_certificate/oracle.log
cat "$stage/oracle.log"
echo 'Certificate checks and profile regeneration agree'
cp ../fresh_volume/*.py ../fresh_volume/run.sh "$stage/"
sh "$stage/run.sh" > "$stage/volume.log"
cmp "$stage/volume.log" ../fresh_volume/checks.log
cmp "$stage/G.txt" ../fresh_volume/G.txt
cmp "$stage/D.txt" ../fresh_volume/D.txt
python3 - <<'PY'
from pathlib import Path
import json
w=json.loads(Path('../audit/geometry/rim_witness.json').read_text())['witness']
for file,k,n in [('G','nested',886),('D','density',443)]:
 a=list(map(int,Path('../fresh_volume/'+file+'.txt').read_text().split()))
 assert a==w[k] and len(a)==n
 print(k,len(a),sum(a))
PY
echo 'Continuous estimates and both signed tables agree'
python3 ../fresh_geometry/check.py
python3 hinge.py > "$stage/hinge.log"
cmp "$stage/hinge.log" hinge.log
cat "$stage/hinge.log"
python3 regression.py
python3 grids.py > "$stage/grids.json"
cmp grids.json "$stage/grids.json"
cmp grids.json ../moduli_review/grids.json
python3 - <<'PY'
import json
p=json.load(open('grids.json'))['sections']
print('sections, proper pairs, equal doubles',len(p),sum(x['proper_pairs'] for x in p),sum(x['collapsed_pairs'] for x in p))
PY
cp *.lean lean.sh check_lean.sh "$stage/"
sh "$stage/check_lean.sh" > "$stage/lean.log"
cmp lean.log "$stage/lean.log"
cat "$stage/lean.log"
(cd ../moduli_review && shasum -a 256 -c manifest.sha256) > "$stage/originals"
echo 'Original review manifest verified'
