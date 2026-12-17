"""Exact linear checks for the third lift and its interaction with all other branches."""
assert __debug__
import z3 as z
from third_bounds import ROWS
r,t,s,b,v=z.Reals('r t s b v')
F=lambda x:z.RealVal(str(x))
U=lambda x:F('.676')+F('1.169')*x
V=lambda x:F('.564')+F('1.414')*x
W=lambda t,s:F('.492')+F('1.497')*s-F('.08')*t
def check(name,body):
 S=z.Solver()
 S.add(body)
 if S.check()!=z.unsat:
    print(name,S.model());return False
 return True
cnt=0
for i,(A0,B,C,D,G) in enumerate(ROWS):
 a,c0,c1,c2,g=[F(int(x))/10**6 for x in (A0,B,C,D,G)]
 P=lambda r,t,s:a+c0*r+c1*t+c2*s
 domain=z.And(r>=0,r<=1,t>=0,t<=1,t>=U(r)-1,s>=0,s>=V(t)-1,s<=V(t))
 right=z.And(r>=F('.5'),s>=F('.166481')+F('.370778')*r-F('.161750')*t)
 left=(r<=F('.5'))
 box=z.And(domain,r<=F('.5'),t<=F('.5'))
 ext=z.And(b>=F('-.5'),b<=1,v>=U(b),v<=1,s>=0,s>=V(v)-1)
 for name,test in [
    ('right',z.And(domain,right,P(r,t,s)>0)),
    ('late',z.And(domain,left,t>=F('.5'),P(r,t,s)>0)),
    ('sigma',z.And(box,s>=F('.375'),P(r,t,s)>0)),
    ('weak',z.And(box,s<=F('.375'),V(t)-s<=F('.5'),P(r,t,s)>0)),
    ('floor',z.And(box,W(t,s)<g)),
    ('height',z.And(box,P(r,t,s)>W(t,s))),
    ('high',z.And(box,t>=F('.44'),r<=(t-F('.176'))/F('1.169'),P(r,t,s)>0)),
    ('external',z.And(ext,P(b,v,s)>0))]:
    cnt+=1
    assert check(f'{name}.{i}',test)

from itertools import product
from collections import Counter
import json
A,O=z.And,z.Or
half=F('.5')
def point(tag):
    class C:pass
    x=C()
    w,t,s,l,r,u,v,h=z.Reals(' '.join(tag+c for c in 'wtslruvh'))
    x.w,x.t,x.s,x.l,x.r,x.u,x.v,x.h=w,t,s,l,r,u,v,h
    x.q=V(u)-v
    x.k=W(u,v)-h
    # Projected tau=u,sigma=v,eta=h. Allow all low points on the left.
    dom=A(r>=0,r<1,u>=0,u<2,u>=U(r)-1,u<U(r),
          v>=0,v<2,h>=0,h<2,
          O(t==u,t==u+2),O(s==v,s==v+2),O(l==h,l==h+2),
          O(u>=1,A(v>=V(u)-1,v<V(u))),
          O(u>=1,v>=F('.75'),A(h>=W(u,v)-1,h<W(u,v))))
    x.L=A(dom,w==r)
    x.Q=A(dom,w==r+2,t==u,u<1,r<half)
    x.B=A(dom,w==r+2,t==u+2,u<half,r<half,v<1,s==v)
    x.C=A(dom,w==r+2,t==u+2,u<half,r<half,v<F('.375'),s==v+2,h<1,l==h)
    x.active=A(u<half,r<half,v<F('.375'),x.q>half,O(u<F('.44'),F('1.169')*r>u-F('.176')))
    # Relax the high input above .88. Its next window is irrelevant.
    x.H=A(r>=-1,r<1,w==2+r,w>1,t>=0,t<3,t>=U(r),v>=0,v<2,h>=0,h<2,
          O(s==v,s==v+2),O(l==h,l==h+2),t!=1,
          O(t>F('.88'),A(v>=V(t)-1,v<V(t),
             O(v>=F('.75'),A(h>=W(t,v)-1,h<W(t,v))))),
          O(t<1,A(s>=V(t-2),s<3,O(s<=1,A(l>=W(t-2,s-2),l<3)))))
    return x
x,y,j=map(point,'xyz')
base=[O(*[getattr(x,k)+getattr(j,k)-2*getattr(y,k)==d for d in (-4,0,4)]) for k in 'wtsl']
out=Counter()
out['support']=cnt
def rule(tag,kinds,assumption,needed):
    body=A(*[getattr(o,c) for o,c in zip((x,y,j),kinds)],*base,assumption)
    S=z.SolverFor('QF_LRA')
    S.add(body)
    status=S.check()
    assert status in [z.sat,z.unsat]
    out['possible' if status==z.sat else 'empty']+=1
    S.add(z.Not(needed))
    if S.check()!=z.unsat:
        raise AssertionError((tag,kinds,S.model()))
    out[tag]+=1
for kinds in product('LQBC',repeat=3):
    rule('low',kinds,y.active,A(x.r+j.r==2*y.r,x.u+j.u==2*y.u,x.u<1,j.u<1,
         x.v+j.v==2*y.v,x.v<F('.75'),j.v<F('.75'),x.h+j.h==2*y.h))
for m in 'LQBC':
    rule('high-high','H'+m+'H',True,A(x.t>1,j.t>1,x.t+j.t==2*y.u+4))
    rule('ordinary','L'+m+'H',True,z.Not(y.active))
    rule('first','Q'+m+'H',y.active,A(x.r+j.r==2*y.r,x.u+j.t==2*y.u,j.r>=-half,j.t<=F('.88'),
         x.v+j.v==2*y.v,x.v<F('.75'),j.v<F('.75'),x.h+j.h==2*y.h))
    rule('second','B'+m+'H',True,A(2*y.q<=x.q,z.Not(y.active)))
    rule('third','C'+m+'H',True,A(j.t==2+2*y.u-x.u,j.t>1,y.u<1,j.s==2+2*y.v-x.v,
       j.s>1,y.v<F('.75'),j.l+x.h==2*y.h,2*y.k<=x.k))
print(json.dumps(dict(out),sort_keys=True))
