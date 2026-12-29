#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
: "${ANTT:?Set ANTT to the local path to rattle/antt}"
export PATH="$ANTT/target/debug:$ANTT/target/release:$PATH"
export LC_ALL=C
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir "$work/src"; cp src/Lib.antt "$work/src"; cp Refine.antt "$work/src/Rows.antt"; cp replay.py "$work"
cd "$work"
python3 - <<'PY'
from pathlib import Path
import os,json
lib=Path(os.environ['ANTT'])/'lib'
Path('antt-project.json').write_text(json.dumps(dict(name='erdos',mounts={'std':str(lib),'native':str(lib/'native')},**{'native-extensions':['nat']})))
PY
antt check --no-cache src
antt print --no-cache --standalone src/Rows.antt > Refine.full
python3 replay.py Refine.full Refine.core.antt
antt-core --kernel new --allow-native-ext nat -j 1 Refine.core.antt
shasum -a 256 src/Rows.antt Refine.core.antt
python3 - <<'PY'
from pathlib import Path
import subprocess
p=Path('src/Rows.antt')
s=p.read_text()
for name,old,new in [
    ('positivePart','total n a +','1 + total n a +'),
    ('hit','z ≤ 1','z ≤ 2'),
    ('restrictSum','z j ≤ 1','z j ≤ 2'),
    ('refinement','2 * cap * s','cap * s'),
    ('unionCost','n * B','n * B - 1'),
    ('addForbidden','new ≤ old','new ≤ old + 1'),
    ('descentBudget','d ≤ c * m','2 * d ≤ c * m')]:
    a=s.index('pub '+name+' :')
    assert old in s[a:s.index('\n'+name+' ',a)]
    p.write_text(s[:a]+s[a:].replace(old,new,1))
    result=subprocess.run(['antt','check','--no-cache','src'],capture_output=True,text=True)
    lines=[l for l in (result.stdout+result.stderr).splitlines() if name in l and any(e in l for e in ('TypeMismatch','TacticRefused','NoProofFound'))]
    assert result.returncode==1 and lines, (name,(result.stdout+result.stderr)[:280])
    print(name,lines[0][:110])
PY
