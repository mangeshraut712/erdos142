"""Finite checks of the interval shear, integer slope and plateau estimates."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import ceil, gcd
import json


def bits(T):
    while T:
        b = T&-T
        yield b.bit_length()-1
        T ^= b


def aps(n,k):
    for j in range(1,n):
        for x in range(n-(k-1)*j):
            yield sum(1<<(x+i*j) for i in range(k))


def rank(n,k):
    masks = list(aps(n,k))
    best = [0]*(n+1)
    free = []
    for S in range(1<<n):
        if all(S&t != t for t in masks):
            free.append(S)
            best[S.bit_length()] = max(best[S.bit_length()],S.bit_count())
    return best,free


def width_lt(z,numer,denom=1):
    # W(z)<numer/denom iff there is a common slope satisfying
    # the strict inequalities for every pair of positions.
    low,dl,high,dh = -10**10,1,10**10,1
    for i in range(len(z)):
        for j in range(i):
            u = (z[i]-z[j])*denom
            v = (i-j)*denom
            if (u-numer)*dl > low*v:
                low,dl = u-numer,v
            if (u+numer)*dh < high*v:
                high,dh = u+numer,v
            if low*dh >= high*dl:
                return False
    return True


def candidate_compression(X,k,d,lam,w,out):
    # Direct sorted greedy representatives for ordered residue intervals.
    P,Q = lam.numerator,lam.denominator
    u,v = w.numerator,w.denominator
    inv = {}
    for x in X:
        i = ((Q-P)*x + P*d-1)//(P*d)
        y = x+i*d
        assert P*y >= Q*x > P*(y-d)
        while y in inv:
            y += d
            out["collision_resolutions"] += 1
        assert (y-x)%d==0
        assert v*(P*y-Q*x) < u*d*P
        inv[y] = x
    assert len(inv)==len(X)
    if X:
        assert max(inv)<ceil(max(X)/lam+w*d)
    out["injections"] += 1
    for y,y1 in combinations(sorted(inv),2):
        delta = y1-y
        if any(y+i*delta not in inv for i in range(2,k)):
            continue
        z = [inv[y+i*delta] for i in range(k)]
        defects = [a-2*b+c for a,b,c in zip(z,z[1:],z[2:])]
        assert any(defects) and all(t%d==0 for t in defects)
        assert width_lt(z,u*d*P,v*Q)
        if k==3:
            assert abs(defects[0]) < 2*lam*w*d
            out[f"triple_error_{abs(defects[0])//d}"] += 1
        out["lifted_progressions"] += 1
    return inv


def no_defect_masks(n,k,d,out):
    bad = []
    for subset in combinations(range(n),k):
        for z in permutations(subset):
            if z[0]>z[-1]:
                continue
            dd = [a-2*b+c for a,b,c in zip(z,z[1:],z[2:])]
            out["defect_candidates"] += 1
            if all(t%d==0 for t in dd) and width_lt(z,k*d):
                bad.append(sum(1<<x for x in subset))
                break
    return bad


def test_candidates(out):
    allr = {}
    for k in range(3,7):
        n = 11 if k==3 else 9
        R,free = rank(n,k)
        allr[k]=R
        if k==3:
            assert R[1:9] == [1,2,2,3,4,4,4,4]
        cases = [(F(k,k-1), F(2*(k-1),k))]
        if k==3:
            cases.extend([(F(2),F(2)),(F(13,8),F(20,13)),(F(5,4),F(6,5))])
        for la,w in cases:
            assert all(R[i]<=w+(i-1)/la for i in range(1,n+1))
        for d in range(1,n+1):
            bad = no_defect_masks(n,k,d,out)
            for mask in free:
                X = list(bits(mask))
                for la,w in cases:
                    candidate_compression(X,k,d,la,w,out)
                if any(t&mask==t for t in bad):
                    continue
                inv = candidate_compression(X,k,d,F(2),F(k,2),out)
                assert all(any(y+i*(y1-y) not in inv for i in range(2,k))
                           for y,y1 in combinations(sorted(inv),2))
                out["defect_free_tests"] += 1
    return allr


def odd_case(out):
    n = 12
    _,free = rank(n,3)
    for mask in free:
        X = list(bits(mask))
        defects = {abs(a+c-2*b) for a,b,c in permutations(X,3)}
        for d in range(1,n+1,2):
            if any(i*d in defects for i in range(5)):
                continue
            inv = {}
            for x in sorted(X,key=lambda x:x%2):
                vals = [(x-d)//2,(x+d)//2] if x%2 else [x//2]
                y = next(y for y in vals if y not in inv)
                inv[y] = x
            assert all(2*y1-y not in inv for y,y1 in combinations(sorted(inv),2))
            out["odd_injections"] += 1


def kappa(h):
    return F(h-1,2) if h%2==0 else F((h-1)**2,2*h)


def rounding(out):
    # Test all words with first value zero and entries in a finite box.
    for h in range(2,6):
        c = kappa(h)
        for rest in product(range(-3,8),repeat=h):
            z = (0,)+rest
            # Candidate slopes witnessing each integer width below eleven.
            # The first and last digit bounds confine them to [-11,11].
            l = min(max(q-i*t for i,q in enumerate(z))-
                    min(q-i*t for i,q in enumerate(z)) for t in range(-11,12))
            if l<h+1:
                continue
            v = l-c
            assert not width_lt(z,v.numerator,v.denominator)
            out["rounded_words"] += 1
    for h in range(2,51):
        m = h//2
        for l in range(h+1,h+8):
            t = F(m,h)
            z = [ceil(t*a) for a in range(h+1)]
            z[1]=l-m+(h%2==0)
            z[h-1]=l
            vals = [x-t*i for i,x in enumerate(z)]
            assert max(vals)-min(vals)==l-kappa(h)
            assert z[h-1]-z[0]>=l and z[1]-z[h]+h-1>=l
            v = l-kappa(h)
            assert not width_lt(z,v.numerator,v.denominator)
            out["sharp_examples"] += 1


def columns(out):
    for k in range(3,7):
        for l in range(k,k+2):
            lam = l-kappa(k-1)
            for d in range(1,6):
                for A in combinations(range(10),3):
                    columns = {a+d*j:a for a in A for j in range(l)}
                    if len(columns) < l*len(A):
                        continue
                    for x,y in combinations(sorted(columns),2):
                        word = [x+j*(y-x) for j in range(k)]
                        if all(v in columns for v in word) and len({columns[v] for v in word})>1:
                            break
                    else:
                        Y = {a+d*ceil((a/lam-a)/d) for a in A}
                        assert len(Y) == len(A)
                        for x,y in combinations(sorted(Y),2):
                            assert not all(x+j*(y-x) in Y for j in range(k))
                        out["isolated_columns"] += 1


def growth(out):
    seq = [F(617,1000),F(6111,10000),F(5715,10000),F(2,5)]
    eps=F(1,100000)
    assert F(8,13)+F(20,13000)<seq[0]
    assert F(1,24*108**3)>F(1,10**8)
    assert F(1,3)+F(1,7)+F(1,27)==F(97,189)>F(51,100)
    for a,b in zip(seq,seq[1:]):
        assert (1-eps)*b*(1-a)-(2*a-1)>F(1,25000)
        for N in (10**8+3,10**10+79,10**20+891):
            s=int(a*N)
            M=N-s
            u=int((1-eps)*b*M)
            v=u
            for _ in range(36):
                v=min(2*v-(2*s-N),(M+v)//2)
            assert v>=int((1-eps)*M)
            assert 3*int((1-eps)*M)>=N
            out["scale_chains"]+=1
    for k in range(3,13):
        n=k-2
        for N in range(2,61):
            for s in range(N//2+1,N):
                M=N-s
                for u in range(max(0,s-n*M),M+1):
                    a=s-u
                    b=min(N-((n+1)*a+n-1)//n,(M+u)//2)
                    assert b>=u
                    G=N-a-b
                    assert a<=n*G and b<=G
                    # Directly test every possible step and split size of
                    # a crossing progression in the union of the two intervals.
                    for z in range(1,k):
                        left_span=z-1
                        right_span=k-z-1
                        if left_span*(G+1) < a and right_span*(G+1)<b:
                            raise AssertionError((N,k,s,u,z))
                    out["growth_splits"]+=1


if __name__ == "__main__":
    counts=Counter()
    R=test_candidates(counts)
    odd_case(counts)
    rounding(counts)
    columns(counts)
    growth(counts)
    print(json.dumps(dict(counts=dict(counts),ranks=R),sort_keys=True,indent=2))

