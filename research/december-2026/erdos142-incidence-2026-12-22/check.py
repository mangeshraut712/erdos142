"""Exact finite audits for the interval rank, hyperplanes, rounding and lifting."""
from itertools import product,combinations
from math import comb,prod
from fractions import Fraction as R
from pathlib import Path
from random import Random
import re

rng=Random(14237)
def pts(m):
    while m:
        i=m&-m
        yield i.bit_length()-1
        m^=i
def prog(n,k):
    return [sum(1<<(x+d*i) for i in range(k)) for x in range(n) for d in range(1,(n-1-x)//(k-1)+1)]
def inside(A,E):
    return [f for f in E if A&f==f]
def ordinary(v):
    return len(set(b-a for a,b in zip(v,v[1:])))==1
def es(n,k):
    E=prog(n,k)
    assert sorted(tuple(pts(f)) for f in E)==[v for v in combinations(range(n),k) if ordinary(v)]
    return E
def checkfinite():
    src=Path("src/Incidence.antt").read_text()
    for n,k,name,price,B in [(9,4,'nine',3,495),(10,3,'ten',2,871)]:
        E=es(n,k)
        if n==10:B=sum(1<<i for i in (0,1,2,5,6,8,9))
        text=src.split('pub '+name+' :')[1].split('\n'+name+' ')[0]
        found=[tuple(ord(x)-97 for x in a.split(' + ')) for a in re.findall(r'^   ([a-j](?: \+ [a-j])+) ≤ '+str(k-1)+r' \+ z\d+',text,re.M)]
        assert found==[tuple(pts(f)) for f in E]
        cnt=[len(inside(i,E)) for i in range(1<<n)]
        opt=max(price*i.bit_count()-e for i,e in enumerate(cnt))
        r=max(i.bit_count() for i,e in enumerate(cnt) if not e)
        rb=max(i.bit_count() for i,e in enumerate(cnt) if not e and i&B==i)
        assert price*B.bit_count()-cnt[B]==opt
        if n==9:
            assert (r,rb,opt)==(7,6,21)
            assert [i for i,c in enumerate(cnt) if i.bit_count()==8 and c<=3]==[B]
            for num,den in [(31,10),(4,1),(599,100)]:
                a=[num*i.bit_count()-e*den for i,e in enumerate(cnt)]
                assert [i for i,z in enumerate(a) if z==max(a)]==[B]
            assert cnt[sum(1<<i for i in (0,1,2,4,5,7,8))]==0
        else:
            assert (r,rb,opt)==(5,5,11)
            assert all(sum(i in {1,2,5} for i in pts(e))==2 for e in inside(B,E))
        print('indicator check',n,k,len(found),'masks',len(cnt),'r, internal, numerator',r,rb,opt)

def bip(n,edges,T):
    adj=[set() for i in range(n)]
    for f in edges:
        f=f&~T
        for i,j in combinations(pts(f),2):adj[i].add(j);adj[j].add(i)
    color={}
    for i in range(n):
        if i in color:continue
        color[i]=0;Q=[i]
        while Q:
            v=Q.pop()
            for j in adj[v]:
                if j not in color:color[j]=1-color[v];Q.append(j)
                elif color[j]==color[v]:return None
    return color
def rounding():
    cases=draws=external=repair=loss=actual=0
    for n in range(5,13):
        for k in (3,4,5):
            E=es(n,k);full=1<<n
            c=[len(inside(b,E)) for b in range(full)]
            r=max(b.bit_count() for b,e in enumerate(c) if not e)
            for H in (1,2,3,4,5,8):
                scores=[H*i.bit_count()-e for i,e in enumerate(c)]
                best=max(scores)
                for B,v in enumerate(scores):
                    if v!=best:continue
                    actual+=1
                    I=inside(B,E)
                    for run in range(7):
                        X=0
                        if run:
                            ext=list(pts((full-1)^B));rng.shuffle(ext)
                            for i in ext:
                                if rng.randrange(2) and not c[X|1<<i]:X|=1<<i
                        edges=[e&B for e in E if e&(B|X)==e]
                        assert all(edges)
                        D=80;g=2
                        y={i:rng.randrange(D//2+1) if run else 0 for i in pts(B)}
                        for f in edges:
                            t=max(0,D-sum(y[i] for i in pts(f)))
                            if t:
                                order=list(pts(f));rng.shuffle(order)
                                for a,i in enumerate(order):
                                    s=(t+len(order)-a-1)//(len(order)-a)
                                    y[i]+=s;t-=s
                        assert all(sum(y[i] for i in pts(f))>=D for f in edges)
                        slack=H*sum(y.values())-D*c[B]
                        load=sum((H-sum(f>>x&1 for f in I))*v for x,v in y.items())
                        over=sum(sum(y[x] for x in pts(f))-D for f in I)
                        assert slack==load+over and min(slack,load,over)>=0
                        near=sum(1<<x for x in y if y[x]>=D-k*g)
                        mid=sum(1<<x for x in y if g<=y[x]<D-k*g)
                        graph=[f&mid for f in edges if not f&near]
                        T=0
                        while True:
                            col=bip(n,graph,T)
                            if col!=None:break
                            i=max(pts(mid&~T),key=lambda x:sum((f>>x)&1 for f in graph))
                            T|=1<<i
                        removed=[]
                        for j in range(1,D+1):
                            A=T|near
                            for x in pts(mid):
                                if (j if col[x] else D+1-j)<=y[x]+k*g:A|=1<<x
                            assert all(f&A for f in edges)
                            assert not c[(B&~A)|X]
                            removed.append(A.bit_count())
                        assert sum(removed)<=sum(y.values())+B.bit_count()*k*g+D*T.bit_count()
                        assert D*(B.bit_count()+X.bit_count()-r)<=sum(y.values())+B.bit_count()*k*g+D*T.bit_count()
                        assert H*D*(B.bit_count()-r)<=slack + D*c[B] - H*D*X.bit_count()+H*(B.bit_count()*k*g+D*T.bit_count())
                        cases+=1;draws+=D;external+=bool(X);repair+=bool(T);loss+=best>H*r
    print('optimizer cases, covers, integer thresholds, exterior, graph deletions, excess covers',actual,cases,draws,external,repair,loss)

def dirs(q,h):
    return [(0,)*i+(1,)+v for i in range(h) for v in product(range(q),repeat=h-1-i)]
def dot(a,b,q):return sum(x*y for x,y in zip(a,b))%q
def fields():
    checked=ok=tuples=0
    for q,h in ((2,2),(3,2),(2,3)):
        V=list(product(range(q),repeat=h))
        D=dirs(q,h)
        assert len(D)==(q**h-1)//(q-1)
        for v in product(V,repeat=h+1):
            tuples+=1
            R=[[ (x-y)%q for x,y in zip(w,v[0])] for w in v[1:]]
            rank=len({tuple(sum(row[i]*z for z,row in zip(c,R))%q for i in range(h)) for c in V})
            if rank<q**h:continue
            ok+=1
            for x in range(h+1):
                visible=0
                for a in D:
                    parts=[dot(a,z,q) for z in v]
                    t=parts.pop(x)
                    visible+=len(set(parts))==1 and t not in parts
                assert visible==1
                checked+=1
    print('field tuples, independent, oriented directions',tuples,ok,checked)

def reveal():
    lifted=oriented=exposed=erased=raw_only=lost=projects=0
    for k,n,H,q in [(3,10,2,7),(3,14,5,11),(4,9,4,7),(4,12,6,7),(5,11,7,5)]:
        E=es(n,k);F=1<<n
        B=max(range(F),key=lambda b:H*b.bit_count()-len(inside(b,E)))
        I=inside(B,E)
        expected={(e,x) for e in I for x in pts(e)}
        assert expected
        D=dirs(q,k-1)
        seen=set();S=q+1
        # All subsets omitting a single auxiliary symbol, giving probability 1/S per bucket.
        for _ in range(10):
            v=[tuple(rng.randrange(q) for _ in range(k-1)) for x in range(n)]
            labels=[rng.randrange(S) for x in range(n)]
            for a in D:
                buckets=[dot(a,w,q) for w in v]
                for excluded in range(S):
                    raw=[0]*q
                    for x in pts(B):
                        if labels[x]!=excluded:raw[buckets[x]]|=1<<x
                    color=[]
                    for r in raw:
                        c=r
                        for e in inside(r,I):c&=~e
                        assert not inside(c,E)
                        color.append(c)
                        erased+=(r^c).bit_count()
                    assert sum(z.bit_count() for z in color)==sum(color).bit_count()
                    projects+=1
                    for i,w in enumerate(color):
                        for x in pts(w):
                            for j,y in enumerate(color):
                                if i==j:continue
                                candidates=inside(y|1<<x,E)
                                if len(candidates)>1:raw_only+=1
                                if len(candidates)==1:
                                    assert (candidates[0],x) in expected
                                    seen.add((candidates[0],x));exposed+=1
            lost+=len(expected-seen)
        assert seen==expected
        oriented+=len(expected);lifted+=1
    print('optimizer systems, lists, oriented recoveries, reports, erased points, ambiguous reports, cumulative misses',lifted,projects,oriented,exposed,erased,raw_only,lost)

def digitsets(d):
    return {sum(2*x*5**i for i,x in enumerate(b)) for b in product((0,1),repeat=d)}
def triple_count(A):
    return {(x,2*y-x,y) for x in A for y in A if x<y and 2*y-x in A}
def lift():
    digits=tuples=tested=passes=0
    for d in range(1,8):
        U=digitsets(d)
        z={x+y for x in U for y in U}
        assert {a-2*b for a in z for b in U}==set(range(1-5**d,5**d,2))
        assert not triple_count(U)
        digits+=len(z)*len(U)
    for d in (1,2,3):
        U=digitsets(d)
        l=(5**d-1)//4
        W={2*z for z in range(l+1)}
        assert U<=W
        for _ in range(2000):
            a=rng.randint(1,5)
            p,q,r=(rng.randrange(10*a*l) for i in range(3))
            def shift(A,x):return {x+a*v for v in A}
            u,v,w=(shift(U,x) for x in (p,q,r))
            if u&v or u&w or v&w or triple_count(u|v|w):continue
            A,B,C=(shift(W,x) for x in (p,q,r))
            assert not (A&B or A&C or B&C)
            for x,z,y in triple_count(A|B|C):
                assert any({x,y,z}<=S for S in (A,B,C))
            passes+=1
            tested+=len(A|B|C)**2
        tuples+=2000
    bad=None
    for p in range(1,60):
        U=digitsets(2)
        V={p+2*x for x in U}
        if U&V or triple_count(U|V):continue
        X=set(range(0,13,2))
        Y={p+2*x for x in X}
        T=triple_count(X|Y)-triple_count(X)-triple_count(Y)
        if X&Y or T:bad=(p,sorted(X&Y),sorted(T)[:1]);break
    print('signed sum tests, center triples, eligible, pairs, varying steps counterexample',digits,tuples,passes,tested,bad)

def cubes():
    total=edges=checked=0
    # Small version uses 6 masks, two complete factors, U of size 32.
    for t,d,H in [(2,5,6),(2,5,8),(4,8,16),(4,8,20),(4,8,22)]:
        masks=[x for x in range(1<<d) if x.bit_count()==t]
        pool=set(masks);group=[]
        for _ in range(H//3):
            a,b=next((x,y) for x in sorted(pool) for y in sorted(pool) if x<y and (x^y) in pool)
            group.append((a,b,a^b));pool.difference_update(group[-1])
        M=[c for g in group for c in g]+sorted(pool)[:H%3]
        assert len(M)==len(set(M))==H
        u={x:2*sum(5**i for i in pts(x)) for x in range(1<<d)}
        U=set(u.values())
        E={(u[x],u[x^a],(u[x]+u[x^a])//2) for x in u for a in M if u[x]<u[x^a]}
        L={z for x,y,z in E}
        assert len(L)*2**t==len(U)*H
        assert U.isdisjoint(L) and triple_count(U|L)==E
        deg=dict.fromkeys(U|L,0)
        for e in E:
            for x in e:deg[x]+=1
        assert {deg[x] for x in U}=={H}
        assert {deg[x] for x in L}=={2**(t-1)}
        for a,b,c in group:
            cosets={tuple(sorted([x,x^a,x^b,x^c])) for x in u}
            assert len(cosets)*4==len(u)
            assert all(all((i^j) in (a,b,c) for i,j in combinations(T,2)) for T in cosets)
        for _ in range(180):
            p=rng.random()
            keep={x for x in U if rng.random()<p}
            gone={z for x,y,z in E if x in keep and y in keep}
            assert len(U)+len(L)-(len(keep)+len(L)-len(gone))>=R(5,8)*len(U)
            checked+=1
        total+=len(U)+len(L);edges+=len(E)
    print('digit examples, vertices, edges, sampled covers',5,total,edges,checked)
    # Smaller full-mask example in dimension four. Three masks, graph splits
    # into four cliques. Enumerate all high-side choices with optimal low repair.
    t,d,H=2,4,3
    u=[2*sum(5**i for i in pts(x)) for x in range(16)]
    E={(u[x],u[x^a],(u[x]+u[x^a])//2) for x in range(16) for a in (3,5,6) if x<(x^a)}
    L={z for x,y,z in E}
    assert triple_count(set(u)|L)==E
    best=0
    for b in range(1<<16):
        S={u[x] for x in pts(b)}
        candidate=len(S)+len(L)-len({z for x,y,z in E if x in S and y in S})
        best=max(best,candidate)
    print('small cube, full high choices, rank, fractional prediction',1<<16,best,len(L)+8)
    assert best<len(L)+8

def cycles():
    def odd_cycle_length(A):
        ans=len(A)+1
        for x in range(len(A)):
            d={x:0};Q=[x]
            for v in Q:
                for w in pts(A[v]):
                    if w not in d:d[w]=d[v]+1;Q.append(w)
                    elif d[w]==d[v]:ans=min(ans,2*d[v]+1)
        return ans
    graphs=costly=0
    for n in range(3,7):
        E=[(1<<i)|(1<<j) for i,j in combinations(range(n),2)]
        for mask in range(1<<len(E)):
            F=[E[j] for j in pts(mask)]
            graph=[0]*n
            for f in F:
                for i in pts(f):graph[i]|=f^(1<<i)
            opt=min(T.bit_count() for T in range(1<<n) if bip(n,F,T)!=None)
            girth=odd_cycle_length(graph)
            assert (girth>n)==(opt==0)
            if opt:
                assert girth%2==1
                costly+=1
            graphs+=1
    print('simple graphs, positive odd-cycle transversal',graphs,costly)
def validate_lift_formula():
    for z in range(5):
        a,b,c=z//3,(z+1)%3//2,(4-z)//3
        assert {a,b,c}<={0,1} and a+b+2==z+2*c
    for d in range(1,6):
        v=digitsets(d)
        assert all(abs(x-y)<=5**d-1 for x in v for y in v)
    A=digitsets(2);B={9+2*x for x in A}
    assert not (A&B) and not triple_count(A|B)
    assert 6 not in A|B and 12 in A and 9 in B
    assert 6+12==2*9
if __name__=='__main__':
    checkfinite();rounding();fields();reveal();lift();cubes();cycles();validate_lift_formula()

def peeling():
    runs=nonempty=steps=0
    for n in range(5,13):
        for k in (3,4,5):
            E=es(n,k)
            c=[len(inside(b,E)) for b in range(1<<n)]
            rank=max(b.bit_count() for b,v in enumerate(c) if v==0)
            for H in (1,2,3,4,5,8):
                score=[b.bit_count()*H-v for b,v in enumerate(c)];best=max(score)
                for B in (b for b,v in enumerate(score) if v==best):
                    for u,v in ((1,10),(1,2),(3,4)):
                        for rule in range(2):
                            A=B
                            while A:
                                I=inside(A,E)
                                d={i:sum(e>>i&1 for e in I) for i in pts(A)}
                                high=[i for i in d if d[i]*v>=H*(v-u)]
                                if not high:break
                                x=sorted(high,key=lambda i:(d[i],i))[rule-1]
                                A^=1<<x
                                steps+=1
                            I=inside(A,E);J=0;m=0
                            for f in I[::1-2*rule]:
                                if not f&J:J|=f;m+=1
                            assert not inside(A&~J,E) and J.bit_count()==k*m
                            assert v*(best-H*rank+c[A])<=u*H*(B.bit_count()-A.bit_count())+v*H*k*m
                            runs+=1;nonempty+=int(m>0)
    print('peeling runs, positive residual matchings, individual removals',runs,nonempty,steps)
if __name__=='__main__':peeling()
