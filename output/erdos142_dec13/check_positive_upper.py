"""Exact Boolean and group-algebra checks for positive_upper.tex."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

assert __debug__
rng=Random(142621)


def polar():
    # Gaussian integers, all operations exact in this range.
    count=nulls=0
    for _ in range(400):
        n=rng.randint(1,15)
        w=[rng.randint(0,12) for i in range(n)]
        def pick():
            return complex(rng.randint(-15,16),rng.randint(-18,18))
        f,g,h=([pick() for i in range(n)] for k in range(3))
        if _%11==0:
            f=[0]*n
            nulls+=1
        value=sum(a*b*c.conjugate()*d for a,b,c,d in zip(w,f,g,h))
        rhs=0
        for j in range(4):
            z=1j**j
            u=[x+z*y for x,y in zip(f,g)]
            rhs+=z*sum(a*b*b.conjugate()*c for a,b,c in zip(w,u,h))
        assert rhs==4*value
        count+=1
    print("Polarization identities",count,"including nulls",nulls)


def fourier():
    # Keep coefficients in the group algebra. The sum over characters
    # extracts the constant term times the order of the group.
    vector=0
    for n in range(1,6):
        G=list(product(range(3),repeat=n))
        for _ in range(20):
            S=set(rng.sample(G,min(14,rng.randint(1,len(G)))))
            t=0
            for x,y in product(S,repeat=2):
                if tuple((-a-b)%3 for a,b in zip(x,y)) in S:
                    t+=1
            # Contract one variable first, count by root-of-unity histograms.
            real=imag=norm=0
            for u in G:
                a=[0]*3
                for x in S:
                    a[-sum(b*c for b,c in zip(x,u))%3]+=1
                b,c=a[0]-a[2],a[1]-a[2]
                # (b+c*w)^3 for w^2+w+1=0
                real+=b**3+c**3-3*b*c*c
                imag+=3*b*b*c-3*b*c*c
                norm+=b*b-b*c+c*c
            assert imag==0 and real==t*len(G) and norm==len(G)*len(S)
            vector+=1
    print("Ternary space Fourier counts",vector)


def intervals():
    cases=pairs=degenerate=0
    for M in range(3,45,2):
        H=(M+1)//2
        for _ in range(11):
            z=rng.randrange(M)
            S=set()
            for x in rng.sample(range(M),M):
                T=S|{x}
                if not any(a!=b and (2*a-b)%M in T for a,b in product(T,repeat=2)):
                    S=T
            B=set(rng.sample(range(M),rng.randint(1,M)))
            V=set(rng.sample(range(M),rng.randint(1,M)))
            U=rng.randint(0,193) # scaled by 100
            f={x for x in B if (z+x)%M in S}
            g={x for x in B if (z+H*x)%M in S}
            T=0
            for x,h in product(f,V):
                y=(x+h)%M
                if y not in g:
                    continue
                T+=100*((z+h)%M in S)-U
                if (z+h)%M in S:
                    assert x==h
                    degenerate+=1
            coeff=[0]*M
            for x,y,h in product(f,g,V):
                # conjugate Fourier f, Fourier g and the positive phase of V
                coeff[(x-y+h)%M]+=100*((z+h)%M in S)-U
                pairs+=1
            assert T==coeff[0]
            cases+=1
    print("Cyclic identities",cases,"Fourier monomials",pairs,"diagonals",degenerate)


def arithmetic():
    c=Q(1,10**8)
    tests=0
    for i in range(100):
        alpha=Q(rng.randint(1,2**i),2**i)
        U=alpha+c*alpha**2
        eps=c*alpha**2/100
        assert 1/alpha-1/U>=c/(1+c)
        assert U*(alpha-4*c*alpha**2)-Q(1,4000)*alpha*U-eps>Q(99,100)*alpha**2
        assert 5*c<=Q(1,4000)**2
        assert 16*c*alpha**2*U+8*eps*U<Q(89,100)*alpha**3
        tests+=1
    print("Reciprocal and error bounds",tests)


if __name__=='__main__':
    polar()
    fourier()
    intervals()
    arithmetic()
