"""Independent integer and rational tests of Sections 11 to 13 of positivity.tex."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod, factorial
from random import Random

assert __debug__
rng = Random(142313)


def fall(x, j):
    return prod(x-i for i in range(j))


def rise(x, j):
    return prod(x+i for i in range(j))


def newton():
    tests = 0
    for h in range(16):
        for b in (1, 2, 3, 4, 13, 99, 200, 10**12+23):
            # h+1 distinct values determine the two polynomials of degree h.
            for x in range(-3, h+5):
                ans = sum(Q(comb(h,j)*fall(x,j),rise(b,j)) for j in range(h+1))
                assert ans == Q(rise(x+b,h), rise(b,h))
                tests += 1
    print("Falling-factorial transform", tests, "identities")


def subsets(S,r):
    return map(frozenset,combinations(S,r))


def free(S):
    return not any(a+c==2*b for a,b,c in combinations(sorted(S),3))


def condition(n, d, m):
    # Arbitrary positive weights on genuine sets. The exact normalization,
    # conditional laws, overlap decomposition and homogeneous lift should agree.
    k = 2*d
    sites = frozenset(range(n))
    configurations = [(S,rng.randint(1,12)) for t in range(m,n+1)
                      for S in subsets(sites,t) if free(S)]
    assert configurations
    basis = [S for i in range(k+1) for S in subsets(sites,i)]
    den = sum(w*fall(len(T),k) for T,w in configurations)
    nu = {}
    for S in basis:
        s=len(S)
        exact = Q(fall(m,s) * sum(w*fall(len(T)-s,k-s)
                                   for T,w in configurations if S<=T),den)
        nu[S]=exact
        direct = sum(Q(w*fall(len(T),k)*comb(len(T)-s,m-s),
                       den*comb(len(T),m))
                     for T,w in configurations if S<=T)
        assert direct == exact
        assert free(S) or exact==0
    assert nu[frozenset()]==1
    count = 0
    for S in basis:
        if len(S)<k:
            assert sum(nu[S|{i}] for i in sites)==m*nu[S]
            count+=1
    g = {S:rng.randint(-4,4) for S in basis if len(S)<=d}
    def quadratic(g):
        return sum(a*b*nu[S|T] for S,a in g.items() for T,b in g.items()
                   if a and b)
    base = quadratic(g)
    assert base>=0
    h = {}
    for D in subsets(sites,d):
        h[D] = sum(Q(a,comb(m-len(S),d-len(S))) for S,a in g.items() if S<=D)
    assert quadratic(h)==base
    test = Q(0)
    for j in range(d+1):
        total = Q(0)
        for T,w in configurations:
            for A in subsets(T,j):
                ga = sum(h[S] for S in subsets(T,d) if A<=S)
                total += w * fall(len(T)-m,j) * ga**2
        assert total>=0
        test += Q(fall(m,k),den*rise(m-k+1,j)) * total
    assert test==base
    return count,len(configurations)


def anchor():
    ntests = 0
    for d in range(2,211):
        D=2*d+2
        r=100*D
        assert (D+1)**2*(3*D*D)**D <= r**(4*D)
        assert 8**D*r**(28*D)<=r**(32*D)
        assert r**(50*D)>=max(32*D,128*2*d,16*r**(32*D))
        assert 3*(2*d)*(2*d+3*comb(2*d,2)) < r**(120*D)//2
        ntests += 1
    print("Constants in the incompatible-site and extension bounds", ntests)


def check_spectral():
    # In the standardized Bernoulli basis the one-site multiplication formula
    # is checked without square roots by using unnormalized centered monomials.
    tests=0
    for n in range(3,9):
        q = [Q(rng.randint(2,15),32) for i in range(n)]
        sites=range(n)
        monomials=[S for i in range(4) for S in subsets(sites,i)]
        a={S:rng.randint(-8,8) for S in monomials}
        raw = Q(0)
        for bits in product((0,1),repeat=n):
            mu=prod(q[i] if v else 1-q[i] for i,v in enumerate(bits))
            val=sum(a[S]*prod(bits[i]-q[i] for i in S) for S in monomials)
            raw += mu*sum(bits)*val**2
        def norm(S):
            return prod(q[i]*(1-q[i]) for i in S)
        diag=sum(norm(S)*a[S]**2*sum(q[i] if i not in S else 1-q[i] for i in sites)
                 for S in monomials)
        cross=sum(2*norm(S)*a[S]*a[S-{i}] for S in monomials for i in S)
        norm2=sum(norm(S)*a[S]**2 for S in monomials)
        assert diag+cross==raw
        assert cross**2<=4*3*sum(q)*norm2**2
        tests+=2**n
    print("Exact product-law expansions over", tests,"Boolean assignments")


if __name__=='__main__':
    newton()
    anchor()
    check_spectral()
    data = [condition(n,d,m) for n,d,m in [(8,2,4),(10,2,5),(11,2,5),(12,3,6)]]
    print("Cardinality constraints",sum(x for x,y in data),
          "full configurations",sum(y for x,y in data))
