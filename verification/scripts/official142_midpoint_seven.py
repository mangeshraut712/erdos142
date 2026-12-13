"""Check strict midpoint potentials on the affine plane of order seven."""

from itertools import permutations
import json

PRIME = 7
POINTS = PRIME**2
ALL = (1 << POINTS)-1


def reflect(center, point):
    x = (2*(center % PRIME) - point % PRIME) % PRIME
    y = (2*(center // PRIME) - point // PRIME) % PRIME
    return x + PRIME*y


def prefixes():
    # The affine stabilizer fixes the first coordinate line pointwise and
    # sends the highest point off that line to (0,1), encoded by 7.
    for length in range(3):
        for extra in permutations(range(2, PRIME), length):
            prefix = (0, 1, *extra, PRIME)
            for i, center in enumerate(prefix):
                later = prefix[i+1:]
                if any(reflect(center, v) in later for v in later):
                    break
            else:
                yield prefix


def midpoint_core(mask, tables):
    while mask:
        rest = mask
        midpoints = 0
        while rest:
            bit = rest & -rest
            rest ^= bit
            chunks = tables[bit.bit_length()-1]
            # Stop as soon as a symmetric pair about this center is found.
            for j, table in enumerate(chunks):
                if mask & table[(mask >> (7*j)) & 127]:
                    midpoints |= bit
                    break
        if midpoints == mask:
            break
        mask = midpoints
    return mask


def reflection_tables():
    tables = []
    for center in range(POINTS):
        chunks = []
        for j in range(PRIME):
            table = [0]*128
            for mask in range(1, 128):
                bit = mask & -mask
                v = 7*j + bit.bit_length()-1
                reflected = 0 if v == center else 1 << reflect(center, v)
                table[mask] = table[mask ^ bit] | reflected
            chunks.append(table)
        tables.append(chunks)
    return tables


def independent_sets(vertices, forbidden, size, chosen=0):
    if size == 0:
        yield chosen
        return
    if vertices.bit_count() < size:
        return
    # Each block is a clique of forbidden pairs. A completion chooses at
    # most one site per block, also after we remove the tail of the order.
    order = []
    rest = vertices
    block = 0
    while rest:
        block += 1
        eligible = rest
        while eligible:
            bit = eligible & -eligible
            vertex = bit.bit_length()-1
            order.append((block, vertex, bit))
            rest ^= bit
            eligible &= rest & forbidden[vertex]
    for block, vertex, bit in reversed(order):
        if block < size:
            break
        vertices ^= bit
        yield from independent_sets(vertices & ~forbidden[vertex], forbidden,
                                    size-1, chosen | bit)


def check_upper(tables):
    cases = {}
    for prefix in prefixes():
        vertices = ALL
        forbidden = [0]*POINTS
        for i, center in enumerate(prefix):
            vertices &= ~(1 << center)
            for later in prefix[i+1:]:
                vertices &= ~(1 << reflect(center, later))
            for v in range(POINTS):
                if v != center:
                    forbidden[v] |= 1 << reflect(center, v)
        count = 0
        for tail in independent_sets(vertices, forbidden, 20-len(prefix)):
            assert midpoint_core(tail, tables)
            count += 1
        cases[str(prefix)] = count
    return cases


def main():
    tables = reflection_tables()
    witness = (0, 1, 2, 7, 8, 9, 10, 15, 17, 20, 21, 23, 24, 26, 29, 31, 35, 37, 40)
    retained = sum(1 << p for p in witness)
    assert retained.bit_count() == 19 and midpoint_core(retained, tables) == 0
    cases = check_upper(tables)
    assert len(cases) == 11 and sum(cases.values()) == 155085
    print(json.dumps({"prefixes": cases, "twenty_site_completions": sum(cases.values()),
                      "largest_size": len(witness)}, sort_keys=True))


if __name__ == "__main__":
    main()
