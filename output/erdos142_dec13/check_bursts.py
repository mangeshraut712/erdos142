"""Check the prefix estimate in the periodic price construction.
The proof in window.tex has no upper limit on the lengths. These are finite
tests for the endpoints, phase shifts and nearly overlapping groups.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, accumulate
import sys
assert __debug__
def check():
    tests=samples=0
    # The subsequent gap is taken large enough to avoid a new peak entering.
    for dims in combinations_with_replacement(range(1,7),6):
        starts=[0,*accumulate(dims)]
        peak=[3*v for v in starts]
        bound=peak[-1]+22
        for r in range(3):
            for q in range(11):
                x=(q+r)//3
                y=(q-r)//3
                b=x+y+1
                assert b>=0
                word=[int(any(j<=i<j+b for j in starts)) for i in range(bound//3+x+2)]
                on=[i for i,v in enumerate(word) if v]
                for a in range(len(on)):
                    assert all(on[a+n]-on[a]>=on[n] for n in range(len(on)-a))
                    tests+=len(on)-a
                actual=[int(min(abs(i-j) for j in peak)<=q) for i in range(r,bound,3)]
                assert word[x:x+len(actual)]==actual
                # Verify prefix dominance of the unshifted word and the error
                # for intervals translated by a number not divisible by three.
                pre=[0,*accumulate(actual)]
                for a in range(len(actual)):
                    for n in range(len(actual)-a+1):
                        assert pre[a+n]-pre[a]<=pre[max(n-1,0)]+x+1
                        samples+=1
    k=Q(1,10**30)
    sigma=1+Q(1,10**8)
    assert 6*k*sigma/(sigma-1)<Q(1,10**20)
    assert Q(146,100)**498 > 16*k**-2
    assert 2*(1-100*k) > (1+100*k)**2*(1+Q(1,10**18))
    print("Prefix tests",tests,"phase and endpoint tests",samples)
if __name__=='__main__':
    check()
