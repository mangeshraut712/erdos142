"""Adversarial exact rational feasibility. Countermodels for altered
LOCAL estimates are not automatically points of recursive torus sets."""
import z3 as z,json
assert __debug__
R=z.RealVal
C=R('1.886')
E=R('1e-18')
nu=R('.000001')
gamma=R('.000000001')
A,O=z.And,z.Or
def W(v,w):return R('.510')+R('1.5')*w-R('.1')*v
def V(a):return R('.564')+R('1.414')*a
def mx(a,b):return z.If(a>b,a,b)
def eq(x,y,carry):return x==y+4*carry
def solve(xs):
    s=z.Solver()
    s.add(*xs)
    check=s.check()
    assert check!=z.unknown
    return s.model() if check==z.sat else None
def sample(m,xs):
    return {str(x):str(m.eval(x,model_completion=True)) for x in xs}
out={}
# Full simultaneous mixed carry descent. Variables are projected coordinates.
vx,vy,vz,wx,wy,wz,t,u,tz,s0,s,sz,ax,a,az,bx,b,bz=z.Reals(
    'vx vy vz wx wy wz t tau tz s0 sigma sz ax eta az bx phi bz')
ct,cs,ca,cb=z.Ints('ct cs ca cb')
root=[vx+vz==2*vy, vx>=-1,vx<=1,vz>=-1,vz<=1,
      wx>=0,wx<1,wz>=1+E,wz<3,wy>R('-.41'),wy<0,wx+wz==4+2*wy,
      u>=0,u<W(vy,wy),t<C,t>=W(vx,wx)-R('1.45'),tz<3,tz>=W(vz,wz-2)]
assert solve(root+[t>=W(vx,wx)-1,eq(t+2+tz,2*u,ct)]) is None
root+=[eq(t+tz,2*u,ct)]
assert solve(root) is not None
assert solve(root+[O(t<=1+2*u,tz<=1,u>=R('.443'),ct!=1)]) is None
shift=R('1.5')*(t-C)+R('.410')
rim=mx(shift-R('.14'),0)
scons=root+[s>=R('.07'),s<1,s<R('.4955')+R('1.5')*u,
           s>=W(wy,u)-1,s<W(wy,u),
           s0>=0,sz>=W(wz-2,tz-2),sz<3,
           eq(s0+shift+sz,2*s,cs)]
edges=[O(s0<1-rim,A(s0>=1+E,s0<3-rim))]
assert solve(scons+edges) is not None
assert solve(scons+edges+[O(s0<=1,sz<=1,cs!=1)]) is None
# At this stage include both H and Q as a relaxation. In Q, ax<1.
acons=[ax<3,az<3,az>=W(tz-2,sz-2),a>=0,a<W(u,s),a<C,eq(ax+az,2*a,ca)]
plane=[ax>=R('2.15')*t-R('2.9185')+R('1.5')*(s0-2)]
assert solve(scons+edges+acons+plane) is not None
assert solve(scons+edges+acons+plane+[O(ax<=1,az<=1,ca!=1,a>=1)]) is None
bcons=[b>=0,b<W(s,a),bx>=V(ax-2),bz>=W(sz-2,az-2),bx<3,bz<3,eq(bx+bz,2*b,cb)]
cap=[b<mx(R('.444')+R('1.5')*a,(1423+4300*a)/3000)]
allrows=scons+edges+acons+plane+bcons+cap
assert solve(allrows) is not None
assert solve(allrows+[O(cb!=1,bx<=1,bz<=1,b>=1)]) is None
# The corner/width argument in Q' must not silently discard a wrap.
xx,zz,yy=z.Reals('sigma_x s_z sigma_y')
j=z.Int('j')
end=[xx>=R('-.218'),zz>R('-.41'),zz<3,yy>=R('-.218'),yy<V(R('.75')),eq(xx+zz,2*yy,j),j!=0]
assert solve(end+[xx<=R('.563999')]) is None
# Opposite lift bits would allow defect -2 if the trim were removed.
h1,h2,h3,t1,t2,t3=z.Reals('h1 h2 h3 t1 t2 t3')
offset=[h1+h3==2*h2,h1>R('.02')+R('1e-22'),h3<R('.02')+gamma-R('1e-22'),
        h1<h3,t1>=R('.772')+h1,t3>=1-h3,t2>=R('.772')+h2,
        t1<C,t2<C,t3<C,t1+t3+2==2*t2]
assert solve(offset+[t1>=R('.772')+h1+gamma]) is None
controls=[
    ('omit_L_trim',scons+[s0<1], [t,u,s0,s,sz]),
    ('omit_H_trim',scons+[s0>=1+E,s0<3,sz<=1],[t,u,s0,s,sz]),
    ('omit_plane',scons+edges+acons+[ax>=R('.676')+R('1.169')*(s0-2),ca==0],
        [t,u,s0,s,sz,ax,a,az]),
    ('omit_cap',scons+edges+acons+plane+bcons+[cb==0],[ax,a,az,bx,b,bz]),
    ('raise_Qprime_ceiling',end+[xx<=R('.564001')],[xx,yy,zz,j]),
    ('omit_gamma',offset,[h1,h2,h3,t1,t2,t3])]
for tag,rows,vs in controls:
    m=solve(rows)
    out[tag]=sample(m,vs) if m is not None else None
assert all(out.values())
print(json.dumps(out,indent=2,sort_keys=True))
