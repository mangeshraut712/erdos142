"""Finite perturbation bounds for arbitrary source cells. No rank assumption."""
from itertools import product,combinations
from collections import defaultdict
from math import comb
from random import Random
rng=Random(142)
Q=600
n=5000
for R in (1,2,3):
    count=survive=0
    for _ in range(40):
        cells=[rng.sample(range(x,x+45,6),5) for x in (100,1100,3000)]
        data=defaultdict(list)
        for x,y,z in product(*cells):
            q=x+z-2*y
            assert Q<=q<2*Q and q%6==0
            # Move the last cell by one to make q coprime to 6.
            data[q+1].append((x,y,z+1))
        for q,rows in data.items():
            A=set(cells[0]+cells[1]+[z+1 for z in cells[2]])|{x+q for x in cells[0]}
            assert len(rows)<=25
            conflicts={x:{y for y in A if y!=x and any(b*(x-y)%q==0 for b in range(1,R+1))} for x in A}
            assert max(map(len,conflicts.values()))<=R*(R+1)*n/Q
            for row in rows:
                count+=1
                if any(y in conflicts[x] for x,y in combinations(row,2)):continue
                survive+=1
                N=set(row).union(*(conflicts[x] for x in row))
                assert comb(len(N),3)<=(3*(1+R*(R+1)*n/Q))**3
                Y={2*x+i:x for x in row for i in (0,q)}
                x,y,z=row
                assert 2*x+2*z==2*(2*y+q) and len(Y)==6
    print(R,count,survive)
