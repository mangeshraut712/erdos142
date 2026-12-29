"""All progression tests use ordinary integer differences, not edited edges."""
from itertools import product, combinations
from fractions import Fraction as R
from math import prod, gcd, comb
from random import Random
rng=Random(142)
def geom(n,k):
    return [sum(1<<(a+t*d) for t in range(k)) for d in range(1,(n-1)//(k-1)+1) for a in range(n-(k-1)*d)]
def inside(A,E):
    return [f for f in E if A&f==f]
def links(B,E,i):
    return [f^(1<<i) for f in E if f>>i&1 and f&(B|1<<i)==f]
def pts(b):
    return [i for i in range(b.bit_length()) if b>>i&1]
def opt():
    cases=ties=above=0
    first=None
    for k in range(3,6):
        for n in range(5,14):
            E=geom(n,k)
            assert sorted(pts(e) for e in E)==[list(c) for c in combinations(range(n),k)
               if len(set(y-x for x,y in zip(c,c[1:])))==1]
            counts=[len(inside(b,E)) for b in range(1<<n)]
            r=max(b.bit_count() for b,e in enumerate(counts) if not e)
            for H in (1,2,3,5,9):
                scores=[H*b.bit_count()-e for b,e in enumerate(counts)]
                best=max(scores)
                for b,val in enumerate(scores):
                    if val!=best:continue
                    cases+=1
                    above+=val>H*r
                    d=[len(links(b,E,i)) for i in range(n)]
                    assert all((v<=H if b>>i&1 else v>=H) for i,v in enumerate(d))
                    assert sum(d[i] for i in pts(b))==k*counts[b]
                    if {bool(b>>i&1) for i,v in enumerate(d) if v==H}=={True,False}:
                        ties+=1
                        if not first:first=(k,n,H,pts(b),d,best,r)
    assert first
    print('exact maximizers, above-rank, mixed ties, first',cases,above,ties,first)
def noise():
    # v=1+j/16, beta=1/5, capped at j=16. Other prices are on a coarser grid..
    cases=weak=0
    weights=[4**j*5**(15-j) for j in range(16)]+[4**16]
    for k,n,H in [(3,6,1),(3,6,2),(4,6,1)]:
        E=geom(n,k)
        for i in range(n):
            F=[(b,pts(b),4*len(inside(b,E))) for b in range(1<<n)]
            for vs in product(range(4,9),repeat=n-1):
                prices=vs[:i]+(0,)+vs[i:]
                A=max((H*sum(prices[x] for x in p)-c,-b) for b,p,c in F if b>>i&1)
                B=max((H*sum(prices[x] for x in p)-c,-b) for b,p,c in F if not (b>>i&1))
                d=len(links(-A[1],E,i))
                chosen=small=0
                for j,w in enumerate(weights):
                    t=H*(16+j)
                    if (4*A[0]+t,A[1])>(4*B[0],B[1]):
                        chosen+=w
                        if t-16*d<=2*H:
                            assert 0<=4*A[0]+t-4*B[0]<=2*H
                            small+=w
                assert 5*small<=3*chosen+5*weights[-1]
                cases+=1
                weak+=small>0
    print('conditional price tables, weak sites',cases,weak)

def thin():
    # One color has probability 1/8. Two disjoint colors have joint
    # outcomes with integer masses 1,1,6 at each point.
    trials=colored=damaged=lost=0
    for n,k in [(7,3),(8,3),(8,4),(7,5)]:
        E=geom(n,k)
        for B in [(1<<n)-1,((1<<n)-1)^4]:
            H=max(1,(1+max(len(links(B,E,i)) for i in pts(B)))//2)
            h=k-1
            J=comb(k,2)
            L=[links(B,E,i)[:2*H] for i in range(n)]
            states={}
            for b in range(1<<n):
                if b&B!=b:continue
                gone=0
                for e in inside(b,E):gone|=e
                assert not inside(b^gone,E)
                states[b]=[(any(e&b==e for e in l),any(e&b==e and e&gone!=0 for e in l),
                      bool(links(b^gone,E,x))) for x,l in enumerate(L)]
            total=8**B.bit_count()
            for x,l in enumerate(L):
                data={b:t[x] for b,t in states.items()}
                raw,damage,kept=[sum(7**(B.bit_count()-b.bit_count()) for b,t in data.items() if t[j]) for j in range(3)]
                assert raw-damage<=kept
                target=R(len(l),8**h)
                assert target*(1-R(2*H,8**h)-R(h*J,8))<=R(raw,total)<=target
                assert R(damage,total)<=target*(R(2*h*H,8**h)+R(h*h*J,8))
                both=[0,0]
                for a,t in data.items():
                    b=B^a
                    while True:
                        w=6**((B^a^b).bit_count())
                        for j in range(2):
                            if t[j] and data[b][j]:both[j]+=w
                        colored+=1
                        if not b:break
                        b=(b-1)&(B^a)
                assert both[0]*total<=raw**2 and both[1]*total<=damage**2
                trials+=1
                damaged+=damage>0
                lost+=kept<raw
    print('thinning tests, colored cases, positive damage, lost votes',trials,colored,damaged,lost)
def packing():
    trials=saturated=systems=samples=0
    bad=None
    for k,n in ((3,9),(3,14),(3,17),(4,16),(5,18)):
        E=geom(n,k)
        for trial in range(80):
            H=1+int(trial%5==0)
            # Integer probabilities in quarters and edge masses in units of 4^-k
            P=[4]*n
            if trial:
                for x in rng.sample(range(n),rng.randrange(1,8)):P[x]=rng.randrange(4)
            unit=4**k
            p=[v*unit//4 for v in P]
            cap=[2*k*H*x for x in p]
            rng.shuffle(E)
            def mass(f):return prod(P[x] for x in pts(f))
            w={}
            for f in E:
                w[f]=min(mass(f),*(cap[x] for x in pts(f)))
                for x in pts(f):cap[x]-=w[f]
            z=[v if c else 0 for v,c in zip(p,cap)]
            keep=sum(1<<i for i in range(n) if z[i])
            I=inside(keep,E)
            assert all(w[f]==mass(f) for f in I)
            W=sum(w.values())
            Z=sum(z)
            M=sum(p)
            left=sum(mass(f) for f in I)
            assert 2*H*(M-Z)<=W-left
            if M>Z:saturated+=1
            d=[sum(mass(f) for f in I if f>>x&1) for x in range(n)]
            assert sum(d)==k*left and all(v<=2*k*H*a for v,a in zip(d,z))
            q=[rng.randrange(2*H+1) for x in range(n)]
            target=sum((k*H-b)*a for a,b in zip(p,q))
            err=k*H*(M-Z)+sum(abs(v-b*a) for v,b,a in zip(d,q,z))
            assert target-err<=k*(H*Z-left)
            T=sum(1<<i for i in range(n) if d[i]>q[i]*z[i])
            fixed=sum(1<<i for i in range(n) if P[i]==4)
            vary=[i for i in range(n) if 0<P[i]<4]
            for weights in (w,{f:mass(f)*(f&T).bit_count() for f in I}):
                V={f:R(a,mass(f)) for f,a in weights.items() if a}
                if not V: continue
                systems+=1
                mu=sum(weights.values())
                delta=0
                for f in V:
                    local=sum(V[g]*R(mass(g&~f),4**((g&~f).bit_count())) for g in V if f&g)
                    assert local<=k*2*k*k*H+k*comb(k,2)**2
                    delta+=local*weights[f]
                total=second=0
                for bits in product((0,1),repeat=len(vary)):
                    y=fixed+sum(b<<i for b,i in zip(bits,vary))
                    wt=prod(P[i] if b else 4-P[i] for b,i in zip(bits,vary))
                    a=sum(V[e] for e in inside(y,V))
                    total+=wt*a
                    second+=wt*a*a
                    samples+=1
                    assert a<=k*len(inside(y,E))
                assert total*unit==mu*4**len(vary)
                assert second*unit**2<=4**len(vary)*(delta*unit+mu**2)
            if not bad and H*Z+W-left < H*M+2*H*(M-Z):bad=(n,k,M,Z,W,left)
            trials+=1
    assert saturated
    print('greedy trims, positive removals, systems, outcomes, extra factor test',trials,saturated,systems,samples,bad)
def digits():
    cases=0
    for j in range(1,10):
        V=[sum(b*3**i for i,b in enumerate(w)) for w in product((0,1),repeat=j)]
        A=set(V)
        assert all((2*x-y not in A) for x in V for y in V if x!=y)
        b=3**j//2
        assert set(range(-b,b+1))<={2*x-y for x in V for y in V}
        cases+=len(V)**2
    tests=0
    for q in range(5,180):
        if gcd(q,6)>1:continue
        for x in range(1,q):
            count=0
            for d in range(q):
                a,b=(x+d)%q,(x+2*d)%q
                direct=bool(a and b and (a+b)%q and (2*a-b)%q and (2*b-a)%q)
                formula=bool(a and b and (2*x+3*d)%q and (x+3*d)%q)
                assert direct==formula
                count+=direct
                tests+=1
            assert count>=q-4
    print('digit pairs, residue tests',cases,tests)
if __name__=='__main__':
    opt();noise();thin();packing();digits()
def many():
    # Exhaustive signed-word replacement test, with adjacent occurrences.
    words=changes=0
    for j in range(1,10):
        for w in product((-1,0,1),repeat=j):
            mark=[i for i in range(j-1) if w[i]==-1 and w[i+1]>=0]
            assert not any(i+1 in mark for i in mark)
            x=sum(z*3**i for i,z in enumerate(w))
            seen=set()
            for selected in product((0,1),repeat=len(mark)):
                v=list(w)
                for i,t in zip(mark,selected):
                    if t:v[i]+=3;v[i+1]-=1
                y=sum(((a+1)//2)*3**i for i,a in enumerate(v))
                z=sum((a%2)*3**i for i,a in enumerate(v))
                assert 2*y-z==x
                seen.add((y,z))
                changes+=1
            assert len(seen)==2**len(mark)
            words+=1
    print('balanced words, representations',words,changes)

def completion():
    # Small analogue using several holes, several columns and actual APs.
    n,q,l=775,31,5
    D={1,7,13}
    # local count of allowed residue pairs after isolation
    def permitted(a,b):
        return a not in D and b not in D and (2*a-b)%q not in D and (2*b-a)%q not in D and ((a+b)*pow(2,-1,q))%q not in D
    assert all(sum(permitted((x+d)%q,(x+2*d)%q) for d in range(q))>=q-4*len(D) for x in range(q) if x not in D)
    def free(s):
        return all(2*y-z not in s for y in s for z in s if y!=z)
    def cover(s):
        return {x for y in s for z in s if y!=z for x in [2*y-z]+([(y+z)//2] if not (y+z)%2 else []) if 0<=x<n}
    E=[pts(f) for f in geom(n,3)]
    holes={i for i in range(n) if i%q in D}
    tests=hits=0
    V=[sum(b*3**j for j,b in enumerate(bits)) for bits in product((0,1),repeat=5)]
    assert free(set(V))
    P=1009
    visited=set()
    for _ in range(300):
        start=rng.randrange(l)
        marker=[start,(start+1)%l]
        active=list(range(q))
        rng.shuffle(active)
        A=[]
        for y in active:
            if permitted(y,y) and all(permitted(y,z) for z in A):A.append(y)
        sample=set()
        for a in marker:
            c,e=rng.randrange(1,P),rng.randrange(P)
            for v in V:
                y=a+l*((c*v+e)%P)
                if y<n and y%q in A:sample.add(y)
        assert free(sample) and not sample&holes
        direct={sum(f)-sum(x for x in f if x in sample) for f in E if sum(x in sample for x in f)==2}
        assert direct==cover(sample) and not direct&holes
        visited.update(direct)
        tests+=1
        hits+=len(direct)
    print('column maps, votes, distinct sites, protected sites',tests,hits,len(visited),len(holes))
    assert hits>0
    # Negative test for protecting a hole by excluding endpoints alone.
    assert 7 in cover({5,9}) and (2*5-9)%q in D
    assert 7 in cover({6,8}) and not {(2*6-8)%q,(2*8-6)%q}&D
many()
completion()
def pairtests():
    trials=cases=loss=0
    fail=None
    for k in (3,4,5):
        for n in range(5,10):
            E=geom(n,k)
            counts=[len(inside(b,E)) for b in range(1<<n)]
            for H in (1,2,4,7):
                best=max(H*b.bit_count()-v for b,v in enumerate(counts))
                # One largest exact optimizer per price
                B=max((b for b,v in enumerate(counts) if H*b.bit_count()-v==best),key=int.bit_count)
                m=B.bit_count()
                T=500
                expected=0
                erasure={}
                for a in range(1<<n):
                    if a&B!=a: continue
                    w=a
                    for e in inside(a,E): w&=~e
                    assert not inside(w,E)
                    erasure[a]=w
                direct=0
                for a,i in erasure.items():
                    c=B^a
                    while True:
                        j=erasure[c]
                        mass=(T-2)**(m-a.bit_count()-c.bit_count())
                        seen={x for x in pts(i) if counts[j|1<<x]>0}
                        from_pairs={x for f in E for x in pts(i&f) if (f&j).bit_count()==k-1}
                        assert seen==from_pairs
                        expected+=len(seen)*mass
                        direct+=sum((f&c).bit_count()==k-1 and bool(f&a) for f in E)*mass
                        cases+=1
                        if c==0:break
                        c=(c-1)&(B^a)
                assert direct==k*(H*m-best)*T**(m-k)
                J=comb(k,2)
                h=k-1
                err=R((2+2*h+1)*H,T**h)+R((h+h*h)*J,T)
                assert err<1
                assert direct*(1-err)<=expected<=direct
                trials+=1
                if expected<direct:
                    loss+=1
                    if not fail:fail=(n,k,H,pts(B),direct,expected,T**m)
    print('pair optima, assignments, strict losses, first strict',trials,cases,loss,fail)
    assert fail
pairtests()
