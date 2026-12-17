from itertools import combinations,product
from functools import cache
assert __debug__
@cache
def aps(n,k):
    return [(tuple(x+j*d for j in range(k)),sum(1<<(x+j*d) for j in range(k))) for d in range(1,(n-1)//(k-1)+1) for x in range(n-(k-1)*d)]
@cache
def free(n,k):
    return [u for u in range(1<<n) if all(u&m!=m for e,m in aps(n,k))]
def rank(n,k):
    return max(u.bit_count() for u in free(n,k))
def matching(pairs):
    # brute force all subsets of the left side as vertex covers completed on right
    return min(t.bit_count()+len({y for x,y in pairs if not (t>>x)&1}) for t in range(1<<b))
for k,b in [(3,b) for b in range(1,7)]+[(5,1),(5,2),(5,3),(7,1),(7,2)]:
    r=rank(b,k)
    R=rank(k*b,k)
    assert R>=(k-1)*r
    checks=0
    for rows in product(free(b,k),repeat=k):
        nsites=sum(u.bit_count() for u in rows)
        if nsites<=R:continue
        sites=sum(1<<(k*x+i) for i,u in enumerate(rows) for x in range(b) if u>>x&1)
        inside=[{x%k:x//k for x in e} for e,m in aps(k*b,k) if sites&m==m]
        assert all(len(e)==k for e in inside)
        for i,j in combinations(range(k),2):
            pairs={(e[i],e[j]) for e in inside}
            assert matching(pairs)>=nsites-R
            checks+=1
    print(k,b,r,R,'slack',R-(k-1)*r,'positive checks',checks,flush=True)
for k in range(4,101):
    for d in range(2,k):
        if k%d:continue
        s=[1+j*d for j in range(k)]
        assert max(s)<k*k and all(x%k for x in s) and len({x%k for x in s})>1
print('composite witnesses passed')
def triples(S):
    return {e for e,m in aps(12,3) if set(e)<=S}
assert rank(4,3)==3 and rank(12,3)==6
assert triples({0,1,3,4,6,7})=={(0,3,6),(1,4,7)}
assert not triples({0,1,3,4}) and not triples({2,5,11})
assert {(0,1,2),(3,4,5)}<=triples({0,1,2,3,4,5,11})
print('rank-tight replacement passed')
