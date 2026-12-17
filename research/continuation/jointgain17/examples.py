from check import *
for t in (6,8,10):
    W=10**t
    D=10*W
    s=2**t
    val=lambda a:sum(v*10**i for i,v in enumerate(a))
    B={val(a) for a in product((0,2),repeat=t)}
    C=[val((1,)+a) for a in product(range(3),repeat=t-1) if a.count(1)==t//2-1][:s]
    L=[(c,c+D,c+2*D) for c in C]
    U=set().union(*L)
    assert len(C)==s and set(ap(U))==set(L)
    for J in [(1,),(0,2),(0,)]:
        Y={x+j*D for j in J for x in B}
        assert not ap(Y) and Y.isdisjoint(U)
        M=[T for T in ap(U|Y) if Y.intersection(T)]
        assert all(len(set(T)&Y)==2 for T in M)
        pins=Counter(next(x for x in T if x in U) for T in M)
        if len(J)==1:
            assert set(pins)=={T[J[0]] for T in L}
            assert set(pins.values())=={2**(t//2-1)}
            assert not ap((U-set(pins))|Y)
        else:assert set(pins)==U
        print(t,J,len(M),len(pins),flush=True)
for h in range(1,6):
    A={sum(v*3**i for i,v in enumerate(a)) for a in product(range(2),repeat=h)}
    L=[tuple(25*a+i+j for j in range(3)) for a in A for i in (0,5)]
    Y={25*a+i for a in A for i in (8,12)}
    U=set().union(*L)
    assert set(ap(U))==set(L) and not ap(Y)
    M=matrix(L,Y)
    assert len(M)==4*len(A) and defect(M,len(L))==len(L)
    assert all(len(Y.intersection(T))<=1 for T in ap(U|Y))
    assert not ap((U-{25*a+i for a in A for i in (2,6)})|Y)
    print('overcharge',len(L))
