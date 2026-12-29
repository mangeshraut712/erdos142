"""Direct checks of all multipliers. Compute the totient by enumeration,
the signed correction via a separate factorization, and lift counts via rows."""
from math import gcd
from collections import Counter
from itertools import product
from fractions import Fraction
from find import edges
def correction(q):
    # S/(q phi(q)), evaluated by prime powers.
    n=q;prod=1;s=1
    while n%3==0:
        n//=3;prod*=2;s=-s
    if prod>=4:return Fraction(0)
    i=5
    while i*i<=n:
        if n%i==0:
            n//=i;prod*=i;s=-s
            while n%i==0: n//=i;prod*=i*i
        i+=2
    if n>1: s=-s;prod*=n
    return Fraction(s,prod)
def run():
    best=Fraction(0);at=[];stats=Counter()
    for q in range(3,4096,2):
        u=[x for x in range(1,q) if gcd(x,q)==1]
        weight=sum(max(4*q-6*x,0) for x in u)
        val=Fraction(2*weight,3*q*len(u))
        assert val==Fraction(8,9)+Fraction(4,9)*correction(q)
        assert val<=Fraction(14,15)
        if val>best: best=val;at=[q]
        elif val==best:at.append(q)
        stats['orders']+=1
    assert best==Fraction(14,15) and at==[15]
    for P in range(3,56,2):
        units=[a for a in range(1,P) if gcd(a,P)==1]
        for n in range((8*P+6)//7,4*P//3+1):
            for k in (3,4,5):
                if any(gcd(P,j)!=1 for j in range(2,k)):continue
                # Generate target edges by their actual coordinates.
                freq=Counter((v[1]-v[0])%P for v in edges(n,k))
                for h in range(1,P):
                    cnt=sum(freq[a*h%P]+freq[-a*h%P] for a in units)
                    assert 15*cnt<=14*P*len(units)
                    if 15*cnt==14*P*len(units):stats['tight']+=1
                    if P<=17:
                        src=[(h*i)%P for i in range(k)]
                        # Count with repetitions if residues occur more than once.
                        mult=Counter(tuple(u%P for u in v) for v in edges(n,k))
                        direct=0
                        for a,b in product(units,range(P)):
                            word=tuple((a*x+b)%P for x in src)
                            direct+=mult[word]+mult[word[::-1]]
                        assert direct==cnt
                        stats['all lifts']+=1
                    stats['steps']+=1
    # Excluding inactive wraps is unsafe for longer words in the multiplier proof.
    # 4-term word 0,4,8,1 mod 11 has span 12 at N=13 (active), so take step 5.
    word=(0,5,10,4)
    assert min(5,11-5)*3>=13
    assert tuple(9*x%11 for x in word)==(0,1,2,3)
    print('multiplier counts',dict(stats),'max',best,at)
if __name__=='__main__':run()
