"""Finite end-to-end tests on k-free palettes admitting short progressions."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import factorial
from random import Random
import json
from check_rankin_grid import base, words

def graph(k,rng,out):
    l=k-1
    s=l.bit_length()
    L=2
    c=min(4,l)
    C=range(c)
    T=range(c)
    R=c
    U=factorial(l)+1
    # A width-three first digit with cyclic wrap and several polynomial digits.
    M=23
    X=tuple(product(range(3),*[range(3) for j in range(s-2)]))
    def f(x):
        a=0
        for j in range(s-2,0,-1):
            a=x[j]+base(2**j,l,3)*(x[j]**2+a)
        return (x[0]-1)%M+(2*l*M+1)*(67*x[0]**2+8*l*a)
    assert len({f(x) for x in X})==len(X)
    P1=1+factorial(l)*(1+2*l*max(f(x) for x in X)//factorial(l))
    A=2*l*U+1
    B=l*(3*R)
    H=(2*l+1)**2
    N=H*A*B**L*2*l*P1
    indexes=tuple(product(C,repeat=L))
    theta={v:rng.randrange(P1) for v in indexes}
    roots=tuple(product(indexes,X))
    labels={e:rng.randrange(U) for e in roots}
    val={e:theta[e[0]]+f(e[1]) for e in roots}
    eventual={}
    def write(i,j,b,y,z):
        h=i+(2*l+1)*j
        w=h+H*(b+A*(y[0]+B*(y[1]+B*z)))
        assert 0<=w<N and w not in eventual
        eventual[w]=(h,b,y[0],y[1],z)
        return w
    root={e:write(0,0,l*labels[e],[l*t for t in e[0]],l*val[e]) for e in roots}
    intended=set()
    used=set()
    shifts=list(product(range(-2,3),repeat=s-1))
    shifts=[h for h in shifts if h>(0,)*(s-1)]
    rng.shuffle(shifts)
    for u in T:
        j=u%L
        records=defaultdict(set)
        for fixed in C:
            if not shifts:
                break
            h=shifts.pop()
            d=rng.choice([-1,0,1])
            candidate=defaultdict(list)
            for v,x in roots:
                if v[j]!=fixed:
                    continue
                w=tuple(t if p==j else t+d for p,t in enumerate(v))
                z=tuple(a+b for a,b in zip(x,h))
                if (w,z) not in labels:
                    continue
                # Coherent increment color in each slice.
                color=tuple(xi*xi-zi*zi for xi,zi in zip(x,z))
                candidate[color].append(((v,x),(w,z)))
            if not candidate:
                continue
            batch=rng.choice(list(candidate.values()))
            for e,e2 in rng.sample(batch,min(len(batch),3)):
                assert e!=e2 and tuple(sorted((e,e2))) not in used
                used.add(tuple(sorted((e,e2))))
                records[fixed].update([e[0],e2[0]])
                side=[]
                for i in range(k):
                    y=[(l-i)*t+i*r for t,r in zip(e[0],e2[0])]
                    assert y[j]==l*fixed
                    assert y[1-j]-i*d==l*e[0][1-j]
                    z=(l-i)*val[e]+i*val[e2]
                    assert (z-(l-i)*theta[e[0]]-i*theta[e2[0]])%P1==(l-i)*f(e[1])+i*f(e2[1])
                    side.append(write(l-i,i,l*u,y,z))
                    out['coherent_values']+=1
                intended.add(tuple(sorted(side)))
                for a,b,g,t in [(1,0,e,side[0]),(0,1,e2,side[-1])]:
                    row=[root[g]]
                    for i in range(1,l):
                        row.append(write(a*i,b*i,(l-i)*labels[g]+i*u,[l*v for v in g[0]],l*val[g]))
                    row.append(t)
                    intended.add(tuple(sorted(row)))
        for a,b in combinations(records,2):
            assert not records[a]&records[b]
            out['fixed_word_independence']+=1
    actual=set()
    for v,w in combinations(sorted(eventual),2):
        if (w-v)%l:
            continue
        step=(w-v)//l
        if v+step not in eventual:
            continue
        row=tuple(v+i*step for i in range(k))
        if all(t in eventual for t in row):
            actual.add(row)
    assert actual==intended and len(actual)==3*len(used)>0
    for _ in range(500):
        v,w=rng.choices(tuple(eventual),k=2)
        x=v+w
        for i,m in enumerate([H,A,B,B]):
            assert x%m==eventual[v][i]+eventual[w][i]
            x//=m
        assert x==eventual[v][-1]+eventual[w][-1]
        out['sum_decodings']+=1
    out['all_k_term_progressions']+=len(actual)
    out['short_palettes']+=1

def main():
    out=Counter()
    rng=Random(147524)
    for k in [5,6,7,8,9,10,13,16,17]:
        for _ in range(3):
            graph(k,rng,out)
    print(json.dumps(dict(out),sort_keys=True,indent=2))

if __name__=='__main__':
    main()
