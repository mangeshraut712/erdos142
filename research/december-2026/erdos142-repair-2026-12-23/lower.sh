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
python3 lower.py >"$work/src/Rows.antt"
cd "$work"
python3 - <<'PY'
from pathlib import Path
import os,json
lib=Path(os.environ['ANTT'])/'lib'
Path('antt-project.json').write_text(json.dumps(dict(name='erdos',mounts={'std':str(lib),'native':str(lib/'native')},**{'native-extensions':['nat']})))
PY
antt check --no-cache src
antt print --no-cache --standalone src/Rows.antt > Lower.full
python3 replay.py Lower.full Lower.core.antt
antt-core --kernel new --allow-native-ext nat -j 1 Lower.core.antt
shasum -a 256 src/Rows.antt Lower.core.antt
python3 - <<'PY'
from pathlib import Path
import subprocess,re
p=Path('src/Rows.antt')
src=p.read_text()
for name in ['lower49','lower50','lower58','common49t15','early49t15','late49t48','short50t49','common50t49','swap58t47']:
    a=src.index('pub '+name+' :')
    b=src.index('\n'+name+' ',a)
    if name.startswith('lower'):
        mod,n=re.subn(r' ≤ (\d+) →\n',lambda m:' ≤ '+str(int(m[1])+1)+' →\n' if int(m[1])>1 else m[0],src[a:b])
        assert mod!=src[a:b] and n>0
    else:
        mod=re.sub(r' ≤ (\d+)$',lambda m:' ≤ '+str(int(m[1])-1),src[a:b])
        assert mod!=src[a:b]
    p.write_text(src[:a]+mod+src[b:])
    out=subprocess.run(['antt','check','--no-cache','src'],capture_output=True,text=True)
    lines=[l for l in (out.stdout+out.stderr).splitlines() if name in l and any(e in l for e in ('TypeMismatch','TacticRefused','NoProofFound'))]
    assert out.returncode==1 and lines,(name,(out.stdout+out.stderr)[:200])
    print(name,lines[0][:130],flush=True)
PY
