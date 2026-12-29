from itertools import combinations
def free(A):
    return all(2*y-x not in A for x,y in combinations(sorted(A),2))
for n in range(3,21):
    for g in range(n,0,-1):
        sets=[set(t) for t in combinations(range(n),g) if free(set(t))]
        if sets:break
    for A,B in combinations(sets,2):
        C=A&B
        U=A|B
        F=[S for S in sets if C<=S<=U]
        for t in combinations(sorted(U-C),3):
            if all(S.intersection(t) for S in F) and all(any(not S.intersection(u) for S in F) for u in combinations(t,2)):
                print(n,g,sorted(A),sorted(B),t,[sorted(S) for S in F])
                quit()
