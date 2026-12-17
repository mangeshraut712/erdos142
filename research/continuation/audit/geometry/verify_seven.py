"""Additional arithmetic for the negative σ projection of low terminal inputs.
Run separately from verify_signed.py, whose checks concern other branches.
"""
import z3 as z,json
from collections import Counter
from itertools import product
from fractions import Fraction as F
from third_cert import KNOTS
assert __debug__
Q=lambda a:z.RealVal(str(a))
U=lambda b:Q('.676')+Q('1.169')*b
V=lambda a:Q('.564')+Q('1.414')*a
nu=Q('0.000001')
A=z.And
r,a,s,r1,a1,s1,r3,a3,s3,p,e,b,h=z.Reals('r a s r1 a1 s1 r3 a3 s3 p e b h')
i,j,k=z.Ints('i j k')
out=Counter()

def check(tag,hyp,claim):
    for goal in claim:
        S=z.Solver()
        S.add(*hyp)
        assert S.check()==z.sat,(tag,hyp)
        S.add(z.Not(goal))
        if S.check()!=z.unsat:raise AssertionError((tag,goal,S.model()))
        out[tag]+=1

def impossible(tag,*hyp):
    S=z.Solver()
    S.add(*hyp)
    if S.check()!=z.unsat:raise AssertionError((tag,S.model()))
    out[tag]+=1

new=[r>=0,r<1,a>=0,a<1,a>=U(r)-1,
     s>=-Q('.218'),s>=V(a)-1+2*nu,s<=-2*nu]
check('signed support',new,[a<Q('.309'),V(a)<1,V(a)-s<=1-2*nu,0<V(a)-s,
     Q('.165660')+Q('.249985')*r-Q('.081744')*a>Q('.14')])
check('signed witnesses',new+[r<Q('.5'),e>=0],[e>=s+nu,Q('.5')>=(V(a)-s)/2+nu,
     s<V(a),s+4>3,s+2<2,a<U(r)])
pairs=KNOTS+((1000,0),) if KNOTS[-1][0]!=1000 else KNOTS
for (l,g),(u,G) in zip(pairs,pairs[1:]):
    lo,hi=Q(l)/1000,Q(u)/1000
    aff=(Q(g)+(Q(G)-Q(g))*(r-lo)/(hi-lo))/1000
    impossible('right deletion',*new,r>=lo,r<=hi,a>=U(r)-1+aff)
# Y uses the signed projection at every σ. Its width-one argument
# is unchanged over a local affine cut.
for bit in product(range(2),repeat=3):
    C=[a1+a3==2*a,s1+2*bit[0]+s3+2*bit[2]==2*(s+2*bit[1])+4*i]
    for y,t in [(s,a),(s1,a1),(s3,a3)]:
        C+=[y>=V(t)-1,y<V(t),y>=-Q('.218'),t>=0,t<1]
    impossible('inner midpoint',*C,s1+s3!=2*s)
# x is in Q or Q+. z is high and has an ordinary low slice.
window=[a1>=0,a1<=Q('.676'),a>=0,a<Q('.44'),a1+a3==2*a,a3>=0,a3<Q('.88'),
        s1>=-Q('.218'),s1>=V(a1)-1,s1<V(a1),s>=-Q('.218'),s>=V(a)-1,s<V(a),
        s3>=0,s3>=V(a3)-1,s3<V(a3),s1+s3==2*s+2*i]
check('mixed lower projection',window,[i==0,s1+s3==2*s])
# x is in Q prime. Include signed values both at x and y.
C=[a1>=0,a1<Q('.5'),a>=0,a<Q('.75'),s1>=-Q('.218'),s1<=Q('.563999'),
    s1>=V(a1)-1,s1<V(a1),s>=-Q('.218'),s>=V(a)-1,s<V(a),
    a3==2+2*a-a1,a3<3,s3>=V(a3-2),s3>-Q('.4'),s3<3,
    s1+s3==2*s+4*i]
check('second lift',C,[s1+s3>-Q('.618'),s1+s3<Q('3.564'),2*s>=-Q('.436'),
         2*s<Q('3.249'),i==0,2*(V(a)-s)<=V(a1)-s1])
impossible('negative center at second lift',*C,s<0)
check('maximum signed hinge',new+[e<=Q('.563999')],[e-s<1])
# The scalar left-cell endpoint controls the r length. At h on the
# boundary of the Q/Q+ cut only the interval of width e is lost.
check('new scalar', [a>=0,a<=Q('.308'),r>=0,r<Q('.5'),Q('1.169')*r<=Q('.324')+a,
       s>=-Q('.218'),s>=V(a)-1+2*nu,s<-2*nu],[a>=U(r)-1,a<U(r),V(a)<1])
check('width ordering',[a1>=0,a1<=a,a<=Q('.308'),h>=V(a)-1+2*nu,h>=-Q('.218'),h<-2*nu],
      [h>=V(a1)-1+2*nu])
print(json.dumps(dict(out),sort_keys=True,indent=2))
