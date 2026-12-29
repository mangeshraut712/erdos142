from verify import *
C={0,1,6,13,14,17}
assert all(any(x+z==2*y for x,y,z in combinations(B,3)) for B in combinations(range(18),9))
def rec(F):
    if not F:return []
    return min(([r]+rec([e for e in F if r not in e]) for r in sorted(min(F,key=len))),key=len)
def aps(A):return [e for e in combinations(sorted(A),3) if e[0]+e[2]==2*e[1]]
U=C|{4,16,5,8}
print('constraints',aps(U))
for a,b in [(4,16),(5,8),(5,16),(4,8)]:
    A=C|{a,b}
    print(a,b,aps(A))
    if aps(A):continue
    I,X,F,*_=families(A,18,3,3)
    table=[dp([e for e in F if e[0] in T]) for j in range(1,4) for T in combinations([1,3,5],j)]
    cost=min(6,min(table[:3])+4,min(table[3:6])+2,table[-1])
    print('table',table,'cost',cost)
    if (a,b)==(5,16):
        selected=[e for e in F if e[0]!=1]
        print('hybrid',selected,rec(resources(selected)))
