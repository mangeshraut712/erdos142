from program import masks,sites
def candidates(B,X,E):
    R=[f&B for f in E if f&(B|X)==f]
    assert all(R)
    for A in masks(B):
        P=0
        for f in R:
            d=f&~A
            if not d:break
            if not d&(d-1):P|=d
        else:
            U=B&~(A|P)
            Q=tuple(sorted({f&U for f in R if not f&P}))
            assert all(g.bit_count()>=2 for g in Q)
            yield 2*A.bit_count()+U.bit_count(),A,U,P,Q
