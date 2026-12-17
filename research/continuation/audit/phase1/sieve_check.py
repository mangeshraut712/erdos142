"""Exact finite arithmetic for the endpoint sieve. Uses only Python's stdlib."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
import json

from smooth_check import check_sources, difference, nearest


def composite_digits():
    cnt = Counter()
    for m, depth, k in ((4,3,3),(6,2,5),(9,2,4),(10,2,3),(15,2,4),(21,1,2)):
        assert gcd(m,k)==1
        R = m**depth
        for den in (113,262147):
            cells = defaultdict(list)
            for v in product(range(R),repeat=2):
                x = F(v[0]-v[1],den)
                y = (3*x+2*v[0]+v[1])/k
                cells[int(128*(x % R)),int(8*k*(y % 1))].append(v)
                cnt['vectors']+=1
            for cell in cells.values():
                digits = set()
                for j in range(depth):
                    M = m**j
                    prefix = {}
                    for v in cell:
                        key = (v[0]%M,v[1]%M)
                        rep = prefix.setdefault(key,v)
                        d = difference(v,rep)
                        z = tuple(a//M for a in d)
                        assert tuple(a*M for a in z)==d
                        x = F(z[0]-z[1],den)
                        y = (3*x+2*z[0]+z[1])/k
                        assert nearest(M*y)<=F(1,8*k)
                        assert nearest(x)<=F(1,128*M)
                        assert nearest(y)<=F(3,128*M*k)
                        digits.add(tuple((k*a)%m for a in z))
                        cnt['comparisons']+=1
                        cnt['nontrivial_divisions']+=int(j>0 and any(z))
                assert len(cell)<=len(digits)**depth
                cnt['cells']+=1
    assert cnt['nontrivial_divisions']>0
    return cnt


def shifts():
    cnt = Counter()
    for m in (4,6,9,10,15):
        for b in (2,3,5):
            if gcd(m,b)>1:
                continue
            q=19
            mods=2003,2011
            reps={}
            for z in product(range(-q//b+1,q//b),repeat=2):
                if (4*z[0]+z[1])%5:
                    continue
                r=tuple((b*a)%m for a in z)
                reps.setdefault(r,z)
            assert reps and all(abs(b*a)<q for z in reps.values() for a in z)
            fibers=defaultdict(list)
            for x in product(range(-q//2+1,q//2+1), repeat=2):
                fibers[tuple(a%m for a in x)].append(x)
            for xs in fibers.values():
                res=set(tuple((a+b*c)%p for a,c,p in zip(x,z,mods))
                        for x in xs for z in reps.values())
                assert len(res)==len(xs)*len(reps)
                cnt['fibers']+=1
                cnt['sums']+=len(res)
            cnt['dilations']+=1
    return cnt


def prime_factors(t):
    return [p for p in range(2,t+1) if t%p==0 and all(p%i for i in range(2,p))]


def endpoint_tests():
    cnt=Counter()
    # Direct integer arithmetic including the constant step.
    for q in (7,11,13,17,21):
        for y in (2,3,5):
            ms=[m for m in range(2,q+1) if min(prime_factors(m))>y]
            S=list(product(range(1,q+1),repeat=2))
            for a in S[::7]:
                rs={m:{((a[0]+a[1]+r)%m,(a[0]-a[1]-r)%m) for r in range(m//2)}
                    for m in ms}
                all_d=[difference(b,a) for b in S
                       if all(1<=2*bb-aa<=q for aa,bb in zip(a,b))]
                good=[d for d in all_d if any(d)
                      and all(p<=y for p in prime_factors(gcd(*d)))
                      and all(tuple(x%m for x in d) not in rs[m] for m in ms)]
                cnt['steps']+=len(all_d)
                cnt['permitted']+=len(good)
                by_masks=[d for d in all_d if any(d) and all(
                    tuple((aa+x)%m for aa,x in zip(a,d)) not in
                    {tuple((aa+z)%m for aa,z in zip(a,r)) for r in rs[m]|{(0,0)}}
                    for m in ms)]
                assert good==by_masks
                for x,z in combinations(good,2):
                    d=difference(x,z)
                    assert max(map(abs,d))<q
                    assert all(p<=y for p in prime_factors(gcd(*d)))==all(
                        any(u%m for u in d) for m in ms)
                    cnt['pairs']+=1
                cnt['families']+=1
    return cnt


def quotas():
    cnt=Counter()
    for strata in ((2,3),(3,5),(3,4,7),(4,6,9)):
        S=list(product(*(range(m) for m in strata),range(3)))
        # Let residue i have m_i classes, permitted masks of size < m_i/2.
        # The last coordinate gives three distinct lifts of each list.
        for J in range(1,1+min(35,len(S)//(2**len(strata)))):
            caps=[(2*J+m-1)//m for m in strata]
            for order in (S,S[::2]+S[1::2]):
                T=set()
                counts=[Counter() for _ in strata]
                for _ in range(J):
                    B=[{r for r,c in cnt_i.items() if c>=cap}
                       for cnt_i,cap in zip(counts,caps)]
                    for i,mask in enumerate(B):
                        assert len(mask)*caps[i]<=len(T)<J
                        assert len(mask)*2<strata[i]
                        cnt['budget_checks']+=1
                    U=[x for x in order if all(r not in mask for r,mask in zip(x,B))]
                    assert len(U)>=J
                    x=next(z for z in U if z not in T)
                    T.add(x)
                    for c,r in zip(counts,x):
                        c[r]+=1
                    cnt['selections']+=1
                for c,cap,m in zip(counts,caps,strata):
                    assert max(c.values())<=cap
                    assert F(max(c.values()),J)<=F(4,m) or 2*J<m
                    cnt['caps']+=1
                cnt['runs']+=1
    return cnt


def constants():
    cnt=Counter()
    for n in range(2,105):
        for j in range(1,n):
            d=F(j,n)
            assert (1-d/10)**2>=1-d/4
            assert (1-d/4)-(1-d)==3*d/4
            cnt['slack']+=1
    # k_xi may be as large as X^{1/60+o(1)}.
    assert F(1,50)-F(1,60)==F(1,300)
    return cnt


if __name__=='__main__':
    print(json.dumps({f.__name__:f() for f in (
        check_sources,composite_digits,shifts,endpoint_tests,quotas,constants)},
        indent=2,sort_keys=True))

