#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
: "${ANTT:?Set ANTT to the local rattle/antt path}"
export PATH="$ANTT/target/debug:$ANTT/target/release:$PATH"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir "$work/src"
cp src/Lib.antt "$work/src/"
cp replay.py "$work"
python3 liftproof.py >"$work/src/Rows.antt"
cd "$work"
python3 - <<'PY'
from pathlib import Path
import os,json
lib=Path(os.environ['ANTT'])/'lib'
Path('antt-project.json').write_text(json.dumps(dict(name='erdos',mounts={'std':str(lib),'native':str(lib/'native')},**{'native-extensions':['nat']})))
PY
antt check --no-cache src
antt print --no-cache --standalone src/Rows.antt > Lift.full
python3 replay.py Lift.full Lift.core.antt
antt-core --kernel new --allow-native-ext nat -j 1 Lift.core.antt
shasum -a 256 src/Rows.antt Lift.core.antt
python3 - <<'PY'
from pathlib import Path
import subprocess,re
p=Path('src/Rows.antt')
src=p.read_text()
for name,old,new in [
    ('rows','dev ≤','dev <'),('variation','v * excess ≤','v * excess <'),
    ('restoreOne','old ≤','old <'),('liftLabels','wrap ≤ 1','wrap < 1'),
    ('exampleGap','cost ≤ 68','cost ≤ 67'),('cubic43','27 *','26 *'),
    ('single21','260 + 68','260 + 67')]:
    a=src.index('pub '+name+' :')
    b=src.index('\n'+name+' ',a)
    mod=src[a:b].replace(old,new,1)
    assert mod!=src[a:b],name
    p.write_text(src[:a]+mod+src[b:])
    out=subprocess.run(['antt','check','--no-cache','src'],capture_output=True,text=True)
    lines=[l for l in (out.stdout+out.stderr).splitlines() if name in l and any(e in l for e in ('TypeMismatch','TacticRefused','NoProofFound'))]
    assert out.returncode==1 and lines,(name,(out.stdout+out.stderr)[:250])
    print(name,lines[0][:130],flush=True)
PY
