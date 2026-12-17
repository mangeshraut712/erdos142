from itertools import combinations
from collections import Counter
from math import prod
from fractions import Fraction as F

def test(n,k):
    E=[(sum(1<<(x+i*d) for i in range(k)),d) for d in range(1,n) for x in range(n-(k-1)*d)]
    assert len(E)==sum(len({b-a for a,b in zip(c,c[1:])})==1 for c in combinations(range(n),k))
    edges=lambda m:[(e,d) for e,d in E if e&m==e]
    num=[len(edges(m)) for m in range(1<<n)]
    sizes=[m.bit_count() for m in range(1<<n)]
    examples=[]
    results=Counter()
    for t in range(2,6):
        opt=max((t*x-y,-x) for x,y in zip(sizes,num))
        sols=[i for i,(x,y) in enumerate(zip(sizes,num)) if (t*x-y,-x)==opt]
        den={m:Counter(d for e,d in edges(m)) for m in sols}
        for M in (2,3):
            penalty=lambda m:sum(max(0,x-M+1) for x in den[m].values())
            best=min(map(penalty,sols))
            for m in sols:
                if penalty(m)>best: continue
                results['optimizers']+=1
                internal=edges(m)
                for i in range(n):
                    if (m>>i)&1:
                        assert sum(e>>i&1 for e,d in internal)<t
                        continue
                    link=[(e,d) for e,d in edges(m|1<<i) if e>>i&1]
                    assert len(link)>=t
                    if t==2 and len(link)==2:
                        active=[[ (j,e) for e,d in internal for j in range(n) if (e&l)>>j&1] for l,_ in link]
                        if all(active):
                            results['double']+=1
                            assert len({e for row in active for _,e in row})==1
                            assert set(active[0]).isdisjoint(active[1])
                    for j in range(n):
                        if not m>>j&1: continue
                        w=m^(1<<i)^(1<<j)
                        lost=[d for e,d in internal if e>>j&1]
                        gain=[d for e,d in link if not e>>j&1]
                        assert len(lost)<=len(gain)
                        if len(lost)!=len(gain): continue
                        results['ties']+=1
                        if not any(den[m][d]>=M for d in lost): continue
                        results['popular']+=1
                        assert any(den[w][d]>=M for d in gain)
                        if not any(den[m][d]>=M for d in gain):
                            results['pre_fails']+=1
                            if not examples: examples.append((n,k,t,M,m,i,j,dict(den[m]),dict(den[w])))
    return results,examples

def scalars():
    tests=0
    for k in range(3,10):
        f=F(k-1,k)
        for i in range(1,51):
            l=F(k-1,2*k-1)+(1-F(k-1,2*k-1))*i/50
            r2=(1-l)*f**2+l
            h=F(1)
            for d in range(41):
                if d: h*=F((k-1)*d,(k-1)*d+1)
                assert h>=f+l*(1-f-F(d,k))
                assert h>=1-F(d,k)
                for j in range(11):
                    K=1+F(j,10*(k-1))
                    rhs=(1-l)*f+l+((1-l)*(1-K*f)**2+l*(K-1)**2)/(2*K)
                    assert rhs==(1/K+K*r2)/2 and rhs**2>=r2
                    tests+=1
    return tests
if __name__=='__main__':
    if not __debug__: raise RuntimeError('assertions disabled')
    counts=Counter()
    examples=[]
    for n in range(2,16):
        for k in range(3,6):
            x,y=test(n,k)
            counts.update(x);examples+=y
    print('summary',counts,'first shortcut failure',examples[:1])
    print('rational checks',scalars())
