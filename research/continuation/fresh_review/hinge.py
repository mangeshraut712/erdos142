"""Check a referee's candidate in exact rational arithmetic against the existing membership oracle."""
import sys
from pathlib import Path
from grids import F,free,K,gates,env,D,U,B
assert __debug__
x,y,z=[tuple(map(F,row.split())) for row in ['2.45 .45 .201 0 0','0 .299975 .128 0 0','1.55 .14995 .055 0 0']]
assert [free(t) for t in (x,y,z)]==['Q+','L','H']
assert [a+c-2*b for a,b,c in zip(x,y,z)]==[4,0,0,0,0]
def psi(point):
    r,a=point[0]%2,point[1]
    k=max((1-v)/u for u,v in K)
    return max(0,U(r)-a-k*r)
assert psi(x)==0 and psi(y)==F('.376025')
print('Q+, L, H. Defect of Psi at u=1:',psi(x)-2*psi(y))
for k,fs in gates:
    # at all knots, x & y untruncated envelopes. H has zero hinges.
    ex,ey=[env(fs,t[0]%2,t[1]) for t in [x,y]]
    assert ex+z[2]>=2*ey
    defect=max(0,ex-x[2])-2*max(0,ey-y[2])
    assert defect>=0
    if k==0: assert defect>0
    print('p', k,'Phi defect',defect)
y2=(F(0),F('.37'),F('.128'),F(0),F(0))
z2=(F('1.55'),F('.29'),F('.055'),F(0),F(0))
assert free(y2)=='L' and free(z2)=='H'
assert [a+c-2*b for a,b,c in zip(x,y2,z2)]==[4,0,0,0,0]
center=env(gates[0][1],*y2[:2])
assert 0<center-y2[2]<D(y2[1])<center
print('Second triple: hinge, D, E0',center-y2[2],D(y2[1]),center)
