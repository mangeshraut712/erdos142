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
b,m,a,d,p=q(676),q(1169),q(564),q(1414),q(0)
def U(r):return b+m*r
def Z(r,t):return a+d*t-p*r
from pathlib import Path
KNOTS=json.loads(Path(__file__).with_name("planes.json").read_text())
m6=lambda i:RealVal(str(i))/10**6
def plane(L,r,t):
    a,b,c=map(m6,L)
    return a+b*r+c*t
def active(r,t,s):
    return And(t<1,Or(*[plane(L,r,t)>s for g,fs in KNOTS for L in fs]))
def residue(v,u):return And(u>=0,u<2,Or(v==u,v==2+u))
def congr(x,y,z):
    return Or(*[x+z-2*y==h for h in (-4,0,4)])
def extra(r,t,s):
    # Restriction in the effective low slice for w >= .5.
    g=If(r<q(567),q(156)-82*(r-q(500))/67,
                If(r<q(643),74*(q(643)-r)/76,0))
    h=If(r<q(567),q(132)+31*(r-q(500))/67,
            If(r<q(643),q(163)+4*(r-q(567))/76,
               If(r<q(757),167*(q(757)-r)/114,0)))
    height=1+t-U(r)-g
    return Or(r<q(500),And(height>=0,
            Or(t>=1,s>=Z(r,t)-1+h-q(1568)*height)))
def inner(t,s):return q(492)+q(1497)*s-q(80)*t
class Point:
    def __init__(self,id):
        self.w,self.t,self.s,self.r,self.u,self.v=Reals(' '.join(id+v for v in 'wtsruv'))
        w,t,s,r,u,v=self.w,self.t,self.s,self.r,self.u,self.v
        self.h=1+u-U(r)
        self.gap=Z(r,u)-v
        def zlow(r,t):
            return And(v>=Z(r,t)-1,v<Z(r,t))
        self.common=And(s>=0,s<4,residue(s,v))
        self.H=And(self.common,w>=1+e,w<3,r==w-2,t>=0,t<3,t>=U(r),
                   Or(And(t<1,zlow(r,t)),And(t>=1+e,s<3,s>=Z(r,t-2))))
        mid=And(self.common,r>=0,r<1,residue(t,u),self.h>=0,self.h<1,
                 Or(u>=1,zlow(r,u)))
        self.L=And(mid,w==r,extra(r,u,v))
        self.A=And(mid,w==r+2,t==u,u<1,r<q(500),u+q(300)*r<=q(680))
        self.B=And(mid,w==r+2,t==u+2,u<q(500),r<q(500),s==v,s<1)
        self.Y=Or(self.L,self.A,self.B)
x,y,z=map(Point,'xyz')
base=[congr(x.w,y.w,z.w),congr(x.t,y.t,z.t),congr(x.s,y.s,z.s)]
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
a1,t1,a2,t2,S,T=Reals('a1 t1 a2 t2 S T')
half=q(500)
for g,fs in KNOTS:
    upper=[a1>=0,a1<=half,t1>=0,t1>=U(a1)-1,t1+q(300)*a1<=q(680),
           a1+a2>=0,t2>=U(a2),t2<=1,t1+t2<=1,T>=0,T>=Z(a2,t2)-1]
    upper.extend([S>=plane(L,a1,t1) for L in fs])
    for L in fs:
        val=plane(L,(a1+a2)/2,(t1+t2)/2)
        rule('envelope transfer',upper,2*val+m6(2)<=S+T,False)
        hit=plane(L,x.r,x.u)
        rule('active ceiling',[x.Y,x.u<1,hit>x.v],
             And(x.r<half,x.u<half,hit<=Z(x.r,x.u)-m6(g),hit<q(900)),False)
for (g,fs),(h,ps) in zip(KNOTS,KNOTS[1:]):
    def envelope(p,r,t,s):
        l=[plane(L,r,t) for L in p]+[Z(r,t)-1,RealVal(0)]
        return And(*[s>=v for v in l],Or(*[s==v for v in l]))
    rule('knot slope',[a1>=0,a1<=half,t1>=0,t1<=half,t1>=U(a1)-1,
          envelope(fs,a1,t1,S),envelope(ps,a1,t1,T)],
          And(T-S<2*m6(h-g),S-T<2*m6(h-g)),False)
for kind in 'LAB':
    v=getattr(y,kind)
    rule('two high',[x.H,v,z.H],And(x.r+z.r==2*y.r,y.u<1,x.t+z.t==2*y.u+4))
    rule('lift and window',[v,active(y.r,y.u,y.v)],And(y.r<half,y.u<half),False)
    rule('outer low with high',[x.L,v,z.H],
         And(y.r>=half,y.r-x.r>=e/2,Not(active(y.r,y.u,y.v))))
    rule('first lift with high',[x.A,v,z.H],
         And(z.r==2*y.r-x.r,z.t==2*y.u-x.u,2*y.h>=1+x.h))
    rule('hinge transfer',[x.A,v,z.H,active(y.r,y.u,y.v)],
         And(x.u<1,y.u<half,z.t<1,x.v+z.v==2*y.v))
    rule('second lift with high',[x.B,v,z.H],
         And(z.r==2*y.r-x.r,z.t==2+2*y.u-x.u,z.t>1,y.u<1,
             z.s+x.s==2*y.v,2*y.gap<=x.gap))
    rule('second threshold',[x.B],And(x.gap>0,x.gap<=1),False)
    for i,j in product('LAB',repeat=2):
        words=[getattr(x,i),v,getattr(z,j)]
        rule('lift equality',words,And(x.r+z.r==2*y.r,x.u+z.u==2*y.u,
            x.w-x.r==z.w-z.r,x.t-x.u==z.t-z.u))
        rule('inner hinge',words+[active(y.r,y.u,y.v)],
             And(x.u<1,y.u<1,z.u<1,x.v+z.v==2*y.v))
# Ordinary floors. Here a second coordinate u is unwrapped, in [0,2.069).
def lifted(t,u):
    return And(t>=0,t<4,Or(t==u,t==u+2,t==u-2))

for B,M,P in [(492,1497,-80),(564,1414,0),(500,1000,0)]:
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
             And(y.u>q(1750),y.u<2,y.r>q(780)))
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
