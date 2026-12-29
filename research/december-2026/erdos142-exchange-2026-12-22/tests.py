from pairs import *
from math import comb
from functools import lru_cache
def counter():
    for n,a,b,f,actual in [(10,667,869,[0,0,2,0,1,2,1,0],-2),(12,3471,3867,[3,0,1,0],44)]:
        V,s,W=graph(n,a,b)
        assert reverse(n,a)==b and quadratic(matrix(s,W),f)==actual
        costs=[]
        for mask in range(1<<n):
            j=mask.bit_count()
            g=sum(1 for i,u,v in combinations(bits(mask),3) if 2*u==i+v)
            if n==10:assert 3*j<=16+2*g
            else:assert j<=6+g and 4*j<=29+g and 8*j<=68+g and 4*g>=3*max(0,j-6)**2
            costs.append(g)
        if n==12:
            assert actual<3*sum(x*y for x,y in zip(f,s))**2
            assert costs[a]==costs[b]==3
        else:assert costs[a]==costs[b]==1
        for z in range(1<<len(V)):
            mask=sum(1<<V[i] for i in bits(z))
            d=quadratic(matrix(s,W),[(z>>i)&1 for i in range(len(V))])
            assert d==2*(costs[a^mask]+costs[b^mask]-costs[a]-costs[b])>=0
        print('witness',n,a,b,actual)
    # In [175], take the whole interval except site 0. Start at
    # arity three and prefer the greatest eligible index and site.
    # This deliberately reverses the required PRIORITY of arities.
    old=list(edges(175,(1<<175)-1));unseen=set(range(175));acc=0
    for i in range(174,127,-1):
        H=[f for f in old if set(f)<=unseen and i in f]
        assert len(H)==i//2>=64
        acc+=sum(0 in f for f in H)
        unseen.remove(i)
    assert acc==24>3+4+16
    print('reversed priority',acc,'allowed',23)
def deletion():
    # Independent exact walk in the 12-site contact. Use actual
    # transition probabilities rather than assuming a binomial model.
    n=12;full=(1<<n)-1
    E=[sum(1<<i for i in F) for F in edges(n,full)]
    graphlist=[[e for e in E if e&x==e] for x in range(full+1)]
    steps=targets=0
    for Y,h in enumerate(graphlist):
        j=Y.bit_count();slack=Q(7-j)+Q(len(h),3)
        if not 0<=slack<=1:continue
        targets+=1
        @lru_cache(None)
        def prob(W):
            nonlocal steps
            l=W.bit_count()-j
            if l<=2*slack:return Q(1)
            steps+=1
            D=Counter(v for f in graphlist[W] for v in bits(f) if not (1<<v)&Y)
            denom=3*len(graphlist[W])
            assert denom and Q(sum(D.values()),denom)>=Q(l,3*(8+l))
            val=sum(r*prob(W^(1<<v)) for v,r in D.items())/denom
            assert val*3**l*comb(l+8,l)>=1
            return val
        assert prob(full)>0
    print('deletion walk',targets,steps)

def verifyModel(M,D,v):
    # Compute the minimum at each cardinality from the proved
    # lower bounds, independently minimizing over all core sizes.
    assert v>=D and M%2==0 and 4*((D+v)**D-D**D)<=M*D**D
    q=[10**40]*(5*M+1)
    for a in range(3*M+1):
        g=max(0,a-2*M)
        for b in range(2*M+1):
            q[a+b]=min(q[a+b],g+M*max(0,b-M)//4)
    for j,g in enumerate(q):
        assert g*(D*M)**D>=M*max(0,D*M+(j-4*M)*v)**D
        assert v*j-g<=4*M*v-M
    assert max(i for i,x in enumerate(q) if not x)==3*M
    print('model bound',M,D,v,len(q))
def modelSmall(M):
    # Repeat one matching and append its second label too.
    E=[];p=M-1
    for part in (0,M):
        for b in range(M):
            z=b%p
            F=[(p,z)]+[((z+i)%p,(z-i)%p) for i in range(1,M//2)]
            assert sorted(x for pair in F for x in pair)==list(range(M))
            E.extend(tuple(sorted((part+x,part+y,M-part+b))) for x,y in F)
    assert len(set(E))==len(E)==M*M
    c=Counter(z for f in E for z in combinations(f,2))
    assert max(c.values())==2
    masks=[sum(1<<x for x in f) for f in E]
    for A in range(1<<(2*M)):
        u=A.bit_count()-M
        assert 4*sum((e&A)==e for e in masks)>=M*u
    print('mixed subsets',M,1<<(2*M))
def dyadic():
    # Every triple of 9 sites and every affine threshold orientation.
    count=0
    for x,y,z in combinations(range(9),3):
        if x+z!=2*y:continue
        for s in range(8):
            for a,b,c in __import__('itertools').product(range(5),repeat=3):
                f=(a,b,c);gain=loss=0
                old=(s==0 or s==7)
                for j in range(4):
                    q=s^sum(1<<i for i,u in enumerate(f) if u>j)
                    now=q==0 or q==7
                    loss+=old and not now;gain+=now and not old
                if old:assert loss==max(f)-min(f)
                else:
                    p=list(bits(s if s.bit_count()==1 else 7^s))[0]
                    u,v=sorted(f[i] for i in range(3) if i!=p)
                    assert gain==max(0,u-f[p],f[p]-v)
                count+=1
    print('thresholds',count)
if __name__=='__main__':
    counter();deletion();dyadic()
    for a in [4,6,8]:modelSmall(a)
    verifyModel(12,2,2);verifyModel(1024,8,8)

