"""Independent exact real-arithmetic checks of the finite case split.
Requires z3-solver. All counterexample searches use linear rational formulas.
Membership in the remaining coordinates is relaxed. Positive wrap in the
input block is tested as a necessary consequence then excluded by induction.
No numerical quadrature or transcendental comparison is performed here.
"""
from z3 import SolverFor, Reals, Or, And, Not, If, RealVal, unsat, sat
from collections import Counter
from itertools import product
import json
assert __debug__
q=lambda n:RealVal(str(n))/1000
e=RealVal('1/1000000000000000000')
b,m,a,d,p=q(678),q(1164),q(560),q(1411),q(11)
def U(r):return b+m*r
def Z(r,t):return a+d*t-p*r
# In each row use g, constant, w coefficient, tau coefficient.
# All four are in units 1/10**6.
CLEAN=[
 [(0,307150,903015,-1725584),(403938,54471,356229,-306039),
   (500000,-25219,297046,-29318)],
 [(0,559996,-11000,-3146067),(500000,59996,-11000,-337079)]]
PASS=[
 [(0,377613,648298,-1506755),(154806,272654,468104,-987946),
  (415202,96106,165002,-141755),(500000,18368,139481,83400)]]


m6=lambda i:RealVal(str(i))/10**6
def plane(L,r,t):
    g,A,B,C=map(m6,L)
    return A+B*r+C*t
def old(r,t,s):
    return And(t<1,Or(*[plane(L,r,t)>s for B in CLEAN for L in B]))
def ramp(r,t,s):
    return And(t<1,Or(*[plane(L,r,t)>s for B in PASS for L in B]))
def active(r,t,s):return Or(old(r,t,s),ramp(r,t,s))
def residue(v,u):return And(u>=0,u<2,Or(v==u,v==2+u))
def congr(x,y,z):
    return Or(*[x+z-2*y==h for h in (-4,0,4)])
def removed(r,t):
    # The named strip raises the bottom of the low interval.
    den1=58
    den2=84
    val=If(r<q(558),q(154)-73*(r-q(500))/den1,
           If(r<q(642),81*(q(642)-r)/den2,RealVal(0)))
    return And(r>=q(500),1+t-U(r)<val)

def inner(t,s):return q(492)+q(1497)*s-q(80)*t
def cap(r,t,s):return m6(90250)+m6(569200)*r+m6(290650)*t-m6(4044000)*s
class Point:
    def __init__(self,id):
        self.w,self.t,self.s,self.r,self.u,self.v=Reals(' '.join(id+v for v in 'wtsruv'))
        w,t,s,r,u,v=self.w,self.t,self.s,self.r,self.u,self.v
        self.h=1+u-U(r)
        self.gap=Z(r,u)-v
        self.k,self.o=Reals(id+'k '+id+'o')
        k,o=self.k,self.o
        self.room=inner(u,v)-o
        def innerrow(time):
            iv=If(inner(time,v)>2,RealVal(2),inner(time,v))
            return Or(v>=q(780), And(o>=iv-1,o<iv))
        def zlow(r,t):
            # On an extra strip, t exceeds 0.828 and v lies above Z.
            return And(v>=Z(r,t)-1, Or(v<Z(r,t),t>q(828)))
        self.rise=And(u<1,cap(r,u,v)>0)
        self.common=And(s>=0,s<4,residue(s,v),residue(k,o))
        self.H=And(self.common,w>=1+e,w<3,r==w-2,t>=0,t<3,t>=U(r),
                   Or(And(t<1,zlow(r,t),innerrow(t)),
                      And(t>=1+e,s<3,s>=Z(r,t-2),
                         Or(And(s<1,innerrow(t-2)),
                            And(s>=1+e,k<3,k>=inner(t-2,s-2))))))
        mid=And(self.common,r>=0,r<1,residue(t,u),self.h>=0,self.h<1,
                 Or(u>=1,And(zlow(r,u),innerrow(u))))
        self.L=And(mid,w==r,Not(removed(r,u)))
        self.A=And(mid,w==r+2,t==u,u<1,r<q(500))
        # A necessary superset of the inner addition; no nonlinear hinge test.
        self.B=And(mid,w==r+2,t==u+2,u<q(500),r<q(500),s==v,s<1,
                   active(r,u,v),s<Z(r,u),d*u<=q(478)+q(160)*r)
        self.C=And(mid,w==r+2,t==u+2,u<q(500),r<q(500),s==v+2,v<q(125),k==o,k<1,
                   self.rise,k<inner(u,v))
        self.Y=Or(self.L,self.A,self.B,self.C)
x,y,z=map(Point,'xyz')
base=[congr(x.w,y.w,z.w),congr(x.t,y.t,z.t),congr(x.s,y.s,z.s),congr(x.k,y.k,z.k)]
count=Counter()
def rule(key,premises,wanted,full=True):
    check=SolverFor('QF_LRA')
    if full:check.add(*base)
    check.add(*premises)
    result=check.check()
    assert result in [sat,unsat]
    count['possible' if result==sat else 'empty']+=1
    check.add(Not(wanted))
    if check.check()!=unsat:
        raise AssertionError((key,check.model()))
    count[key]+=1
for B in CLEAN+PASS:
    assert B[0][0]==0 and B[-1][0]==500000
    for l,u in zip(B,B[1:]):
        assert l[0]<u[0]
        for r,t in product([0,q(500)],repeat=2):
            rule('tilt gradient',[],And(plane(l,r,t)-plane(u,r,t)<2*m6(u[0]-l[0]),
                plane(u,r,t)-plane(l,r,t)<5*m6(u[0]-l[0])),False)
    for L in B:
        term=plane(L,x.r,x.u)
        rule('affine ceiling',[x.Y,x.u<1,term>x.v],And(term<=Z(x.r,x.u)-m6(L[0]),term<q(999)),False)
        if B in PASS:
            rule('transfer ceiling',[z.H,z.t<1],plane(L,z.r,z.t)<=z.v,False)
rule('deepest ceiling',[x.Y,x.rise],
    And(cap(x.r,x.u,x.v)<=inner(x.u,x.v),inner(x.u,x.v)>=m6(466700)),False)
for kind in 'LABC':
    v=getattr(y,kind)
    # The input Z would have a forbidden positive wrap in t.
    rule('two high',[x.H,v,z.H],
         And(x.r+z.r==2*y.r,y.u<1,x.t+z.t==2*y.u+4))
    rule('lift and window',[v,active(y.r,y.u,y.v)],
         And(y.r<q(500),y.u<q(414)),False)
    rule('old hinge window',[v,old(y.r,y.u,y.v)], y.h<q(500),False)
    rule('outer low with high',[x.L,v,z.H],
         And(y.r>=q(500),y.r-x.r>=e/2,Not(active(y.r,y.u,y.v))))
    rule('first lift with high',[x.A,v,z.H],
         And(z.r==2*y.r-x.r,z.t==2*y.u-x.u,2*y.h>=1+x.h,Not(old(y.r,y.u,y.v))))
    rule('hinge transfer',[x.A,v,z.H,ramp(y.r,y.u,y.v)],
         And(x.u<q(828),y.u<1,z.t<q(828),x.v+z.v==2*y.v,Not(ramp(z.r,z.t,z.v))))
    rule('second lift with high',[x.B,v,z.H],
         And(z.r==2*y.r-x.r,z.t==2+2*y.u-x.u,z.t>1,y.u<1,
             z.s+x.s==2*y.v,2*y.gap<=x.gap))
    rule('second threshold',[x.B],And(x.gap>0,x.gap<=1),False)
    rule('third height',[v,y.rise],
         And(y.r<q(500),y.u<q(414),y.v<q(125),cap(y.r,y.u,y.v)<=q(470)),False)
    rule('first and deepest',[x.A,v,z.H,y.rise],
         And(x.u<q(828),z.t<q(828),x.v+z.v==2*y.v,x.v<1,z.v<1,
             x.o+z.o==2*y.o, cap(z.r,z.t,z.v)<=0))
    rule('second and deepest',[x.B,v,z.H,y.rise],
         And(z.t>1,z.s<1,x.v+z.s==2*y.v, x.v<1,
             x.o+z.o==2*y.o, cap(z.r,z.t-2,z.s)<=0))
    rule('third lift with high',[x.C,v,z.H],
         And(z.r==2*y.r-x.r,z.t==2+2*y.u-x.u,z.t>1,y.u<1,
             z.s==2+2*y.v-x.v,z.s>1,y.v<1,z.k+x.k==2*y.o,2*y.room<=x.room))
    rule('third threshold',[x.C],And(x.room>0,x.room<q(700)),False)
    for i,j in product('LABC',repeat=2):
        words=[getattr(x,i),v,getattr(z,j)]
        rule('lift equality',words,And(x.r+z.r==2*y.r,x.u+z.u==2*y.u,
            x.w-x.r==z.w-z.r,x.t-x.u==z.t-z.u))
        rule('inner hinge',words+[active(y.r,y.u,y.v)],
             And(x.u<q(828),y.u<1,z.u<q(828),x.v+z.v==2*y.v))
        rule('deepest hinge',words+[y.rise],
             And(x.u<1,z.u<1,x.v<1,z.v<1,x.v+z.v==2*y.v,x.o+z.o==2*y.o))
# Ordinary floors. Here a second coordinate u is unwrapped, in [0,2.069).
def lifted(t,u):
    return And(t>=0,t<4,Or(t==u,t==u+2,t==u-2))

for B,M,P in [(492,1497,-80),(560,1411,-11),(500,1000,0)]:
    X,Y,W=Reals('A0 A1 A2')
    params=[X>=-1,W>=-1,X<=1,W<=1,X+W==2*Y]
    def cut(v,r):return q(B)+q(M)*r+q(P)*v
    def high(u,v):return And(u.w>=1+e,u.w<3,u.r==u.w-2,
                    u.t>=0,u.t<3,u.t>=cut(v,u.r))
    def low(u,v):
        T=cut(v,u.r)
        normal=And(u.u>=T-1,u.u<T)
        strip=And(2-T>0,2-T<m6(242400),u.u>=T+e,u.u<2) if P else False
        return And(u.w==u.r,u.r>=0,u.r<1,lifted(u.t,u.u),
                   u.u>=0,Or(normal,strip))
    two=params+[high(x,X),low(y,Y),high(z,W)]
    T=cut(Y,y.r)
    rule('ordinary positive wrap',two+[y.u<T],
          And(x.r+z.r==2*y.r,y.u<1,x.t+z.t==2*y.u+4))
    if P:
        rule('strip high inputs',two+[y.u>T],
             And(x.r+z.r==2*y.r,x.t>1,z.t>1,x.t+z.t==2*y.u))
        rule('strip positive wrap',two+[y.u>T,x.s>=inner(x.r,x.t-2),
             z.s>=inner(z.r,z.t-2),x.s<3,z.s<3,y.s>=0,y.s<inner(y.r,y.u-2)],
             And((x.t-2)+(z.t-2)==2*(y.u-2),x.s+z.s==2*y.s+4))
        rule('support away from previous lifts',params+[low(y,Y),y.u>T],
             And(y.u>q(1750),y.u<2,y.r>q(828 if B==560 else 780)))
    delta=x.u+z.u-2*y.u
    wraps=Or(delta==0,delta==2,delta==-2)
    words=params+[low(x,X),low(y,Y),low(z,W)]
    rule('ordinary low',words, And(x.r+z.r==2*y.r,wraps,
          Or(delta!=0,Or(*[(x.t-x.u)-(z.t-z.u)==k for k in (-4,0,4)]))))
    rule('ordinary no strip',words+[x.u<cut(X,x.r),y.u<T,z.u<cut(W,z.r)],delta==0)
    rule('ordinary mixed',params+[low(x,X),low(y,Y),high(z,W)],
         And(y.r>=q(500),y.r-x.r>=e/2))
    rule('ordinary high',params+[high(x,X),high(y,Y),high(z,W)],x.r+z.r==2*y.r)

# Within one active interval. Variables H, d are heights, and T=theta.
# Introduce L*T and L*d by letter aliases in the hinge checks below.
H0,H1,H2,d0,T0,T1,T2=Reals('H0 H1 H2 d0 T0 T1 T2')
band=[d0>=m6(10),d0<m6(242400),H0>=d0,H2>=d0,H0<=m6(242400),
      H2<=m6(242400),H0+H2==2*H1]
def tag(kind,H,T):
    if kind=='A':return And(T>=0,T<H)
    if kind=='B':return And(T>=H,T<1)
    return And(T>=1+e,T<=1+q(480)*d0)
for l,middle,r in product('ABE',repeat=3):
    assumptions=band+[tag(l,H0,T0),tag(middle,H1,T1),tag(r,H2,T2)]
    rule('real active center',assumptions+[T0+T2==2*T1,T1<d0/2],
         l==middle==r=='A',False)
    if l==r:
        rule('ordinary common type',assumptions+[T0+T2==2*T1], l==middle,False)
    rule('negative defect',assumptions+[T0+T2==2*T1-2],
         middle=='E' and l==r=='A',False)
    rule('positive defect',assumptions+[T0+T2==2*T1+2],
         middle=='A' and 'E' in (l,r) and 'A' not in (l,r),False)

# Congruences in s reduced by the affine V. Scale T by the common L.
r0,span,M=(m6(3020),q(216)-q(800)*d0,q(1497))
a=(1+span)/2
r0=r0+span/2
r1,r2,za,ya,xa,db,yl,dl,dx,sF=Reals('r1 r2 za ya xa db yl dl dx sF')
def congr_small(t,base):
    # The arguments below have absolute value less than 10.
    return Or(*[t==base*j for j in range(-6,7)])
def hinge(t):return If(t>=0,t,0)
strip=band+[dl>=0,r1>=r0+dl,r1<=r0+span+dl,r1<q(492)]
rule('two strips congruence',strip+[ya>0,ya<=1,r2>=0,r2<q(492),
     congr_small(2*ya-2*M-r1-r2,4)],False,False)
rule('rotation bound',strip+[ya>0,ya<=1,db>=0,yl>=0,2*yl==dl-db,
     sF>=0,sF<3,congr_small(2*ya-1-r1+r0+db+sF,4)],ya<=a+yl,False)
rule('negative gain',strip+[xa>0,xa<=1,za>0,za<=1,dx>=0,dx<=2*dl,
     congr_small(xa+za-2*M-2*r1,2)],
     And(xa+za==2*(M-1+r1),
         hinge(xa-a-dx)+hinge(za-a-(2*dl-dx))>=m6(40)),False)
rule('real gap',band+[xa>0,xa<=1,za>0,za<=1,ya>0,ya<=1,
      congr_small(xa+za-2*ya,2)],xa+za==2*ya,False)
print(json.dumps(dict(count),sort_keys=True))
