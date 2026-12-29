def moduli(n,k):
    q=3
    while q<2*n:
        yield q
        q+=2*(q//(32*k)+1)
def phases(q):
    return {i*q//4 for i in range(4)}
checks=0
for k in range(3,10):
    n=1024
    for q in moduli(n,k):
        for d in range(q,min(2*n,q+q//(16*k)+1),2):
            if (k-1)*d>=2*n: break
            for e in (0,1):
                for r in range(q):
                    s=next(s for s in phases(q) if e*((q-1)//2) <= (r+s)%q < e*((q-1)//2)+(q+1)//2-(k-1)*(d-q)//2)
                    for i in range(k):
                        x=r+(i*d+e)//2
                        f=x+s-(x+s)//q
                        assert f==r+s-(r+s)//q+i*((d-1)//2)
                    assert (d-1)//2 < q-1
                    checks+=1
print(checks,"word/phase tests")
