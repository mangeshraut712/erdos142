"""Translate the eight affine panels and dual witnesses into data for Lean."""
from pathlib import Path
import json,math,sys,re
from collections import defaultdict
sys.path.insert(0,'../certificates')
from gate_duals import claims,DATA,GATES
assert __debug__
p=Path('../GATE_TABLE.tex')
d=defaultdict(list)
for line in p.read_text().splitlines()[10:35]:
    parts=line.split('&')
    assert len(parts)==8
    for group in [parts[:4],parts[4:]]:
        if group[0].strip():
            a,*rest=map(int,[x.strip().strip('\\') for x in group])
            d[a].append(rest)
assert sorted(d.items())==[(k,rows) for k,rows in GATES]
w=[q for (typ,_,_),q in zip(claims(),json.loads(DATA.read_bytes()),strict=True) if typ=='transfer']
assert sum(map(len,d.values()))==len(w)==49
def fmt(xs):
    m=math.lcm(*(v for _,_,v in xs))
    return '('+str(m)+',['+','.join(f'({i},{u*(m//v)})' for i,u,v in xs)+'])'
out=['import Planes','namespace Signed','open Gate','noncomputable section','set_option maxRecDepth 8000','set_option maxHeartbeats 9000000']
for p,rows in sorted(d.items()):
    out.append(f'def table{p} : List Plane := ['+',\n  '.join('⟨'+','.join(map(str,r))+'⟩' for r in rows)+']')
    out.append(f'def proof{p} : List Witness := ['+',\n  '.join(map(fmt,w[:len(rows)]))+']')
    del w[:len(rows)]
    out.append(f'theorem mirror{p} : Mirror (roof table{p}) :=\n  checkedMirror _ (sound _ proof{p} (by decide +kernel))\n#print axioms mirror{p}')
assert not w
out+=['end','end Signed']
Path('Data.lean').write_text('\n'.join(out)+'\n')
