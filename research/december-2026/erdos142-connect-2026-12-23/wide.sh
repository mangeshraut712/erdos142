#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
: "${ANTT:?Set ANTT to the local path to rattle/antt}"
export PATH="$ANTT/target/debug:$ANTT/target/release:$PATH"
export LC_ALL=C
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir "$work/src"; cp src/Lib.antt "$work/src"; cp widegen.py replay.py "$work"
cd "$work"
python3 - <<'PY'
from pathlib import Path
import os,json
lib=Path(os.environ['ANTT'])/'lib'
Path('antt-project.json').write_text(json.dumps(dict(name='erdos',mounts={'std':str(lib),'native':str(lib/'native')},**{'native-extensions':['nat']})))
PY
python3 widegen.py >src/Rows.antt
antt check --no-cache src
antt print --no-cache --standalone src/Rows.antt > Wide.full
python3 replay.py Wide.full Wide.core.antt
antt-core --kernel new --allow-native-ext nat -j 1 Wide.core.antt
shasum -a 256 src/Rows.antt Wide.core.antt
python3 - <<'PY'
from pathlib import Path
p=Path('src/Rows.antt')
s=p.read_text()
for n in (23,24):
    h=s.index('pub full'+str(n)+' :')
    assert ' ≤ 9 *' in s[h:s.index('\nfull'+str(n)+' ',h)]
    s=s[:h]+s[h:].replace(' ≤ 9 *',' + 1 ≤ 9 *',1)
p.write_text(s)
PY
if antt check --no-cache src >reject 2>&1; then exit 1; fi
grep 'TypeMismatch' reject | cut -c1-128
test "$(grep -c TypeMismatch reject)" -eq 2
