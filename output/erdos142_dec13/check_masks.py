"""Independent finite checks of identities in masks.tex.

The checks validate arithmetic, combinatorial identities and finite analogues.
They cannot establish existence of the field for arbitrarily large orders.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, prod
from random import Random

assert __debug__
rng = Random(142341)


def constants():
    # Exact inequalities, using the classical elementary bounds on pi.
    upper_pi = Q(22, 7)
    eta = Q(1, 1000)
    length = Q(1, 2) - 2*eta
    assert 1/length < Q(201, 100)
    a = 2*upper_pi*eta
    assert (1-a*a/2)*(1-a*a/50) / (length*upper_pi) > Q(63,100)
    assert Q(201,100) - 1 - 2*Q(63,100)**2 < Q(1,3)
    assert 4*320002 < 2*10**6
    assert (2 + 8/Q('0.005')**2) == 320002
    assert 2*10**6*Q(1,10**16)*2/Q('0.002')**2 < Q(1,6)
    assert Q(960,10**22) < Q(1,4*10**16)
    # This vertex only needs exp(epsilon/4) <= 1/(1-epsilon/4).
    assert 2*9**2/(1-Q(1,4*10**16)) < 200
    assert (3*10**11)**2 >= 4*10**22+1
    assert 4*32*200*3*10**11 < 10**16
    assert 8*600**6 < 10**18
    assert (10**16)**2*3*10**18 < (10**26)**2
    for d in range(2, 301):
        # Compare powers by exponents for large d.
        D=2*d+2
        assert 2*d+1<=3**d and 2*d<=10**d
        assert 8**d*8 < 10**(5*d)
        assert 710*d-120*D >= 350*d > 111*D+2
        assert 362*d >= 120*D+3
        assert 16*D < 10**(20*d)
        assert 8*d*(2*d+3*comb(2*d,2)) < 10**(20*d)
    print("Exponential constants and 299 finite size comparisons")


def direct_solutions(S, a,b,c,j,n):
    def solves(x,y):
        z=a*x-b*y-c*j
        return (z%n if n else z)==0
    return [(x,y) for x in S for y in S if solves(x,y)]


def has_triple(S,n):
    for x,y,z in permutations(S,3):
        u=x+z-2*y
        if not (u%n if n else u):
            return True
    return False


def all_subsets(S):
    for i in range(len(S)+1):
        yield from map(frozenset,combinations(S,i))


def erased():
    t = u = 0
    for n in [0, 3, 5, 7, 9, 11]:
        B = set(range(n or 9))
        free = [S for S in all_subsets(B) if not has_triple(S,n)]
        C={}
        for S in free:
            hits=set()
            for j in B:
                indicators=[]
                for a,b,c in [(1,-1,2),(2,1,1)]:
                    pairs=direct_solutions(S,a,b,c,j,n)
                    m=len(pairs)
                    assert len({x for x,y in pairs})==len({y for x,y in pairs})==m
                    value=sum((-1)**(k-1)*comb(m,k) for k in range(1,m+1))
                    assert value==bool(pairs)
                    indicators.append(value)
                U,V=indicators
                if U+V-U*V-int(j in S):
                    hits.add(j)
                t+=1
            assert hits=={j for j in B if has_triple(S|{j},n)}
            C[S]=hits
        for S,T in product(free,repeat=2):
            total=0
            for J in all_subsets(C[S]&T):
                for K in all_subsets(C[T]&S):
                    assert not (J&K or J&S or K&T or (J|K)&(S&T))
                    total+=(-1)**(len(J)+len(K))
            assert total==1-int(has_triple(S|T,n))
            u+=1
    print("Ordered activation tests", t, "union erasure tests", u)


def tree_costs():
    # Maximum product in (8) over shapes by root sizes, testing the charge.
    top = [None, Q(1)]
    count=0
    for k in range(2,250):
        choices=[top[a]*top[k-a]*a*(k-a)/(k-1) for a in range(1,k)]
        count+=len(choices)
        top.append(max(choices))
        assert top[-1] <= 32**k
    print("Tree splits",count)


def marked():
    # Exact finite analogues on odd cyclic groups, including composite
    # orders. Unmarked weights vary with the argument. Do not assume
    # independence of r simultaneous arguments.
    records=nontrivial=0
    for n in (3,5,7,9):
        def weight(i,t):
            # two unmarked gate products with disjoint supports
            return (1000+t*t) if i==side(t) else 0
        def side(t):
            return int(t>n//2)
        def star(i,t):
            return (1+t) if i==side(t) else 0
        @lru_cache(None)
        def check(V):
            nonlocal records,nontrivial
            if len(V)==1:
                return Q(1)
            r=len(V)
            direct=0
            split=defaultdict(int)
            for theta,phi in product(range(n),repeat=2):
                arg={x:(theta*x+phi)%n for x in V}
                s0=tuple(x for x in V if not side(arg[x]))
                s1=tuple(x for x in V if side(arg[x]))
                W={x:weight(0,arg[x])+weight(1,arg[x]) for x in V}
                # Uncontracted sum over distinguished entries
                direct+=sum(star(0,arg[x])*star(1,arg[y])*
                            prod(W[z] for z in V if z not in (x,y))
                            for x,y in permutations(V,2))
                if not s0 or not s1:
                    continue
                # Recursive sum with independent choices of marks
                split[s0,s1]+=prod(sum(star(i,arg[x])*
                                   prod(weight(i,arg[y]) for y in side_set if x!=y)
                                   for x in side_set)
                                  for i,side_set in enumerate((s0,s1)))
            assert direct>0
            value=sum(m*check(L)*check(R) for (L,R),m in split.items())/direct
            records+=1
            nontrivial+=int(len(split)>2)
            assert value==1
            return value
        for r in range(2,min(n,6)+1):
            for V in combinations(range(n),r):
                check(V)
    print("Finite shared-phase tree identities",records,"with >2 splits",nontrivial)

def circular_projection():
    # Exact Fourier coefficient convolution on a finite grid without aliasing.
    tests=negative=0
    for r in range(2,11):
        for _ in range(60):
            q=3*r
            P=[{i:rng.randrange(-4,5) for i in range(-q,q+1) if rng.randrange(4)==0}
               for j in range(r)]
            if _==0:
                for row in P:
                    row[q]=1
                    row.pop(-q,None)
            f={0:1}
            for row in P:
                acc=defaultdict(int)
                for (a,b) in product(row,f):
                    acc[a+b]+=row[a]*f[b]
                f=acc
            # Dirty terms from testing the rQ boundary really can matter.
            assert all(-q*r<=i<=q*r for i in f)
            N=2*q*r+1
            full={i%N:f.get(i,0) for i in range(-q*r,q*r+1)}
            assert all(full[a%N]==f[a] for a in f)
            assert sum(full.values())==prod(sum(p.values()) for p in P)
            negative += int(f.get(-q*r,0)+f.get(q*r,0)!=0)
            tests+=1
    assert negative
    print("Circular coefficient tests",tests,"short kernel failures",negative)


def paired():
    # Symbolic extraction: select all exponents one in a product of
    # linear polynomials, then impose character constraints. Compare
    # with all k-sets of actual pairs ordered after solving.
    def select(s,k):
        D={tuple([None]*k):1}
        for x in s:
            D2=D.copy()
            for a,w in D.items():
                for i in range(k):
                    if a[i] is None:
                        new=(*a[:i],x,*a[i+1:])
                        D2[new]=D2.get(new,0)+w
            D=D2
        return {a:w for a,w in D.items() if None not in a}
    t=starts=0
    for n in (0,3,5,7,9,15):
        for a,b,c in ((1,-1,2),(2,1,1)):
            for i in range(40):
                s=tuple(rng.sample(range(n or 12),rng.randint(1,min(5,n or 12))))
                k=rng.randint(1,min(len(s),3))
                j=rng.randrange(n or 12)
                X=select(s,k)
                F={((i,l),x):rng.randint(-5,8) for i in (1,2)
                   for l in range(k) for x in s}
                def condition(x,y):
                    r=a*x-b*y-c*j
                    return not (r%n if n else r)
                def term(z):
                    return prod(F[(1,l),x]*F[(2,l),y] for l,(x,y) in enumerate(z))
                got=sum(wx*wy*term(zip(x,y)) for x,wx in X.items() for y,wy in X.items()
                        if all(condition(*q) for q in zip(x,y)))
                pairs=direct_solutions(s,a,b,c,j,n)
                expect=sum(term(word) for v in combinations(pairs,k)
                           for word in permutations(v))
                assert got==expect
                starts+=bool(expect)
                t+=1
    print("Two-list coefficient extractions",t,"nonzero weighted cases",starts)


def fourier():
    # Independent convolution of toy one-sided W coefficients and two
    # marked Fourier lists. Compare the geometric inverse residual and
    # the unmarked positive-frequency bound on composite groups.
    tests = resonant = 0
    for n in (0,3,5,7,9,15,21):
        for r in range(2,min(7,n or 9)+1):
            for _ in range(15):
                x=tuple(rng.sample(range(n or 30),r))
                z={-4:Q(1,43),-1:Q(2,5),0:Q(1),1:Q(2,5),4:Q(1,43)}
                w={0:Q(1),1:Q(1,32*r),2:Q(-1,32*r),4:Q(1,43*r)}
                q={(0,0):Q(1)}
                for i,t in enumerate(x):
                    q2=defaultdict(Q)
                    for (a,b),u in q.items():
                        for j,v in (z if i<2 else w).items():
                            h=b+t*j
                            q2[a+j,h%n if n else h]+=u*v
                    q=q2
                delta=q[0,0]-1
                assert abs(delta)<Q(1,2)
                inv=sum((-delta)**i for i in range(10))
                assert inv*(1+delta)==1-(-delta)**10
                tests+=1
                resonant+=bool(delta)
    assert resonant>0
    print("Fourier corrections",tests,"nonzero resonances",resonant)


if __name__=='__main__':
    constants()
    tree_costs()
    marked()
    paired()
    circular_projection()
    fourier()
    erased()
