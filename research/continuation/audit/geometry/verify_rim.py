"""Exact branch arithmetic in the signed low window and near W=1."""
import z3 as z, json
from itertools import product
from collections import Counter
assert __debug__
F=lambda x:z.RealVal(str(x))
U=lambda x:F('.676')+F('1.169')*x
V=lambda x:F('.564')+F('1.414')*x
W=lambda t,s:F('.510')+F('1.5')*s-F('.1')*t
A,O=z.And,z.Or
out=Counter()
r=z.Real('r')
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
a0=F('.41')
all_indices=[p>=-1 for p in (vx,vy,vz)]+[p<=1 for p in (vx,vy,vz)]+[vx+vz==2*vy]
Y=[wy<0,ty>=F('.443'),ty<W(vy,wy)]
implies('negative support',all_indices+Y,[
  wy>-a0,ty<F('.610'),2-W(vy,wy)>F('1.39'),ty>=W(vy,wy)-1])
Wmid=wx+wz==2*wy+4*iw
high=[wz>=1+tiny,wz<3,tz>=W(vz,wz-2),tz<3]
low=[wx>-a0,wx<1,tx>-a0,tx<F('1.886')]
for b in range(2):
    bound=1 if b else F('1.45')
    conds=all_indices+low+high+Y+[Wmid,tx>=W(vx,wx)-bound]
    implies('mixed sandwich',conds,[iw==1,tx+2*b+tz>2*ty+4*b,tx+2*b+tz<2*ty+4*(b+1)])
    for c in range(2):
        impossible('signed mixed congruence',*conds,tx+2*b+tz==2*(ty+2*c)+4*it)
    implies('point of shifted floor',all_indices+[
        wx>=0,wx<1,hx==2-W(vx,wx),hx<F('.114'),
        tx>=(1-hx if b else F('.772')+hx+eps),tx<F('1.886')],
        [wx>=F('.85'),tx>=F('.662'),tx<W(vx,wx),tx>=W(vx,wx)-bound])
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
        conds+=[d>=F('-.11'),d<F('.114'),t<F('1.886'),
                t>=(1-d if b else F('.772')+d+eps)]
    impossible('asymmetric sign',*conds,tx+tz<2*ty)
    impossible('asymmetric large defect',*conds,tx+tz>2*ty+2)
    if bx!=bz:impossible('equal midpoint bits',*conds,tx+tz==2*ty)
    if bx==bz:
        implies('same-lift midpoint',conds,[tx+tz==2*ty])
s1,s3,a1,a3,b1,b3=z.Reals('s1 s3 a1 a3 b1 b3')
t,s,a,b=z.Reals('t2 s2 a2 b2')
ip,iq,ir=z.Ints('ip iq ir')
def mid(l,m,r,d):return l+r==2*m+4*d
extra=[wy<0,t>=F(0),t<F('.443'),t<W(vy,wy)]
implies('extra range',all_indices+extra,[wy>F('-.41'),W(wy,t)<F('1.25'),
                  W(wy,t)-1<=F(43)*t/30-F(337)/750])
start=all_indices+low+high+extra+[Wmid,tx>=W(vx,wx)-F('1.45'),mid(tx,t,tz,it)]
implies('extra mixed',start,[iw==1,it==1,tx>1+2*t,tz>F('2.114')+2*t])
impossible('upper mixed',*all_indices,*low,*high,*extra,Wmid,tx>=W(vx,wx)-1,mid(tx+2,t,tz,it))
C=F('1.886')
shift=F('1.5')*(tx-C)+F('.410')
q=s-shift/2
rim=z.If(shift>F('.14'),shift-F('.14'),0)
last=[F('.070')<=s,s>=W(wy,t)-1,s<W(wy,t),s<F('.4955')+F('1.5')*t,s<1,
      0<=s1,O(s1<1-rim,A(s1>1,s1<3-rim)),
      s3>=W(wz-2,tz-2),s3<3,mid(s1+shift,s,s3,ip)]
implies('translated s carry',start+last,
        [2*q>=-rim,0<=rim,rim<F(.27),s3>2*q,ip==1,s1>1,s3>1,s1+s3==4+2*q,q<1])
cap1=F('.444')+F('1.5')*a
cap2=(1423+4300*a)/3000
projections=[a>=0,a<C,a<W(t,s),b>=0,O(b<cap1,b<cap2)]
A0=F('2.15')*tx-F('2.9185')
As=[*start,*last,*projections[:3],a1<3,a1>=A0+F('1.5')*(s1-2),
    mid(a1,a,a3,iq),a3<3,a3>=W(tz-2,s3-2)]
implies('plane carry',As,[a1+a3>=2*W(t,s),iq==1,a1>1,a3>1,a<1])
impossible('terminal Q',*As,a1<=1)
Bs=[*As,*projections[3:],mid(b1,b,b3,ir),b1<3,b1>=V(a1-2),b3<3,b3>=W(s3-2,a3-2)]
implies('b carry',Bs,[b1+b3>=2*cap1,b1+b3>=2*cap2,ir==1,b1>1,b3>1,b<1])
implies('high crossing',all_indices+[O(0==W(vx,wx),0==V(wx))],[wx>=F('-.41'),wx<=F('-.26')])
h=2-W(s,a)
eps=F(1)/10**9
implies('lower edge at restricted projection',[s>=F('.07'),s<F('1'),a>=0,a<1,h<F('.114'),t>=0,a<W(t,s)],
        [F('.772')+h+eps<=W(s,a)-1+eps,h>0])
implies('replacement width',all_indices+[wx>=0,wx<1,2-W(vx,wx)<F('.114')],
        [F('.772')+2-W(vx,wx)+eps<1,W(vx,wx)>C])
implies('new projected ceiling',[t>=0,t<F('.443'),s>=F('.070'),s<1,s<F('.4955')+F('1.5')*t,
         2-W(t,s)<F('.114')],[F('.772')+2-W(t,s)+eps<=W(t,s)-1+eps,2-W(t,s)>0])
implies('cost bounds',[tx>1,tx<C,r>=0,r<=F('.5')],
        [A0+F('1.5')*r-(U(r)-1)<=A0+F('.4895'),A0<F('1.1364')])
implies('terminal H cost',[tx>1,tx<C,r>=-1,r<=1],
        [A0+F('1.5')*r-U(r)==A0-F('.345')-F('.331')*(1-r)])
implies('zero jump range',[wx>=F('-.41'),wx<=F('-.26')],
        [F('.510')-F('.1')*wx-F('.443')<=F('.108')])

# Two high inputs and a negative projected center. Check both cuts.
for i0 in (0,1):
    cut=lambda a,x:W(a,x) if i0==0 else V(x)
    conds=all_indices+[wx>1,wz>1,wx<3,wz<3,Wmid,
        wy>=0,wy<1,ty>-a0,ty<0,ty>=cut(vy,wy)-1,
        tx<3,tz<3,tx>=cut(vx,wx-2),tz>=cut(vz,wz-2),
        tx+tz==2*ty+4*it]
    implies('signed center carry',conds,[iw==1,tx+tz==4+2*ty,wx-2+wz-2==2*wy])
    implies('signed lower position',all_indices+[wx>=0,wx<1,tx<0,tx>=cut(vx,wx)-1],
        [cut(vx,wx)<1,tx>-1,wx<F('.394')])
for bx,by,bz in product((0,1),repeat=3):
    conds=[hx+hz==2*hy,tx+2*bx+tz+2*bz==2*(ty+2*by)+4*it]
    for d,t0 in [(hx,tx),(hy,ty),(hz,tz)]:
        conds+=[t0>=d-1,t0<d,t0>-a0,t0<F('1.886')]
    impossible('ordinary signed midpoint',*conds,O(tx+tz!=2*ty,bx!=bz))
# There is no E band where signed lifts are used. Any projection
# satisfying the old upper cut excludes a new negative representative.
implies('projection',[tx<0,tx>=hx-1,tx>-a0],
        [tx+2>hx,tx+2>1])
# In the terminal component x in Q,Q+,Q' forces b>=-.5.
# The actual coordinate of y can be on either representative.
for by in (0,1):
    conds=[wx>=0,wx<F('.5'),wy>=0,wy<1,wz>-1,wz<1,
        wx+2+wz+2==2*(wy+2*by)+4*iw]
    implies('terminal separation',conds,[wx+wz==2*wy,wz>-F('.5')])
    implies('ordinary terminal',[wx>=0,wx<1,wy>=0,wy<1,wz>-1,wz<1,
        wx+wz+2==2*(wy+2*by)+4*iw],[wy>F('.5'),wy>wx])
# The signed contribution is available on the entire small rectangle.
r1=z.Real('r1')
implies('extra terminal',[wx>-1,wx<-F('.5'),wx<(r1-F('.676'))/F('1.169'),
        tx>=r1,r1>=0,tx<=F('.308')],[U(wx)<tx,V(tx)<1])
implies('crossing cell',[hx<=1,hz>=1,hy<=hz,hy>=hx,hz-hx<=F('.0025')],
        [hy>=1-F('.0025'),hy<=1+F('.0025')])
# The moving t plane on H and Q at a fixed cell of a.
v,l,u,cut=z.Reals('v l u plane')
P=[v>=1,v<C,l>=0,u==l+F('.001'),r>=-1,r<1,
   a>=l,a<=u,cut>=F('2.15')*v-F('2.9185'),a<cut+F('1.5')*r]
implies('moving H',P+[a>=U(r)],[
    r>=(l-cut)/F('1.5'),r<=(u-F('.676'))/F('1.169')])
implies('moving Q',P+[r>=0,r<=F('.5'),a>=U(r)-1,a<=F('.676')-F('.513')*r],[
    r>=(l-cut)/F('1.5'),r<=(u+F('.324'))/F('1.169'),r<=(F('.676')-l)/F('.513')])
implies('unrestricted negative',all_indices+Y,[wy>F('-.12')])
implies('raw low crossing',all_indices+[W(vx,wx)==1],[
    F('.510')-F('.1')*wx-F('.443')<=F('.067')])
implies('common interval',all_indices+[wx>=0,wx<1,W(vx,wx)>C],[
    wx>F('.85'),2-W(vx,wx)>=F('-.11'),2-W(vx,wx)<F('.114')])
implies('rim high losses',[r>=-1,r<1,a>=U(r),a<=u,a>=l,
           O(a<cut+F('1.5')*r,r>=1-rim)],[
    r<=(u-F('.676'))/F('1.169'),O(r>=(l-cut)/F('1.5'),r>=1-rim)])
implies('rim low range',[tx>1,tx<C,r>=1-rim,r<1],[r>F('.73'),U(r)>1,U(r)<2])
implies('rim first dimensions',[tx>1,tx<C,s1>=2,s1<F('2.5'),a1>=2,a1<3],
    [s1<3-rim,a1>=A0+F('1.5')*(s1-2)])
implies('reached cuts',extra+[s>=F('.07'),s<1,s<F('.4955')+F('1.5')*t,
    a>=0,a<1,a<W(t,s)],[W(t,s)<2,W(s,a)<2])
implies('reached small sigma',[t>=0,s>=F('.07'),s<F('.1'),a>=0,a<W(t,s)],[a<F('.66')])
print(json.dumps(dict(out),sort_keys=True,indent=2))
