from itertools import product
def aps(S,k):
    return {(x,y-x) for x in S for y in S if y>x and all(x+i*(y-x) in S for i in range(2,k))}
for k in range(3,9):
    B=4*k+1
    U=[sum(v*B**i for i,v in enumerate(row)) for row in product(range(3),repeat=4) if sum(v*v for v in row)==5]
    m=len(U)
    C=8*k*B**4+1
    steps=[C+2*u for u in U]
    star={j*d for j in range(k) for d in steps}
    assert aps(star,k)=={(0,d) for d in steps}
    for center in (False,True):
        lo=star if center else {2*k*u+j for u in U for j in range(k)}
        # Place isolated padding far above the star.
        if center:
            T=4*(max(star)+2*max(U)+1)
            lo=lo|{T+2*u for u in U[1:]}
        assert len(lo)==k*m
        assert aps(lo,k)==({(0,d) for d in steps} if center else {(2*k*u,1) for u in U})
        assert sum(x%2 for x in lo)==m*(k//2)
    print(k,m,'passed')
