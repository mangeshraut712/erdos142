"""Check auxiliary lower-window implications over exact real rationals.

The proof is in lower_window.tex. The solver checks necessary implications,
including all possible label triples, and positive width of an explicit box.
It works with relaxed inequalities so any unsat conclusion also holds for
the geometrically admissible triples. Earlier CE inputs are hypotheses.
"""
from collections import Counter
from itertools import product
import json
from z3 import And, RealVal, Reals, Or, Not, SolverFor, sat, unsat, If
assert __debug__
q=RealVal
C=Counter()
def prove(kind,premises,claim):
    s=SolverFor('QF_LRA')
    s.add(*premises)
    result=s.check()
    assert result in (sat,unsat)
    C["empty" if result==unsat else "feasible"]+=1
    s.add(Not(claim))
    assert s.check()==unsat, (kind,s.model())
    C[kind]+=1
m=q('1.497')
d=q('.15')
a=q('.105')
L=q('.42')
def profit(b,w,t,s):return a-L*b-w-q('.60')*t-q('1.65')*s
def U(w):return q('.676')+q('1.169')*w
def V(w):return q('.564')+q('1.414')*w
def V0(t,s):return q('.492')+m*s-q('.080')*t
b,w,t,s=Reals("b w t s")
prove('positive target has unmixed center',[b>=0,w>=0,t>=0,s>=0,profit(b,w,t,s)>0],
      And(b<q('.25'),w<q('.5'),t<q('.176'),s<q('.064'),1+t-U(w)<q('.5'),V(t)-s>q('.5')))
def mod(r,h):return Or(*[r==h*i for i in range(-5,6)])
class Label:
    def __init__(self,name):
        self.u,self.w,self.t,self.j,self.s,self.sigma,self.f,self.fi,self.u0,self.u1=Reals(' '.join(name+i for i in ('u w t j s sigma f fi u0 u1').split()))
        self.b=1-self.j
        self.D=V0(self.w,self.u)-1
        self.gamma=self.D-m*d
        self.domain=And(self.w>=0,self.w<1,self.u==V(self.w)-1,self.u>=q('.53'),self.u<=q('.565'),
                        self.t==self.u+self.j, self.fi>=0,self.fi<4,
                        Or(self.fi==self.t,self.fi==self.t+2),self.s>=0,self.s<4)
        self.A=And(self.j>=0,self.t<1,Or(self.s==self.sigma,self.s==self.sigma+2),
                   self.sigma>=0,self.sigma<2,Or(self.j>d,And(self.sigma>=self.D+m*self.j,self.sigma<1+self.D+m*self.j)))
        self.B=And(self.t>1,self.j<1,self.f>=0,self.f<3,mod(self.s-self.f-self.gamma,4))
        self.N=And(self.fi==self.t,self.j<0,self.j>=-d,self.sigma>=self.D+m*self.j,self.sigma<1,
                   Or(self.s==self.sigma,self.s==self.sigma+2),self.f==self.sigma-self.gamma,self.f>=0,
                   self.u0>=0,self.u1>=0,profit(-self.j,self.f,self.u0,self.u1)>=q('.002'))
x,y,z=[Label(v) for v in ('x','y','z')]
base=[x.domain,y.domain,z.domain,x.u+z.u==2*y.u,x.w+z.w==2*y.w,
      mod(x.fi+z.fi-2*y.fi,4),mod(x.s+z.s-2*y.s,4)]
defect=x.j+z.j-2*y.j
for k,l,n in product('ABN',repeat=3):
    pre=base+[getattr(x,k),getattr(y,l),getattr(z,n)]
    prove('all defects',pre,Or(defect==0,defect==2,defect==-2))
    prove('real endpoint t lift agreement',pre+[defect==0],x.fi-x.t==z.fi-z.t)
    if (k=='B')==(n=='B'):
        prove('real homogeneous',pre+[defect==0],(l=='B')==(k=='B'))
    if l=='B':
        prove('real positive center',pre+[defect==0,y.b<q('.25')],k=='B' and n=='B')
    prove('positive defect',pre+[defect==2],k==n=='B' and l=='N')
    prove('negative defect',pre+[defect==-2],{k,n}=={'N','A'} and l=='B')
    if k==n=='B' and l=='N':
        prove('positive defect projection',pre+[defect==2],And(x.b+z.b==-2*y.j,mod(x.f+z.f-2*y.f,4)))
    if k=='N' and l=='B' and n=='A':
        prove('negative defect projection',pre+[defect==-2],
              And(2*y.b<=d,z.j<=d,z.t<q('.78'),2*y.f>=0,
                  *[Or(y.f<i,y.f>=i+a) for i in range(3)]))
# A joint cylinder in T and F: a low t, sigma, tau', sigma' and an arbitrary
# earlier point in the common remaining T slice.
h,p,r,j=Reals('delta p r j')
v=V(w)-1
D=V0(w,v)-1
gamma=D-m*d
u=v-h
sigma=gamma+p
box=[v>=q('.53'),v<=q('.565'),h>=q('.148'),h<=q('.149'),
     p>=q('.004'),p<=q('.012'),r>=q('.001'),r<=q('.017'),j>=q('.001'),j<=q('.008')]
def window(y,b):return And(y>=0,y<1,y>=b-1,y<b,b<2)
prove('box',box,And(w>q('.6'),w<q('.78'),gamma>0,gamma<q('.07'),u>=0,u<q('.78'),sigma<q('.1'),
    window(sigma,V0(w,u)),window(r,V0(u,sigma)),window(j,V0(sigma,r)),window(r,U(p)),window(j,V(r)),
    profit(h,p,r,j)>q('.002')))
# All t near this modification are <.78, so the altered preceding strips
# of CE are absent. At the outermost layer b<-.5 kills Q and Q+ mixed cases.
a1,t1,v1,v2,r1,r2=Reals('a1 t1 v1 v2 r1 r2')
prove('branch isolation',[r1<q('.5'),r2<q('-.5'),r1+r2==2*a1,a1>=0],False)
prove('inclusion in high slice',[r2<q('-.5'),v>=q('.53'),v<=q('.565')],w>=U(r2))
from fractions import Fraction as F
mu=F('.560675001')
v=8*F('.4')*F('.035')/(4**6*F('1.414'))*F('.001')*F('.008')*F('.016')*F('.007')*216*10**6/mu**4
assert v>F(2,100000)
C['box_volume_power10_minus10_floor']=int(v*10**10)
print(json.dumps(dict(C),indent=2,sort_keys=True))
