from itertools import combinations,combinations_with_replacement
A=(0,2,3,8,9,11)
def free(a):
    return all(x+z!=2*y for x,y,z in combinations(a,3))
def family(a,h):
    return {frozenset((x,y,z)) for x,y,z in combinations_with_replacement(a,3)
            if any(abs(x+y+z-3*w)==h for w in (x,y,z))}
assert free(A)
assert not any(free(s) for s in combinations(range(12),7))
F=family(A,13)
assert len(F)==6 and all(len(e)==3 for e in F)
assert all(e&f for e,f in combinations(F,2))
assert all(any(not e.intersection(pair) for e in F) for pair in combinations(A,2))
print('r3(12)=6, height 13, matching 1, cover 3')
print(sorted(tuple(sorted(e)) for e in F))
for b in [A,(0,1,3,4,9,10,12)]:
    assert free(b)
    c=sorted(x+36*y for y in b for x in A)
    assert free(c)
    assert family(c,13)=={frozenset(x+36*y for x in e) for y in b for e in F}
    print(len(c),len(family(c,13)),len(b),3*len(b))
