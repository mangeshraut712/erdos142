"""Exact linear checks for the successive projected-coordinate bounds."""
assert __debug__
import z3 as z
from third_bounds import ROWS
r,t,s,b,v=z.Reals('r t s b v')
F=lambda x:z.RealVal(str(x))
U=lambda x:F('.676')+F('1.169')*x
V=lambda x:F('.564')+F('1.414')*x
W=lambda t,s:F('.5')+F('1.5')*s-F('.1')*t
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
          s>-F('.4'),l>-F('.4'),
          O(s==v-2,s==v,s==v+2),O(l==h-2,l==h,l==h+2),t!=1,
          O(t>F('.88'),A(s>=0,O(v>=F('.75'),l>=0))),
          O(t>F('.88'),A(v>=V(t)-1,v<V(t),
             O(v>=F('.75'),A(h>=W(t,v)-1,h<W(t,v))))),
          O(t<1,A(s>=V(t-2),s<3,O(s<=1,A(l>=W(t-2,s-2),l<3)))))
    return x
x,y,j=map(point,'xyz')
base=[O(*[getattr(x,k)+getattr(j,k)-2*getattr(y,k)==d for d in (-8,-4,0,4,8)]) for k in 'wtsl']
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
    rule('second','B'+m+'H',True,A(2*y.q<=x.q,z.Not(y.active),j.s+x.v==2*y.v,j.t>F('1.5')))
    rule('third','C'+m+'H',True,A(j.t==2+2*y.u-x.u,j.t>1,y.u<1,j.s==2+2*y.v-x.v,
       j.s>F('1.625'),y.v<F('.75'),j.l+x.h==2*y.h,2*y.k<=x.k))

# Keep the terminal variables separate from the one-floor model.
def impossible(tag, *parts):
    S=z.Solver()
    S.add(*parts)
    verdict=S.check()
    if verdict!=z.unsat:raise AssertionError((tag,verdict,S.model()))
    out[tag]+=1

def implies(tag,hyp,targets):
    S=z.Solver()
    S.add(*hyp)
    assert S.check()==z.sat,tag
    for goal in targets:impossible(tag,*hyp,z.Not(goal))

vx,vy,vz,wx,wy,wz,tx,ty,tz,hx,hy,hz=z.Reals('ix iy iz wx0 wy0 wz0 tx0 ty0 tz0 hx hy hz')
iw,it,k=z.Ints('iw it k')
eps=F(1)/10**9
tiny=F(1)/10**18
a0=F('.4')
all_indices=[p>=-1 for p in (vx,vy,vz)]+[p<=1 for p in (vx,vy,vz)]+[vx+vz==2*vy]
Y=[wy<0,ty>=F('.467'),ty<W(vy,wy)]
implies('negative support',all_indices+Y,[
  wy>-a0,ty<F('.6'),2-W(vy,wy)>F('1.4'),ty>=W(vy,wy)-1])
Wmid=wx+wz==2*wy+4*iw
high=[wz>=1+tiny,wz<3,tz>=W(vz,wz-2),tz<3]
low=[wx>-a0,wx<1,tx>=0,tx<F('1.934')]
for b in range(2):
    bound=1 if b else F('1.4')
    conds=all_indices+low+high+Y+[Wmid,tx>=W(vx,wx)-bound]
    implies('mixed sandwich',conds,[iw==1,tx+2*b+tz>2*ty+4*b,tx+2*b+tz<2*ty+4*(b+1)])
    for c in range(2):
        impossible('signed mixed congruence',*conds,tx+2*b+tz==2*(ty+2*c)+4*it)
    implies('point of shifted floor',all_indices+[
        wx>=0,wx<1,hx==2-W(vx,wx),hx<F('.066'),
        tx>=(1-hx if b else F('.868')+hx+eps),tx<F('1.934')],
        [wx>=F('.88'),tx>=F('.768'),tx<W(vx,wx),tx>=W(vx,wx)-bound])
implies('mixed ordinary',low+high+[Wmid,wy>=0,wy<1],
        [iw==0,wy-wx>=tiny/2])
for mode in ('old','new'):
    center=Y if mode=='new' else [wy>=0,wy<1,ty>=0,ty<W(vy,wy)]
    inputs=all_indices+center+high+[Wmid,wx>=1+tiny,wx<3,tx>=W(vx,wx-2),tx<3,
                                 tx+tz==2*ty+4*it]
    implies('two high '+mode,inputs,[iw==1,it==1,tx>1,tz>1,ty<1])
for bx,by,bz in product((0,1),repeat=3):
    conds=[hx+hz==2*hy,hx-hz<eps,hz-hx<eps,
           tx+2*bx+tz+2*bz==2*(ty+2*by)+4*it]
    for d,t,b in [(hx,tx,bx),(hy,ty,by),(hz,tz,bz)]:
        conds+=[d>=F('-.1'),d<F('.066'),t<F('1.934'),
                t>=(1-d if b else F('.868')+d+eps)]
    impossible('asymmetric sign',*conds,tx+tz<2*ty)
    impossible('asymmetric large defect',*conds,tx+tz>2*ty+2)
    if bx!=bz:impossible('equal midpoint bits',*conds,tx+tz==2*ty)
    if bx==bz:
        implies('same-lift midpoint',conds,[tx+tz==2*ty])
sx,sy,sz,r0,h0,gap=z.Reals('sx0 sy0 sz0 radius h0 gap')
for j0 in (1,):
    cut=(lambda u,r:W(u,r)) if j0==0 else (lambda u,r:V(r))
    hfloor=F('.1') if j0==0 else F('.022')
    hceil=F('.2424') if j0==0 else F('.19168')
    conds=all_indices+[wy>=0,wy<1,h0==2-cut(vy,wy),h0>=hfloor,h0<hceil,
                       gap>=tiny,gap<=F('.48')*h0,ty==2-h0+gap,
                       r0>0,sy==W(wy,ty-2)-r0,sy>=0]
    implies('upper-strip support',conds,[wy>F('.77'),ty>F('1.75'),
                 ty<(F('1.934') if j0==0 else F('2')),r0<F('.5')])
    conds+=[wx>1,wx<3,wz>1,wz<3,Wmid,tx>=cut(vx,wx-2),tz>=cut(vz,wz-2),
            tx<3,tz<3,tx+tz==2*ty+4*it]
    implies('high pair at upper strip',conds,[iw==1,it==0,tx>1,tz>1])
    conds+=[sx>=W(wx-2,tx-2),sz>=W(wz-2,tz-2),sx<3,sz<3,sx+sz==2*sy+4*k]
    implies('inner signed high pair',conds,[k==1,sx>1,sz>1])
implies('ordinary core used', [wx>F('.77'),wx<1,tx>=0,tx<1],
        [W(wx,tx)<F('1.934')])
implies('third ordinary', [wx>=0,wx<1,tx>=0,tx<F('.75')],
        [W(wx,tx)<F('1.7576')])
implies('negative rectangle',[wx<0,wx> -a0,tx>=F('.467'),tx<W(vx,wx),
                                 vx>=-1,vx<=1],
        [tx<=F('.6'),W(wx,tx)<F('1.7576')])

s1,s3,a1,a3,b1,b3,c1,c3=z.Reals('s1 s3 a1 a3 b1 b3 c1 c3')
t,s,a,b,c=z.Reals('t2 s2 a2 b2 c2')
ip,iq,ir,iv=z.Ints('ip iq ir iv')
def mid(l,m,r,d):return l+r==2*m+4*d
extra=[wy<0,t>=0,t<F('.467'),t<W(vy,wy)]
implies('extra range',all_indices+extra,[wy>F('-.4'),W(wy,t)<F('1.25'),
                  W(wy,t)-1<=F(43)*t/30-F('.46')])
start=all_indices+low+high+extra+[Wmid,tx>=W(vx,wx)-F('1.4'),mid(tx,t,tz,it)]
implies('extra mixed',start,[iw==1,it==1,tx>1,tz>F('2.066')+2*t])
impossible('upper mixed',*all_indices,*low,*high,*extra,Wmid,tx>=W(vx,wx)-1,mid(tx+2,t,tz,it))
last=[0<=s,s>=W(wy,t)-1,s<W(wy,t),s<F('.2495')+F('1.5')*t,
      0<=s1,s1<3,s3>=W(wz-2,tz-2),s3<3,mid(s1,s,s3,ip)]
implies('s carry',start+last,[s<F('.95'),s3>F('.499')+3*t,ip==1,s1>1,s3>1,W(t,s)<F('1.934')])
pa=z.If(s>=F('.75'),F('.3725'),F('-.04475'))+F('1.5')*s
pb=z.If(z.Or(s>=F('.75'),a>=F('.75')),F('.439'),F('-.0395'))+F('1.5')*a
projections=[a>=0,a>=W(t,s)-1,a<W(t,s),a<pa,
             b>=0,b>=W(s,a)-1,b<W(s,a),b<pb]
implies('a window',extra+last[:4]+projections[:4]+[a<1],[W(s,a)<F('1.934')])
implies('automatic b',extra+last[:4]+projections[:4]+[s>=F('.75'),a<1,b<W(s,a)],[b<pb])
implies('c window',[a>=0,b>=0,b<F('.6875')],[W(a,b)<F('1.934')])
# A direct check with the terminal branch data and no assumed inner
# wrap equations beyond actual congruences. On H the input exclusions
# are available after projection to the b coordinate.
As=[*start,*last,*projections[:4],mid(a1,a,a3,iq),a3<3,a3>=W(tz-2,s3-2)]
common=[s1>=2,s1<F('2.5'),a1>=U(s1-2)-1]
H=[a1<3,a1>=U(s1-2)]
Q=common+[a1<1]
Qp=common+[a1>=2,a1<F('2.5'),a1-2>=U(s1-2)-1]
implies('a carry H',As+H,[iq==1,a1>1,a3>1,a<1])
impossible('a carry Q',*As,*Q)
implies('a carry higher',As+Qp,[iq==1,a1>1,a3>1,a<F('.75'),s<F('.75')])
Bs=[*As,*projections[4:],mid(b1,b,b3,ir),b3<3,b3>=W(s3-2,a3-2)]
implies('b carry H',Bs+H+[b1<3,b1>=V(a1-2)],[ir==1,b1>1,b3>1,b<1])
impossible('b carry second',*Bs,*Qp,b1<1,b1>=V(a1-2)-1)
Qpp=Qp+[b1>=2,b1<F('2.375'),b1-2>=V(a1-2)-1]
implies('b carry third',Bs+Qpp,[ir==1,b1>1,b3>1,b<F('.6875')])
Cs=Bs+Qpp+[c>=0,c>=W(a,b)-1,c<W(a,b)-F('.5'),mid(c1,c,c3,iv),
              c1<1,c1>=W(a1-2,b1-2)-1,c3<3,c3>=W(a3-2,b3-2)]
impossible('c carry third',*Cs)
print(json.dumps(dict(out),sort_keys=True,indent=2))
