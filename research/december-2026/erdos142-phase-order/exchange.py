"""Finite switching count, with actual repeated sites and residue conflicts."""
from collections import Counter,defaultdict
from random import Random
rng=Random(142)
for t in (1,3,5):
    A=set(range(701))
    lists={}
    for q in range(17,60,2):
        rows=[]
        used=set()
        order=list(A)
        rng.shuffle(order)
        for y in order:
            if y in used:continue
            for x in order:
                z=t*q+2*y-x
                if z in A and len({x,y,z})==3 and not used.intersection((x,y,z)):
                    rows.append((x,y,z))
                    used.update((x,y,z))
                    break
            if len(rows)==45:break
        if t==3:
            j=(q-17)//2
            rows=[(y+160+10*t*(j//5),y,y-160+t*(17+2*(j%5))) for y in range(200,245)]
        assert len(set().union(*map(set,rows)))==135
        assert len(rows)==45
        lists[q]=rows
    J=len(lists)
    counts=Counter((y,u) for rows in lists.values() for x,y,z in rows for u in (x,z))
    for T in (1,3,5):
        groups=defaultdict(list)
        bad=0
        for q,rows in lists.items():
            for x,y,z in rows:
                if counts[y,z]>counts[y,x]: x,z=z,x
                if counts[y,z]>T:
                    bad+=1
                    continue
                groups[2*y-z].append((q,x,y,z))
        assert bad*T<=2*J*45*J**.5
        switched=Counter()
        paid=conflict=0
        for group in groups.values():
            for p,_,y,z in group:
                for q,x,_,_ in group:
                    assert x+z-2*y==t*q
                    switched[q,x,y,z]+=1
                    if {y,z}&{q,q+1}:paid+=1
                    if len({x%q,y%q,z%q})<3:conflict+=1
        assert max(switched.values(),default=0)<=T
        assert paid<=2*J*J # stationary sites cost up to 2 per ordered pair for a two-site mask
        print(t,T,bad,sum(switched.values()),max(switched.values(),default=0),conflict,paid)
