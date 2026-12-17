"""Direct subsolution check at both rates. No iteration, no use of production operators.
Uses the given profile, signed minorants and scalar charges certified separately.
"""
from pathlib import Path
import json
from hashlib import sha256
from functools import lru_cache
from fractions import Fraction as Q
from itertools import accumulate
assert __debug__
base=Path(__file__).resolve().parents[1]
data=(base/'replay/profile.txt').read_bytes()
assert sha256(data).hexdigest()=='c66100c93da1e10d3b763da3a3c18c734adb26a86d039604f8a61b811f6d3659'
rows=[list(map(int,r.split())) for r in data.splitlines()]
assert len(rows)==402 and all(len(y)==3002 for y in rows)
X=rows[:201]
Z=rows[201]
assert all(y==Z for y in rows[201:])
w=json.loads((base.parent/'audit/geometry/rim_witness.json').read_text())['witness']
S=10**9
U=10**6
R=802533767
assert R==w['R']
M=R*S//562123000
G=w['nested']
assert len(G)==886 and max(G)<U
T=Z[:1001]
assert max(max(Z),M)<=1440000000 and min(T)>0
def up(x,d):return -((-x)//d)
def pos(x):return max(x,0)
def widths():
    # For each t slab re-evaluate all a cells using physical units 10^-6.
    vals=[]
    for j in range(1,444):
        t=U+2000*j
        d=pos(3*(t-1886000)//2+270000)
        plane=215*t//100-2918500
        charge=0
        for a in range(3000):
            lo=a*1000
            pivot=(lo-plane)*2//3
            qmax=min(500000,up(1000*(lo+325000),1169),up(1000*(676000-lo),513))
            hmax=min(U,up(1000*(lo-675000),1169))
            drop=pos(qmax-max(pivot,0))+pos(hmax-max(-U,min(U-d,pivot)))
            k=a+(a>=1000)
            charge+=drop*max(Z[k],Z[k+1])
        # convert (0.00120+0.18*d/U+charge/(16000*S*U))/.710
        amount=Q(12,10000)+Q(18*d,100*U)+Q(charge,16000*S*U)
        x=amount*U/Q('.710')
        vals.append(up(x.numerator,x.denominator))
    assert vals==w['density']
    return vals
dens=widths()

# Primitive from the left of each cell, final partial segment from the right.
class Row:
    def __init__(self,row):
        self.y=row
        self.trap=list(accumulate((0 if i==1000 else p+q for i,(p,q) in enumerate(zip(row,row[1:]))),initial=0))
    def raw(self,a):
        assert 0<=a<=3*U
        j=up(a,1000)+(a>U)
        h=(-a)%1000
        return self.trap[j]*U-h*((2000-h)*self.y[j]+h*self.y[j-1])
pr=[Row(y) for y in X]
z=Row(Z)
def integral(r,t):
    k,d=divmod(r+1000,10)
    num=(10-d)*pr[k].raw(t)
    if d:num+=d*pr[k+1].raw(t)
    return num//(20000*U)
@lru_cache(None)
def wedge(y):
    if y<=0:return 0,0
    a=pos(y-443000)
    # L1 at a fixed cut in units 1/(60*3378000000).
    linear=a*a*(57942000+18*a)
    other=sum(g*(pos(y-500*i)**2-pos(y-500*i-500)**2) for i,g in enumerate(G))
    return linear,other
def signed(r,bottom):
    if bottom>=0:return 0
    z0=510000-100*r
    assert bottom%2==0
    hi,lo=wedge(z0),wedge(z0+3*bottom//2)
    return (hi[0]-lo[0])//202680000000+(hi[1]-lo[1])//3378000000
@lru_cache(None)
def moving(y):
    if y<=U:return 0
    val=0
    for i,d in enumerate(dens):
        a=y-U-2000*i
        if a<=0:break
        val+=d*(a*a-pos(a-2000)**2)
    return val
def cost(r,c):
    if c>=U:return 0
    return up(moving(2010000-100*r)-moving(510000-100*r+3*pos(c)//2),3*S)
def charge(c,m):
    if c<=1886000:return 0
    a=c-1772000
    b=pos(2*U-c)
    return up((a-b)*(m-1249000000+215*(a+b)),U)
rates=(562123000,562123040)
minima={mu:{'X':[10**30],'Z':[10**30]} for mu in rates}
# column orientation, a single Z row suffices since Z is constant in v
for name,table in [('X',X),('Z',[Z])]:
    for i,row in enumerate(table):
        assert row[1000]<=row[1001] and row[1000]<=M<=row[0]+row[1000]
        for j,y in enumerate(row):
            assert 0<y<=2*S
            if i:assert abs(y-table[i-1][j])<=1300000
            if j not in (0,1001):assert abs(y-row[j-1])<=1700000
            r=j if j<=1000 else j-2001
            c=610000+1500*r-1000*i if name=='X' else 564000+1414*r
            if j<=1000:
                a=max(0,min(U,c-U))
                common=2*(integral(r,min(U,c))-integral(r,a)-1)
                if name=='X':
                    common+=2*signed(r,c-U)-460000*(abs(c-U)<=2500)
            else:
                common=integral(r,3*U)-integral(r,pos(c))-1+signed(r,c)-cost(r,c)
            for mu in rates:
                m=R*S//mu
                val=common
                if j<=1000:
                    val+=2*(m*a//U)
                    if name=='X':val-=charge(c,m)
                diff=S*val-4*mu*y
                if diff<minima[mu][name][0]:
                    minima[mu][name]=[diff,i-100 if name=='X' else 0,j]
# Independent integration of the four scalar pieces at grid corners.
knots=[(500,159),(505,151),(520,130),(535,111),(540,105),(555,88),
       (565,77),(580,61),(600,41),(620,22),(640,4),(645,0),(1000,0)]
def gz(r):
    for (a,b),(c,d) in zip(knots,knots[1:]):
        if a<=r<=c:return up(1000*((c-r)*b+(r-a)*d),c-a)
    raise ValueError(r)
def primitive(a):return z.raw(a)//(2000*U)
def scalar(mu):
    m=R*S//mu
    total=0
    for l,h in [(0,500),(500,1000),(-1000,1000)]:
        for r in range(l,h+1):
            c=676000+1169*r
            if l<0:term=primitive(3*U)-primitive(pos(c))-1
            else:
                a=pos(c-U)
                term=2*(primitive(min(c,U))-primitive(a+(gz(r) if l else 0))-1+m*a//U)
                if l==0:
                    q=min((U*(y-r)+2000*r*p)//(y+r) for y,p in knots[:-1])
                    term+=primitive(min(U,c-U+q))-primitive(a)-1
            total+=term*(1 if r in (l,h) else 2)
    # The two ordinary lift credits were recomputed in intersections.cpp at both rates.
    result=total//32000+663671-119848-16795+233250+7*88045
    return (S*result-mu*R)//S
for mu,record in minima.items():
    for label in ['X','Z']:
        record[label][0]//=4*S
        assert record[label][0]>410
    record['R']=scalar(mu)
    assert record['R']>275
assert [minima[rates[0]][k][0] for k in ('X','Z')]+[minima[rates[0]]['R']]==[743,830,902]
print(json.dumps(minima,indent=2))
