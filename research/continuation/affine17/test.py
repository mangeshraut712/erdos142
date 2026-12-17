from itertools import combinations,product
from fractions import Fraction as F
from collections import Counter
from math import prod,ceil

def edges(n,k):
    return [tuple(range(i,i+k*d,d)) for d in range(1,n) for i in range(n-(k-1)*d)]

def power(n):
    return [j for j in range(2,n+1) if all(j%p for p in range(2,j))]

def ranges():
    trials=0
    for k in range(3,6):
        r=[0]
        for n in range(1,14):
            E=edges(n,k)
            assert sorted(E)==[e for e in combinations(range(n),k) if len({y-x for x,y in zip(e,e[1:])})==1]
            r.append(max(m.bit_count() for m in range(1<<n) if not any(all(m>>x&1 for x in e) for e in E)))
            ps=power(n)
            ranks={p:sum(r[len(range(i,n,p))] for i in range(p)) for p in ps}
            for m in range(1<<n):
                es=[e for e in E if all((m>>x)&1 for x in e)]
                budget=1
                for p in ps:
                    ep=[e for e in es if not (e[1]-e[0])%p]
                    degree=Counter(x for e in ep for x in e)
                    for D in (1,2,3,6):
                        low=sum(all(degree[x]<D for x in e) for e in ep)
                        assert D*(m.bit_count()-ranks[p]-low)<=k*len(ep)
                    budget*=p**len(ep)
                assert budget<=n**len(es)
                trials+=1
    print('interval subsets',trials)

def digits():
    T=[0,1,3]
    A=[0,1,3]
    C=[0,1,3]
    L,D,H,J=11,9,7,4
    S=4*H*D*J
    n=L*(S+100)+4
    count=0
    for k in (3,4,5):
        for delta in range(D,2*D):
            for shift in [-S,-S+1,-4*H*D,0,95,100,S]:
                cols=[]
                for t,c,a in product(T,C,A):
                    d=D+(delta-D+t)%D
                    col=tuple(t+L*(shift+t+a+d*i+4*H*D*c) for i in range(H))
                    if 0<=col[0] and col[-1]<n: cols.append(col)
                B={x for col in cols for x in col}
                assert len(B)==len(cols)*H
                E={tuple(x+i*(y-x) for i in range(k)) for x in B for y in B if x<y
                   and all(x+i*(y-x) in B for i in range(2,k))}
                expected={tuple(col[j] for j in e) for col in cols for e in edges(H,k)}
                assert E==expected
                assert max(Counter(x for e in E for x in e).values(),default=0)<H
                count+=1
    print('tag and clipping cases',count)

def endpoints():
    count=0
    for n in range(5,35):
        for t in range(5):
            for q in range(1,5):
                for i in range(n):
                    m=len(range(i,n,q))
                    for d in (q,2*q):
                        col=3
                        cut=max(0,m-5*d*(col-1)//q)
                        actual=sum(x%5==t for x in range(i,i+cut*q,q))
                        brute=sum(all(x+5*d*j in range(i,n,q) for j in range(col)) for x in range(t,n,5))
                        assert actual==brute
                        count+=1
    print('boundary counts',count)
if __name__=='__main__':
    if not __debug__: raise ValueError()
    ranges()
    digits()
    endpoints()

def priority():
    from math import comb
    count=0
    for k in range(3,10):
        h=k-1
        f=F(1)
        for d in range(1,51):
            f*=F(h*d,h*d+1)
            assert f==sum(F((-1)**i*comb(d,i),h*i+1) for i in range(d+1))
            for rho in [F(1,2),F(2*k-2,2*k-1),F(99,100)]:
                assert f>rho-F(d,k)*rho**k
                if rho>=F(2*k-2,2*k-1):
                    assert f>=rho-d*(rho-F(h,k))
                count+=1
    print('priority cases',count)
if __name__=='__main__': priority()

def modular():
    tests=0
    for L in (32,37,64,97,101,257):
        for u,v in product(range(L//32),repeat=2):
            for x in range((L+3)//4,L//3+1):
                assert (2*u-v-x)%L and (2*x-u-v)%L
                tests+=1
    print('modular triples',tests)
if __name__=='__main__': modular()
