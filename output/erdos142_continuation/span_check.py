"""Finite checks on the replacement, tail estimate and separated-digit lemma in span.tex."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
import json

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def free(A,k):
    for a,b in combinations(sorted(A),2):
        if all(a+j*(b-a) in A for j in range(2,k)):
            return False
    return True

@lru_cache(None)
def sets(n,k):
    return [a for bits in range(1<<n)
            if free(a:=frozenset(i for i in range(n) if bits>>i&1),k)]

def w(t,j):
    return t/((t+j)*(t+j+1))

def check():
    counts=dict(replacements=0,reflections=0,products=0,tail_bounds=0,scale_bounds=0)
    for k in range(3,7):
        for H in range(1,8):
            families=sets(H,k)
            size=max(map(len,families))
            for A in families:
                for B in families:
                    if len(B)!=size:
                        continue
                    C={2*H+i for i in B}
                    R={5*H-1-i for i in C}
                    assert free(A|C,k) and free(A|R,k)
                    counts['replacements']+=2
            for t in [F(i,2) for i in range(2,2*H+1)]:
                x=t/H
                Z=t*size/H**2
                assert 1/(x+F(5,2))**2-1/(x+15)>=F(15,784)
                for j in range(2*H,3*H):
                    assert (w(t,j)+w(t,5*H-1-j))/2>=Z/size/(x+F(5,2))**2
                    counts['reflections']+=1
                for l in (1,2,16):
                    assert sum(1/(x+j)**2 for j in range(l,l+64))+1/(x+l+63)<=1/(x+l-1)
                    counts['tail_bounds']+=1
        for m,q in product(range(1,6),repeat=2):
            for B,D in product(sets(m,k),sets(q,k)):
                A={a+2*m*b for a,b in product(B,D)}
                assert len(A)==len(B)*len(D) and free(A,k)
                assert all(0<=j<2*m*q for j in A)
                counts['products']+=1
    for i in range(3,100):
        t=F(i,3)
        m=(i+2)//3
        assert w(t,m-1)>=1/(6*t)
        for H in range(m,8*m+1):
            u=H/t
            assert (H+m-1)//m<=2*u
            if H>=2*m:
                assert u/8<=H//(2*m)<=u
            else:
                assert u<4
            counts['scale_bounds']+=1
    return dict(status="PASS",**counts)

if __name__=="__main__":
    print(json.dumps(check(),indent=2,sort_keys=True))
