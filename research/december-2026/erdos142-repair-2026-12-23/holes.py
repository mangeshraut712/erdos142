"""Direct tuple enumeration to test translation bound (138), including
when all sites are present. Never use the screen of a repaired set."""
from itertools import combinations
from collections import Counter, defaultdict
from recount import weights
from fractions import Fraction as F
def run():
    C=Counter()
    for k in range(3,8):
        n=11
        edges=[sum(1<<(i+j*d) for j in range(k)) for d in range(1,n) for i in range(n-(k-1)*d)]
        for t in range(1,n):
            byword=defaultdict(list)
            for S,w in weights(k).items():
                for g in range(-n-t,n):
                    b=tuple(i*g+t*s for i,s in enumerate(S))
                    if len(set(b))<k or max(b)-min(b)>=n:continue
                    i,j=next((i,j) for i,j in combinations(range(k),2) if (b[j]-b[i])%(k-1)==0)
                    d=(b[j]-b[i])//(k-1)
                    for x in range(-min(b),n-max(b)):
                        mask=sum(1<<(x+r) for r in b)
                        witness=sum(1<<(x+b[i]+u*d) for u in range(k))
                        assert witness in edges
                        byword[S,g].append((mask,witness,w))
            for B in range(1<<n):
                h=n-B.bit_count()
                E=[y for y in edges if B&y==y]
                charge=F(0)
                for pairs in byword.values():
                    valid=0
                    for x,y,w in pairs:
                        if x&B==x and all((x&z).bit_count()<2 for z in E):
                            valid+=1;charge+=w
                            assert y&B!=y
                    assert valid<=(k-2)*h
                assert 2*charge<=(k-2)**2*h*(1+F(2*n-2,k-1))
                C[k]+=1;C['positive']+=charge>0
    print(C)
if __name__=='__main__':run()
