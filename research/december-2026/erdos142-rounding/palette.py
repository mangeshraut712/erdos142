"""Compare all physical lifts to monochromatic edges on base representatives."""
from itertools import product, combinations
from random import Random
rng=Random(142)
q=11
T=3*q
colors=(0,1,3,4)
def edges(A,k,h):
    out=set()
    for tag,Z in [(0,A),(1,{2*x+i:v for x,v in A.items() for i in (0,h)})]:
        for x,y in combinations(sorted(Z),2):
            if tag and not (y-x)%2:continue
            P=[x+i*(y-x) for i in range(k)]
            if all(p in Z for p in P):
                out.add((tag,tuple(sorted(Z[p] for p in P))))
    return out
for k in range(3,7):
    tested=ordinary=mixed=0
    for _ in range(8):
        b=[(j-(j%2)*q)//2+q for j in range(k)]
        while len(b)<6:
            x=rng.randrange(T)
            if all((x-y)%q for y in b):b.append(x)
        base=edges(dict(zip(b,range(6))),k,q)
        for c in product(colors,repeat=6):
            keep={(t,e) for t,e in base if len({c[i] for i in e})==1}
            actual=edges({v+3*T*c[i]:i for i,v in enumerate(b)},k,q)
            assert actual==keep
            tested+=1
            ordinary+=sum(t==0 for t,e in actual)
            mixed+=sum(t==1 for t,e in actual)
    print(k,tested,ordinary,mixed)
