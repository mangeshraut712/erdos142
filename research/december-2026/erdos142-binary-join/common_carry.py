from itertools import permutations
tests=kept=created=0
for q in (5,7,11,13):
 for j in (1,3,5,7):
    for a in range(q):
        if (1-j*a)%q==0:continue
        for t in (1,3,5,2*j,-2*j):
            for x,y in permutations(range(q),2):
                z=2*y-x+t*q
                for c in range(q):
                    vals=[x,y,z]
                    phase=[(a*u+c)%q for u in vals]
                    images=[u+j*(c-r) for u,r in zip(vals,phase)]
                    assert len({v%q for v in images})==3
                    carry=(phase[0]+phase[2]-2*phase[1])//q
                    out=images[0]+images[2]-2*images[1]
                    assert out==(t-j*carry)*q and abs(carry)<=1
                    d=(a*(x-y))%q
                    d=min(d,q-d)
                    assert (carry==0)==(d<=phase[1]<q-d)
                    if abs(t)==2*j and carry*t>0:
                        assert abs(out)==j*q
                        created+=1
                    if carry==0:kept+=1
                    tests+=1
print(tests,'identities;',kept,'unchanged;',created,'transferred')
