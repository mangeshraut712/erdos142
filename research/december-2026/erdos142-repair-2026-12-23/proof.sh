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
python3 generate.py >"$work/src/Rows.antt"
cd "$work"
python3 - <<'PY'
from pathlib import Path
import os,json
lib=Path(os.environ['ANTT'])/'lib'
Path('antt-project.json').write_text(json.dumps(dict(name='erdos',mounts={'std':str(lib),'native':str(lib/'native')},**{'native-extensions':['nat']})))
PY
antt check --no-cache src
antt print --no-cache --standalone src/Rows.antt > Proof.full
python3 replay.py Proof.full Proof.core.antt
antt-core --kernel new --allow-native-ext nat -j 1 Proof.core.antt
shasum -a 256 src/Rows.antt Proof.core.antt
python3 - <<'PY'
from pathlib import Path
import subprocess,re
p=Path('src/Rows.antt')
src=p.read_text()
for name,old,new in [
 ('jointBill','4 * e','3 * e'),('copiesCap','140 *','139 *'),('powerCap','560 *','559 *'),
 ('twoGaps','h ≤ 1','h < 1'),('inject','b < period','b ≤ period'),
 ('shortBound','gap ≤ v','gap < v'),('tail','80 * delta','79 * delta'),
 ('packing','total m pay ≤','total m pay <'),('localCover','pay ≤ weight *','pay < weight *'),
 ('exchange','second < first','second + 1 < first'),('affineRepair','n * threshold +','n * threshold + 1 +'),
 ('evenWidth','4 * a','3 * a'),('oddWidth','4 * a','3 * a'),
 ('gridSize38','4 * 186 *','3 * 186 *'),('allWords15','2 * 127','2 * 126'),
 ('raw48','6932','9000')]:
    a=src.index('pub '+name+' :')
    b=src.index('\n'+name+' ',a)
    mod=src[a:b].replace(old,new,1)
    assert mod!=src[a:b],name
    p.write_text(src[:a]+mod+src[b:])
    proof=subprocess.run(['antt','check','--no-cache','src'],capture_output=True,text=True)
    lines=[l for l in (proof.stdout+proof.stderr).splitlines() if name in l and any(e in l for e in ('TypeMismatch','TacticRefused','NoProofFound'))]
    assert proof.returncode==1 and lines,(name,(proof.stdout+proof.stderr)[:500])
    print(name,lines[0][:134],flush=True)
PY
