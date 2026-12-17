"""Separate integer checks for the positive interpolation argument in POSITIVE.md."""
from pathlib import Path
from fractions import Fraction as Q
import re
if not __debug__:raise RuntimeError("Run without optimization")
raw=Path('../Arrays.lean').read_text()
assert '>>> (32*k)) % 4294967296' in raw
rows={}
for i,s in re.findall(r'def data(\d+) : Nat := (0x[0-9a-fA-F]+)',raw):
    if int(i)<100: continue
    n=int(s,16)
    rows[int(i)]=[(n>>(32*k)) & (2**32-1) for k in range(1001)]
assert set(rows)==set(range(100,201))
slope=max(abs(v-u) for row in rows.values() for u,v in zip(row,row[1:]))
param=max(abs(rows[i+1][j]-rows[i][j]) for i in range(100,200) for j in range(1001))
M=1427683559
assert f'def freeFloor : Nat := {M}' in Path('../Knots.lean').read_text()
j1=max(Q(M-x[0]-x[1000],2) for x in rows.values())
jC=-(2*(M-1249000000)+430000000*Q(228,1000))/4
j2=max(Q(2*x[1000]-M-1249000000,4) for x in rows.values())
assert max(j1,jC,j2)<=0
assert slope<=1700000 and param<=1300000
print('Largest absolute consecutive differences for slice and parameter',slope,param)
print('Maximum derivative jumps at 1, C, 2',j1,jC,j2)
def chord(da,dw):
    return (425000000*dw**2+65000000*abs(da*dw))/4
a,b=chord(Q(1,1000),Q(15,10000)),chord(0,Q(-1,1000))
assert a+b==Q(5915,16) and a+b<739
print('Proposed positive error arithmetic',a,b,a+b)
