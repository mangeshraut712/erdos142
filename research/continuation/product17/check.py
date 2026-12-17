from itertools import combinations
from fractions import Fraction as F
from collections import defaultdict

def exact(n,k):
    E=[tuple(range(a,a+k*d,d)) for d in range(1,n) for a in range(n-(k-1)*d)]
    assert E==sorted((c for c in combinations(range(n),k) if len({b-a for a,b in zip(c,c[1:])})==1),key=lambda c:(c[1]-c[0],c[0]))
    def bit(x,i): return (x>>i)&1
    def prod(a):
        v=F(1)
        for x in a: v*=x
        return v
    def energy(x): return sum(prod(bit(x,i) for i in e) for e in E)
    X=range(1<<n)
    # Dependent law, all positive. Reveal a prior mask, then a fresh fair mask.
    weight=[F(1,2**energy(x)) for x in X]
    m=sum(weight)
    def posterior(mask):
        out={}
        for y in {x&mask for x in X}:
            pool=[x for x in X if x&mask==y]
            out[y]=[sum(weight[x]*bit(x,i) for x in pool)/sum(weight[x] for x in pool) for i in range(n)]
        return out
    post=[posterior(mask) for mask in X]
    b=k*(k-1)//2
    D=max(sum(i in e for e in E) for i in range(n))
    for old in {0,1,(1<<n)-1}:
        diff=reg=inc=moment=0
        for x in X:
            p=post[old][x&old]
            G=[F(0)]*n
            for e in E:
                for j,i in enumerate(e):
                    G[i]+=prod(bit(x,l) for l in e[:j])*prod(p[l] for l in e[j+1:])
            gap=energy(x)-sum(prod(p[i] for i in e) for e in E)
            assert gap==sum((bit(x,i)-p[i])*G[i] for i in range(n))
            diff+=weight[x]*gap
            total=[F(0)]*n
            for mask in X:
                pp=post[old|mask][x&(old|mask)]
                g=[F(0)]*n
                for e in E:
                    for j,i in enumerate(e):
                        g[i]+=prod(2*bit(x&mask,l) for l in e[:j])*prod(p[l] for l in e[j+1:])
                for i in range(n):
                    total[i]+=g[i]
                    reg+=weight[x]*(pp[i]-p[i])*g[i]
                    inc+=weight[x]*(pp[i]-p[i])**2
                    moment+=weight[x]*g[i]**2
            assert total==[a*len(X) for a in G]
        assert reg==diff*len(X) and reg**2<=inc*moment
        assert moment<=m*len(X)*n*(D**2+D*(k-1)*b*2**(k-1))
    return len({0,1,(1<<n)-1})*len(X)**2

print("joint states",sum(exact(n,k) for n in range(1,7) for k in range(3,6)))

def inverse(y,b):
    if y<=0: return F(1)
    if y>=2*b: return F(0)
    j=int(y)
    return (1-(y-j)/2)/2**j

def slope_check():
    trials=0
    for b in (3,16,128,1024):
        L=(2*b-1).bit_length()
        for j in range(-3,2*b+2):
            for z in [F(0),F(1,3),F(3,4)]:
                y=j+z
                p=inverse(y,b)
                assert 0<=p<=1
                if 0<=y<2*b:
                    assert 2**j*p==1-z/2
                w=inverse(y+F(8,L),b)
                assert w<=p
                if y<=L and L+F(8,L)<2*b: assert p-w<=F(8,L)*p
                if y>L: assert p<=F(1,2**L)
                trials+=1
    return trials

def lines(k,m,H):
    E=[[(j,(a+j*d)%m) for j in range(k)] for a in range(m) for d in range(H)]
    pairs=[p for e in E for p in combinations(e,2)]
    assert len(set(pairs))==len(pairs)
    from collections import Counter
    assert Counter(i for e in E for i in e)=={(j,x):H for j in range(k) for x in range(m)}
    if k*m<=15:
        assert max(H*mask.bit_count()-sum(all(mask>>(j*m+x)&1 for j,x in e) for e in E)
                   for mask in range(1<<(k*m)))==H*(k-1)*m
    # x=1/3. Exponentiate the strict product objective comparison.
    # k log(3) - (2k/3 + (2/3)^k)log(2) > (k-1)log(2).
    assert 3**(k*3**k)>2**((k-1)*3**k+2*k*3**(k-1)+2**k)
print('inverse cases',slope_check())
for k,m in [(3,5),(4,7),(5,11)]:
    for H in (1,m//2,m):
        lines(k,m,H)
print('finite field cases',9)
