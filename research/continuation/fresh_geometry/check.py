"""Private rerun with Python 3. No packages, network, proof certificates, or floats."""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations, pairwise, product
from math import lcm
from collections import defaultdict

root = Path(__file__).resolve().parents[1]
def readforms(file, first_line, last_line):
    data = defaultdict(list)
    for line in file.read_text().splitlines()[first_line-1:last_line]:
        values = line.rstrip('\\').split('&')
        assert len(values)==8
        for row in (values[:4],values[4:]):
            if row[0].strip():
                p,A,B,C=(F(int(n),10**6) for n in row)
                data[p].append((A,B,C))
    return data
old = sum(readforms(root.parents[1]/'output/erdos142_dec13/envelopes.tex',111,126).values(),[])
new = readforms(root/'GATE_TABLE.tex',11,35)
assert len(old)==31 and sum(map(len,new.values()))==49
assert sorted(new)==[F(i,1000) for i in (0,209,269,304,340,380,440,500)]
knots = [(F(y,1000),F(z,1000)) for y,z in zip(
    (500,505,520,535,540,555,565,580,600,620,640,645),
    (159,151,130,111,105,88,77,61,41,22,4,0))]
nu = F('1e-6')
eps = F('1e-18')
U = lambda x: F('.676')+F('1.169')*x
V = lambda x: F('.564')+F('1.414')*x
W = lambda v,x: F('.51')+F('1.5')*x-F('.1')*v
D = lambda x: max(0,V(x)-1)
# Affine triples c+x*r+y*a
one,r,a=(1,0,0),(0,1,0),(0,0,1)
def add(*fs):
    return tuple(map(sum,zip(*(f if isinstance(f,tuple) else (f,0,0) for f in fs))))
def mul(k,f):
    return tuple(k*x for x in f)
def sub(f,g):
    return add(f,mul(-1,g))
def val(f,x,y):
    return f[0]+f[1]*x+f[2]*y
def ints(f):
    L = lcm(*(x.denominator for x in f))
    return tuple(int(x*L) for x in f)
count=defaultdict(int)
def check(kind,domain,above):
    # Assert no point of a bounded closed domain satisfies ALL strict
    # inequalities above > 0. If weakly feasible, average its vertices.
    planes = list(map(ints,list(domain)+list(above)))
    good = [False]*len(above)
    for (c,x,y),(h,j,k) in combinations(planes,2):
        den=x*k-j*y
        if not den: continue
        R,A=y*h-k*c,c*j-h*x
        if den<0: den,R,A=-den,-R,-A
        if any(C*den+X*R+Y*A<0 for C,X,Y in planes): continue
        for i,(C,X,Y) in enumerate(planes[len(domain):]):
            good[i] |= C*den+X*R+Y*A>0
        assert not all(good), (kind,planes)
    count[kind]+=1
half=F('.5')
zero=(0,0,0)
vv=(F('.564'),0,F('1.414'))
dd=add(vv,-1)
base=[zero,dd]
lo=(F('.324'),-F('1.169'),1) # a+1-U(r)
left=[r,sub(half,r)]
poly=left+[a,sub(half,a),lo]
for p,forms in new.items():
    for f in forms+base:
        check('ceiling',poly,[add(f,-F('.563999'))])
        check('ceiling',poly,[add(sub(f,vv),p)])
        check('left support',left+[add(a,-half),sub(1,a)],[sub(f,dd)])
grid=knots+[(F(1),F(0))]
assert min(U(x)-1+y for x,y in grid)==F('.41226')
for (x,y),(X,Y) in pairwise(grid):
    slope=(Y-y)/(X-x)
    threshold=add(lo,-y+slope*x,mul(-slope,r))
    right=[add(r,-x),sub(X,r),threshold,sub(1,a)]
    for f in sum(new.values(),[]):
        check('right support',right,[sub(f,g) for g in old+base])
for p,p2 in pairwise(sorted(new)):
    for q,t in [(p,p2),(p2,p)]:
        for f in new[q]+base:
            check('slope',poly,[add(sub(f,g),nu-2*abs(q-t)) for g in new[t]+base])
print(dict(count),flush=True)
# Mirror. For fixed r,a split the triangle b>=-r,U(b)<=v<=1-a at
# d=0, j=0, j-.65d=0. Check every intersection of two nonparallel
# boundary or split lines still in the triangle. Each line is B*b+C*v+g.
dom=left+[a,lo,sub(F('.68'),add(a,mul(F('.3'),r)))]
m=F('1.169'); n=F('1.414'); J=F('.28')
d=(0,n,add(-F('.436')))
j=(m*J,-J,add(F('.055')+J*U(0)))
js=tuple(j[i]-F('.65')*d[i] for i in (0,1))+(sub(j[2],mul(F('.65'),d[2])),)
lines=[(1,0,r),(-m,1,add(-U(0))),(0,-1,sub(1,a)),d,j,js]
for (B,C,g),(P,Q,G) in combinations(lines,2):
    det=B*Q-P*C
    if not det: continue
    b=mul(F(1)/det,sub(mul(C,G),mul(Q,g)))
    v=mul(F(1)/det,sub(mul(P,g),mul(B,G)))
    vals=[add(mul(i,b),mul(k,v),w) for i,k,w in lines]
    region=dom+vals[:3]
    dv,jv=vals[3:5]
    gate=base[:1]+[dv,jv,add(jv,mul(F('.35'),dv))]
    for p,forms in new.items():
        for A0,B0,C0 in forms:
            lhs=add(2*A0,2*nu,mul(B0,add(r,b)),mul(C0,add(a,v)))
            check('mirror',region,[sub(lhs,add(f,h)) for f,h in product(forms+base,gate)])
print('mirror checks',count['mirror'],flush=True)
# Exact F5 witness, outermost first. All projected tails use the lower
# lifts and T3 and T2; the terminal H point has w=2+b.
x,y,z=[tuple(map(F,row.split())) for row in (
    '2.45 .45 .201 0 0','0 .299975 .128 0 0','1.55 .14995 .055 0 0')]
assert tuple(i+k-2*j for i,j,k in zip(x,y,z))==(4,0,0,0,0)
for w,t,s,t3,t2 in [x,y,z]:
    assert 0<=t<=1-eps and max(0,V(t)-1)<=s<min(1-eps,V(t)) # Z4
    assert max(0,W(t,s)-1)<=t3<min(1-eps,W(t,s)) # T3
    assert max(0,half+t3-1)<=t2<min(1-eps,half+t3) # T2 -> seed
def Bcut(t):
    return min((i-t+2*t*j)/(i+t) for i,j in knots)
def e0(x,t):
    return max([D(t)]+[val(f,x,t) for f in new[0]])
rx,ax,sx = x[0]-2,x[1],x[2]
ry,ay,sy = y[:3]
b,v,sz = z[0]-2,z[1],z[2]
hx,hy=1+ax-U(rx),1+ay-U(ry)
assert 0<=rx<half and 0<=ax<half and Bcut(rx)<=hx<1 and e0(rx,ax)>=sx+nu
assert 0<=ry<half and 0<=hy<1
assert -half<=b<1 and v==U(b)
assert sz>=D(v)+max(0,F('.055')-F('.65')*D(v)-J*(v-U(b)))
assert sz==F('.055')
def psi(u,r,h):
    slope=max([0]+[(u-z)/y for y,z in knots])
    return max(0,u-h-slope*r)
phi0=e0(rx,ax)-sx-2*max(0,e0(ry,ay)-sy)
psi1=psi(1,rx,hx)-2*psi(1,ry,hy)
assert phi0>=nu and psi1==-F('.75205')
print('F5 witness p=0 Phi defect, u=1 Psi defect',phi0,psi1)
# Additional numerical endpoints from the positive-wrap and score argument
assert F('.772')-F('.110')+F('1e-9')>2+F('.110')-F('1.45')
assert F('.581')+F('1.5')*F('1.886')==2*F('.4955')+F('1.5')*F('1.886')-F('.410')==F('.410')+3
assert F('1.074')-(F('.086')-F(1,15))-F('1.590')/15==F(2*1423,3000)
assert 3-F(2,15)==F(2*4300,3000)
assert V(F('.309'))>1 and F('.165660')-F('.081744')*F('.309')>F('.14')
assert -F('.41')-F('.218')-2*V(F('.75'))>-4 and 3+F('.563999')+F('.436')<4
assert 2**64*802533767>10**28
print('endpoint arithmetic OK')
# A second actual triple separates E0>D from the stronger hinge-height claim.
y2=(F(0),F('.37'),F('.128'),F(0),F(0))
z2=(F('1.55'),F('.29'),F('.055'),F(0),F(0))
assert tuple(i+k-2*j for i,j,k in zip(x,y2,z2))==(4,0,0,0,0)
for w,t,s,t3,t2 in [y2,z2]:
    assert 0<=t<=1-eps and max(0,V(t)-1)<=s<min(1-eps,V(t))
    assert max(0,W(t,s)-1)<=t3<min(1-eps,W(t,s))
    assert max(0,half+t3-1)<=t2<min(1-eps,half+t3)
v2=z2[1]
assert 0<=1+y2[1]-U(y2[0])<1
assert v2>=U(b) and sz>=D(v2)+max(0,F('.055')-F('.65')*D(v2)-J*(v2-U(b)))
height=e0(y2[0],y2[1])-y2[2]
assert 0<height<D(y2[1])<height+y2[2]
print('Second F5 center hinge height and D',height,D(y2[1]))
