"""Integer checks for the high-k phase mask, residual switches and covering step."""
from collections import Counter, defaultdict
from math import gcd, comb, factorial
from random import Random
import json
from check_interval_scale import chain, surviving, prime_list


def bits(mask):
    while mask:
        v = mask & -mask
        yield v
        mask ^= v


def subsets(mask):
    m = mask
    while True:
        yield m
        if not m:
            break
        m = (m-1) & mask


def good_digit(x,p):
    while x:
        if x%p == p-1:
            return False
        x //= p
    return True


def mask_checks(c):
    for p in prime_list(47):
        q,ell = 1,0
        while q <= 1024:
            L = sum(1<<x for x in range(q) if good_digit(x,p))
            assert L.bit_count() == (p-1)**ell
            assert surviving(L,0,q,p) == L
            for d in range(1,q):
                assert not surviving(L,d,q,p)
                c["digit_steps"] += 1
            q *= p
            ell += 1
    samples = []
    for k,Q,P,p,ell in [(14,2,89,13,0),(17,2,131,3,3),(21,3,191,5,2),
                        (34,3,419,31,1),(46,4,1031,41,1),
                        (56,5,53,17,2),(64,5,67,7,3)]:
        K = k-3*Q
        q = p**ell
        M,chain_rec = chain(Q,3)
        assert 3 < K and gcd(M,q) == gcd(M,P) == 1 and p <= k
        tests = [(1,1,Q+1)] + [(L*x,len(par),K) for L,_,x,par in chain_rec]
        S = [all((m*x%P)*b < (b-a)*P for m,a,b in tests) for x in range(P)]
        D = q*P
        label = [M*x//P%q for x in range(D)]
        mask = sum(1<<x for x in range(D) if S[x%P] and good_digit(label[x],p))
        assert mask.bit_count() == (p-1)**ell * sum(S)
        for x in range(P):
            assert sorted(label[x::P]) == list(range(q))
            c["label_fibres"] += 1
        count = 0
        for d in range(D):
            starts = surviving(mask,d,D,k)
            c["mask_steps"] += 1
            if starts:
                for bit in bits(starts):
                    x = bit.bit_length()-1
                    word = [(x+j*d)%D for j in range(k)]
                    assert all(label[y] == label[x] for y in word)
                    phases = [M*y%P for y in word]
                    assert all(a-2*b+t == 0 for a,b,t in zip(phases,phases[1:],phases[2:]))
                count += starts.bit_count()
        assert count*q <= mask.bit_count()*D
        if Q <= 4:
            assert count > mask.bit_count()
        c["mask_progressions"] += count
        c["nonconstant_mask_progressions"] += count-mask.bit_count()
        samples.append([k,Q,P,p,ell,mask.bit_count(),count])
    return samples


def minimal(edges):
    minimal_edges = []
    for e in sorted(set(edges),key=lambda v:(v.bit_count(),v)):
        if not any(f&e == f for f in minimal_edges):
            minimal_edges.append(e)
    return tuple(minimal_edges)


def independent(H,W):
    return {I for I in subsets(W) if not any(E&I == E for E in H)}


def switch_check(c,W,H,u,v):
    k = max((E.bit_count() for E in H),default=1)
    n = W.bit_count()
    ind = independent(H,W)
    cnt = Counter()
    blocked = Counter()
    images = Counter()
    occ = Counter()
    total = 0
    for X in ind:
        a = X.bit_count()
        wt = u**a * (v-u)**(n-a)
        total += wt
        for x in bits(X):
            occ[x] += wt
        frags = minimal([e&~X for e in H])
        assert 0 not in frags
        for F in frags:
            j = F.bit_count()
            cnt[j] += wt
            y = F&-F
            if j == 1:
                blocked[y] += wt
            Y = X|(F^y)
            assert Y in ind and not y&Y
            assert (Y|y) not in ind
            for E in H:
                if E&(Y|y) == E:
                    assert E&F == F
            images[Y,y,j] += 1
            c["switches"] += 1
    for x in bits(W):
        assert v*occ[x] == u*(total-blocked[x])
        c["singleton_identities"] += 1
    for (_,_,j),count in images.items():
        assert count <= comb(k-1,j-1)
        c["preimage_bounds"] += 1
    for j in range(1,k+1):
        assert cnt[j]*u**(j-1) <= comb(k-1,j-1)*(v-u)**(j-1)*cnt[1]
    assert sum(cnt.values())*u**(k-1) <= v**(k-1)*cnt[1]
    c["fragment_bounds"] += 1
    return occ,total,ind


def cover_check(c,W,H,u,v,d):
    # Bernoulli probability u/v and query threshold 1-1/d.
    seen = {}
    n = W.bit_count()
    for I in independent(H,W):
        T = N = 0
        previous = None
        while True:
            X = W&~(N|T)
            rem = minimal([e&~T for e in H if not e&N])
            assert 0 not in rem
            ind = independent(rem,X)
            occ = Counter()
            mass = 0
            for A in ind:
                a = A.bit_count()
                wt = u**a * (v-u)**(X.bit_count()-a)
                for x in bits(A):
                    occ[x] += wt
                mass += wt
            # All potentials have denominator v^n.
            potential = mass*(v-u)**N.bit_count() * v**T.bit_count()
            assert (v-u)**n <= potential <= v**n
            if previous is not None:
                prev_potential,prev_ans,prev_occ,prev_mass = previous
                if prev_ans:
                    assert potential*prev_mass*u == prev_potential*prev_occ*v
                    assert d*potential < (d-1)*prev_potential
                else:
                    assert potential*prev_mass == prev_potential*(prev_mass-prev_occ)
                c["potential_tests"] += 1
            forced = [e for e in rem if e.bit_count() == 1]
            query = [x for x in bits(X) if d*v*occ[x] < (d-1)*u*mass]
            if not query:
                assert not forced
                C = W&~N
                assert 2*u*n*d >= v*T.bit_count()
                assert T&I == T and I&C == I
                if T in seen:
                    assert seen[T] == C
                else:
                    seen[T] = C
                for e in H:
                    if e&C == e:
                        assert any(f&e == f for f in rem)
                c["cover_outputs"] += 1
                break
            x = min(forced) if forced else min(query)
            ans = bool(x&I)
            previous = (potential,ans,occ[x],mass)
            if ans:
                assert not forced
                T |= x
                c["positive_answers"] += 1
            else:
                N |= x
                c["negative_answers"] += 1


def hypergraph_checks(c):
    W = 15
    families = {minimal([e for e in range(1,16) if mask>>(e-1)&1])
                for mask in range(1<<15)}
    assert len(families) == 167
    for H in sorted(families):
        for u,v,d in [(1,7,9),(2,5,3)]:
            switch_check(c,W,H,u,v)
            cover_check(c,W,H,u,v,d)
            c["small_families"] += 1
    rng = Random(142)
    for n in range(5,10):
        W = (1<<n)-1
        for t in range(24):
            H = minimal([rng.randrange(1,W+1) for _ in range(12)])
            switch_check(c,W,H,3,8)
            cover_check(c,W,H,3,8,8)
            c["sampled_families"] += 1


def interval_checks(c):
    for n in range(1,14):
        W = (1<<n)-1
        for k in range(3,9):
            H = [sum(1<<(x+i*d) for i in range(k))
                 for d in range(1,n) for x in range(n-(k-1)*d)]
            profile = defaultdict(int)
            a = Counter()
            for B in subsets(W):
                s = B.bit_count()
                degrees = Counter()
                for e in H:
                    if e&B == e:
                        for x in bits(e):
                            degrees[x] += 1
                Delta = max(degrees.values(),default=0)
                profile[Delta] = max(profile[Delta],s)
                a[s] += Delta == 0
            alpha = profile[0]
            for j in range(1,alpha):
                # Use ordered counts for the actual projected-root inequality.
                assert (factorial(j)*a[j])**(j+1) >= (factorial(j+1)*a[j+1])**j
                c["ordered_projection_bounds"] += 1
            for r,s in [(1,3),(2,3),(1,1),(4,3),(3,1)]:
                Z = sum(a[j]*r**j*s**(n-j) for j in range(n+1))
                m = max(x for d,x in profile.items() if r**(k-1)*d <= s**(k-1))
                assert Z**k >= (s+r)**((k-1)*m)*s**(n*k-(k-1)*m)
                c["finite_pressure_bounds"] += 1


if __name__ == "__main__":
    counts = Counter()
    samples = mask_checks(counts)
    hypergraph_checks(counts)
    interval_checks(counts)
    print(json.dumps({"counts":dict(counts),"samples":samples},sort_keys=True,indent=2))

