from orient import maxima
from collections import Counter
cases=0
for n in range(4,29):
    rows=maxima(n)
    if any(0 not in A for A in rows):continue
    for w in range(1,n//4+1):
        for A in maxima(n-3*w):
            bill=Counter()
            for x in A:
                for y in A:
                    if y//w==2*(x//w)+2:
                        t=y-2*x
                        assert 1<=t<=3*w
                        assert y+t==2*(x+t)
                        bill[t]+=1
            for t,b in bill.items():
                S={x+t for x in A}
                assert all(2*len(S-set(B))>=b for B in rows)
                cases+=1
print(cases,'endpoint counts passed')
