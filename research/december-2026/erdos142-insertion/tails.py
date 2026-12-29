"""Exact integer tail checks, both directions included by ordered enumeration."""
from itertools import combinations
from collections import Counter
from math import sqrt, fsum

def free(a):
    return all(2*y-x not in a for x,y in combinations(sorted(a),2))

cases = checks = positive = 0
for n in range(1,11):
    groups = [[set(x) for x in combinations(range(n),s) if free(set(x))]
              for s in range(1,n+1)]
    g = max(len(a) for group in groups for a in group)
    for group in groups:
        for c in group:
            d = g-len(c)
            for b in group:
                if c & b:
                    continue
                cases += 1
                sites = {x for x in b if free(c | {x})}
                u = len(sites)
                counts = Counter(z for x,y in combinations(sites,2) for z in c
                                 if not free({x,y,z}))
                a = sorted((counts[z] for z in c), reverse=True)
                if u>d:
                    positive += 1
                for j in range(len(c)+1):
                    assert u*u <= (d+j)*(u+2*sum(a[j:]))
                    checks += 1
                if d and u>d:
                    assert fsum(map(sqrt,a))+1e-10 >= u/sqrt(2)*fsum(
                        1/sqrt(i*(i+1)) for i in range(d,u))
print("ordered pairs",cases,"tail checks",checks,"u>d",positive)
