from random import Random
rng=Random(142)
for D in (2,4,8,16,32,64,128):
    B=16*D**6
    b=[i+D*rng.randrange(B) for i in range(D)]
    T={}
    for i in range(D):
        for j in range(D):
            l=(2*j-i)%D
            if i==j or l<i:continue
            v=abs(b[i]+b[l]-2*b[j])
            assert v%D==0 and D*D<v//D<2*B
            T.setdefault(v//D,[]).append((i,j,l))
    assert len(T)==D*(D-1)//2
    assert all(len(w)==1 or (len(w)==2 and w[0][0]==w[1][1] and w[1][0]==w[0][1]) for w in T.values())
    assert len({a*t for a in range(1,D+1) for t in T})==len(T)*D
    print(D,len(T),'magnitudes verified')
