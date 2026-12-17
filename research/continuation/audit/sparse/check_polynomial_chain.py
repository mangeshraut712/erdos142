"""Small rational checks supporting polynomial_chain.tex."""
from collections import Counter
from fractions import Fraction as F
from math import lcm
from random import Random
import json


def norm(x,n):
    return min(x%n, (-x)%n)


def check_linear():
    stats = Counter()
    for q,L,N in [(2,48,12289),(3,72,15553),(4,96,18432)]:
        # tau = 1/q and epsilon = tau^2/64.
        Q = 64*q*q
        for a in range(N):
            stats["linear_inputs"] += 1
            if sum(Q*norm(a*h,N) <= N for h in range(1,L+1))*q >= L:
                assert any(Q*L*norm(a*s,N) <= 8*s*q*N for s in range(1,2*q+1))
                stats["large_return_sets"] += 1
    return stats


def differences(values,depth):
    for _ in range(depth):
        values = [x-y for y,x in zip(values,values[1:])]
    return values


def check_chain():
    stats = Counter()
    rng = Random(1725787)
    for d in (1,2,3,4):
        for Q in (3,4,5):
            M = lcm(*range(1,Q+1))
            k = 1200
            sequence = [1]
            for bit in bin(M)[3:]:
                sequence.append(2*sequence[-1])
                if bit == '1':
                    sequence.append(1+sequence[-1])
            assert len(sequence)-1 <= 4*Q
            assert sequence[-1] == M
            for _ in range(60):
                q = rng.randint(1,Q)
                coeff = [rng.randint(0,q-1) for _ in range(d+1)]
                coeff[0] += rng.randint(0,49)*q
                small = [rng.randint(-2,2) for _ in range(d)]
                # P(n) = a0 + R(n)/q + sum_j e_j(n/k)^j/(20M)
                modulus = 100*M*q*k**d
                shift = rng.randrange(0,100)*modulus//100
                R = []
                E = []
                phases = []
                for n in range(k):
                    r = sum(c*n**j for j,c in enumerate(coeff))
                    e = sum(c*n**(j+1)*k**(d-j-1) for j,c in enumerate(small))
                    r *= modulus//q
                    e *= 5*q
                    R.append(r)
                    E.append(e)
                    phases.append((r+e+shift)%modulus)
                # Test any actual retained samples under a stricter
                # configuration-specific displacement bound throughout.
                slope_numer = sum((j+1)*abs(x) for j,x in enumerate(small))
                for u in sequence:
                    omission = F(u*q*slope_numer,20*M*k)
                    assert omission < 1
                    y = [u*x%modulus for x in phases]
                    if max(y)*omission.denominator >= modulus*(
                            omission.denominator-omission.numerator):
                        break
                    for n in range(q,k,q):
                        assert y[n]-y[0] == u*(E[n]-E[0])
                        assert abs(y[n]-y[0]) < modulus
                        stats["residue_displacements"] += 1
                    stats["retained_tests"] += 1
                else:
                    assert u == M
                    assert all(y[n]-y[0] == M*(E[n]-E[0]) for n in range(k))
                    assert set(differences(y,d+1)) == {0}
                    if max(y) != min(y):
                        stats["nonconstant_final_words"] += 1
                    stats["final_words"] += 1
    assert stats["nonconstant_final_words"] > 50
    return stats


if __name__ == "__main__":
    out = check_linear()
    out.update(check_chain())
    print(json.dumps(dict(out),indent=2,sort_keys=True))

