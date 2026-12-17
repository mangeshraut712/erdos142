"""Finite exact tests of shifted square equations and color-dependent APs."""
from collections import Counter,defaultdict
from itertools import product,combinations
from math import prod
from random import Random
import json

def plus(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def norm(x):return sum(t*t for t in x)
def scale(a,x):return tuple(a*t for t in x)
def add(x,y,i,l):return plus(scale(l-i,x),scale(i,y))

def coloring(T):
    col={}
    for x in range(-T,T+1):
        avoid={col[y] for y in range(-T,x) if 2*y-x in col and col[2*y-x]==col[y]}
        col[x]=next(i for i in range(1+len(avoid)) if i not in avoid)
    return col

def setup(q,r):
    A={x:(sum((2*q-1)**j*t for j,t in enumerate(x)),norm(x))
       for x in product(range(q),repeat=r)}
    colors=coloring(r*q*q)
    D=defaultdict(list)
    for x,z in product(A,repeat=2):D[(sub(z,x),colors[norm(z)-norm(x)])].append((x,z))
    return A,D

def caps(q,r,l,result):
    A,D=setup(q,r)
    weights={(x,y):prod(1+int(t==v) for t,v in zip(x,y)) for x,y in product(A,repeat=2)}
    cap=Counter()
    for x,y in product(A,repeat=2):cap[plus(A[x],A[y])]+=weights[x,y]
    max_cap=max(cap.values())
    for i in range(l+1):
        P={(x,z):add(A[x],A[z],i,l) for x,z in product(A,repeat=2)}
        source=lambda e:e[1] if l==i else e[0]
        total=Counter()
        for (w,c),(v,e) in product(D,repeat=2):
            obs={}
            for a,b in product(D[w,c],D[v,e]):
                s=plus(P[a],P[b])
                x,y=a[0],b[0]
                val=(plus(x,y),norm(plus(scale(l,sub(x,y)),scale(i,sub(w,v)))))
                assert s not in obs or obs[s]==val
                obs[s]=val
                assert s[0]==l*(A[x][0]+A[y][0])+i*(A[a[1]][0]-A[x][0]+A[b[1]][0]-A[y][0])
                total[s]+=weights[source(a),source(b)]
                result['shifted_square_tests']+=1
        assert max(total.values())<=max_cap*len(A)**2
        assert sum(total.values())==sum(weights.values())*len(A)**2
        result['averaged_caps']+=len(total)

def same_shift(q,r,l,result):
    A,D=setup(q,r)
    for W,edges in D.items():
        tables=[{add(A[x],A[z],i,l):(x,z) for x,z in edges} for i in range(l+1)]
        assert all(len(tab)==len(edges) for tab in tables)
        for a,b in product(edges,repeat=2):
            first=add(A[a[0]],A[a[1]],0,l)
            second=add(A[b[0]],A[b[1]],1,l)
            seq=[plus(first,scale(i,sub(second,first))) for i in range(l+1)]
            if all(point in tab for point,tab in zip(seq,tables)):
                assert len({tab[point] for point,tab in zip(seq,tables)})==1 and a==b
                result['intended_paths']+=1
            else: result['rejected_paths']+=1
        for tab in tables:
            for p,v in combinations(tab,2):
                assert sub(scale(2,p),v) not in tab and sub(scale(2,v),p) not in tab
                result['same_header_tests']+=2
    pooled=defaultdict(list)
    for (w,c),edges in D.items():pooled[w].extend(edges)
    for w,edges in pooled.items():
        tables=[{add(A[x],A[z],i,l):(x,z) for x,z in edges} for i in range(l+1)]
        for a,b in combinations(edges,2):
            for x,y in [(a,b),(b,a)]:
                first=scale(l,A[x[0]])
                second=add(A[y[0]],A[y[1]],1,l)
                seq=[plus(first,scale(i,sub(second,first))) for i in range(l+1)]
                if all(point in tab for point,tab in zip(seq,tables)):
                    result['spurious_paths_without_color']+=1

def main():
    result=Counter()
    for l in range(2,7):
        caps(3,2,l,result)
        same_shift(4,2,l,result)
    same_shift(3,3,2,result)
    assert result['spurious_paths_without_color']>0
    print(json.dumps(dict(result),sort_keys=True,indent=2))

if __name__=='__main__':main()

