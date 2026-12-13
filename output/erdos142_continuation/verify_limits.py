"""Compare both independent runs, verify the spare margin and enclose the constants."""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

if not __debug__:
    sys.exit("Assertions must be enabled.")

def log_bounds(x, m=20):
    assert x > 1
    z = (x-1)/(x+1)
    partial = 2*sum((z**(2*j+1))/(2*j+1) for j in range(m))
    return partial, partial + 2*z**(2*m+1)/((2*m+1)*(1-z*z))

def verify(root):
    rec=json.loads((root/'family_checks.json').read_text())
    assert rec==json.loads((root/'family_cpp.json').read_text())
    assert rec['status']=='PASS' and rec['steps']==40 and rec['shape']==[201,3002]
    S,n,J=10**9,1000,100
    e,c=Q(1,10**10),Q(1,10**12)
    lam=Q(rec['rate'],10**6)
    mu=lam+Q(1,10**8)
    assert lam==Q(560583,10**6) and lam<mu<1
    assert rec['R']==801181245 and rec['M']==rec['R']//lam==1429192902
    assert 0<rec['R']<rec['M']<=2*S and c*2*S<Q(1,8)
    for name in ('X','Z'):
        lo,hi,total,dw,dv=rec[name]
        assert 0<lo<=hi<=2*S and 0<=dw<=3*S and 0<=dv<=S//4
        assert lo*201*3002<=total<=hi*201*3002
    assert rec['node_margins']==[1416,2188,5282] and min(rec['node_margins'])>=1000
    m,p=Q('1.5'),Q('0.08')
    assert (3*m*m+m/2)/2<=4 and 3*p*p/2<Q('0.01')
    assert 3*(3**2+m**2)+(3+m)/2+2*16<70
    bilinear=Q(4*S,8*n*n)+Q(S,800*J*J)
    auxiliary=Q(S,8*n*n)*(Q(3*4,4)+Q(70,32))
    assert bilinear==625 and auxiliary==Q('648.4375') and max(bilinear,auxiliary)<650
    assert rec['M']-rec['R']/mu<=rec['M']*(mu-lam)/mu<40
    assert 2*S*(mu-lam)==20 and 10*e*2*S==2
    reserve=1000-650-40-20-2
    assert reserve>0
    a,b=log_bounds(1/lam)
    x,y=log_bounds(Q(2))
    assert log_bounds(1/mu)[1]<a
    assert Q('2.15179546')**2 < 8*a < 8*b < Q('2.151796')**2
    assert Q('2.58456975')**2 < 8*a/y < 8*b/x < Q('2.584570')**2
    return dict(status="PASS",rate=str(lam),induction_rate=str(mu),reserved_margin=reserve,
                bilinear_loss=str(bilinear),auxiliary_loss=str(auxiliary),
                natural=['2.15179546','2.151796'],base_two=['2.58456975','2.584570'])

if __name__=='__main__':
    print(json.dumps(verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent),
                     indent=2,sort_keys=True))
