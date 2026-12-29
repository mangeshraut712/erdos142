from itertools import combinations
from collections import Counter
checks=words=shared=0
for q in (11,13,17,19):
    for k in range(3,10):
        for shift in range(q):
            Y={(i+shift)%q+q*((i+shift)//q) for i in range(q)}
            # Separate the parity classes in the source.
            Y={x//2 if x%2==0 else (x+3*q)//2 for x in Y}
            H=[q,3*q,5*q]
            cap=Counter()
            for x,z in combinations(sorted(Y),2):
                for y in Y:
                    if abs(x+z-2*y) in H:
                        cap[z-x]+=1
            bill=Counter()
            steps={}
            for h in H:
                Z={2*x+b for x in Y for b in (0,h)}
                for d in range(1,max(Z)+1,2):
                    for z in sorted(Z):
                        W={z+i*d for i in range(k)}
                        if not W<=Z: continue
                        Z-=W
                        words+=1
                        for a in range(1,(k+1)//2,2):
                            bill[a*d]+=k-2*a
                            steps.setdefault(a*d,set()).add(d)
            assert bill<=cap
            shared+=sum(len(s)>1 for s in steps.values())
            checks+=1
print(checks,words,shared)
# Two disjoint prescribed words give the same sampled stride.
q=k0=41
k=7
blocks=[(42,1),(52,3)]
Y={(p-q*(p%2))//2 for z,d in blocks for p in range(z,z+k*d,d)}
assert len({x%q for x in Y})==len(Y)==14
assert all(not all(x+i*d in Y for i in range(k)) for x in Y for d in range(1,max(Y)+1))
bill=Counter()
for z,d in blocks:
    for a in range(1,(k+1)//2,2):
        bill[a*d]+=k-2*a
cap=Counter(z-x for x,z in combinations(sorted(Y),2) for y in Y if abs(x+z-2*y)==q)
assert bill<=cap and bill[3]==6
print('shared stride 3',bill[3],cap[3])
