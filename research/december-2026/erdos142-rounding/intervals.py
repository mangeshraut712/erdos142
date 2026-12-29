"""Exact residual covers for the two interval switches in FA."""
from itertools import combinations
from random import Random

rng = Random(142)
widths = cases = tests = local = crossings = positive = 0
for d in (9, 15, 21):
    h = 3*d
    for _ in range(60 + (d == 9)):
        A = []
        for residue, target in ((0, 7), (1, 10), (2, 13)):
            pool = list(range(residue, 6*h, 3))
            rng.shuffle(pool)
            for v in pool:
                if any((v-u)%h == 0 for u in A):
                    continue
                if any(v in (2*x-z,2*z-x) or 2*v == x+z for x,z in combinations(A,2)):
                    continue
                A.append(v)
                if len(A) == target:
                    break
        if _ == 60:
            A = [h+3*v for v in (0,3,8,19,22,23,29,33,34)]
            assert len({v%h for v in A}) == len(A)
            assert all(x+z!=2*y for x,z in combinations(A,2) for y in A)
        B = sorted(v for v in A if v%3 == 0)
        odd = [(x,y,z) for x,z in combinations(sorted(A),2) for y in A
               if abs(x+z-2*y)==h]
        paid = {(y,int(x+z>2*y)) for x,y,z in odd}
        edges = [(x,z) for x,y,z in odd if {x,y,z} <= set(B)]
        even = [(x,y,z) for x,z in combinations(B,2) for y in B
                if abs(x+z-2*y)==2*h]
        subsets = [set(S) for k in range(len(B)+1) for S in combinations(B,k)]
        def cover(rows):
            return next(len(S) for S in subsets if all(S.intersection(row) for row in rows))
        def residual(s):
            return [(x,y,z) for x,y,z in even if s[x]==s[z]!=s[y]
                    and x+z-2*y==2*h*(2*s[y]-1)
                    and all((v,s[v]) not in paid for v in (x,y,z))]
        def cut(s):
            return sum(s[x]!=s[z] for x,z in edges)
        def flip(s):
            return {v:1-i for v,i in s.items()}
        D = max(cut(s)-cover(residual(s))-cover(residual(flip(s)))
                for S in subsets for s in [{v:int(v in S) for v in B}])
        if _ == 60:
            print('special case: edges',len(edges),'D',D)
        if _ == 60:
            assert len(edges)==8 and D==7
        n = 6*h
        for w in range(1,n+1):
            centers = {(y,i) for x,y,z in even for i in (int(x+z>2*y),)
                       if z-x<2*w and (z-x)%4==0 and (x-y)%2
                       and not paid.intersection({(y,i),(x,1-i),(z,1-i)})}
            demand = w*len(edges)+sum(max(0,z-x-w) for x,z in edges)
            assert w*len(centers)+(w+n-1)*D+4*len(B)*min(w,h)>=demand
            widths += 1
        cases += 1
        grid = sorted({0,6*h} | {v+i for v in B for i in (0,1)})
        for b,c in combinations(grid,2):
            tests += 1
            E = sum(int(b<=x<c)+int(b<=z<c) for x,z in edges)
            F = sum(x<b and z>=c for x,z in edges)
            region = lambda v: (v>=b)+(v>=c)
            J = {(y,i) for y in B for i in (0,1) if region(y)!=region(y+(2*i-1)*h)}
            cuts = []
            for j in (0,1):
                s = {v:int(v>=c) if not b<=v<c else (v+j)%2 for v in B}
                cuts.append(cut(s))
                K = 0
                for t in (s,flip(s)):
                    rows = []
                    for x,y,z in residual(t):
                        if (y,t[y]) in J:
                            crossings += 1
                            continue
                        assert b<=y<c and 2*b<=x+z<2*c
                        assert (z-x)%4==0 and (x-y)%2 and z-x<2*(c-b)
                        assert 2*b-c<=x<z<2*c-b
                        rows.append((x,y,z))
                        local += 1
                    K += cover(rows)
                assert K+len(J)+D>=cut(s)
                positive += cut(s)>D+len(J)
            assert sum(cuts)==E+2*F
print('sources',cases,'intervals',tests,'local row occurrences',local,
      'crossing occurrences',crossings,'positive demands',positive)
print('single-class width checks', widths)
