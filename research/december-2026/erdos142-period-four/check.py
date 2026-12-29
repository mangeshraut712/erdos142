from collections import Counter
c=Counter()
for k in range(3,13):
 for q in range(1,22,2):
    for step in range(1,61):
        for start in range(4):
            E=[start+j*step for j in range(k)]
            def decode(y):
                j=(-y*pow(q,-1,4))%4
                return (y-j*q)//2,j
            if step%2 and (step+q)%4:E.reverse()
            D=E[1]-E[0]
            X,J=zip(*map(decode,E))
            assert all(x%2==j%2 for x,j in zip(X,J))
            if D%4==0:
                assert len(set(J))==1
                continue
            G=[y-x for x,y in zip(X,X[1:])]
            if len(set(G))==1:continue
            assert len(set(G))==2 and max(G)-min(G)==2*q
            assert len({j//2 for j in J})==2
            if k>=6:assert sum(a!=b for a,b in zip(G,G[1:]))>=2
            c['mixed']+=1
            if D%2==0:
                assert len({x%2 for x in X})==1
                assert {2*((x-x%2)//2)+q*(j//2) for x,j in zip(X,J)}=={(y-(2+q)*(X[0]%2))//2 for y in E}
            elif k>=7:
                i=J.index(0);x=X[i];a=(D-q)//2
                assert a%2 and X[i:i+4]==tuple(x+j*a for j in range(4))
                assert J[i:i+4]==(0,1,2,3)
                assert (i and X[i-1]==x-a-2*q) or (i+4<k and X[i+4]==x+4*a+2*q)
                c['blocks']+=1
print(c)
