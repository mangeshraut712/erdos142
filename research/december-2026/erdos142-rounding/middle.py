"""Verify the fixed-middle path formula by exhaustive physical search."""
from itertools import combinations,product
def subsets(A):
    return (set(x) for j in range(len(A)+1) for x in combinations(A,j))
def free(A):
    return not any((x+z)%2==0 and (x+z)//2 in A for x,z in combinations(A,2))
def test(A,h):
    mid={2*x+h for x in A}
    pins=set(); edges=set(); even=[]
    left=lambda x:x%2
    for x,z in combinations(sorted(A),2):
        for y in A:
            d=x+z-2*y
            if abs(d)==h:
                i=int(d<0)
                pins.add((y,1-i))
                edges.add((x,z) if i!=left(x) else (z,x))
            if abs(d)==2*h:
                i=int(d<0)
                even.append({(x,i),(z,i),(y,1-i)})
    if not even and not pins:return
    def cut(F):
        for D in subsets(A):
            S={x for x in A-D if (x,left(x)) in F}
            for _ in A:S.update(y for x,y in edges if x in S and y not in D)
            if not any((y,1-left(y)) in F for y in S):return len(D)
    base=cut(pins)
    residual=[e for e in even if e.isdisjoint(pins)]
    value=min(cut(pins|set(f)) for f in product(*residual))
    actual=len(A)
    for bits in product((0,1,2),repeat=len(A)):
        chosen={(x,i) for x,i in zip(sorted(A),bits) if i!=2}
        Y=mid|{2*x+2*i*h for x,i in chosen}
        ok=not pins&chosen and not any(e<=chosen for e in even) and not any(
            (x,1-left(x)) in chosen and (z,left(z)) in chosen for x,z in edges)
        assert ok==free(Y)
        if ok:actual=min(actual,bits.count(2))
    assert actual==value and 2*base<=len(pins)
    if value>base and not getattr(test,"found",False):
        print("strict",h,sorted(A),sorted(pins),sorted(edges),base,value)
        test.found=True
    return int(bool(residual)),int(bool(base)),int(value>base),3**len(A)
for h in [5,7,9]:
    totals=[0]*5
    for A in combinations(range(2*h+3),5):
        if A[0]!=0 or len({x%h for x in A})<5 or not free(set(A)):continue
        result=test(set(A),h)
        if result:totals=[u+v for u,v in zip(totals,(1,*result))]
    print(h,*totals)
