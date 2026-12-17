"""Alternative certificate via exact binary odds. Independent of test.py."""
from fractions import Fraction as F
from math import prod,gcd
assert __debug__
D=[32,27,25,49,11,13,17,19,23,29,31,37,41,43,47,53,59,61]
assert all(gcd(d,e)==1 for d in D for e in D if d<e)
for num,bound in [(9,10**24),(10,4*10**24)]:
    t=F(num,100)
    rhs=F(bound*1001,60000)/t
    factors=[]
    for d in D:
        runs,rem=divmod(60,d)
        deficit=(F(1,500)*(1+F(bool(rem),runs))) if runs else F(61*1001,30000)-2
        count=3000-(3000*deficit/t).__ceil__()
        assert 0<count<3000
        # choose integer weights, compare rational products with no logs
        w=max(1,round(F(count*(d-1),3000-count)))
        factors.append(F(w**count*d**3000,(w+d-1)**3000))
    assert prod(factors)>rhs**3000
    print('integer-weight certificate verified',num,bound)

# Enumerate all subsets, find strongest small examples with distinct, even steps
for k in (3,4,5):
    best=(F(0),None)
    for n in range(k,19):
        ap=[(sum(1<<(i+b*j) for j in range(k)),b) for b in range(1,n) for i in range(n-(k-1)*b)]
        rank=0
        candidates=[]
        for v in range(1<<n):
            if v.bit_count()<=rank and v.bit_count()%k:continue
            E=[(w,b) for w,b in ap if w&v==w]
            if not E:rank=max(rank,v.bit_count());continue
            if len(E)<2 or len(E)*k!=v.bit_count():continue
            if len(set(b for _,b in E if not b%2))!=len(E):continue
            if sum(w for w,_ in E)==v and all(w&w2==0 for w,_ in E for w2,_ in E if w!=w2):
                candidates.append((len(E),v,E))
        if candidates:
            s,v,E=max(candidates)
            ratio=F(s*(k-1),rank)
            if ratio>best[0]:best=(ratio,(n,rank,[(w.bit_length()-1-(k-1)*b,b) for w,b in E]))
    print('best distinct even steps, k=',k,best)
