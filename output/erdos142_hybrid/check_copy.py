"""Exact diagnostic tests of suffix.tex sections 6–8."""
from fractions import Fraction as F
from itertools import combinations
import json
import sys

if not __debug__:
    sys.exit("Assertions must be enabled.")

def w(t, n):
    return t/((t+n)*(t+n+1))

def kernel(t, i, H):
    s = t+i
    # Compute p by the change of density, then check the closed form.
    q = [w(s,j)/w(t,j) for j in range(H+1)]
    p = [q[0]]+[t*(q[j]-q[j-1])/(t+j) for j in range(1,H+1)]
    tails = [F(1)]+[i*s/((s+j-1)*(s+j)) for j in range(1,H+2)]
    assert all(p[j] == tails[j]-tails[j+1] >= 0 for j in range(H+1))
    assert p[0] == (t+1)/(s+1) and p[0] >= t/s
    assert sum(p)+tails[H+1] == 1
    # First moment after summing the remaining infinite telescoping differences.
    assert sum(j*x for j,x in enumerate(p))+(H+1)*tails[-1]+i*s/(s+H+1) == i
    return p

def copy_tests():
    rows,tests = 0,0
    for t in map(F, ("1","3/2","100","301/3","10000")):
        for i in [0,1,2,9,41,102,500]:
            H = 48
            p = kernel(t,i,H)
            rows += 1
            for a in range(H+1):
                # Unnormalized version of (8) for one site. Empty later suffixes
                # have zero T so the p sum terminates.
                score = (w(t,a) if a < i else 0)+w(t,i+a)
                expected = sum(p[j]*w(t+j,a-j) for j in range(a+1))
                original = w(t+i,a-i) if a >= i else 0
                assert score-w(t,a) == (t/(t+i))*(expected-original)
                tests += 1
    assert F(1,2)*F(1,2)*F(1,2)*F(2,3)**3 == F(1,27)
    return rows,tests

def repeated():
    # Check decoding across shifts, allowing every source in the interval.
    checked = defects = 0
    for n in (6,12,18):
        for i in range(1,n+1):
            for k in range(3,7):
                encodings = set()
                for j in range(i,2*n+1):
                    positions = {x:x for x in range(i)}
                    positions.update({j+x:x for x in range(n)})
                    for start in range(i):
                        for d in range(1,(n+j-1-start)//(k-1)+1):
                            terms = [start+u*d for u in range(k)]
                            if terms[-1] < j or not all(x in positions for x in terms):
                                continue
                            src = [positions[x] for x in terms]
                            if k == 3:
                                assert abs(src[0]+src[2]-2*src[1]) == j
                                defects += 1
                            if len(set(src)) == k:
                                continue
                            x = next(a for a in src if src.count(a) == 2)
                            y = next(a for a in src if a != x)
                            ell, m = j//d, abs(x-y)//d
                            assert ell*d == j and abs(x-y) == m*d
                            assert 1 <= ell < k and 1 <= m < k
                            key = (x,y,m,ell,src.index(x))
                            assert key not in encodings
                            encodings.add(key)
                            checked += 1
    return checked,defects

rows,tests = copy_tests()
count,defects = repeated()
print(json.dumps(dict(status="PASS",kernel_rows=rows,basis_tests=tests,
                      repeated_source_encodings=count,defect_tests=defects),
                 sort_keys=True,indent=2))
