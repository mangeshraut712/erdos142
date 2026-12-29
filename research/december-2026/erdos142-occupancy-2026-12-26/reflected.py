"""All nonempty free masks of half-lengths through 17, both target parities."""
from collections import Counter
C=Counter()
def triples(X):
    return sum((X&(X>>h)&(X>>(2*h))).bit_count() for h in range(1,X.bit_length()//2+1))
def check(n):
    for A in range(1,1<<n):
        if triples(A):continue
        C["sets"]+=1
        T=[i for i in range(n) if A>>i&1]
        E=sum(1<<(2*i) for i in T)
        O=sum(1<<(2*(n-1-i)) for i in T)
        pairs=Counter(x+z for x in T for z in T if x<z)
        for h in range(1,n+1,2):
            for e,o in [(E,O),(O,E)]:
                target=2*(n-1)+(h if e==E else -h)
                count=sum(pairs[target-2*y] for y in T)
                X=e|(o<<h)
                assert triples(X)==2*count
                C['orientations']+=1
                for N in (2*n-1,2*n):
                    B=X&((1<<N)-1)
                    assert 2*len(T)-B.bit_count()<=(h+1)//2
                    assert triples(B)<=2*count
                    C['clipped']+=1
for n in range(1,18): check(n)
print(dict(C))
