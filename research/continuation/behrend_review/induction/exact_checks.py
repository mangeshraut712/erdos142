"""Standalone exact arithmetic spot checks for the signed midpoint proof."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from hashlib import sha256
import json
import re

P = Path(__file__).resolve().parents[2]
R = P.parents[1]
A = P/'audit/geometry/geometry_rim.tex'
CE = R/'output/erdos142_dec13/envelopes.tex'
G = P/'GATE_TABLE.tex'
hashes = {str(q.relative_to(R)):sha256(q.read_bytes()).hexdigest() for q in (A,CE,G,P/'audit/geometry/RimInput.lean')}
assert list(hashes.values())[0].startswith('39d4fb466e6fe084')
assert list(hashes.values())[1].startswith('e96946cc5d7e9b82')
raw = A.read_text()
knots = re.findall(r'1000[yz]&([0-9&]+)',raw)
assert len(knots)==4
knots = [(F(int(a),1000),F(int(b),1000)) for i in (0,2)
         for a,b in zip(knots[i].split('&'),knots[i+1].split('&'))]
assert len(knots)==12 and knots[-1][1]==0
first = [int(z) for z in re.search(r'(?m)^0 & (\d+) & (\d+) & (-?\d+) &', G.read_text()).groups()]
def W(v,w): return F('.510')+F('1.5')*w-F('.1')*v
def U(r): return F('.676')+F('1.169')*r
def V(a): return F('.564')+F('1.414')*a
C,trim,e,nu = map(F,['1.886','1e-9','1e-18','1e-6'])
def d(t): return F('1.5')*(t-C)+F('.410')
def A0(t): return F('2.15')*t-F('2.9185')
def cap(g): return max(F('.444')+F('1.5')*g,(1423+4300*g)/3000)
def midpoint(x,y,z): return (x+z-2*y)%4==0
# The signs of the clipped and offset corrections really can differ.
x,y,z=map(F,['.35','.67','.99'])
a,b,c=map(F,['.15','1.595','1.04'])
assert x+z==2*y and midpoint(a,b,c+2) and a+c-2*b==-2
for s,t in [(x,a),(y,b),(z,c)]:
    hi=min(W(-1,s),2)
    assert hi-1<=t<hi and abs(t-1)>=e
assert F('.5')+a-1<=0<F('.5')+a
h=F('.0200000005')
assert h%trim==trim/2
w=(2-h-F('.510'))/F('1.5')
a,b,c=map(F,['1.86','.86','1.86'])
assert 0<=w<1 and W(0,w)==2-h
assert midpoint(a,b,c+2) and a+c-2*b==2
assert F('.772')+h+trim<=b<a<C and 1-h<=c<C
assert W(w,b)-1<=F('.8')<W(w,b)
assert F('1.3')-1<=F('.6')<F('1.3')
# Extremal offsets, glue and separation. The open top makes -2 impossible.
for h in map(F,['-.110','.114']):
    assert F('.772')+h+trim>=2-h-F('1.45')
    assert 1-h+2==2-h+1
assert F('.772')+trim+1-trim==2*C-2
assert (2*F('1e-22'))**2/2==2*F('1e-44')
# Check the moving plane as affine identities at zero and a spanning list
# of basis vectors in (t,tau,sigma,s0), and both signs at actual sizes.
samples=[(F(0),)*4]+[tuple(F(int(j==i)) for j in range(4)) for i in range(4)]
samples+=list(product(map(F,['1.01','1.61','1.811','1.886']),map(F,['0','.3','.443']),map(F,['.07','.42','.93']),map(F,['1.1','2.2','2.73'])))
for t,tau,sig,s0 in samples:
    tz=4+2*tau-t
    sz=4+2*sig-d(t)-s0
    assert W(1,tz-2)==F('.581')+3*tau+F('1.5')*(C-t)
    assert W(1,tz-2)==2*(F('.4955')+F('1.5')*tau)-d(t)
    assert A0(t)+F('1.5')*(s0-2)+W(tz-2,sz-2)==2*W(tau,sig)
    assert midpoint((s0+d(t))%4,sig,sz)
    if 1<t<=C:
        rim=max(F(0),d(t)-F('.140'))
        assert 2*sig-d(t)>=-rim and 0<=rim<=F('.270')
assert d(F('1.01'))<0<d(F('1.811'))
# Each branch of cap follows from a nonnegative combination of slacks.
caps=0
for R0,Q0,g in product([F(i,4) for i in range(-4,5)],[F(i,4) for i in range(-4,5)],[F(i,8) for i in range(9)]):
    lo=V(R0)+W(Q0,2*g-R0)
    assert lo-2*(F('.444')+F('1.5')*g)==F('.086')*(1-R0)+F('.1')*(1-Q0)
    assert lo-2*(1423+4300*g)/3000==(F('.086')-F(1,15))*(1-R0)+(F('1.590')+2*g-R0-F('1.5')*Q0)/15
    if R0+F('1.5')*Q0 <= F('1.590')+2*g: assert lo>=2*cap(g)
    caps+=1
# Terminal support, strict upper margin and first-knot slack.
rightmin=min(U(y)-1+z for y,z in knots)
assert rightmin>F('.4')
assert V(F('.309'))>1
assert first[1]>=0 and first[2]<0
zeromin=(first[0]+first[2]*F('.309'))/10**6
assert zeromin>F('.14')
assert F('-.41')-F('.218')-2*V(F('.75'))>-4
assert 3+F('.563999')+2*F('.218')==F('3.999999')<4
assert F('3.564')+2*F('.218')==4
assert 2*F('5e-9')<=F('.1')*nu
assert knots[0]==(F('.5'),F('.159'))
assert U(0)==F('.676') and F('1.169')-2*(1-F('.159'))==F('-.513')
print(json.dumps(dict(inputs=hashes,defect_witnesses=[-2,2],plane_tests=len(samples),
                      cap_tests=caps,knots=len(knots),right_min=str(rightmin),
                      zero_form_lower=str(zeromin),result='passed'),indent=2))
