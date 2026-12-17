#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
dest="$(mktemp -d "$PWD/replay/gate-audit.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh gate_audit.py > "$dest/translation.json"
./local.sh - "$dest/input" <<'PY'
from gate_audit import NEW, shape, charge
from precise_cost import evaluate
from third_bounds import volume
import sys
with open(sys.argv[1],'w') as out:
    for x,y in shape()[:-1]: print(x*1000,y*1000,file=out)
    for p,rows in NEW:
        print(p,len(rows),file=out)
        for row in rows:print(*row,file=out)
    low,_,_=evaluate(560684)
    assert low==103582 and volume(560684)['floor']>=5800
    print(low,charge()['ceiling'],2500,5800,file=out)
PY
clang++ -std=c++17 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -O3 gate_state.cpp -o "$dest/check"
"$dest/check" < "$dest/input" > "$dest/output"
./local.sh - "$dest" <<'PY'
from pathlib import Path
import sys,json
from fractions import Fraction as F
p=Path(sys.argv[1])
s=json.loads(Path('../../certificates/gate_volume.json').read_text())
data=json.loads((p/'translation.json').read_text())
lam=F('0.560684')
mu=lam+F('1e-9')
y=(1-lam)/(1+lam)
lower=16*sum(y**i/i for i in range(1,50,2))
upper=lower+16*y**51/(51*(1-y*y))
c=s['algebra']['coefficient_times_1e10']
assert c==[21514605495,21514605496]
assert F(c[0],10**10)**2<lower<upper<F(c[1],10**10)**2
data['coefficient_times_1e10']=c
for line in (p/'output').read_text().splitlines():
    key,*vals=line.split()
    if key in ('cut0_gap','height_difference_min'):
        assert int(vals[0])>0
    else:
        target=s['algebra' if key in ('quadratic_gap','chord_floor') else 'witness'][key]
        assert (list(map(int,vals)) if len(vals)>1 else int(vals[0]))==target,key
    data[key]=list(map(int,vals)) if len(vals)>1 else int(vals[0])
loss=F(data['M'],10**9)/mu+F(6,64)/(lam*mu)+F(2,8)/(lam*mu)+2+F(2,5)
assert loss<10
reserve=min(min(data['node_margins'][:2])-F(149399,400)-F(104000,839817),data['node_margins'][2]-F(25625,96))-10
assert reserve>158 and str(reserve)==s['algebra']['remaining_lower']
data['surplus']=str(reserve)
print(json.dumps(data,indent=2,sort_keys=True))
PY
