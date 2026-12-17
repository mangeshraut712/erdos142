"""Additional finite stress tests for phase_cover.tex and adaptive_cover.tex.

These examples are diagnostics. The only finite enumeration used by the
proof itself is the nine-term integer rigidity theorem, also proved in Lean.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import json
import z3
assert __debug__
def rigidity_z3():
    x=z3.Ints('x0 x1 x2 x3 x4 x5 x6 x7 x8')
    solver=z3.SolverFor('QF_LIA')
    for i in range(2,9):
        for d in range(1,1+i//2):
            a,b,c=x[i-2*d],x[i-d],x[i]
            solver.add(z3.Distinct(a,b,c),z3.Or(a+b==2*c,a+c==2*b,b+c==2*a))
    assert solver.check()==z3.sat
    solver.add(z3.Or(*[x[i-2]+x[i]!=2*x[i-1] for i in range(2,9)]))
    assert solver.check()==z3.unsat
    return 'SAT hypotheses, UNSAT failure'
def modular(q):
    def next_(a,b):
        return set() if a==b else {(2*a-b)%q,((a+b)*(q+1)//2)%q,(2*b-a)%q}
    seq={(0,1)}
    for i in range(2,9):
        seq={w+(x,) for w in seq for x in set.intersection(
            *(next_(w[i-2*d],w[i-d]) for d in range(1,1+i//2)))}
    if q>=101:assert seq=={tuple(range(9))}
    return len(seq)
def affine(p):
    # Verify two-label uniformity by exhaustive enumeration.
    h=0
    for x,y in combinations(range(p),2):
        ct=Counter(((a*x+b)%p,(a*y+b)%p) for a in range(1,p) for b in range(p))
        assert len(ct)==p*(p-1) and set(ct.values())=={1}
        h+=1
    return h
def mark_test(k=3,q=7,one=False):
    # Non-monotone marks and weighted activation. Check the conditional
    # lower bound for every successive event after all prior failures.
    bad={sum(1<<((a+i*d)%q) for i in range(k)) for d in range(1,q) for a in range(q)}
    d=1 if one else k
    tests=[sum(1<<x for x in T) for T in combinations(range(q),d)
           if sum(1<<x for x in T) not in bad]
    assert tests
    p=F(1,400)
    def activation(S):return F(1+(S%5),16)
    def good(S,M):
        # The same mark bit can help one test and hurt another.
        return ((S&M).bit_count()+S//4)%2==0
    mass=(1<<q)
    states={}
    for X in range(1<<q):
        if any(X&B==B for B in bad):continue
        v=p**X.bit_count()*(1-p)**(q-X.bit_count())/mass
        for M in range(mass):states[X,M]=v
    lower=F(1)
    before=sum(states.values())
    for S in tests:
        for (X,M),v in states.items():
            if X&S==S and good(S,M):
                states[X,M]=v*(1-activation(S))
        after=sum(states.values())
        ratio=(before-after)/before / (activation(S)*p**d/2)
        assert ratio>=F(1,2)
        lower=min(lower,ratio)
        before=after
    return dict(k=k,q=q,size=d,checks=len(tests),min_ratio_1e6=int(10**6*lower))
def lift_samples():
    # The same no-negative-wrap test applies at both lifted coordinates.
    n=24
    good=0
    for x in range(n):
        for y in range(2*n):
            for j in range(-2,3):
                z=2*y-2*n-x+4*n*j
                if not 0<=z<3*n:continue
                # Sufficient arithmetic bounds give 2+x+z>2*y.
                if 2*n+x+z<=2*y:continue
                assert j==1 and n<z and y<n
                good+=1
    return good
if __name__=='__main__':
    print(json.dumps(dict(
        rigidity=rigidity_z3(), modular={q:modular(q) for q in [5,7,11,13,17,19,23,31,101,1009]},
        affine={q:affine(q) for q in [5,7,11,13,17]},
        marks=[mark_test(k,7,b) for k in (3,4) for b in (True,False)],
        lift=lift_samples()),sort_keys=True,indent=2))
