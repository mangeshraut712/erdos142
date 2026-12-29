from itertools import combinations
from fractions import Fraction
cases=events=0
for k in (3,4):
    n=9
    edges=[sum(1<<(a+j*d) for j in range(k)) for a in range(n)
           for d in range(1,n) if a+(k-1)*d<n]
    free=[s for s in range(1<<n) if all(s&e!=e for e in edges)]
    rank=[max((s&t).bit_count() for t in free) for s in range(1<<n)]
    for S,R in enumerate(rank):
        if not R: continue
        maximal=[t for t in free if t&S==t and 2*t.bit_count()>=R and
                 not any(t!=x and t&x==t and x&S==x for x in free)]
        for b in (Fraction(1,8),1):
            keep=[]
            for t in sorted(maximal,key=int.bit_count,reverse=True):
                if all((t&~x).bit_count()>b for x in keep): keep.append(t)
            assert all(min((t&~x).bit_count(),(x&~t).bit_count())>b for t,x in combinations(keep,2))
            child=S
            while child:
                if rank[child]>=Fraction(R,2)+4*b:
                    assert max((child&x).bit_count() for x in keep)>=Fraction(R,2)+3*b
                    events+=1
                child=(child-1)&S
            cases+=1
print(cases,'parent and threshold cases,',events,'successful child events')
