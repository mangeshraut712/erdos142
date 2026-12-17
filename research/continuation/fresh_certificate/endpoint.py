"""Direct endpoint check for the printed W,V,U rules with arbitrary integers."""
from gates import F,knots
from array import array
from itertools import accumulate
from pathlib import Path
from math import ceil
import json
assert __debug__
S=10**9; D=10**6; rate=562123001; mu=F(rate,S)
witness=json.loads(Path('../audit/geometry/rim_witness.json').read_text())['witness']
raw=array('q')
raw.frombytes(Path('tmp/profiles').read_bytes())
R=raw.pop()
assert R==802533767 and len(raw)==3002*402
rows=[raw[j:j+3002].tolist() for j in range(0,len(raw),3002)]
assert rows==[list(map(int,line.split())) for line in Path('../behrend_review/replay/profile.txt').read_text().splitlines()]
M=R*S//rate
X=rows[:201];Z=rows[201]
assert all(row==Z for row in rows[201:])
assert M==1427683559 and F(R,rate)>F('1.42') and max(M,max(Z))<=1440000000
for i,Y in enumerate(rows):
    assert min(Y)>230000000 and max(Y)<=2*S
    assert Y[1000]<=Y[1001] and Y[1000]<=M<=Y[0]+Y[1000]
    assert max(abs(a-b) for j,(a,b) in enumerate(zip(Y,Y[1:])) if j!=1000)<=1700000
    if 0<i<201: assert max(abs(a-b) for a,b in zip(Y,rows[i-1]))<=1300000
assert max(y[1000] for y in X[185:])<1270000000
assert min(y[0] for y in X[59:75])>360000000
p=[262,324,390,461,534,608,682,753,822,890,951,1005,1053,1094,1129,1159,1184,1205,1223,1239,1243]
def base(j,step):
    k=min(19,j//step)
    return p[k]*1000+(p[k+1]-p[k])*1000*(j-k*step)//step
gaps=[
min(X[100+i][j]-1000*base(j,50)-800*(100-i)*(1000-j) for i in range(101) for j in range(1001)),
min(row[j]-1249000000-430000*(j-1000) for row in X[185:] for j in range(660,1001)),
min(row[j]-1017000000-900000*(j-500) for row in X[88:101] for j in range(443,611)),
min(116*(278692*D+1404124000*j-756280000*i+396183*j*j-507370*i*j+174300*i*i)//100-1000*X[i+100][j] for i in range(40,61) for j in range(120,451)),
min(124*(290000000-700000*i+1560000*j)//100-X[i+100][j] for i in range(9,38) for j in range(86))]
print('minorant and majorant gaps',gaps)
assert gaps==[1594156,659943,845460,1085952272,1705018]
def up(n,d):return -((-n)//d)
def nested():
    K=2000
    # Build the sigma rows as columns of E, discarding no unused cells.
    pref=[[0] for _ in range(140,K)]
    lo=[max(140,up(1075*(i+1)-337*K,750)) for i in range(886)]
    hi=[min(K,991+3*i//2) for i in range(886)]
    def scale(x):
        assert 0<=x<=2*D*K
        return max(0,x//2252-1)
    def step(row,i,j,h):
        a=max(0,up(15*j-i+15-9800,10))
        b=min((10200+15*j-i-1)//10,3772,h)
        assert a<=b
        return scale(row[min(b,K)]-row[min(a,K)]+(max(b,K)-max(a,K))*1420000)
    ps=[base(j,100) for j in range(K)]
    for j in range(K):
        row=list(accumulate((ps[t]+(1999-j)*(1999-t)//50 for t in range(K)),initial=0))
        h=max((1776+3*j)//2,(1423*K+4300*j)//3000)
        for i,P in enumerate(pref,140):
            P.append(P[-1]+step(row,i,j,h))
    return [scale(sum(step(pref[j-140],i,j,3772) for j in range(lo[i],hi[i]))) for i in range(886)]
G=nested()
print('G entries',len(G),min(G),max(G),sum(G))
assert G==witness['nested'] and sum(G)==497981927 and 0<=min(G)<=max(G)<=D
def Dplus(j):
    A=4300*j-768500
    delta=max(0,3000*j-1059000)
    charge=0
    for k in range(3000):
        lower=2*(k*1000-A)//3
        end=min(D,up(D*(k-675),1169))
        h=max(0,end-max(-D,min(lower,D-delta)))
        end=min(D//2,up(D*(k+325),1169),up(D*(676-k),513))
        q=max(0,end-max(0,lower))
        t=k+(k>=1000)
        charge+=(h+q)*max(Z[t],Z[t+1])
    bill=F(12,10000)+F(18*delta,100*D)+F(charge,16000*D*S)
    return ceil(D*bill/F('.710'))
loss=[Dplus(j) for j in range(1,444)]
print('D+ entries',len(loss),min(loss),max(loss),sum(loss))
assert loss==witness['density'] and max(loss)<230000
# Integral of twice the triangular kernel with a step-function density,
# y, tick in millionths. Summation by parts.
def kernel(weights,tick):
    moments=[(0,0,0)]
    for i,(a,b) in enumerate(zip([0]+weights,weights+[0])):
        c0,c1,c2=moments[-1]
        moments.append((c0+b-a,c1-2*i*tick*(b-a),c2+(i*tick)**2*(b-a)))
    def ev(y):
        if y<=0:return 0
        A,B,C=moments[min(y//tick+1,len(weights)+1)]
        return A*y*y+B*y+C
    return ev
K=kernel(G,500);B=kernel(loss,2000)
def full(y):
    u=max(y-443000,0)
    return u*u*(9657000+3*u)
def N(r,v):
    if v>=0:return 0
    assert v%2==0
    z=510000-100*r;b=z+3*v//2
    return (full(z)-full(b))//33780000000+(K(z)-K(b))//3378000000
def moving(r,c):
    if c>=D:return 0
    assert c%2==0
    return up(B(1010000-100*r)-B(-490000-100*r+3*c//2),3*S)
hi=lo=0
for j in range(1,309):
    t=1414*j-436000
    hi+=min(1169,2*(j+492))*(2000*N(j,t)//563)
    b=N(j,max(-218000,t+2))-N(j,-2)-3
    assert b>0
    lo+=min(1169,2*(j+323))*b
hi//=128000*1169
lo//=128*1169*563
assert (hi,lo)==(233250,88045)
print('signed scalar additions',hi,lo)
# Evaluate primitives at each r after interpolation of the row entries.
def primitive(Y,T,d):
    a=[(10-d)*v+d*w for v,w in zip(Y,T)]
    pr=list(accumulate((0 if i==1000 else v+w for i,(v,w) in enumerate(zip(a,a[1:]))),initial=0))
    def ev(t):
        j,h=divmod(t,1000)
        j+=int(t>D)
        val=pr[j]*D
        if h:val+=h*(2000*a[j]+h*(a[j+1]-a[j]))
        return val//(20000*D)
    return ev
def profiles():
    best={'X':(10**20,),'Z':(10**20,)}
    corners=0
    for r in range(-1000,1001):
        j,d=divmod(r+1000,10)
        I=primitive(X[j],X[min(200,j+1)],d)
        for low in ([True,False] if r>=0 else [False]):
            col=r if low else r+2001
            for label,i in [('Z',0)]+[('X',i) for i in range(-100,101)]:
                isX=label=='X'
                c=510000+1500*r-1000*i if isX else 564000+1414*r
                if low:
                    a=min(D,max(0,c-D))
                    value=2*(I(min(D,c))-I(a)-1+M*a//D)
                    if isX:
                        value+=2*N(r,c-D)
                        if abs(c-D)<=2500:
                            value-=460000; corners+=1
                        if c>1886000:
                            h=2*D-c
                            u=max(h,0)
                            value-=up((228000-h-u)*(M-1249000000)+215*((228000-h)**2-u*u),D)
                else:
                    value=I(3*D)-I(max(0,c))-1+N(r,c)-moving(r,c)
                old=(X[i+100] if isX else Z)[col]
                best[label]=min(best[label],(S*value-4*rate*old,i,col))
    assert corners==737
    return best
best=profiles()
print('profile margins (units 1/(4S)), parameter, column',best)
assert (best['X'][0]//(4*S),best['Z'][0]//(4*S))==(742,830)
def scalar():
    I=primitive(Z,Z,0)
    def v(r,side):
        u=676000+1169*r
        if side=='H':return I(3*D)-I(max(0,u))-1
        a=max(0,u-D)
        if side=='Q':
            width=min((D*(y-r)+2000*r*z)//(y+r) for y,z in knots)
            end=min(D,u-D+width);assert end>=a
            return I(end)-I(a)-1
        charge=0
        if side=='R':
            for (y,z),(i,j) in zip(knots,knots[1:]+[(1000,0)]):
                if y<=r<=i:charge=up(1000*((i-r)*z+(r-y)*j),i-y);break
            else:assert False
        return 2*(I(min(u,D))-I(a+charge)-1+M*a//D)
    def trap(t,a,b):return sum(v(r,t)+v(r+1,t) for r in range(a,b))
    total=trap('H',-1000,1000)+trap('L',0,500)+trap('R',500,1000)+trap('Q',0,500)
    return total//32000+hi+7*lo+663671-119848-16795
margin=S*scalar()-rate*R
print('scalar margin (units 1/S)',margin)
assert margin//S==901
