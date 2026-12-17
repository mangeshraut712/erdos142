from itertools import combinations,product
from functools import cache
from collections import Counter
from fractions import Fraction
assert __debug__
C=Counter()
def subsets(S):
    for k in range(len(S)+1):
        for T in combinations(S,k):
            yield frozenset(T)
def free(S):
    return all(2*x-y not in S for x in S for y in S if x!=y)
@cache
def rank(n):
    return max(len(S) for S in subsets(range(n)) if free(S))
def check(n):
    b=n//3
    N=set(range(n))
    rows=[{x for x in N if x%3==i} for i in range(3)]
    E=[{x,x+d,x+2*d} for d in range(1,n) for x in range(n-2*d)]
    assert rank(n)>=2*rank(b)
    tested=set()
    for U in subsets(N):
        if not U or len(U)%3:continue
        L=[e for e in E if e<=U]
        if len(L)*3!=len(U) or set().union(*L)!=U:continue
        C['induced']+=1
        if any(len({x%3 for x in e})>1 for e in L):C['crossing']+=1
        for i in range(3):
            I=rows[i]
            t=sum(e<=I for e in L)
            for V in subsets(U-I):
                if not free(V):continue
                assert len(V)<=2*(len(L)-t)
                if (i,V) in tested:continue
                tested.add((i,V))
                j,l=(i+1)%3,(i+2)%3
                A=V&rows[j]
                B=V&rows[l]
                P={v for a,y in product(A,B) for v in (2*a-y,2*y-a) if v in N}
                assert P<=I
                for d in range(-n,n+1):
                    if (d-j+l)%3:continue
                    assert all(3*(x+d)==(x-d)+2*(x+2*d) for x in B)
                    AA={a for a in A if {a+d,a-2*d}<=N-P}
                    BB={x+d for x in B if {x-d,x+2*d}<=N-P}
                    assert not AA&BB and AA|BB<=rows[j] and free(AA|BB)
                    assert len(AA)+len(BB)<=rank(b)
                    C['folds']+=1
                D={2*x-y-z for x,y,z in product(V,repeat=3)}
                for h in range(1,n//4+1):
                    K=sum((d-j+l)%3==0 for d in range(-h,h+1))
                    assert K*(rank(n)+4*rank(2*h))>=2*len(V)*(K-2*len(P))
                    C['average']+=1
                    if not D&{h,-h,2*h,-2*h}:
                        assert rank(n)>=2*len(V)-rank(h)
                        C['missing']+=1
for n in (3,6,9,12,15):check(n)
assert Fraction(5,4)/(Fraction(4,3)*(1-Fraction(162,3000)))<Fraction(992,1000)
print(C)
