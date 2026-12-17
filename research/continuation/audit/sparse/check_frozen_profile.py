"""Finite checks of the fixed-coordinate graph, projection counts and label arithmetic."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product,combinations
from random import Random
from math import prod
import json


C=(0,1,3,4)
X=(0,1,3,4)
U=7
P=101
T=(0,1,3,4)
R=5


def kernels(out):
    for L in range(2,7):
        S=list(product(range(2),repeat=L))
        N=len(S)
        # Integer-scaled single-coordinate projections, diagonalized on the Walsh basis.
        for mask in S:
            chi={x:(-1)**sum(t*b for t,b in zip(mask,x)) for x in S}
            for x in S:
                val=sum(sum(chi[y] for y in S if y[j]==x[j]) for j in range(L))
                expected=N*L//2 if not any(mask) else (N//2 if sum(mask)==1 else 0)
                assert val==expected*chi[x]
                out['eigenvector_entries']+=1
        rng=Random(142+L)
        for _ in range(30):
            A=rng.sample(S,rng.randrange(N+1))
            s=len(A)
            v=sum(sum(t*t for t in Counter(x[j] for x in A).values()) for j in range(L))
            assert L*s*s<=2*v<=L*s*s+s*N
            out['indicator_bounds']+=1


def projected(out):
    for l in range(2,7):
        for i in range(l+1):
            c=Counter((l-i)*x+i*y for x,y in product(C,repeat=2))
            shifted=Counter()
            for d in range(-R,R+1):
                p=[l*x+i*d for x in C if x+d in C]
                assert len(set(p))==len(p)
                shifted.update(p)
            assert c==shifted and max(c.values())<=len(C)
            for y,n in c.items():
                t=F(n,2*R+1)
                rho=F(len(C),2*R+1)
                assert t==len(C)*rho*F(n,len(C)**2)
                out['shift_projection_means']+=1
            for z in [0,1]:
                # Coincident endpoints use one variable, distinct endpoints two.
                law=Counter(((l-i)*a+i*(b if z else a))%P for a,b in product(range(P),repeat=2))
                assert len(law)==P and min(law.values())==max(law.values())
                out['vertical_uniform_laws']+=1
            if i<l:
                for t in T:
                    law=Counter(((l-i)*b+i*t)%U for b in range(U))
                    assert len(law)==U
                    out['root_uniform_laws']+=1


def graph(l,L,rng,out):
    indices=list(product(C,repeat=L))
    roots=list(product(indices,X))
    labels={e:rng.randrange(U) for e in roots}
    theta={c:rng.randrange(P) for c in indices}
    f=lambda e:theta[e[0]]+e[1]
    fixed={u:t%L for t,u in enumerate(T)}
    data={}
    for h,u in enumerate(T,1):
        j=fixed[u]
        for value in C:
            data[u,value]=([0 if s==j else rng.choice([-3,-2,-1,0,1,2,3]) for s in range(L)],
                           h*rng.choice([-1,1]))
    allsites=set()
    intended=set()
    H=(2*l+1)**2;A=2*l*U+1;B=18*l
    def site(i,j,b,c,z):
        w=i+(2*l+1)*j+H*(b+A*(sum(t*B**s for s,t in enumerate(c))+B**L*z))
        assert 0<=w<H*A*(B**L)*2*l*P
        assert w not in allsites
        allsites.add(w)
        return w
    base={e:site(0,0,l*labels[e],[l*t for t in e[0]],l*f(e)) for e in roots}
    used=set()
    for u in T:
        j=fixed[u]
        deps=defaultdict(set)
        for e in roots:
            c,x=e
            d,h=data[u,c[j]]
            v=tuple(t+a for t,a in zip(c,d))
            z=(x+h)%11
            e2=(v,z)
            if e2 not in labels:continue
            assert v[j]==c[j] and z==x+h
            deps[c[j]].update([c,v])
            assert (e,e2) not in used and (e2,e) not in used
            used.add((e,e2))
            left=[base[e]];right=[base[e2]];opp=[]
            for i in range(1,l):
                left.append(site(i,0,(l-i)*labels[e]+i*u,[l*t for t in c],l*f(e)))
                right.append(site(0,i,(l-i)*labels[e2]+i*u,[l*t for t in v],l*f(e2)))
            for i in range(l+1):
                y=[(l-i)*t+i*r for t,r in zip(c,v)]
                assert y[j]==l*c[j]
                assert all(y[s]-i*d[s]==l*c[s] for s in range(L))
                opp.append(site(l-i,i,l*u,y,(l-i)*f(e)+i*f(e2)))
                out['fixed_coordinate_recoveries']+=1
            left.append(opp[0]);right.append(opp[-1])
            intended.update(tuple(sorted(p)) for p in (left,right,opp))
        for a,b in combinations(deps,2):
            assert not deps[a]&deps[b]
            out['disjoint_translation_slices']+=1


    actual=set()
    for a,b in combinations(sorted(allsites),2):
        if a+l*(b-a) not in allsites:continue
        path=tuple(a+(b-a)*i for i in range(l+1))
        if all(v in allsites for v in path):actual.add(path)
    assert actual==intended and len(actual)==3*len(used)
    out['induced_progressions']+=len(actual)
    out['graphs']+=1


def main():
    out=Counter()
    kernels(out);projected(out)
    rng=Random(142773)
    for l in range(2,7):
        for _ in range(4):graph(l,2,rng,out)
        graph(l,3,rng,out)
    print(json.dumps(dict(out),sort_keys=True,indent=2))


if __name__=='__main__':main()

