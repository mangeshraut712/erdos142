# Direct enumeration of induced matchings via recursive addition of labels.
from collections import Counter
from fractions import Fraction
from itertools import combinations
assert __debug__
def search(n,k):
    E=[(b,sum(1<<(x+i*b) for i in range(k))) for b in range(1,(n-1)//(k-1)+1) for x in range(n-(k-1)*b)]
    best={}
    def visit(mask,steps,start):
        if len(steps)>=4:
            C=Counter(steps)
            if len(C)>=2 and min(C.values())>=2:
                key=all(b%2==0 for b in steps)
                if key not in best or len(steps)>best[key][0]:
                    best[key]=len(steps),mask,steps
        for j in range(start,len(E)):
            b,A=E[j]
            if mask&A:continue
            M=mask|A
            if any(w!=A and w&A and w&M==w for _,w in E):continue
            visit(M,steps+[b],j+1)
    visit(0,[],0)
    def rank(mask,lower):
        if mask.bit_count()<=lower:return lower
        bad=next((w for _,w in E if w&mask==w),None)
        if bad is None:return mask.bit_count()
        while bad:
            bit=bad&-bad
            lower=rank(mask^bit,lower)
            bad^=bit
        return lower
    for even,(s,mask,steps) in sorted(best.items()):
        U=[x for x in range(n) if mask>>x&1]
        edges=[T for T in combinations(U,k) if len(set(y-x for x,y in zip(T,T[1:])))==1]
        assert len(set().union(*edges))==len(U)==k*len(edges)==k*s
        assert sorted(T[1]-T[0] for T in edges)==sorted(steps)
        # Exact comparison to Q=2, using only the half-length rank
        r=rank((1<<(n//2))-1,0)
        print(n,k,even,s,r,Fraction((k-1)*s,2*r),edges)
for n,k in [(20,3),(24,3),(28,3),(22,4),(26,4)]:
    search(n,k)
search(32,3)
