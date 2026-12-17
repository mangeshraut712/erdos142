"""Independent arithmetic comparisons for the compact signed-lift proof.
Requires no numerical, geometry or old-paper modules. Coordinates in
the projected row checks are in units of 1/K. The integration checks
use rational arithmetic or the integer area of clipped triangles.
"""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from itertools import accumulate
from math import floor, ceil
import json, re, sys
assert __debug__
root=Path(__file__).resolve().parents[1]
folder=root/'audit/geometry'
doc=(folder/'geometry_rim.tex').read_text()
w=json.loads((folder/'rim_witness.json').read_text())
p0=doc.split('thousandths at $i/20$')[1].split(r'\end{gathered}')[0]
p=list(map(int,re.findall('[0-9]+',p0)))
assert len(p)==21 and p==sorted(p)
D,K,S=10**6,2000,10**9
R=F(562123,D)
mu=R+F(1,S)
M=w['witness']['M']
stats=Counter()
def avg(number):
    return max(0,number//2252-1)
assert avg(2252*15)==14
def lowend(i,j):
    # cell left endpoint must exceed max_C W(v,t)−1
    return max(0, (10200+15*(j+1)-i-20000+9)//10)
def upend(i,j):
    return min(3772,(10200+15*j-(i+1))//10)
def PRow(i):
    # Evaluate minorant as the sum of two minima (monotone components).
    u=[0]
    for a,b in zip(p,p[1:]):
        for d in range(100):
            j=len(u)
            u.append(u[-1]+10*((100-d)*a+d*b)+(K-1-i)*(K-j)//50)
    assert len(u)==2001
    return u
def whole(prefix,i,j,cap):
    left=lowend(i,j)
    right=min(upend(i,j),cap)
    if right<=left:return 0
    if left>K:
        # The sigma threshold for this case is below .1, so eta<.66
        # is necessary. Impossible at this eta. Only unused E rows can occur here.
        assert i<200 and j>=1320 and cap!=3772
        stats['unreachable']+=1
        return 0
    raw=prefix[min(right,K)]-prefix[left]+max(right-K,0)*1420000
    return avg(raw)

# Check all used sigma rows against the saved G after summing over t.
def rows():
    from array import array
    inner=[array('q',PRow(i)) for i in range(K)]
    total=[0]*886
    innerchecksum=0
    for sigma in range(140,K):
        row=[0]
        for eta in range(K):
            row.append(row[-1]+whole(inner[eta],sigma,eta,max(888+(3*eta)//2,(1423*K+4300*eta)//3000)))
        innerchecksum+=sum(row)
        stats["phi_estimates"]+=K
        for t in range(886):
            if (sigma*750 < 1075*(t+1)-337*K or
                2*(sigma+1)>1982+3*t):continue
            if sigma<200: assert upend(t,sigma)<=1320
            total[t]+=whole(row,t,sigma,3772)
            stats["eta_estimates"]+=1
    assert innerchecksum==w['witness']['nested_stats'][0]
    G=[avg(v) for v in total]
    assert G==w['witness']['nested'] and sum(G)==497981927
    stats['sigma_comparisons']=len(G)
    return G

# Implement the written integrals directly without the intermediate
# two-variable primitive. Half-open endpoints have area zero.
G=rows()
def J(t):
    if t<=0: return F(0)
    total=0
    for j,val in enumerate(G):
        if 500*j>=t:break
        begin=500*j
        end=min(t,begin+500)
        total+=(end-begin)*(2*t-end-begin)*val
    return F(total*S,6*F('.563')*D**3)
def H(t):
    s=max(0,F(t,D)-F('.443'))
    # Integrate the affine minorant by the triangle centroid.
    return S*s*s/(2*F('1.5')*2*F('.563'))*(F('1.017')+F('.9')*(F('.443')+s/3-F('.5')))
def N(index,raw):
    z=510000-100*index
    assert raw%2==0
    q=z+min(0,3*raw//2)
    return floor(H(z)-H(q))+floor(J(z)-J(q))
zcredit=0
lcredit=0
for j in range(1,309):
    v=F(j-1,1000)
    length=min(F(1,2),1+(v-F('.676'))/F('1.169'))
    z=N(j,1414*j-436000)
    zcredit+=floor(F(2*z,F('.563')))*length/64000
    lo=max(-218000,1414*j-435998)
    amount=N(j,lo)-N(j,-2)-3
    assert amount>0
    lcredit+=F(amount,64000*F('.563'))*min(F(1,2),(v+F('.324'))/F('1.169'))
assert floor(lcredit)==w['witness']['single_floor']==88045
assert floor(zcredit)==w['witness']['zstrip_floor']==233250
stats['terminal_floor']=floor(lcredit)
stats['negative_high_floor']=floor(zcredit)
# Independent gate charge. Integrate by triangular slices across d and s.
v0=F('0.0915')
v1=v0+F('.055')/F('.28')
v2=F('.436')/F('1.414')
v3=v2+F('.055')/(F('1.414')*F('.65'))
def inner(v):
    b=max(F(0),F('1.414')*v-F('.436'))
    j=F('.055')-F('.65')*b
    m=min(v-v0,j/F('.28'))
    u=F('.29')-F('.07')*v+F('1.56')*b
    # Integrate u(j−.28d)+.78(j−.28d)² on [0,m].
    e=F('.28')*m
    return m*(u*(j-e/2)+F('.78')*(j*j-j*e+e**2/3))
gate=F(0)
for a,b in zip([v0,v1,v2],[v1,v2,v3]):
    gate+=(b-a)*(inner(a)+3*inner((2*a+b)/3)+3*inner((a+2*b)/3)+inner(b))/8
gate*=F('1.24')*S/(32*F('1.169')*R)
assert ceil(gate)==w['algebra']['charges'][1]==16795
stats['gate_ceiling']=ceil(gate)

# Dilation and floor margins, also a disjoint enclosure of the logarithm
# by summing powers of 1−R, not the transformed series of the paper.
x=1-R
z=sum(x**j/j for j in range(1,68))
zt=z+x**68/(68*(1-x))
left,right=w['algebra']['coefficient_times_1e10']
assert F(left,10**10)**2<8*z<8*zt<F(right,10**10)**2
assert 4*mu**3>F('.71') and 32**10*3*S<10**28
assert F(max(w['witness']['density']),D)<=F('.23')
profile=F('2.2975')*S/(8*1000**2)+F('.0094')*S/(8*100**2)
margin=w['witness']['node_margins']
balance=min(min(margin[:2])-profile-F(1,2),margin[-1]-270)-10
assert balance==F(w['algebra']['reserve_lower'])==F(5245,16)
# Independent calculation of the total lengths lost in each of the
# 443 intervals. Direct lattice point counts before dividing by D use
# exclusive high limits and inclusive low limits. Indices start at 0.
def rimwidths(t):
    amax=215*t//100-2918500
    trim=max(0,270000+3*(t-1886000)//2)
    tw=0
    for k in range(3000):
        bottom=1000*k
        v=(2*(bottom-amax))//3
        u1=-((1000*(675000-bottom))//1169)
        u2=-((1000*(-325000-bottom))//1169)
        u3=-((1000*(bottom-676000))//513)
        tw+=max(0,min(u1,D)-max(-D,min(v,D-trim)))
        tw+=max(0,min(D//2,u2,u3)-max(0,v))
    return tw
ww=[rimwidths(1000000+2000*j) for j in range(1,444)]
assert max(ww)==w['witness']['width_total']
stats['rim_width_sum']=sum(ww)
stats['margin_sixteenths']=balance.numerator
stats['times_1e10_lower']=left
print(json.dumps(stats,indent=2,sort_keys=True))
