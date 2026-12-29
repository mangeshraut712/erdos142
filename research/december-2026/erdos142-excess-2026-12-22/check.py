"""Exact small checks, independent of AnTT. All estimates below use integers."""
from itertools import combinations,product
from math import gcd,factorial
from collections import Counter
from fractions import Fraction
from random import Random
from find import bits,mask,edges,totals,forms,hit
count=Counter()
def ordinary(v):
    return all(2*y==x+z for x,y,z in zip(v,v[1:],v[2:]))
def periods(n,k):
    return [p for p in range((3*n+3)//4,7*n//8+1) if gcd(p,factorial(k-1))==1]
def words(B,p,k,n):
    h=k-1
    # Use first two integer sites, then search by residue. Does not assume a
    # collision choice has already been made.
    for x,y in product(B,repeat=2):
        d=(y-x)%p
        if d==0 or h*min(d,p-d)>=n: continue
        options=[[z for z in B if (z-x-j*d)%p==0] for j in range(2,k)]
        for w in product(*options):
            v=(x,y)+w
            if v[0]<v[-1] and not ordinary(v):yield v
def rank_tests():
    for n,B,t in [(6,(0,1,2,4,5),3),(8,(0,1,2,3,5,6,7),4)]:
        V=edges(n,3)
        # Test all subsets, without using zeta counting.
        def present(S):return [v for v in V if set(v)<=set(S)]
        ranks=[(len(bits(x)),len(present(bits(x)))) for x in range(1<<n)]
        r=max(a for a,b in ranks if not b)
        R=max(t*a-b for a,b in ranks)
        assert r==4 and R==t*len(B)-len(present(B))>t*r
        old,z,num=forms(n,3,B,periods(n,3),r,True)
        assert old==present(B)
        if n==6:
            assert num==2 and len(old)==2
            assert all(hit({0},f)>=q[0] for f,q in z.items())
        if n==8:
            # Identity alone has exact optimum 5.
            F=set(range(6))-{3}
            isolated=set()
            for x in range(1<<n):
                if mask(B)&x!=x: continue
                loads={old.index(v) for v in present(bits(x))}
                assert len(loads & F)>=len(bits(x))-r
                if len(bits(x))==r+1 and len(loads)==1: isolated.update(loads)
            assert isolated==F and old[3]==(1,3,5)
            reps=B[:-1]
            back={(x+2)%7:x for x in reps}
            T=(0,2,3,5,7)
            assert all(x%7 in back for x in T)
            assert present(T)==[(3,5,7)]
            assert tuple(back[x%7] for x in present(T)[0])==old[3]
            assert all((i,) in z for i in range(6))
        print('rank comparison',n,'r',r,'price',t,'score numerator',R,'ordinary',len(old),'folded subsets incl. repeats',num)
def detailed(B,n,k,t,r,R):
    assert t*len(B)-sum(set(e)<=set(B) for e in edges(n,k))==R
    pairs={z for e in edges(n,k) if set(e)<=set(B) for z in combinations(e,2)}
    costs=[]
    for p in periods(n,k):
        # Unordered candidate subsets, enumerate their ordered modular words directly.
        allwrap=[]
        from itertools import permutations
        for v in permutations(B,k):
            if v[0]>=v[-1] or len({x%p for x in v})<k: continue
            a=(v[1]-v[0])%p
            if (k-1)*min(a,p-a)>=n or any((v[i]-v[i-1])%p!=a for i in range(2,k)):continue
            if not ordinary(v):allwrap.append(v)
        assert sorted(allwrap)==sorted(words(B,p,k,n))
        clean=[w for w in allwrap if not pairs.intersection(combinations(sorted(w),2))]
        best=min((t*(len(B)-j)+sum(set(v)<=set(S) for v in clean),S)
                 for j in range(len(B)+1) for S in combinations(B,j) if len({x%p for x in S})==j)
        costs.append(best[0])
        print('optimum',B,'period',p,'wraps',len(allwrap),'clean',len(clean),'cost and witness',best)
    return costs
def cut_tests():
    best=Fraction(-100); low=high=None
    for n in (*range(5,17),20):
      for k in ((3,) if n==20 else (3,4,5)):
        ps=periods(n,k)
        if not ps:continue
        E=edges(n,k)
        e=totals(n,E)
        sizes=[x.bit_count() for x in range(1<<n)]
        r=max(s for s,z in zip(sizes,e) if not z)
        # Check the graph-pair reconstruction bound, with a fixed
        # representative in each period. Then allow arbitrary choices.
        K=3 if k==3 else 3*k**4
        for t in ((1,2,3,4,5,7,9) if n==20 else (1,2,3,4,7,11,100)):
            score=[t*s-z for s,z in zip(sizes,e)];R=max(score)
            if (n,k,t)==(20,3,3): assert (r,R)==(9,28)
            for x,Q in enumerate(score):
                if Q!=R:continue
                B=bits(x);m=len(B)
                G={pair for v in E if mask(v)&x==mask(v) for pair in combinations(v,2)}
                assert k*e[x]<=t*m and len(G)<=k*(k-1)*e[x]//2
                bad=0;delta=0;U=0
                pairload=Counter()
                for p in ps:
                    c=m-len({z%p for z in B})
                    V=list(words(B,p,k,n))
                    good=[];blocked=[]
                    for v in V:
                        A=set(combinations(sorted(v),2)) & G
                        (blocked if A else good).append(v)
                    # Brute force optimize over every collision-free site cut.
                    # Sites indexed locally to make transforms small.
                    map0={z:i for i,z in enumerate(B)}
                    def lift(f):return tuple(map0[z] for z in f)
                    gs=totals(m,map(lift,good));bs=totals(m,map(lift,blocked))
                    cs=totals(m,(lift((z,z+p)) for z in B if z+p in B))
                    d=t*m;chosen=0
                    for y in range(1<<m):
                        if cs[y]:continue
                        cost=t*(m-y.bit_count())+gs[y]
                        assert R*(n-p)<=n*(cost+bs[y])
                        if k==3:
                            assert 15*t*m*(n-p)+p*e[x]+n*gs[y] <= 15*n*cost+14*p*bs[y]
                            if n*cost<=t*m*(n-p):
                                assert e[x]<=14*bs[y]
                                if not e[x]:
                                    assert not gs[y] and n*(m-y.bit_count())==m*(n-p)
                            count['multiplier cuts']+=1
                        count['cuts']+=1
                        if cost<d or cost==d and bs[y]<bs[chosen]:d=cost;chosen=y
                    for v in blocked:
                        if mask(lift(v))&chosen==mask(lift(v)):
                            pairload.update(set(combinations(sorted(v),2)) & G)
                    bad+=bs[chosen]; U+=n-p; delta+=d
                    if R>t*r:
                        if not c: count['strict collision-free periods']+=1
                        if not c and d*n<=t*r*(n-p): count['strict favorable collision-free periods']+=1
                        obs=(n,k,t,B,p,r,d,R,e[x],c)
                        if d*n>t*r*(n-p) and high is None: high=obs
                        if d*n<=t*r*(n-p) and low is None: low=obs
                    count['period choices']+=1
                    if 16*t*c<=R:
                        for seq in (good,good[::-1]):
                            reps={b%p:b for b in B}
                            X=set(reps.values())
                            deg=Counter();f=0
                            for v in seq:
                                if set(v)<=X and all(deg[z]<t for z in v):
                                    deg.update(v);f+=1
                            lost=sum(set(v)<=X for v in blocked)
                            assert R<=16*(k*f+lost)
                            assert d<=t*c+k*f
                            if f:count['nonempty clean packings']+=1
                            count['clean packings']+=1
                assert max(pairload.values(),default=0)<=K*m
                assert bad<=K*m*len(G)
                L=K*(k*(k-1)//2)
                assert (U+n*L*m)*e[x]+n*delta>=t*m*U
                if R>t*r:
                    count['strict optimizers']+=1
                    z=Fraction(t*m*U-n*delta,U+n*L*m)-(m-r)
                    best=max(best,z)
                count['optimizers']+=1
                if len(ps)>1: count['multiple periods']+=1
    print('clean cuts',dict(count),'best lower bound minus m-r at strict optimizers',best)
    print('at or below free threshold',low,'above threshold',high)
if __name__=='__main__':
    rank_tests()
    cut_tests()
    assert detailed((0,1,2,5,6,11,13,14,18,19),20,3,3,9,28)==[12,10]
    assert detailed((0,1,3,4,9,10,12,13,18,19),20,3,3,9,28)[0]==6
