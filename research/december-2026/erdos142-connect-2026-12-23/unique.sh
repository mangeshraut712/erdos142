#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
: "${ANTT:?Set ANTT to the local path to rattle/antt}"
export PATH="$ANTT/target/debug:$ANTT/target/release:$PATH"
export LC_ALL=C
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir "$work/src"; cp src/Lib.antt "$work/src"; cp unique.py replay.py "$work"
cd "$work"
python3 - <<'PY'
from pathlib import Path
import os,json
lib=Path(os.environ['ANTT'])/'lib'
Path('antt-project.json').write_text(json.dumps(dict(name='erdos',mounts={'std':str(lib),'native':str(lib/'native')},**{'native-extensions':['nat']})))
PY
python3 unique.py >src/Rows.antt
grep '^-- Height' src/Rows.antt
antt check --no-cache src
antt print --no-cache --standalone src/Rows.antt > Unique.full
python3 replay.py Unique.full Unique.core.antt
antt-core --kernel new --allow-native-ext nat -j 1 Unique.core.antt
shasum -a 256 src/Rows.antt Unique.core.antt
python3 - <<'PY'
from pathlib import Path
import subprocess
p=Path('src/Rows.antt')
s=p.read_text()
# Strengthen each bound by one unit, separately.
for name in ['unique','optimal','strictGap']+[n+str(t) for t in range(1,17) for n in ('minimum','witness')]:
    b=s.index('\n'+name+' ',s.index('pub '+name+' :'))
    a=s.rindex(' ≤ ',0,b)
    p.write_text(s[:a]+' + 1'+s[a:])
    result=subprocess.run(['antt','check','--no-cache','src'],capture_output=True,text=True)
    lines=[l for l in (result.stdout+result.stderr).splitlines() if name in l and any(e in l for e in ('TypeMismatch','TacticRefused','NoProofFound'))]
    assert result.returncode==1 and lines, (name,(result.stdout+result.stderr)[:280])
    print(name,lines[0][:105])
PY
