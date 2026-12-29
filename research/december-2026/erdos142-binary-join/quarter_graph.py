from itertools import product
from quarter import free
def rules(E,F,O,P):
    X={o for o in O if not any(2*o+1-e in E or (e+o)%2==0 and (e+o)//2 in F for e in E)}
    Y={p for p in P if not any(2*p+1-f in F or (f+p+1)%2==0 and (f+p+1)//2 in E for f in F)}
    return (O==X and P==Y and
            not any(2*e-1-o in O for e in E for o in O) and
            not any(2*f-1-p in P for f in F for p in P) and
            not any(2*p+1-o in E or 2*o-p in F for o in O for p in P))
cases=0
for u in range(1,6):
    sets=[{i for i in range(u) if x>>i&1} for x in range(1<<u)]
    sets=list(filter(free,sets))
    for s in product(sets,repeat=4):
        assert rules(*s)==free({4*x+i for i,t in enumerate(s) for x in t})
        cases+=1
print(cases,'quarter tests passed')
