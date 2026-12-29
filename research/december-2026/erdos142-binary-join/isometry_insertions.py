from itertools import product
n=6
U=set(range(n))
def edges(A):
    return sum(2*y-x in A for x in A for y in A if x<y)
sets=[{i for i in U if i in s} for s in [{i for i in U if mask>>i&1} for mask in range(1<<n)]]
es=list(map(edges,sets))
checks=0
for w in [1,2,4]:
    optimum=max(w*len(B)-e for B,e in zip(sets,es))
    val=[{y:max(0,w+e-edges(B|{y})) for y in U-B} for B,e in zip(sets,es)]
    for sign,t in product((-1,1),range(-n,2*n)):
        for i,B in enumerate(sets):
            for j,C in enumerate(sets):
                lhs=sum(val[i].get(sign*x+t,0) for x in C)+sum(val[j].get(sign*(x-t),0) for x in B)
                assert lhs<=optimum+es[i]+es[j]
                checks+=1
print(checks,'weighted inequalities on six sites')
