"""Exact arithmetic tests for partial source columns and threshold constants."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from json import dumps


def no_ap(A, k):
    return not any(x < y and all(x+i*(y-x) in A for i in range(2,k))
                   for x,y in product(A, repeat=2))


def test_columns(A, k, d, q, w, masks=False):
    B = {}
    lo, hi = {}, {}
    for a in A:
        if masks:
            u, v = (a*a+3*a+d)%3-1, (a*a+q+a)%3-1
            lo[a], hi[a] = F(u,15), F(1,2)+F(v,15)
        else:
            lo[a], hi[a] = F(0), w
        shift = ((1-q)*a)%d
        for j in range(-q//2,q):
            z = F(shift+d*j,d*q)
            if lo[a] <= z < hi[a]:
                y = q*a+shift+d*j
                assert y%d == a%d
                assert y not in B
                B[y] = (a,z)
    for x,y in combinations(sorted(B),2):
        if not all(x+i*(y-x) in B for i in range(2,k)):
            continue
        a,z=zip(*(B[x+i*(y-x)] for i in range(k)))
        errors = [a[i]-2*a[i+1]+a[i+2] for i in range(k-2)]
        if not any(errors):
            assert len(set(a))==1
            counts['single_column']+=1
            continue
        assert abs(errors[0])==d and errors==[errors[0]*(-1)**i for i in range(k-2)]
        counts['alternating']+=1
        if masks:
            roles = [(i+int(errors[0]<0))%2 for i in range(k)]
            zeta=[z[i]-F(roles[i],2) for i in range(k)]
            for i in range(1,k-1):
                assert zeta[i-1]+zeta[i+1]==2*zeta[i]
                if roles[i]:
                    assert 2*hi[a[i]] - 1 > lo[a[i-1]]+lo[a[i+1]]
                else:
                    assert hi[a[i-1]]+hi[a[i+1]] - 1 > 2*lo[a[i]]
                counts['role_costs']+=1
    counts['lifts'] += 1


counts = Counter()
for k in range(3,8):
    # A includes only high sources away from both boundaries.
    for A0 in combinations(range(8),4):
        A0=set(A0)
        if not no_ap(A0,k):
            continue
        for d,q in product((1,2,3), (4,5,8,10)):
            A={x+d for x in A0}
            test_columns(A,k,d,q,F(5,8))
            test_columns(A,k,d,q,F(1,2),True)

for h in range(2,20):
    j0,j1=2*(h//2),2*((h+1)//2)-1
    k=h+1
    C=F(1,h-1) if h%2==0 else F(h-1,h*(h-2))
    assert C == F(1,2*j1)+F(1,2*(j0-1))
    # count grid points by exact enumeration of low labels and by triangles
    for q in (16,48,96,144):
        m=5*q//8
        direct=Counter()
        for u,v in product(range(m),repeat=2):
            zs=[(u+i*(v-u))%q for i in range(k)]
            if max(zs)>=m:continue
            errors=[zs[i]-2*zs[i+1]+zs[i+2] for i in range(k-2)]
            if any(errors):
                assert errors==[errors[0]*(-1)**i for i in range(k-2)]
                direct[errors[0]]+=1
        a=m-q//2
        exact=sum(max(a-j1*v,0) for v in range(a))+sum(
            max(a-(j0-1)*v,0) for v in range(1,a+1))
        assert direct[-q]==direct[q]==exact
        assert abs(F(exact)-C*a*a) <= 2*a
        counts['area_checks']+=1
    def phi(z):
        if z<=1:return F(0)
        if z<=F(k,h):return 2**k*(z-1)
        return F(2**k*h**h,k**k)*z**k
    threshold=F(2**(k+2)*h,k)
    for c in (F(0),F(1),threshold/2,threshold):
        x=F(2)/(1-c/(2**(k+2)*h))
        assert 2*phi(x/2)/x == c/(4*h)
        assert 2**(k+1)-c/h>0
        counts['branch_checks']+=1
    for x in (F(2*k,h),F(4*k,h),F(9*k,h)):
        c=F(8*h**k,k**k)*x**h
        assert 2*phi(x/2)/x == c/(4*h)
        assert (k-2)*c/(2*h)>0
        counts['branch_checks']+=1
    if k>=5:
        for sign,x,d in product((1,-1),range(4),range(4)):
            a=[x,x+d]
            for j in range(k-2):
                a.append(2*a[-1]-a[-2]+sign*(-1)**j)
            U=[i for i in range(1,h) if (i+int(sign<0))%2]
            L=[i for i in range(1,h) if i not in U]
            J=U if len(U)>=2 else L
            t=0 if J is U else 1
            center=next(i for i in J if a[i]%2==t)
            assert (a[center-1]-a[center+1])%2==1
            counts['parity_selectors']+=1
print(dumps(dict(counts),indent=2,sort_keys=True))
