"""Finite checks for matchings after reduction modulo q and their Fourier cost."""

from cmath import exp
from collections import Counter
from functools import lru_cache
from itertools import combinations
import json
from math import ceil, log, pi


def free_sets(n, k=3):
    allowed = {0}
    for x in range(n):
        conflicts = [sum(1 << (x-j*h) for j in range(1, k))
                     for h in range(1, x//(k-1)+1)]
        allowed |= {bits | (1 << x) for bits in allowed
                    if all(bits & mask != mask for mask in conflicts)}
    return allowed


def vertices(bits, n):
    return [x for x in range(n) if bits & (1 << x)]


def residue_edges(values, q, k=3):
    edges = []
    for a, b in combinations(values, 2):
        if a % q == b % q:
            edges.append(((a, b), a-b))
    for sites in combinations(values, k):
        ordered = tuple(sorted(sites, key=lambda x: x % q))
        diffs = [(b % q)-(a % q) for a,b in zip(ordered, ordered[1:])]
        if diffs[0] > 0 and len(set(diffs)) == 1:
            defects = [a+c-2*b for a,b,c in zip(ordered, ordered[1:], ordered[2:])]
            edges.append((ordered, next(d for d in defects if d)))
    return edges


def maximal_matching(edges):
    used = set()
    chosen = []
    for sites, defect in edges:
        if used.isdisjoint(sites):
            chosen.append((sites, defect))
            used.update(sites)
    assert all(not used.isdisjoint(v) for v, _ in edges)
    return chosen


def verify(n, values, r3):
    m = len(values)
    deficit = m-r3[n//2]
    assert deficit > 0
    moduli = range((n+2)//3, n//2+1)
    charges = Counter()
    collision_count = edges_checked = fourier_checks = 0
    for q in moduli:
        representatives = {x % q: x for x in values}
        collisions = m-len(representatives)
        collision_count += collisions
        full_edges = residue_edges(values, q)
        matching = maximal_matching(full_edges)
        assert 3*len(matching) >= m-r3[q]
        for sites, defect in full_edges:
            t, remainder = divmod(abs(defect), q)
            assert 1 <= t <= 5 and remainder == 0 and 60 % t == 0
            if len(sites) == 3:
                assert len(set(x % q for x in sites)) == 3
            edges_checked += 1
        if 2*collisions <= deficit:
            triple_edges = residue_edges(sorted(representatives.values()), q)
            triples = maximal_matching(triple_edges)
            counts = Counter(abs(d) for _, d in triples)
            assert max(counts.values())*30 >= deficit
            charges[max(counts, key=counts.get)] += 1
        if m == r3[n]:
            for theta in (0.013, 1/60, 1/11, 1/4, 1/2, 0.618):
                phase = {x: exp(2j*pi*theta*x) for x in values}
                mean = sum(phase.values())/m
                direction = mean/abs(mean) if abs(mean) > 1e-12 else 1
                single_costs = [abs(phase[x]-direction)**2 for x in values]
                assert abs(sum(single_costs) - 2*m*(1-abs(mean))) < 1e-10
                left = abs(1-exp(2j*pi*60*q*theta))**2
                for sites, defect in matching:
                    cost = sum(abs(phase[x]-direction)**2 for x in sites)
                    assert abs(1-exp(2j*pi*defect*theta))**2 <= 6*cost+1e-12
                    assert left <= 6*(60//(abs(defect)//q))**2*cost+1e-10
                assert (m-r3[q])*left <= 36*60**2*m*(1-abs(mean))+1e-8
                fourier_checks += 1
    assert collision_count <= m*(m-1)
    assert all(q_count <= 2 for q_count in charges.values())
    assert 2*len(charges)*deficit >= len(moduli)*deficit-2*m*(m-1)
    return edges_checked, fourier_checks, sum(charges.values())


def unshared_moduli(n):
    return [q for q in range(n//3+1, n//2+1)
            if (8*q > 3*n or q % 3) and (5*q > 2*n or q % 4)]


def matching_number(masks, size):
    @lru_cache(None)
    def best(available):
        if not available:
            return 0
        first = available & -available
        answer = best(available ^ first)
        for mask in masks:
            if mask & first and mask & available == mask:
                answer = max(answer, 1+best(available ^ mask))
        return answer
    return best((1 << size)-1)


def check_sumsets(n, values, k, rk):
    m = len(values)
    edges = {}
    for ix in combinations(range(m), 3):
        sites = [values[i] for i in ix]
        mask = sum(1 << i for i in ix)
        for middle in sites:
            d = abs(sum(sites)-3*middle)
            if d:
                edges.setdefault(d, set()).add(mask)
    midsums = {a+c for a,c in combinations(values, 2)}
    outer = {2*b-a for a in values for b in values if a != b}
    scaled = {2*a for a in values}
    total = 0
    for d, masks in edges.items():
        number = matching_number(masks, m)
        total += number
        assert number <= sum(v+signed in midsums for v in scaled for signed in (d,-d))
        assert number <= sum(v+signed in outer for v in values for signed in (d,-d))
    assert total <= m*min(len(midsums), len(outer))
    lower = 0
    for q in unshared_moduli(n):
        reps = sorted({v % q:v for v in values}.values())
        folded = residue_edges(reps, q, k)
        chosen = maximal_matching(folded)
        assert k*len(chosen) >= len(reps)-rk[q]
        lower += len(reps)-rk[q]
    assert k*total >= lower
    return len(edges)


def cyclic_mixing(n, values):
    modulus = 2*n+1
    m = len(values)
    gap_factor = max(abs(sum(exp(2j*pi*xi*x/modulus) for x in values))/m
                     for xi in range(1,modulus))
    assert gap_factor < 1
    order = 2+max(0,ceil(log(2*(modulus/m-1))/-log(gap_factor)))
    counts = [1] + [0]*(modulus-1)
    for _ in range(order):
        counts = [sum(counts[(z-a) % modulus] for a in values) for z in range(modulus)]
    bound = gap_factor**(order-2)*(modulus/m-1)
    assert max(abs(modulus*t/m**order-1) for t in counts) <= bound+1e-10
    assert 2*modulus*min(counts) >= m**order

    sums = {a+b for a,b in combinations(values, 2)}
    mixed_order = 1
    while gap_factor**mixed_order*(modulus/len(sums)-1) > 0.5:
        mixed_order += 1
    counts = [0]*modulus
    for u in sums:
        for v in sums:
            counts[(u+v) % modulus] += 1
    for _ in range(mixed_order):
        counts = [sum(counts[(z-a) % modulus] for a in values) for z in range(modulus)]
    mass = len(sums)**2*m**mixed_order
    bound = gap_factor**mixed_order*(modulus/len(sums)-1)
    assert max(abs(modulus*t/mass-1) for t in counts) <= bound+1e-10
    assert 2*modulus*min(counts) >= mass
    return order


def general_length_checks():
    k_hosts = {}
    offset_classes = cyclic_examples = 0
    for k in (3,4,5):
        sets = [free_sets(n,k) for n in range(15)]
        rk = [max(x.bit_count() for x in collection) for collection in sets]
        hosts = 0
        for n in (9,11,13,14):
            best = sorted(bits for bits in sets[n] if bits.bit_count() == rk[n])
            for bits in best[::max(1,len(best)//12)]:
                values = vertices(bits,n)
                for q in range((n+2)//3,n//2+1):
                    edges = residue_edges(values,q,k)
                    matched = maximal_matching(edges)
                    assert k*len(matched) >= len(values)-rk[q]
                    for sites,d in matched:
                        assert d and d % q == 0
                        assert len(sites) in (2,k)
                offset_classes += check_sumsets(n,values,k,rk)
                assert cyclic_mixing(n,values) >= 2
                cyclic_examples += 1
                hosts += 1
        k_hosts[k] = hosts
    for n in range(6,1501):
        moduli = unshared_moduli(n)
        multiples = [q*t for q in moduli for t in range(1,6) if q*t < 2*n]
        assert len(set(multiples)) == len(multiples)
        assert abs(480*len(moduli)-67*n) < 4*480
    return {"fixed_length_hosts": k_hosts, "exact_matching_offset_classes": offset_classes,
            "cyclic_mixing_examples": cyclic_examples,
            "mixed_convolution_examples": cyclic_examples, "modulus_packings": 1495}


def main():
    r3 = [0]
    sets = [set()]
    for n in range(1, 15):
        sets.append(free_sets(n))
        r3.append(max(bits.bit_count() for bits in sets[n]))
    hosts = edge_checks = phase_checks = rich_moduli = 0
    for n in range(6, 15):
        for bits in sets[n]:
            if bits.bit_count() <= r3[n//2]:
                continue
            edge, phase, rich = verify(n, vertices(bits, n), r3)
            hosts += 1
            edge_checks += edge
            phase_checks += phase
            rich_moduli += rich

    single = [0, 1, 3, 4]
    example = single + [9+x for x in single]
    assert all(a+c != 2*b for a, b, c in combinations(example, 3))
    assert len(example) > r3[9]
    folded = residue_edges(example, 9)
    assert len(folded) == 4 and all(len(sites) == 2 for sites, _ in folded)
    for n in range(3, 15):
        a = vertices(max(sets[n], key=int.bit_count), n)
        assert len(a) == r3[n] and all((2*x) % 2 == 0 for x in a)
    return {"near_extremal_hosts": hosts, "folded_edge_checks": edge_checks,
            "matching_fourier_checks": phase_checks, "rich_moduli": rich_moduli,
            "pure_collision_pairs": len(folded), "threshold_examples": 12,
            **general_length_checks()}


if __name__ == "__main__":
    print(json.dumps(main()))
