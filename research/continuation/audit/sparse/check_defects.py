"""Exact checks of the finite offset lift and its sign polytopes."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
import json


def second(a):
    return tuple(x - 2*y + z for x,y,z in zip(a,a[1:],a[2:]))


def area(poly):
    return abs(sum(u[0]*v[1] - u[1]*v[0]
                   for u,v in zip(poly,poly[1:] + poly[:1])) / Q(2))


def cut(poly, fun):
    out = []
    for u,v in zip(poly,poly[1:] + poly[:1]):
        a,b = fun(u), fun(v)
        if a >= 0:
            out.append(u)
        if (a > 0 > b) or (b > 0 > a):
            out.append(tuple((a*y-b*x) / (a-b) for x,y in zip(u,v)))
    return out


def sign_polygon(s):
    poly = [(Q(0),Q(0)),(Q(1),Q(0)),(Q(1),Q(1)),(Q(0),Q(1))]
    for i in range(2,len(s)+2):
        t = sum((i-j-1)*x for j,x in enumerate(s[:i-1]))
        def value(u):
            return (1-i)*u[0] + i*u[1] - t
        poly = cut(poly,value)
        poly = cut(poly,lambda u: 1-value(u))
    return area(poly)


def count_ap(s,k):
    total = 0
    h = k-1
    for x in s:
        for z in s:
            if x < z and not (z-x)%h:
                d = (z-x)//h
                total += all(x+j*d in s for j in range(1,h))
    return total


def finite_tests():
    n = 6
    ntests = Counter()
    weights = {}
    for k in range(3,10):
        w = {}
        for s in product([-1,0,1],repeat=k-2):
            ntests["sign_polygons"] += 1
            v = sign_polygon(s)
            if v:
                w[s] = v
                signs = [i for i in s if i]
                assert all(x == -y for x,y in zip(signs,signs[1:]))
        assert sum(w.values()) == 1
        zero = (0,)*(k-2)
        assert w.pop(zero) == Q(1,k-1)
        assert sum(w.values()) == Q(k-2,k-1)
        weights[k] = {"number":len(w),
                      "weights":dict(sorted(Counter(map(str,w.values())).items()))}
        if k >= 7:
            continue
        fs = []
        for mask in range(1,1<<n):
            a = {x for x in range(n) if mask>>x & 1}
            if count_ap(a,k) == 0:
                fs.append(a)
        all_words = {}
        for d in range(1,n+3):
            words = []
            for word in product(range(n),repeat=k):
                dif = second(word)
                if any(dif) and all(i == 0 or abs(i) == d for i in dif):
                    s = tuple(i//d for i in dif)
                    if s in w:
                        words.append((word,s))
            all_words[d] = words
            ntests["feasible_source_words"] += len(words)
        for q in range(2,8):
            counts = Counter(second(j) for j in product(range(q),repeat=k))
            ntests["label_words"] += sum(counts.values())
            assert counts[zero] == 2*count_ap(set(range(q)),k) + q
            assert sum(counts[tuple(-q*t for t in s)] for s in w) + counts[zero] == q*q
            for d,words in all_words.items():
                for l in ([1-q,0] if gcd(q,d) == 1 else [1-q]):
                    assert gcd(q+l,d) == 1
                    weight = Counter()
                    offsets = [(l*x)%d for x in range(n)]
                    for word,s in words:
                        dv = second(tuple(offsets[x] for x in word))
                        assert all(i%d == 0 for i in dv)
                        t = tuple(-q*a - b//d for a,b in zip(s,dv))
                        value = counts[t]
                        assert value <= q*q
                        weight[frozenset(word)] += value
                        if k == 3:
                            assert value <= (q+1)**2//4
                            if not l:
                                assert value == q*q//4
                    for a in fs:
                        b = {q*x+offsets[x]+d*j for x in a for j in range(q)}
                        assert len(b) == len(a)*q
                        assert min(b) >= 0 and max(b) < q*(n+d)
                        actual = count_ap(b,k)
                        expected = len(a)*(counts[zero]-q)
                        expected += sum(v for s,v in weight.items() if s <= a)
                        assert expected == 2*actual, (a,b,k,q,d,l,expected,actual)
                        if k == 3 and not l:
                            signs = sum(abs(second(t)[0]) == d for t in product(a,repeat=3))
                            assert expected == 2*len(a)*((q-1)**2//4) + q*q//4 * signs
                            ntests["exact_three_term"] += 1
                        ntests["interval_lifts"] += 1
                        ntests["image_pairs"] += len(b)**2
                        ntests["image_edges"] += actual
    return {"checks":dict(ntests), "signs":weights}


if __name__ == "__main__":
    print(json.dumps(finite_tests(),indent=2,sort_keys=True))

