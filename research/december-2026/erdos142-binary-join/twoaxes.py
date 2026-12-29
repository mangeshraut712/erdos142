from collections import Counter
for r in (3,5,7,11,13,17,19,23,29,31):
    P=2*r
    B=4*r**4
    f=[sum(i**j*B**(j-1) for j in range(1,5)) for i in range(r)]
    b=[i+P*16*r*f[i] for i in range(r)]
    b+=[b[i]+r*(2*i+1) for i in range(r)]
    assert all(v%P==i for i,v in enumerate(b))
    counts=Counter()
    for x in range(P):
        for d in range(1,P):
            y,z=(x+d)%P,(x+2*d)%P
            l,rem=divmod(b[x]+b[z]-2*b[y],P)
            assert rem==0 and 0<abs(l)<P**20
            if d==r:
                assert abs(l)==2*(x%r)+1
            else:
                assert abs(l)>P
            counts[l]+=1
    assert max(counts.values())<=16
    print(r,sum(counts.values()),max(counts.values()))
