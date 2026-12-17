"""Independent check from Lewis's PUBLIC witness values. No upstream code imported.
Lower sums on interval intersections avoid curvature estimates for the comparison.
Also certify the stated rate with a different, local interpolation allowance."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from itertools import accumulate
import json

assert __debug__
data=(Path(__file__).resolve().parents[1]/'public/witness.txt').read_bytes()
assert sha256(data).hexdigest()=='3f34c65e578f7a1968203a4f238dcf487fe23076653844f511a3d028b20e7a83'
v=[list(map(int,x.split())) for x in data.splitlines()]
n=32000
assert [len(row) for row in v]==[n+1,n+1] and min(map(min,v))>0
w,r,g,t=F(271,400),F(27,1000),F(-1,6),F(7,1000)
ell=-g*t/(2*w)
assert r*w/3+ell<t and 0<ell<F(1,100)
base=F(-3,8)
grid=[base+F(j,n) for j in range(n+1)]
end=grid[-1]
assert (t-g*end)/(2*w)<F(1,10) and -2*ell>F(-1,10) and F(85,100)+ell<F(9,10)
assert base<-w/3-F(1,8)<2*w/3+F(1,8)<end
# In angle coordinates. At activation both branches have the same image.
# The affine formula below includes the inactive extrapolation at the cut.
def image(z,a):
    lower=max(0,min(a*z-F(1,4),-g*z/(2*w)))
    switch=lower+F(1,2)
    top=min(lower+F(3,4),a*z+F(1,2))
    assert lower<top and 0<=lower<F(1,10)
    direct=lambda y: 2*w*(y-F(1,6))+g*z
    reflect=lambda y: -2*(2*w*(y-F(2,3))+g*z)
    return direct(lower),direct(min(top,switch)),reflect(max(top,switch)),reflect(switch)
def at(i,z):
    x=(z-base)*n
    j=min(n-1,int(x))
    return v[i][j]+(x-j)*(v[i][j+1]-v[i][j])
prefix=[list(accumulate(row,initial=0)) for row in v]
def primitive(i,z):
    # Integral times 2n via the interior full tent functions and the last linear arc.
    assert base<=z<=end
    x=(z-base)*n
    j=int(x)
    return 2*prefix[i][j]-v[i][0]+v[i][j]+(x-j)*(at(i,z)+v[i][j])
def mass(i,l,u):
    return (primitive(i,u)-primitive(i,l))/(2*n) if u>l else F(0)
def transfer(A,B):
    return sum(mass(0,max(A[j],B[j]),min(A[j+1],B[j+1]))/((j+2)*w) for j in (0,2))
const=3*mass(1,-w/3,2*w/3)/(4*w)
L=n*max(abs(u-vv) for u,vv in zip(v[0],v[0][1:]))
mins=[F(1),F(1)]
n_active=n_inactive=0
cuts=[]
for i,a in enumerate([F(1),1-r]):
    cut=next(z for z in grid if a*z>=F(1,4)+(t-g*z)/(2*w))
    assert 0<cut<F(3,8)
    cuts.append(int((cut-base)*n))
    pts=sorted(set(grid+[F(1,4)/a,F(1,4)/(a+g/(2*w))]))
    for x,y in zip(pts,pts[1:]):
        height=max(at(i,x),at(i,y))
        if x>=cut:
            n_active+=1
            common=exact=const/height
        else:
            n_inactive+=1
            assert y<=cut
            A=image(x,a)
            B=image(y,a)
            assert all(base<=z<=end for z in A+B)
            # Simultaneously valid subintervals on a whole segment.
            common=transfer(A,B)/height
            # Alternatively each primitive has derivative with Lipschitz
            # constant L; the weights here include the full squared travel.
            allowance=L*sum((A[j]-B[j])**2/((2+2*(j//2))*w) for j in range(4))/8
            exact=min((transfer(V,V)-allowance)/at(i,z) for z,V in ((x,A),(y,B)))
        mins[0]=min(mins[0],common)
        mins[1]=min(mins[1],exact)
assert mins[0]>F(58,100)
assert mins[1]>F(580517,10**6)
print(json.dumps(dict(cuts=cuts,active=n_active,inactive=n_inactive,
                      common_floor_1e12=int(mins[0]*10**12),
                      chord_floor_1e12=int(mins[1]*10**12)),sort_keys=True,indent=2))
