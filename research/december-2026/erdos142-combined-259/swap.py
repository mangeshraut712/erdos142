from verify import *
seed=(2,3,5,12,13,16,17)
assert not any(all(x+z!=2*y for x,y,z in combinations(B,3)) for B in combinations(range(19),9))
for x in (0,6):
    A=sorted((*seed,x))
    assert all(a+c!=2*b for a,b,c in combinations(A,3))
    residues=sorted(a%6 for a in A)
    clips=[sum(2*a+h>=38 for a in A) for h in (3,9,15)]
    I,X,F,*L=families(A,19,3,3)
    separate=[dp(f) for f in (I,X,*L)]
    assert separate==[5,5,4,3,3] and clips==[0,2,4] and residues==[0,0,1,2,3,4,5,5]
    pairs=[dp([e for e in F if e[0]!=t]) for t in [1,3,5]]
    allcost=dp(F)
    U=min(9,3+min(pairs),allcost)
    assert U==(8 if x==0 else 9)
    uncovered=[(t,W) for t,W in F if t!=1 and {2,12}.isdisjoint(W) and not {5,16}<=set(W)]
    assert uncovered==([] if x==0 else [(3,(5,6,13)),(5,(5,6,13))])
    print(A,residues,clips,separate,pairs,allcost,U,uncovered)
