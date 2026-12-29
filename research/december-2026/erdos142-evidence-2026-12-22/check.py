"""Independent finite checks, no dependence on theorem prover or stored ranks."""
from math import gcd
from collections import Counter
from itertools import combinations,product
from random import Random
R=Random(142)
stats=Counter()
def prime(x): return x>=2 and all(x%j for j in range(2,x))
def mask(v): return sum(1<<x for x in v)
def totals(n,edges):
    counts=[0]*(1<<n)
    for F in edges: counts[mask(F)]+=1
    for i in range(n):
        b=1<<i
        for x in range(1<<n):
            if x&b: counts[x]+=counts[x^b]
    return counts
def integer(t):
    return len({b-a for a,b in zip(t,t[1:])})==1
for n in range(5,14):
  sizes=[bin(i).count('1') for i in range(1<<n)]
  for k in (3,4,5):
    ordinary=[v for v in combinations(range(n),k) if integer(v)]
    e=totals(n,ordinary)
    r=max(s for s,c in zip(sizes,e) if not c)
    best=[]
    for num,den in ((1,1),(3,2),(2,1),(3,1),(7,1),((1<<k)*(2*n-1).bit_length()**(4*k-4),1)):
        scores=[num*m-den*c for m,c in zip(sizes,e)]
        top=max(scores)
        best.extend((i,num,den) for i,v in enumerate(scores) if v==top)
    seen=set()
    for p in range(n,n+8):
      if not prime(p) or p<=k: continue
      M,Q,K=p*(p-1),n*(p-1),2*len(ordinary)
      assert 2*K<=M
      wraps=[]
      for a,d in product(range(n),range(1,p)):
          v=tuple((a+d*i)%p for i in range(k))
          if max(v)<n and v[0]<v[-1] and not integer(v):
              assert v not in seen
              seen.add(v)
              wraps.append(v)
      w=totals(n,wraps)
      # Pull each target integer edge back under every affine map.
      pulls=[]; mass=[0]*n
      for a,c in product(range(1,p),range(p)):
          back={(a*x+c)%p:x for x in range(n)}
          for y,x in back.items(): mass[x]+=int(y<n)
          for v in ordinary:
              if all(y in back for y in v): pulls.append(tuple(back[y] for y in v))
      assert mass==[Q]*n
      edges=totals(n,pulls)
      for x,m in enumerate(sizes):
          assert edges[x]==K*(e[x]+w[x]) and Q*m<=M*r+edges[x]
          stats['mask_tests']+=1
      for x,num,den in best:
          m=sizes[x]
          y=x
          while True:
              assert num*Q*sizes[y]+den*M*e[x]<=num*M*m+den*edges[y]
              stats['cuts']+=1
              if not y: break
              y=(y-1)&x
          if not e[x] or 8*num*m*(p-n)>n*den*e[x]: continue
          d=(num*Q+den*K-1)//(den*K)
          for seq in (wraps, list(reversed(wraps))):
              deg=[0]*n; f=0
              for v in seq:
                  if mask(v)&x==mask(v) and max(deg[i] for i in v)<d:
                      f+=1
                      for i in v: deg[i]+=1
              cut=mask(i for i in range(n) if deg[i]==d)
              assert d*sizes[cut]+w[x^cut]<=k*f
              assert 8*K*k*f>=3*M*e[x]
              stats['packing']+=1
              if cut: stats['saturated']+=1
print(dict(stats))
# Explicit counterexample to using the parity implication for even moduli.
assert (0+4-2*5)%6==0 and (0-4)%2==0 and 0+4!=2*5
for p in range(3,36,2):
  half=(p+1)//2
  for x,y,v in product(range(p),repeat=3):
    m,c,d=[(u+w)*half%p for u,w in ((x,y),(x,v),(y,v))]
    assert (x+y==2*m)==(x%2==y%2)
    assert x+y==2*m or x+v==2*c or y+v==2*d
    stats['parity']+=1
roles=((0,1,3,-1),(1,4,0,1),(4,3,1,1),(3,0,4,-1))
ids=[0,1,3,4]
assert all(sorted(row[a] for row in roles)==ids for a in range(3))
assert len({frozenset(row[:2]) for row in roles})==4
assert all(i==j==h or i+j!=2*h for i,j,h in product(ids,repeat=3))
def progressions(B):
    return {(x,y,2*y-x) for x in B for y in B if x<y and 2*y-x in B}
# Use genuine maximum sets found by enumeration, in independent affine copies.
L=13
N=1000*L
center=lambda i:100*L*(2*i+1)
free=max((set(v) for j in range(L+1) for v in combinations(range(L),j) if not progressions(set(v))),key=len)
print('finite seed',sorted(free))
for trial in range(32):
    cells={}
    for i in ids:
        a=R.randrange(1,29); t=R.randrange(29)
        for u in range(-L,L+1):
            if (a*u+t)%29 in free:
                cells[i,u]=tuple(center(i)+5*u+j for j in range(3))
    B=set().union(*cells.values())
    assert progressions(B)==set(cells.values())
    for P in range(N+1,N+L+1,2):
        witnesses=[]
        for i,j,h,sg in roles:
            assert center(i)+center(j)-2*center(h)==sg*N
            a,b=next((a,b) for a,b in product(range(3),range(2)) if (a-2*b-sg*(P-N))%5==0)
            d=(sg*(P-N)-a+2*b)//5
            for u,v in product(range(-L,L+1),range(-(3*L//4),3*L//4+1)):
                if (u+v-d)%2: continue
                z=(u+v-d)//2
                assert abs(z)<=L
                if not all(q in cells for q in ((i,u),(j,v),(h,z))): continue
                x,m,y=cells[i,u]; V=cells[j,v][a]; C=cells[h,z][b]
                assert x+V-2*C==y+V-2*(C+1)==sg*P
                witnesses.append((x,m,y,V,C,C+1))
        for _ in range(15):
            a=R.randrange(1,P)
            while gcd(a,P)!=1: a=R.randrange(1,P)
            t=R.randrange(P)
            image={x:(a*x+t)%P for x in B}
            retained={x for x in B if image[x]<N and R.randrange(30)}
            edges=progressions({image[x] for x in retained})
            fresh=set()
            for row in witnesses:
                if not set(row)<=retained: continue
                x,m,y,V,C,D=map(image.get,row)
                if x+y==2*m: continue
                out=tuple(sorted((x,V,C) if x+V==2*C else (y,V,D)))
                assert out in edges and out not in fresh
                fresh.add(out)
                stats['fresh']+=1
            stats['maps']+=1
print(dict(stats))
assert all(stats[j]>0 for j in ('fresh','packing','saturated'))

# Exhaust the shorter periods. Test by building all translated inverse images,
# comparing to direct counts on the much smaller residue sets.
from math import factorial
stats=Counter()
for n in range(5,17):
  for k in (3,4,5):
    ordinary=[v for v in combinations(range(n),k) if integer(v)]
    e=totals(n,ordinary)
    sizes=[bin(x).count('1') for x in range(1<<n)]
    words_seen=set()
    for P in range((3*n+3)//4,7*n//8+1):
        if gcd(P,factorial(k-1))!=1: continue
        stats['periods']+=1
        if not prime(P): stats['composite']+=1
        # Use earliest representatives. Preimages of every target edge.
        mult=Counter()
        for c in range(P):
            for v in ordinary:
                w=tuple((x-c)%P for x in v)
                assert len(set(w))==k
                mult[min(w,w[::-1])]+=1
        for w,z in mult.items():
            delta=(w[1]-w[0])%P
            assert z==sum(max(n-(k-1)*a,0) for a in (delta,P-delta))<=n
        # independently construct each modular word from its first two residues
        active=[]
        for x,y in product(range(P),repeat=2):
            if x==y: continue
            w=tuple((x+(y-x)*i)%P for i in range(k))
            if w[0]>w[-1] or (k-1)*min(abs(x-y),P-abs(x-y))>=n: continue
            assert w in mult
            if integer(w): continue
            assert w not in words_seen
            words_seen.add(w)
            active.append(w)
        wraps=totals(P,active)
        edges=totals(P,mult.elements())
        for mask0 in range(1<<P):
            assert edges[mask0]<=n*(e[mask0]+wraps[mask0])
            if P<=9:
                images=[mask(j for j in range(n) if mask0>>( (j-c)%P)&1) for c in range(P)]
                assert sum(sizes[y] for y in images)==n*sizes[mask0]
                assert sum(e[y] for y in images)==edges[mask0]
                stats['direct_lifts']+=1
            stats['residue_sets']+=1
        for num,den in ((1,1),(3,2),(3,1),(7,1),(100,1)):
            h=[num*m-den*c for m,c in zip(sizes,e)]
            top=max(h)
            for x,U in enumerate(h):
                if U!=top: continue
                # To test wraps on original slots retain the earlier endpoint of
                # each collision, as for the direct lifted counts above.
                earliest=(x&((1<<P)-1)) | (x>>P)
                label=[i if (x>>i)&1 else i+P for i in range(P)]
                c=sizes[x]-sizes[earliest]
                if 16*num*c>U: continue
                d=(num+den-1)//den; deg=[0]*P; f=0
                for w in active + [w for w in mult if integer(w)]:
                    if mask(w)&earliest!=mask(w) or integer([label[j] for j in w]): continue
                    if max(deg[i] for i in w)<d:
                        f+=1
                        for i in w: deg[i]+=1
                cut=mask(i for i in range(P) if deg[i]==d)
                y=earliest^cut
                W=sum(mask(w)&y==mask(w) and not integer([label[j] for j in w]) for w in mult)
                assert num*n*sizes[y]<=P*U+den*edges[y]
                assert n*U<=P*U+n*(num*(c+sizes[cut])+den*W)
                assert d*sizes[cut]+W<=k*f and 16*den*k*f>=U
                stats['packing']+=1
                if not prime(P): stats['composite_pack']+=1
                if cut: stats['saturated']+=1
print('fold',dict(stats))
# Without the order restriction a target triple can reuse the same residue.
assert tuple(x%6 for x in (0,3,6))==(0,3,0)
