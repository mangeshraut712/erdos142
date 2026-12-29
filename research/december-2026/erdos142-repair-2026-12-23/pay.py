"""Independent input check via pattern library. For each obstructed
instance, export an inequality on actual support incidence variables.
When the sites pay the free-rank lower price or more, no Z is cheap."""
from catalog import bits
from cases import data,weighted
from dual import wins
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
@lru_cache(None)
def words(k,n,B):return {t:(E,G) for t,E,G in weighted(k,n,B,n)}
cases={}
for l in open('ties.cost'):
    k,n,t,B,e,p,s,r,y,z,c=map(int,l.split())
    if not wins(F(r,s),e,k):cases[k,n,t,B]=(e,p,s,r)
assert len(cases)==462
print("""from Prim.Native.Nat use ℕ, ◌+◌, ◌*◌, ◌≤◌, ◌<◌
pub boundSeven : 6 * 816 * 816 < 4 * 1000 * 1000
boundSeven = omega
""")
for num,l in enumerate(open('dual.cost')):
    k,n,t,B,e,D,fee,*arr=map(int,l.split())
    assert k in [5,7]
    h,p,s,r=cases.pop((k,n,t,B))
    E,G=words(k,n,B)[t]
    assert e==h==len(E) and len(E|G)==len(E)+len(G) and sum(G.values())==F(r,s)
    L=data(k)[n]
    free=max(i for i,(g,_) in enumerate(L) if not g)
    assert F(fee,D)==F(3*e,B.bit_count()-free)==F(p,s)
    terms=E|G
    W=dict(zip(arr[::2],arr[1::2]))
    assert 2*len(W)==len(arr)
    P=Counter()
    for x,w in W.items():
        assert 0<w<=D*terms[x]
        for i in bits(x):P[i]+=w
    assert max(P.values())<=fee
    threshold=2000 if k==5 else 2184
    assert 1000*sum(W.values())>=D*e*threshold
    name='pay'+str(num)
    z=['z'+str(x) for x in bits(B)]
    a=['a'+str(j) for j in range(len(W))]
    print('--',k,n,t,B,e,D,fee)
    print('pub '+name+' : ('+' '.join(z+a)+' : ℕ) →')
    for j,x in enumerate(W):
        print('  1 ≤ '+' + '.join([a[j]]+['z'+str(xi) for xi in bits(x)])+' →')
    print('  '+str(sum(W.values()))+' ≤ '+str(fee)+' * ('+' + '.join(z)+') + '+' + '.join(str(w)+' * '+a[j] for j,w in enumerate(W.values())))
    print(name+' '+' '.join(z+a+['e'+str(i) for i in range(len(a))])+' = omega\n')
assert not cases
