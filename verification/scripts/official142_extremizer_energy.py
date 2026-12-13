"""Exact finite checks of the additive energy argument in (E6)--(E9)."""

from collections import Counter
from itertools import product
import json


def check(sites, stats):
    """Use integer comparisons throughout, with alpha = energy / m**3."""
    a = set(sites)
    m = len(a)
    sums = Counter(x + y for x, y in product(a, repeat=2))
    diffs = Counter(x - y for x, y in product(a, repeat=2))
    energy = sum(t*t for t in sums.values())
    assert energy == sum(t*t for t in diffs.values())
    assert 0 < energy <= m**3
    # Direct count uses the unique fourth term. The two tests below
    # compare sums on the line and in the cyclic embedding in (E9).
    assert energy == sum(x+y-c in a for x, y, c in product(a, repeat=3))
    modulus = 2*(max(a)-min(a)+1)+1
    assert len({t % modulus for t in sums}) == len(sums)
    for reps in (sums, diffs):
        top = sum(n for _, n in reps.most_common(m))
        assert top*top <= m*energy

    s = {t for t, n in sums.items() if 6*m*m*n >= energy}
    d = {t for t, n in diffs.items() if 6*m*m*n >= energy}
    assert d == {-v for v in d}
    assert energy*max(len(s), len(d)) <= 6*m**4
    vertices = {c: {x for x in a if x-c in d} for c in a}
    common = {(x, y): {z for z in a if x-z in d and z-y in d}
              for x, y in product(a, repeat=2)}
    assert all(zs == {c for c in a if {x, y} <= vertices[c]}
               for (x, y), zs in common.items())
    bad = {(x, y) for (x, y), zs in common.items()
           if 8*m*m*len(zs) < energy}

    retained = incidences = deleted = 0
    pivots = []
    for c, v in vertices.items():
        rows = {y: {x for x in v if x+y in s and x+y-c in a} for y in v}
        retained += sum(map(len, rows.values()))
        keep = {}
        for y, partners in rows.items():
            count = sum((x, y) in bad for x in v)
            incidences += count
            if 2*count > len(partners):
                deleted += len(partners)
                stats["positive_rows_deleted"] += bool(partners)
                assert len(partners) <= 2*count
            else:
                keep[y] = partners
        weight = sum(map(len, keep.values()))
        pivots.append((weight, keep))
        stats["pivots"] += 1
    assert 2*retained >= energy
    assert incidences == sum(len(common[p]) for p in bad)
    assert 8*incidences <= energy
    assert deleted <= 2*incidences
    assert retained-deleted == sum(weight for weight, _ in pivots)
    weight, rows = max(pivots, key=lambda entry: entry[0])
    assert 4*m*weight >= energy
    stats["bad_incidences"] += incidences

    levels = [{y for y in rows if len(rows[y]) >= j} for j in range(1, m+1)]
    assert sum(map(len, levels)) == weight
    last = Counter()
    for level in levels:
        labels = {x+y for x, y in product(level, repeat=2)}
        if level:
            # At 5|B+B| the sum test in G10 loses at most half of B.
            b = len(level)
            restricted = {x+y for x in level for y in level if x != y}
            assert b-1+4*len(restricted) <= 5*len(labels)
        last.update(labels)
    witnesses = {}
    for y, partner in product(rows, repeat=2):
        q, r = len(rows[y]), len(rows[partner])
        if q >= r > 0 and r == last[y+partner]:
            witnesses[y+partner] = (y, partner)
    assert witnesses.keys() == last.keys()
    used = set()
    for w, (y, partner) in witnesses.items():
        j = last[w]
        xs = {x for x in rows[y] if (x, partner) not in bad}
        assert 2*len(xs) >= j
        stats["unequal_row_witnesses"] += len(rows[y]) != len(rows[partner])
        before = len(used)
        for x in xs:
            for z in common[x, partner]:
                triple = (x+y, x-z, z-partner)
                t, u, v = triple
                assert t in s and u in d and v in d and t-u-v == w
                assert triple not in used
                used.add(triple)
        assert 16*m*m*(len(used)-before) >= j*energy
    stats["distinct_triple_labels"] += len(used)
    total = sum(last.values())
    assert total*energy <= 16*m*m*len(used) <= 16*m*m*len(s)*len(d)**2
    assert total*energy**4 <= 3456*m**14
    scale = (17280*m**13+energy**4-1)//energy**4
    assert 5*total <= scale*m
    assert (m+scale)*energy**4 <= 17282*m**13
    stats["sets"] += 1


def maxima(modulus, k, cyclic):
    """Return the exact maximum in every host, including repeated residues."""
    edges = set()
    for x in range(modulus):
        for step in range(1, modulus):
            if not cyclic and x+(k-1)*step >= modulus:
                continue
            edge = 0
            for j in range(k):
                edge |= 1 << ((x+j*step) % modulus)
            edges.add(edge)
    values = [0] * (1 << modulus)
    for mask in range(1, 1 << modulus):
        if any(mask & edge == edge for edge in edges):
            values[mask] = max(values[mask ^ (1 << j)]
                               for j in range(modulus) if mask >> j & 1)
        else:
            values[mask] = mask.bit_count()
    return values


def check_cyclic(stats):
    for modulus in range(1, 11):
        length = (modulus+1)//2
        for k in (3, 4, 5):
            ordinary = maxima(modulus, k, False)
            cyclic = maxima(modulus, k, True)
            for host in range(1, 1 << modulus):
                n = host.bit_count()
                pieces = [sum(((host >> ((i+j) % modulus)) & 1) << j
                              for j in range(length)) for i in range(modulus)]
                best = max(pieces, key=int.bit_count)
                t = best.bit_count()
                assert 2*t >= n
                assert 16*ordinary[best] >= 3*ordinary[(1 << t)-1]
                assert cyclic[host] >= cyclic[best] == ordinary[best]
                assert 32*cyclic[host] >= 3*ordinary[(1 << n)-1]
                stats["cyclic_hosts"] += 1
                if cyclic[host] != n:
                    continue
                a = [i for i in range(modulus) if host >> i & 1]
                sums = Counter(x+y for x, y in product(a, repeat=2))
                residues = Counter((x+y) % modulus for x, y in product(a, repeat=2))
                ordinary_energy = sum(f*f for f in sums.values())
                cyclic_energy = sum(f*f for f in residues.values())
                assert ordinary_energy <= cyclic_energy <= 2*ordinary_energy
                stats["cyclic_free_sets"] += 1
                stats["extra_cyclic_collisions"] += cyclic_energy > ordinary_energy
    assert stats["extra_cyclic_collisions"]


def main():
    stats = Counter()
    for mask in range(1, 1 << 10):
        check([x for x in range(10) if mask >> x & 1], stats)
    # The isolated middle site has very few common neighbors. This
    # exercises nonzero deleted weights even when tiny hosts do not.
    check([*range(24), 100, *range(200, 224)], stats)
    check([*range(-65, -42), 0, 1, *range(65, 88)], stats)
    assert stats["positive_rows_deleted"] and stats["unequal_row_witnesses"]
    check_cyclic(stats)
    return stats


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run these checks without Python optimization.")
    print(json.dumps(main(), sort_keys=True))
