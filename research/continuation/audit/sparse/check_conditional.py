"""Finite exact checks for conditional transfer and symmetric powers."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def add_joint(D,E,P):
    W=Counter()
    for (x,z),(u,v) in product(D,E):
        W[(x+u)%P,(z+v)%P]+=D[x,z]*E[u,v]
    return W


def project(D,f):
    A=Counter()
    for (x,z),w in D.items():
        A[f(x,z)]+=w
    return A


def exp_scaled(A):
    n=sum(A.values())
    return F(n**n,prod(c**c for c in A.values()))


def marginals(D):
    return project(D,lambda x,z:x),project(D,lambda x,z:z)


def one_plus_chi(D):
    X,Z=marginals(D)
    return sum(F(w*w,X[x]*Z[z]) for (x,z),w in D.items())


def sym_coeff(D,t):
    X,Z=marginals(D)
    # The matrix of A^* A in point coordinates.
    B={(x,y):sum(F(D[x,z]*D[y,z],X[x]*Z[z]) for z in Z)
       for x,y in product(X,X)}
    Q={(x,y):F(int(x==y)) for x,y in product(X,X)}
    traces=[]; coeff=[F(1)]
    for j in range(1,t+1):
        Q={(x,y):sum(Q[x,k]*B[k,y] for k in X) for x,y in product(X,X)}
        traces.append(sum(Q[x,x] for x in X))
        coeff.append(sum(traces[i]*coeff[j-1-i] for i in range(j))/j)
    return coeff


def type_joint(D,t):
    W=Counter({((),()):1})
    for i in range(t):
        T=Counter()
        for (a,b),(x,z) in product(W,D):
            T[tuple(sorted(a+(x,))),tuple(sorted(b+(z,)))]+=W[a,b]*D[x,z]
        W=T
    return W


def compare(D,P,tmax,out):
    X,Z=marginals(D)
    chi=one_plus_chi(D)-1
    assert chi>=0
    C=sym_coeff(D,tmax)
    Dsum=Counter({(0,0):1});B=F(1)
    for t in range(1,tmax+1):
        B*=1+chi/t
        Dsum=add_joint(Dsum,D,P)
        assert one_plus_chi(Dsum)<=C[t]<=B
        # The multiset statistics realize the full symmetric subspace.
        assert one_plus_chi(type_joint(D,t))==C[t]
        out['symmetric_coefficients']+=1
        Xs,Zs=marginals(Dsum)
        Us=project(Dsum,lambda x,z:(z-x)%P)
        n=sum(Us.values())
        assert exp_scaled(Xs)<=exp_scaled(Us)*C[t]**n
        out['correlated_entropy_bounds']+=1
        UZ=Counter({((z-x)%P,z):w for (x,z),w in Dsum.items()})
        assert exp_scaled(UZ)==exp_scaled(Dsum)
        out['entropy_subtractions']+=1
    G=sum(max(D[x,z] for x in X) for z in Z)
    U=project(D,lambda x,z:(z-x)%P)
    assert max(U.values())<=G
    assert G*len(X)>=sum(U.values())
    for mask in range(1,1<<P):
        E={i for i in range(P) if mask>>i&1}
        mass=sum(U[u] for u in E)
        assert mass<=G*max(sum((z-x)%P in E for x in X) for z in Z)
        out['guessing_extractions']+=1
    if set(D.values())=={1}:
        assert G==len(Z)
        assert one_plus_chi(D)<=F(len(Z),min(X.values()))
        out['restricted_sums']+=1


def main():
    out=Counter()
    for P,R,tmax in ((2,3,4),(3,2,3)):
        for a in product(range(R),repeat=P*P):
            D=Counter({divmod(j,P):v for j,v in enumerate(a) if v})
            if D:
                compare(D,P,tmax,out)
                out['joint_laws']+=1
    print(json.dumps(dict(out),indent=2,sort_keys=True))


if __name__=='__main__':main()

