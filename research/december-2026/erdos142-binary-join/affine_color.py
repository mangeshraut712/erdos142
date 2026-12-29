from itertools import product
def test(base,r,b):
    def vals(h):
        return {sum(a*c for a,c in zip(base,u)) for u in product(range(-h,h+1),repeat=len(base))}
    V=vals(b)
    U=vals(b-2**(r+1))
    assert len(U)/len(V)>=1-2*len(base)*2**(r+1)/(2*b+1)
    count=0
    for x in (100003,1000006):
        def choices(v):
            return {s*(2**j)*v+t:s for j in range(r+1) for s in (1,-1) for t in V}
        X=choices(x)
        assert len(X)==2*(r+1)*len(V)
        for j in range(1,r):
            for s in (1,-1):
                for t in U:
                    val=s*2**j*x+t
                    for a in base:
                        assert val in choices_cache[2*a-x] and choices_cache[2*a-x][val]==-s
                        assert choices_cache[2*x-a][val]==s
                        if (x+a)%2==0:assert choices_cache[(x+a)//2][val]==s
                    count+=1
    return count
for base in ([1],[1,4],[3,17]):
    r=3;b=21
    V={sum(a*c for a,c in zip(base,u)) for u in product(range(-b,b+1),repeat=len(base))}
    choices_cache={v:{s*2**j*v+t:s for j in range(r+1) for s in (1,-1) for t in V} for x in (100003,1000006) for a in base for v in (2*a-x,2*x-a,(x+a)//2)}
    print(base,test(base,r,b))
