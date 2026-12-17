"""Finite checks for selected steps, graph tags, and affine intercept laws."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, gcd, prod
import json


def inc_cuts(n,G):
    for s in range(1,n//2+1):
        for A in combinations(range(n),s):
            S=set(A)
            yield S,sum((x in S)!=(x+h in S) for h in G for x in range(n-h))


def cut_test(out):
    n=8
    G=(1,2)
    possible=[{x,x+h,x+2*h} for h in G for x in range(n-2*h)]
    for mask in range(1<<len(possible)):
        E=[e for i,e in enumerate(possible) if mask>>i&1]
        out['subfamilies']+=1
        def crosses(S,E):return sum(bool(e&S and e-S) for e in E)
        if not all(2*crosses(S,E)>=len(S) for S,_ in inc_cuts(n,G) if 2<=len(S)<=4):continue
        out['robust_families']+=1
        removed=[frozenset()]
        for U in removed:
            assert len(U)<2
            V=set(range(n))-U
            F=[e for e in E if not e&U]
            for s in (1,2):
                for A in combinations(V,s):
                    S=set(A)
                    if 2*crosses(S,F)<s:removed.append(U|frozenset(S))
            out['peeling_states']+=1
    for n in range(6,14):
        for k in range(3,min(n//2+1,6)):
            G=tuple(range(1,n//(2*(k-1))+1))
            for S,_ in inc_cuts(n,G):
                wrong=sum(x+h in S for h in G for x in S)
                c=sum(bool(S&Y and Y-S)
                      for h in G for x in range(n-(k-1)*h)
                      for Y in [{x+i*h for i in range(k)}])
                assert 2*c>=len(G)*len(S)-2*wrong
                out['endpoint_counts']+=1


def parts(V,T):
    unseen=set(V); parts=[]
    while unseen:
        u=unseen.pop()
        q=[u]
        for a in q:
            U={v for v in unseen if v-a in T}
            unseen-=U;q+=list(U)
        parts.append(set(q))
    return parts


def test_tag(n,G,f,eps,out):
    dh={h:tuple(f[x+h]-f[x] for x in range(n-h)) for h in G}
    V={h:set(dh[h]) for h in G}
    R=max(map(len,V.values()))
    dif={h:{u-v for u,v in product(V[h], repeat=2)} for h in G}
    T=set(); steps=0
    def errors(T):
        return sum(len(parts(W,T))-1 for W in V.values())
    while errors(T)>eps*len(G)/4:
        cur=errors(T)
        for h in G:
            C=parts(V[h],T)
            if len(C)==1:continue
            for W in C:
                tested=set()
                for g in G:
                    for x in range(n-h-g):
                        l=dh[h][x]; r=dh[h][x+g]
                        if (l in W)!=(r in W):
                            assert r-l==dh[g][x+h]-dh[g][x] in dif[g]
                            tested.add(g)
                assert 2*len(tested)>=eps*len(G)
                out['component_cuts']+=1
        choices=[T|dif[g] for g in G]
        assert sum(map(errors,choices))<=len(G)*(1-eps/4)*cur
        T=min(choices,key=errors);steps+=1
        assert errors(T)<cur
    successful=[g for g in G if len(parts(V[g],T))==1]
    D=set().union(*(dif[g] for g in successful))
    assert all(len(parts(W,D))==1 for W in V.values())
    # Test the integer word representation by a shortest-path expansion.
    words={0}; remaining=set().union(*dif.values())
    for _ in range((R-1)**2):
        if remaining<=words:break
        words.update({u+t for u in words for t in T})
    assert remaining<=words
    out['tag_functions']+=1
    out['tag_selections']+=steps
    for z in range(1,(n-1)//2+1):
        for x in range(n-2*z):
            tree={x:None};q=[x]
            for a in q:
                for h in G:
                    for b in (a-h,a+h):
                        if 0<=b<n-z and b not in tree:
                            tree[b]=a;q.append(b)
            v=x+z; total=0
            while tree[v] is not None:
                w=tree[v];h=abs(w-v)
                delta=f[v+z]-f[v]-f[w+z]+f[w]
                assert delta in dif[h]
                total+=delta;v=w
            assert total==f[x+2*z]-2*f[x+z]+f[x]
            out['transported_differences']+=1


def tag_test(out):
    for n,G,Fset in [(8,(1,2),product(range(3),repeat=7)),
                     (12,(1,2,3),product(range(2),repeat=11))]:
        eps=min(F(v,len(G)*len(S)) for j in range(n//2,n+1)
                for S,v in inc_cuts(j,G))
        assert eps>0
        for f in Fset:test_tag(n,G,(0,)+f,eps,out)


def conv(a,b,p):
    out=Counter()
    for x,y in product(a,b):out[(x+y)%p]+=a[x]*b[y]
    return out


def support_add(A,B,p):
    return {(x+y)%p for x in A for y in B}


def norm(a):
    return F(sum(v*v for v in a.values()),sum(a.values())**2)


def moments(out):
    p=7
    for wt in product(range(3),repeat=p):
        if not any(wt):continue
        X=Counter({i:w for i,w in enumerate(wt) if w})
        Y=Counter({0:1})
        Z=conv(X,X,p)
        # E exp(U-W)<=1 tested directly.
        assert sum(X[y]*Z[(x+y)%p] for x in X for y in X)<=sum(X.values())**3
        out['entropy_tilt_tests']+=1
        for t in range(1,5):
            Y=conv(Y,X,p)
            for B in [(1,), (1,2), (1,2,5), (2,3,4,6)]:
                V=Counter({0:1})
                for b in B:V=conv(V,Counter({b*x%p:v for x,v in Y.items()}),p)
                assert norm(Y)**len(B)<=norm(V)
                out['joint_collisions']+=1
            for s in [{0,1,2},{1,2,3,4,5,6},{0,3,6}]:
                A={0}
                for _ in range(t):A=support_add(A,s,p)
                assert F(sum(X[x] for x in s),sum(X.values()))**(2*t)<=len(A)*norm(Y)
                out['support_bounds']+=1
    for p in (5,7,11):
        for a,b in product(range(p),repeat=2):
            if not (a or b):continue
            for k in (3,4,5):
                C=[(b-a*i)%p for i in range(k)]
                if not all(C):continue
                for H in (1,2,3):
                    B=Counter({1:1})
                    for c in C:
                        B=Counter({u:sum(B[v] for h in range(1,H+1) for v in B
                                  if v*pow(c,h,p)%p==u) for u in range(1,p)})
                    assert sum(B.values())==H**k
                    for i,j in combinations(range(k),2):
                        r=C[j]*pow(C[i],-1,p)%p
                        assert H*sum(abs(B[q]-B[q*r%p]) for q in B)<=4*H**k
                        for x,d in product(range(p),repeat=2):
                            assert ((x+j*d)-r*(x+i*d)-(j-i)*(a*x+b*d)*pow(C[i],-1,p))%p==0
                            out['matched_phases']+=1


def main():
    out=Counter()
    cut_test(out)
    tag_test(out)
    moments(out)
    print(json.dumps(dict(out),indent=2,sort_keys=True))


if __name__=='__main__':main()

