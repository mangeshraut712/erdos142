from fractions import Fraction as Q
from collections import Counter
from itertools import product
count=Counter()
def parts(N,q,j,right):
    n=(N+q-1)//q
    h=q//j*j
    rows=[]
    for base in range(0,h*n,j*n):
        rows.extend((range(base+r,base+j*n,j),True) for r in range(j))
    rows.extend((range(i*n,(i+1)*n),False) for i in range(h,q))
    assert len(rows)==q
    assert all(len(row)==n for row,_ in rows)
    ids=[None]*N
    for i,(row,stride) in enumerate(rows):
        for x in row:
            if right:x=q*n-1-x
            if x<N:
                assert ids[x] is None
                ids[x]=(i,stride)
    assert all(ids)
    return ids
witness=None
for N in range(3,36):
    for q in range(2,N+1):
        for j in range(2,q+1):
            A,B=(parts(N,q,j,r) for r in (False,True))
            count['partition_pairs']+=1
            for k in range(3,min(7,N)+1):
                for d in range(1,(N-1)//(k-1)+1):
                    for x in range(N-(k-1)*d):
                        flags=[a[x][1] for a in (A,B) if all(a[x+i*d]==a[x] for i in range(1,k))]
                        assert flags.count(False)<=1
                        assert not flags.count(True) or d%j==0
                        assert len(flags)<=1+(d%j==0)
                        count['edge_checks']+=1
                        if witness is None and d%j and flags:
                            witness=(N,q,j,k,x,d)
assert witness
print('Single partition can miss a nondivisible step (N,q,j,k,x,d)',witness)
for k in range(3,6):
    edges=[[]]
    profiles=[{0:0}]
    for N in range(1,15):
        masks=[(sum(1<<(N-1-i*d) for i in range(1,k)),d) for d in range(1,(N-1)//(k-1)+1)]
        edges+=[a+[d for mask,d in masks if mask&s==mask] for s,a in enumerate(edges)]
        profile={}
        for s,a in enumerate(edges):
            profile[s.bit_count()]=min(profile.get(s.bit_count(),10**6),len(a))
        profiles.append(profile)
        def score(n,t):
            return Q(max(m*t.numerator-e*t.denominator for m,e in profiles[n].items()),t.numerator)
        for v in (2,3,5,8):
            C=score(N,v)
            for s,a in enumerate(edges):
                if not a or v*s.bit_count()-len(a)!=v*C:continue
                count['optimizers']+=1
                d=Q(len(a),v)
                for q in range(2,N+1):
                    n=(N+q-1)//q
                    cv=q*score(n,v)
                    for j in range(2,q+1):
                        f=Q(q//j*j,q)
                        p=Q(sum(step%j==0 for step in a),len(a))
                        for t in (Q(1,2),Q(v),v*(1+p)/2,Q(3*v,2)):
                            ct=q*score(n,t)
                            assert ct>=C+d-v*d/t*((1+p)/2 if q%j else p)
                            assert (1-f)*cv+f*ct>=C+d/2-v*d/t*p
                            if t==v*(1+p)/2: assert ct>=C
                            count['price_tests']+=1
print(dict(count))
