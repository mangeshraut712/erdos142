"""Independent exact checks of counts, powers, profile propagation and cutoffs."""
import itertools, json, re, math
from pressure import *
from pathlib import Path
def count(B,n,k=3):
    g=0
    for d in range(1,(n-1)//(k-1)+1):
        b=B
        for i in range(1,k):
            b &= B>>(i*d)
        g+=b.bit_count()
    return g
def mask(S):return sum(1<<i for i in S)
def rankrows():
    rows=[]
    for file in ('reach.log','double.log','ranks2','wideranks'):
        R=[0]
        for row in Path(file).read_text().splitlines():
            n,r,*v=map(int,row.split())
            if file.endswith('.log'):
                _,*sites=v;assert sites==sorted(set(sites));B=mask(sites)
            else:
                hi,lo,_=v;B=(hi<<64)|lo
            assert len(R)==n and R[-1]<=r<=R[-1]+1
            assert B.bit_length()<=n and B.bit_count()==r and not count(B,n)
            R.append(r)
        rows.append(R)
    for R in rows[1:]:
        m=min(len(rows[0]),len(R))
        assert R[:m]==rows[0][:m]
    n=min(len(rows[0]),len(rows[1]))-1
    assert n>=128 and min(map(len,rows))>=129
    print('rank searches, last completed lengths',*[len(v)-1 for v in rows],'; joint limit',n)
    return rows[0][:n+1]
def profiles(R):
    direct=[tuple(map(int,line.split())) for line in Path('direct.txt').read_text().splitlines()]
    assert [(k,n,m) for k,n,m,g in direct]==[(k,n,m) for k in range(3,8) for n in range(1,36) for m in range(n+1)]
    print('direct comparisons',len(direct))
    for k in range(3,8):
        T=data(k)
        assert list(T)==list(range(1,max(T)+1))
        tested=Counter()
        for kk,n,m,g in direct:
            if k==kk:assert T[n][m][0]==g
        for n,L in T.items():
            assert len(L)==n+1
            r=max(i for i,(e,_) in enumerate(L) if not e)
            if k==3:assert r==R[n]
            E=L[n][0]
            for m,(e,B) in enumerate(L):
                assert B.bit_count()==m and B.bit_length()<=n and count(B,n,k)==e
                tested['cells']+=1
                if r<m<n:
                    tested['interior']+=1
                    assert e*(n-r)**k>E*(m-r)**k
                if k==3 and 7*(n-m)+3<=n:
                    h=n-m
                    z=((1<<h)-1)<<(m//2)
                    assert e==count(((1<<n)-1)^z,n)
                    tested['central']+=1
            if n<=r:continue
            # Anchor grid a=r,r+1/3,r+2/3. Compare against every
            # competing size using products of integers only.
            for offset,D in itertools.product(range(3),(2,3,4,5,8,13,24)):
                a=3*r+offset
                g,m=min((Q(L[m][0],(3*m-a)**D),m) for m in range(r+1,n+1))
                for i,(e,B) in enumerate(L):
                    if 3*i<=a or g*(3*i-a)**D!=e:continue
                    x=3*i-a
                    for j,(f,_) in enumerate(L):
                        assert e*max(0,3*j-a)**D<=f*x**D
                        assert 3*D*e*(j-i)<=x*(f-e)
                        if j!=i:assert 3*D*e*(j-i)<x*(f-e)
                    tested['contacts']+=1
                    tested['proper']+=i<n
        print('k, limit, checks',k,max(T),dict(tested))
def concrete(R):
    src=Path('src/Price.antt').read_text()
    for n,H,s,t,c,name in [(8,[2,5],4,1,22,'high8'),(8,[2,5],32,27,138,'low8'),
                   (19,[8,9],14,1,189,'high19'),(19,[6,7,8,9,10,14],112,27,1078,'low19')]:
        B=((1<<n)-1)^mask(H)
        e=count(B,n);assert (n-len(H))*s-e*t==c
        G=[g for g in intervals(n,3) if g&B==g]
        assert len(G)==e
        f=src.split('pub '+name+' :')[1].split('\n'+name+' ')[0]
        F=[(int(i),int(j),int(k),int(l)) for i,j,k,l in re.findall(r'u(\d+) \+ u(\d+) \+ u(\d+) ≤ 2 \+ l(\d+)',f)]
        assert [mask((i,j,k)) for i,j,k,l in F]==intervals(n,3)
        assert [l for i,j,k,l in F]==list(range(len(F)))
        assert [int(i) for i in re.findall(r'u(\d+) ≤ 1 →',f)]==list(range(n))
        assert f.endswith(f'{s} * ('+' + '.join(f'u{i}' for i in range(n))+f') ≤ {c} + {t} * ('+' + '.join(f'l{i}' for i in range(len(F)))+')')
        if name=='high19':
            assert max(sum((g>>i)&1 for g in G) for i in range(n))==13
            assert Q(217,4)>Q(686,13)
            assert any((N,m,A,v,vv)==(19,17,B,14,Q(217,4)) for N,m,A,G,v,q,vv,u in gen(3,19))
    assert [e for e,_ in data(3)[8]][4:]==[0,1,2,6,12]
    assert 2*3**4<=4**4 and 2*5**4<=6*4**4 and 2*3**4>6*2**4
    assert R[81]==22
    G=intervals(81,3)
    degree=[sum((g>>i)&1 for g in G) for i in range(81)]
    assert degree[40]==80 and max(degree[:40]+degree[41:])<=78
    assert len(G)==1600 and 1520*59**3<1600*58**3
    assert count(((1<<44)-1)^mask(range(16,28)),44)==120
    assert count(((1<<44)-1)^mask([*range(16,27),35]),44)==119
    y=Q(1,100);assert 1-4*y+5*y*y<(1-y)**4
    print('AnTT interval statements and examples at 8,19,44,81 verified')

# Verify the rational constants in the large finite interval argument.
def transfer(R):
    h=min(range(120,len(R)),key=lambda i: Q(R[i],i))
    a=Q(R[h],h)+Q(1,4000)
    for l,left,right in [(h,a,Q(3,5)),(21,Q(3,5),Q(4,5))]:
        rho=Q(R[l],l)
        b=math.ceil(max(x-rho*i for i,x in enumerate(R[:l])))
        p=(l-1)//2
        assert rho<left<right<1 and b>=1 and p>=1
        for t in (left,right):
            assert (t-rho)**2>max(b*b,p*b)*t**24
        print('stride',l,R[l],b,p,'range',left,right)
    assert Q(1)-Q(9,2)/5>Q(4,5)**24
    assert 16*Q(8,9)**24<1
    D=24
    K=Q(4,27)*(1-a)**2*(D+1)**2*Q(D+1,D-1)**(D-1)/a**(D-1)
    n=K.numerator//K.denominator
    f=lambda t:t**(D-1)*(1-t)**2
    z=Q(D-1,D+1)
    # Recompute by substituting the worst possible t into the unsimplified inequality.
    assert n*a**(D-1)*f(z)<=Q(16,27)*(1-a)**2<(n+1)*a**(D-1)*f(z)
    assert n>=10**16
    print('D=24 endpoint cutoff',n)
def dense():
    # Test each ordered-side inequality. Distances and displacements
    # are doubled, avoiding floating-point comparisons at the cutoff.
    tests=0
    for n in range(10,130):
        for h in range(1,(n-3)//7+1):
            M=2*(2*h-1)
            degree=[i//2+(n-1-i)//2+min(i,n-1-i) for i in range(n)]
            C=range((n-h)//2,(n-h)//2+h)
            d=sum(sorted(degree,reverse=True)[:h])
            assert sum(degree[i] for i in C)==d
            assert count(((1<<n)-1)^mask(C),n)==(n-1)**2//4-d+h*(h-1)
            u=[2*max(0,abs(2*i-n+1)-h-2) for i in range(n)]
            t=[(1 if 2*i>=n-1 else -1)*min(M,3*v//2) for i,v in enumerate(u)]
            for i,j in combinations(range(n),2):
                o=int(2*i<j)+int(2*j-i>=n)
                assert 3*M*M*o+2*t[i]*t[j]<=3*M*(u[i]+u[j])
                if i not in C and j in C:assert u[i]<=4*(degree[j]-degree[i])
                if j not in C and i in C:assert u[j]<=4*(degree[i]-degree[j])
                tests+=1
    print('central pair checks',tests)
if __name__=='__main__':
    R=rankrows()
    profiles(R)
    concrete(R)
    transfer(R)
    dense()

    examples=0
    for M in range(1,13):
        for T in range(1,10):
            k0=2*M*T
            E=(T-1)**2//4
            for A in range(1<<M):
                Y=sum(((1<<T)-1)<<(2*T*i) for i in range(M) if A>>i&1)
                assert Y.bit_length()<=k0 and Y.bit_count()==A.bit_count()*T
                assert count(Y,k0)==E*A.bit_count()+(T+2*E)*count(A,M)
                examples+=1
    print('product checks',examples)
