from itertools import combinations
def find(a):
    E=[frozenset(e) for e in combinations(a,3) if e[0]+e[2]==2*e[1]]
    def rec(F,U):
        v=set().union(*F)
        for p in combinations(v,2):
            if all(e.intersection(p) for e in F):break
        else:
            print(F);return True
        for e in U[:]:
            if not e.intersection(p):
                U.remove(e)
                if rec(F+[e],[f for f in U if f&e]):return True
    while E:
        e=E.pop()
        if rec([e],[f for f in E if f&e]):return True
for n in range(5,25):
    if find(range(n)):print(n);break
