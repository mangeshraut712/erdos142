from fractions import Fraction as F
from hashlib import sha256
from math import ceil
from pathlib import Path
from re import findall

digest='c66100c93da1e10d3b763da3a3c18c734adb26a86d039604f8a61b811f6d3659'
data=Path('../checkpoints/blobs/'+digest).read_bytes()
assert sha256(data).hexdigest()==digest and __debug__
rows=[list(map(int,row.split())) for row in data.splitlines()]
assert len(rows)==402 and all(len(row)==3002 for row in rows)
X=rows[:201]
Z=rows[201]
assert all(z==Z for z in rows[201:])
S=10**9
R=802533767
mu=F(562123001,S)
lam=F(562123,10**6)
M=R//mu
assert 142*S//100<=M<=144*S//100 and M==1427683559
assert max(Z)*100<=144*S and 4*mu**3>F(710,1000)
assert R>4*mu**2*(230*S//1000)
assert F(1,32**10)>3*S*F(1,10**28)
for i,row in enumerate(rows):
    assert min(row)>0 and max(row)<=2*S
    assert row[1000]<=row[1001] and row[1000]<=M<=row[0]+row[1000]
    assert all(abs(x-y)<=1700000 for k,(x,y) in enumerate(zip(row,row[1:])) if k!=1000)
    if i not in (0,201):
        assert all(abs(x-y)<=1300000 for x,y in zip(row,rows[i-1]))
    if i<201:
        assert min(row[:1001])>230000000 and row[1000]<=1270000000
        if 59<=i<=74: assert row[0]>=360000000
print('row bounds and jumps OK')
p=[262,324,390,461,534,608,682,753,822,890,951,1005,1053,1094,1129,1159,1184,1205,1223,1239,1243,1243]
interior=min(X[100+i][j]-((50-j%50)*p[j//50]+j%50*p[j//50+1])*20000-800*(100-i)*(1000-j) for i in range(101) for j in range(1001))
assert interior==1594156
print('interior',interior)
tail=min(X[i][j]-(1249000000+430000*(j-1000)) for i in range(185,201) for j in range(660,1001))
assert tail==659943
print('tail',tail)
negative=min(X[i][j]-(1017000000+900000*(j-500)) for i in range(88,101) for j in range(443,611))
assert negative==845460
print('negative',negative)
D=lambda a:max(0,F(1414,1000)*a-F(436,1000))
P=lambda a,s:F(278692+1404124*s-75628*a+396183*s*s-50737*a*s+1743*a*a,10**6)
P0=lambda a,s:F(29,100)-F(7,100)*a+F(156,100)*s
e=min(F(116,100)*P(F(i,100),F(j,1000))-F(X[100+i][j],S) for i in range(40,61) for j in range(120,451))
assert e>F(116,100)*F(396183*10**2+1743*10**4,4*10**14)
f=min(F(124,100)*P0(F(i,100),F(j,1000))-F(X[100+i][j],S) for i in range(9,38) for j in range(86))
assert f==F(1705018,S) and e==F(1085952272,10**12)
print('majorant gaps',e,f)
knots=[(500,159),(505,151),(520,130),(535,111),(540,105),(555,88),(565,77),(580,61),(600,41),(620,22),(640,4),(645,0)]
assert all(abs(F(1169,1000)+F(t-z,u-y))<=F(3,2) for (y,z),(u,t) in zip(knots,knots[1:]))
# Lower bound for Q positivity after multiplication by .5+r.
# (-.324+1.169r)(.5+r)+.5-r = 1.169r^2-.7395r+.338
assert 7395**2<4*11690*3380
# Piecewise dimensional speed U'+B' with -4<=B'<=0
assert F(1169,1000)-4>=-3
# Curvature and jumps in units of S
s=F(167,1000)
b=F(1,100)*((2*F('0.9657')+F('1.8')*s)/(24*F('.563'))+1/(12*F('.563')))
assert b+F('.230')*F('2.15')**2/6<F('.19') and 2*b<F('.008')
assert F('.230')*F('.15')**2/6<F('.0009')
u=lambda t:(2*F('.9657')*t+F('.9')*t*t)/(4*F('.563'))+F(497981927,2*563*2000*1000)
assert u(F('.108'))<F('.36') and u(F('.067'))/2<F('.18')
print('jump bounds',u(F('.108')),u(F('.067'))/2)
curv=(F('2.1075')+F('.19'))*S/8000000+(F('.0085')+F('.0009'))*S/80000
traps=(3*F('2.1075')/4+F(53,32))*S/12000000
print('profiles and scalar allowances',curv,traps)
assert curv==F(6475,16) and traps<270
from itertools import accumulate
from array import array
K=2000
def row(f): return array('q',accumulate(f,initial=0))
def weight(pref,L,H):
    return max(0,500*(pref[H]-pref[L])//(563*K)-1) if H>L else 0
def bottom(i,j): return max(0,-980+(15*j-i+15+9)//10)
def top(i,j): return min(3772,1020+(15*j-i-1)//10)
def cap(j): return max(888+3*j//2,(1423*K+4300*j)//3000)
def Pbase(i):
    # 10^6 * .08 / 2000^2 = 1/50.
    return row([10*((100-k%100)*p[k//100]+(k%100)*p[k//100+1])+(K-i-1)*(K-k-1)//50 for k in range(K)]+[1420000]*K)
Pbase_rows=[Pbase(i) for i in range(K)]
def off(i):
    edge=1320 if i<200 else K
    values=[weight(Pbase_rows[j],bottom(i,j),min(cap(j),top(i,j))) for j in range(edge)]
    assert max(values)<=2000000
    return row(values+[0]*(K-edge)+[1420000]*K)
E=[None]*140+[off(i) for i in range(140,K)]
def g(i):
    # 43(i+1)/30 - 337*2000/750, ceiling of left endpoint
    L=max(140,-((26960-43*(i+1))//30))
    H=min(2000,991+3*i//2)
    vals=[]
    for j in range(L,H):
        a=bottom(i,j)
        b=top(i,j)
        assert 140<=j<2000
        assert 10200+(15*(j+1)-i)<=40000
        assert j>=200 or b<=1320
        vals.append(weight(E[j],a,b))
    assert max(vals)<=2000000
    return max(0,500*sum(vals)//(563*K)-1)
G=[g(i) for i in range(886)]
assert sum(G)==497981927 and max(G)<=10**6
print('negative nested',len(G),min(G),max(G),sum(G))
Path('G.txt').write_text(' '.join(map(str,G))+'\n')
Dstar=10**6
upper=lambda p,q:-((-p)//q)
cellmax=[max(Z[i],Z[i+1]) for i in range(3001) if i!=1000]
def Dplus(j):
    A=-768500+4300*j
    d=max(0,3000*j-1059000)
    bill=0
    for k,z in enumerate(cellmax):
        l=k*1000
        u=l+1000
        b=2*(l-A)//3
        h=max(0,min(Dstar,upper(1000*(u-676000),1169))-max(-Dstar,min(b,Dstar-d)))
        q=max(0,min(500000,upper(1000*(u+324000),1169),upper(1000*(676000-l),513))-max(0,b))
        bill+=z*(h+q)
    return ceil((1200+F(18*d,100)+F(bill,16000*S))/F('.710'))
Ds=[Dplus(j) for j in range(1,444)]
print('step loss min/max/sum',min(Ds),max(Ds),sum(Ds))
assert max(Ds)==188135 and sum(Ds)==15051641
Path('D.txt').write_text(' '.join(map(str,Ds))+'\n')
# Kernel for an input q in millionths. Exact linear tail, direct strip areas.
def primitive(q):
    h=max(0,q-443000)
    tail=F(h*h*(9657000+3*h),33780*10**6)
    # trapezoid numerator with area in 1/(2*10^12)
    tr=0
    for i,v in enumerate(G):
        x=q-500*i
        if x<=0: break
        w=min(x,500)
        tr+=v*w*(2*x-w)
    return tail,F(tr,3378*10**6)
def N(j,u):
    z=510000-100*j
    return sum((a-b)//1 for a,b in zip(primitive(z),primitive(z+3*min(0,u)//2)))
hi=lo=0
bounds=[]
for j in range(1,309):
    u=1414*j-436000
    hi+=min(1169,2*(j+492))*(2000*N(j,u)//563)
    b=N(j,max(-218000,u+2))-N(j,-2)-3
    bounds.append(b)
    lo+=min(1169,2*(j+323))*b
hi//=128000*1169
lo//=128*1169*563
print('terminal high, low per lift, minimum signed difference',hi,lo,min(bounds))
assert (hi,lo)==(233250,88045) and min(bounds)>0
