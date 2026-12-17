"""Exact linear checks for the negative strip extension of cut zero."""
import z3 as z
import json
from fractions import Fraction as F
assert __debug__
vx,vy,vz,wx,wy,wz,x,y,t=z.Reals('vx vy vz wx wy wz x y t')
iw,it=z.Ints('iw it')
q=z.RealVal
def U(v,w):return (492+1497*w-80*v)/1000
def V(w):return (564+1414*w)/1000
r={'tested':0,'branches':{}}
def reject(name,*conds):
 s=z.Solver()
 s.add(*conds)
 assert s.check()==z.unsat,(name,s.model())
 r['tested']+=1
 r['branches'][name]=r['branches'].get(name,0)+1
def allow(*conds):
 s=z.Solver()
 s.add(*conds)
 assert s.check()==z.sat
vbox=[vx>=-1,vx<=1,vy>=-1,vy<=1,vz>=-1,vz<=1,vx+vz==2*vy]
Y=[wy<0, y>=q('.5345'), y<U(vy,wy)-q('.003')]
rbox=[vy<q('-.56875'),wy>q('-.024'),y<q('.569'),y>=U(vy,wy)-1,2-U(vy,wy)>q('1.4')]
for a in rbox:reject('new domain',*vbox,*Y,z.Not(a))
for cut in (U(vx,vy),V(vy)):
 reject('high access',*vbox,*Y,cut>wy)
allow(*vbox,*Y,vy==q('-.95'),wy==q('-.01'))
L=[wx>=q('-.024'),wx<1,x>=0,x>=U(vx,wx)-1,x<q('2.069')]
H=[wz>=1+q('1e-18'),wz<3,t>=U(vz,wz-2),t<3]
wc=wx+wz==2*wy+4*iw
for i in (-1,0,1):
 for j in (-1,0,1):
    tc=x+2*i+t==2*(y+2*j)+4*it
    reject('mixed new center',*vbox,*L,*Y,*H,wc,tc)
reject('mixed ordinary wrap',*L,*H,wc,wy>=0,wy<1,iw!=0)
reject('mixed ordinary separation',*L,*H,wc,wy>=0,wy<1,wy-wx<q('5e-19'))
reject('low-only',wx>=q('-.024'),wx<1,wy>=q('-.024'),wy<1,
       wz>=q('-.024'),wz<1,wc,iw!=0)
for mode in ('new','old'):
 C=Y if mode=='new' else [wy>=0,wy<1,y>=0,y<U(vy,wy),y<q('2.069')]
 hyp=vbox+C+H+[wx>=1+q('1e-18'),wx<3,x>=U(vx,wx-2),x<3,wc,x+t==2*y+4*it]
 for c in (iw==1,it==1,x>1,t>1,y<1):
    reject('two high '+mode,*hyp,z.Not(c))
reject('higher lift',*vbox,*Y,wx<q('.5'),wz>=0,2+vy==2+2*wz-wx)
reject('upper strip',*vbox,*Y,wx>=2*q('1.7576')-q('2.069'),2+vy>=wx)
assert F(3450,100000)/F('1.497')<F('.024')
r['check_credit']=sum(max(3450-8*i,0)**2*104000//(4*1497*561) for i in range(2001))
print(json.dumps(r,sort_keys=True,indent=2))
