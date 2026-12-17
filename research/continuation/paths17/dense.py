from test import aps,graph,product
assert __debug__
for t in (6,8,10):
    M=2**t
    def enc(a):return 25*sum(v*10**i for i,v in enumerate(a))
    B=[enc(a) for a in product((0,2),repeat=t)]
    C=[enc((1,)+a) for a in product(range(3),repeat=t-1) if a.count(1)==t//2-1][:M]
    L=[tuple(x+i+j for i in range(3)) for x in C for j in (0,5)]
    U=set().union(*L)
    D={x+i for x in C for i in (2,6)}
    Y={x+i for x in C for i in (8,12)}|{x+i for x in B for i in (2,6)}
    assert len(U)==6*M and len(Y)==4*M and U.isdisjoint(Y)
    T=aps(U|Y)
    assert set(T)==set(L)|{a for a in T if Y.intersection(a) and D.intersection(a)}
    assert all(a in T for a in L)
    assert len(T)==M*2**(t//2)+6*M
    assert {tuple(a) for a in T if not Y.intersection(a)}==set(L)
    assert len({a for a in T if len(Y.intersection(a))==2})==M*2**(t//2)
    assert not aps((U-D)|Y)
    print(t,len(L),len(Y),len(T)-len(L))
