from itertools import combinations
from collections import Counter
from fractions import Fraction as F
from math import prod

def test(n,k):
    E=[sum(1<<(a+i*d) for i in range(k)) for d in range(1,n) for a in range(n-(k-1)*d)]
    count=Counter()
    for b in range(1<<n):
        edges=[e for e in E if e&b==e]
        xs=[x for x in range(n) if b>>x&1]
        true=sum(len(set(y-x for x,y in zip(c,c[1:])))==1 for c in combinations(xs,k))
        assert true==len(edges)
        rem=b
        debit=0
        i=0
        while rem:
            s=0
            for x in xs:
                if rem>>x&1:
                    a=s|(1<<x)
                    if all(a&e!=e for e in edges): s=a
            assert s
            debit+=i*s.bit_count()
            rem^=s
            i+=1
        assert debit<=true
        count[len(xs),true]+=1
    r=max(j for j,m in count if not m)
    def W(z,u): return sum(v*z**j*u**m for (j,m),v in count.items())
    for z,u in [(F(1),F(0)),(F(1,3),F(1,2)),(F(2),F(1,2)),(F(3),F(1))]:
        assert W(z,u)<=W(z,0)*W(z*u,u)
        assert W(z,u)<=prod(W(z*u**i,0) for i in range(n))
    assert max(j-m for j,m in count)==r
    return 1<<n
print('verified subset cases',sum(test(n,k) for n in range(1,15) for k in range(3,6)))
