"""Ordinary arithmetic models with the same H-regular shadow and different costs."""
from itertools import combinations
from collections import Counter
from program import sites

def model(t,H,s,same=True):
    d=2*t;u=1<<d;c=(1<<(s+1))-2
    pool=[i for i in range(u) if i&1 and i.bit_count()==t and 2*(i&c).bit_count()==s]
    J=(H-2)//2
    assert H%2==0 and 2**(t-1)<=2*J and len(pool)>=H-2
    pairs=[(i,i^c) for i in pool if i<(i^c)][:J]
    good={i for pair in pairs for i in pair}
    good.add(min(i for i in range(u) if i&1 and i.bit_count()==t and i&c!=c and i not in good))
    masks=good|{c}
    assert len(masks)==H
    if same:
        pool=[i for i in range(u) if i&1 and i.bit_count()==t and
              all(((i>>l)&3) in (1,2) for l in range(1,t,2))]
        base=[(i,i^6) for i in pool if i<(i^6)][:J]
        basegood={i for b in base for i in b}
        basegood.add(min(set(pool)-basegood))
        def T(x):return x^(c^6) if x&2 else x
        pairs=[(T(i),T(j)) for i,j in base]
        good={T(i) for i in basegood}
        masks=good|{c}
        assert all(T(T(x))==x for x in range(u))
        assert all(T(i^a)==T(i)^T(a) and T(a) in masks for i in range(u) for a in basegood|{6})
        assert len(masks)==H and all(x.bit_count()==t and x&1 and x&c!=c for x in good)
    U=[sum(2*5**j for j in sites(i)) for i in range(u)]
    def mid(i,h):return (U[i]+U[i^h])//2
    E={(U[i],mid(i,h),U[i^h]) for i in range(u) for h in masks if i<(i^h)}
    P=set(U)|{y for x,y,z in E}
    assert len(E)==H*u//2
    assert {(x,y,2*y-x) for x in P for y in P if x<y and 2*y-x in P}==E
    pad={2*5**d+i for i in U[:u//4-u//(1<<s)]}
    Q=P|pad
    assert len(Q)==u+u//4+(H-1)*(u>>t)
    assert not any(2*y-x in Q for x in P for y in pad)
    assert not any(2*y-x in Q for x in pad for y in P if y>x)
    assert not any(2*y-x in Q for x in pad for y in pad if x<y)
    assert not any(2*y-x in pad for x in P for y in P if x<y)
    deg=Counter(i for e in E for i in e)
    assert all(deg[i]==H for i in U)
    assert all(deg[mid(i,h)]==1<<((s if h==c else t)-1) for i in range(u) for h in masks)
    cheap={v for i,v in enumerate(U) if i&1}|{mid(i,c) for i in range(u) if not i&1}
    assert len(cheap)==u//2+(u>>(s+1))
    assert all(not cheap.isdisjoint(e) for e in E)
    count=Counter(); blocks=[]
    for a,b in pairs:
        cliques={tuple(sorted([i,i^a,i^b,i^c])) for i in range(u)}
        assert 4*len(cliques)==u
        for v in cliques:
            if same:
                pairs4=list(combinations(v,2))
                support={U[i] for i in v}|{mid(i,i^j) for i,j in pairs4}
                labels={(i,j) for i,j in pairs4 if i^j!=c}
                assert len(labels)==4 and len(support)<=10
                x=v[0];y=x^a;z=x^b;h=x^c
                # Kx -> Dh -> Ky -> Dx and Dx -> Ky -> Dz -> Kx.
                assert all(tuple(sorted(p)) in labels for p in [(h,y),(x,y),(z,x)])
                assert h^x==c==y^z
                blocks.append((support,labels))
            for i,j in combinations(v,2):
                assert i^j in masks
                count[i,j]+=1
    assert len(count)==(2*J+1)*u//2 and all(v==(J if i^j==c else 1) for (i,j),v in count.items())
    if u==16:
        best=10**6
        for keep in range(1<<u):
            loss=u-keep.bit_count()
            if loss>=best:continue
            mids={mid(i,h) for i in sites(keep) for h in masks if i<(i^h) and keep>>(i^h)&1}
            best=min(best,loss+len(mids))
        assert best==len(cheap)
    # Check the two linear lower bounds on all possible counts below target.
    M=1<<(s-1);g=1<<(t-1)
    for a in range(len(cheap)) if u<=256 else []:
        for b in range(len(cheap)-a):
            h=len(cheap)-a-b-1
            assert (2*J*(u//2-a)>g*b or J*(5*u//4-2*a)>g*b+J*M*h)
    if same:
        assert len(blocks)==J*u//4
        assert max(Counter(v for S,_ in blocks for v in S).values())<=M*J
        assert len(set().union(*(L for _,L in blocks)))==4*len(blocks)
        target=(u+128*M-1)//(128*M)
        chosen=set()
        for _ in range(H):
            used=set();num=0
            for i,(S,L) in enumerate(blocks):
                if i not in chosen and S.isdisjoint(used):
                    chosen.add(i);used.update(S);num+=1
                    if num==target:break
            assert num==target
        assert len(chosen)==H*target
        print('disjoint families, cliques per family, distinct blocks',H,target,len(chosen))
    print('switch t,H,s, points, triples, deletions, excess',t,H,s,len(P),len(E),len(cheap),len(cheap)-u//2)
if __name__=='__main__':
    model(2,4,2,False)
    for t,H in [(4,10),(4,12),(6,64)]:
        for s in range(2,t+1,2):model(t,H,s)

