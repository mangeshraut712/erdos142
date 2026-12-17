from itertools import product,combinations
from functools import cache
from math import lcm,prod,comb
assert __debug__
@cache
def aps(n,k):
    return [(sum(1<<(i+j*d) for j in range(k)),d) for d in range(1,n//(k-1)+1) for i in range(n-(k-1)*d)]
for k in (3,4,5):
    N=19
    r=[0]*(N+1)
    M=[0]*(N+1)
    sets=[]
    E=aps(N,k)
    for b in range(1,1<<N):
        n=b.bit_length()
        inside=[(e,d) for e,d in E if b&e==e]
        if not inside:
            r[n]=max(r[n],b.bit_count())
        elif b.bit_count()==k*len(inside) and sum(e for e,d in inside)==b and all(e&f==0 for (e,d),(f,j) in combinations(inside,2)):
            sets.append((b,inside))
            M[n]=max(M[n],len(inside))
    flat=[]
    for n in range(1,N+1):
        M[n]=max(M[n-1],M[n])
        r[n]=max(r[n-1],r[n])
        assert (k-1)*M[n]<=r[n]
    for b,inside in sets:
        for n in range(b.bit_length(),N+1):
            for d in range(2,n+1):
                u=b.bit_count()-sum(step%d==0 for e,step in inside)
                assert u<=sum(r[len(range(i,n,d))] for i in range(d))
                for t in range(1,n):
                    assert u*t <= (n+d*t)*r[t]
                if d%2==0 and d<=n//2 and u==d*r[(n+d-1)//d]:
                    flat.append(((k-1)*len(inside),r[n],n,d,[x for x in range(n) if b>>x&1]))
    print(k,len(sets),r,M,'tight',len(flat),max(flat,key=lambda a:a[0]/a[1],default=None),flush=True)
for n in range(2,501):
    assert lcm(*range(1,n+1))%comb(2*(n//2),n//2)==0
# Count mixed progressions with copies, directly, including coincident images.
for k in (3,4,5):
    n=7
    E=aps(n,k)
    free=[b for b in range(1<<n) if all(b&e!=e for e,d in E)]
    count=0
    for b,c in product(free,repeat=2):
        u,v=b.bit_count(),c.bit_count()
        total=0
        for a in range(n):
            j=c<<a
            total+=(b&j).bit_count()
            for e,d in aps(n+a,k):
                if (b|j)&e==e:
                    total+=1<<((b&j&e).bit_count())
        assert total<=u*v+(6 if k==3 else 6*(k-2)*2**k)*u*v*(u+v)
        count+=1
    print('shift checks',k,count)
S={0,1,3,4,6,7}
assert [tuple(x for x in S if e>>x&1) for e,d in aps(8,3) if all(x in S for x in range(8) if e>>x&1)]==[(0,3,6),(1,4,7)]
def images(i):
    row=[x//2 for x in S if x%2==i]
    return {tuple(sorted(t+sign*x for x in row)) for sign in (1,-1) for t in range(-3,4) if all(0<=t+sign*x<4 for x in row)}
checks=0
for U,V in product(images(0),images(1)):
    forced={(x,x) for x in set(U)&set(V)}
    opts=[]
    for a in (0,1):
        for pattern in product([0,1],repeat=3):
            if all(x in (U,V)[i] for x,i in enumerate(pattern,a)):
                opts.append([(x,y) for x,i in enumerate(pattern,a) for y,j in enumerate(pattern,a) if i==0 and j==1])
    from itertools import permutations
    for assignment in product(*opts):
        assert any(set(zip(U,p))<=forced.union(assignment) for p in permutations(V))
        checks+=1
assert checks>0
print('perfect parity assignments',checks)
