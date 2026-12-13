"""Exact small checks for the digit and polynomial constructions for official 142."""
from collections import deque
from itertools import combinations, product


def masks(size):
    for bits in range(1 << size):
        yield tuple(x for x in range(size) if bits >> x & 1)


def first_return(mask, radix, length):
    zero = (0,) * (length - 2)
    columns = {}
    for row in product(mask, repeat=length):
        delta = tuple(z - 2*y + x for x, y, z in zip(row, row[1:], row[2:]))
        if any(x != row[0] for x in row):
            columns[delta] = row
    if zero in columns:
        return [columns[zero]]
    if mask:
        columns[zero] = (mask[0],) * length
    seen = {zero}
    queue = deque([(zero, [])])
    while queue:
        carry, previous = queue.popleft()
        for delta, digits in columns.items():
            total = tuple(c + d for c, d in zip(carry, delta))
            if any(t % radix for t in total):
                continue
            new = tuple(t // radix for t in total)
            assert all(abs(t) <= 1 for t in new)
            if new == zero and previous:
                return previous + [digits]
            if new not in seen:
                seen.add(new)
                queue.append((new, previous + [digits]))
    return None


def expansions(mask, radix, depth):
    current = {0}
    for _ in range(depth):
        current = {radix*n + a for n in current for a in mask}
    return current


def has_ap(points, length):
    return any(all(x + j*(y-x) in points for j in range(2, length))
               for x, y in combinations(sorted(points), 2))


def check_automata():
    count = witness_count = 0
    for length, maximum_radix, depth in ((3, 7, 3), (4, 5, 3), (5, 4, 3)):
        for radix in range(2, maximum_radix + 1):
            for mask in masks(radix):
                path = first_return(mask, radix, length)
                direct = next((h for h in range(1, depth+1)
                               if has_ap(expansions(mask, radix, h), length)), None)
                if direct or (path and len(path) <= depth):
                    assert path and direct == len(path)
                if path:
                    assert len(path) <= min(3**(length-2), 2*length**3)
                    row = [sum(col[j]*radix**i for i, col in enumerate(path))
                           for j in range(length)]
                    assert len(set(row)) == length
                    assert all(z+y == 2*x for z, x, y in zip(row, row[1:], row[2:]))
                    witness_count += 1
                run = 1 + length//2
                if any(set(range(s, s+run)) <= set(mask) for s in mask):
                    cyclic = any(all((s+j*d) % radix in mask for j in range(length))
                                 for s in mask for d in range(1, radix))
                    assert cyclic == has_ap(expansions(mask, radix, 2), length)
                count += 1
    assert len(first_return((0, 2, 5), 7, 3)) == 3
    return count, witness_count


def has_polynomial(points, length, degree):
    # A degree-D tuple is determined by its first D+1 values. Extend by
    # the last element in each successive forward-difference row.
    for prefix in product(points, repeat=degree+1):
        if len(set(prefix)) == 1:
            continue
        diffs = list(prefix)
        tail = []
        while diffs:
            tail.append(diffs[-1])
            diffs = [v-u for u, v in zip(diffs, diffs[1:])]
        for _ in range(length-len(prefix)):
            for j in range(degree-1, -1, -1):
                tail[j] += tail[j+1]
            if tail[0] not in points:
                break
        else:
            return True
    return False


def check_lifts():
    trials = nontrivial = 0
    # Both D=1 and D=2; in several cases S is a union of shell levels.
    parameters = [(3, 1, 5, 2), (5, 1, 5, 2), (5, 1, 7, 2),
                  (6, 2, 5, 2), (7, 2, 9, 2), (5, 1, 3, 3)]
    for length, degree, radix, dim in parameters:
        m = 1 + (radix-1)//(2**degree)
        size = 1 + dim*(m-1)**2
        rows = [(sum(x*radix**i for i, x in enumerate(v)), sum(x*x for x in v))
                for v in product(range(m), repeat=dim)]
        # Evaluate all singleton and two-point choices for the inner family.
        for card in (1, 2):
            for levels in combinations(range(size), card):
                if has_polynomial(levels, length, 2*degree):
                    continue
                total = largest = 0
                for shift in range(1-size, size):
                    shell = {n for n, h in rows if h-shift in levels}
                    assert not has_polynomial(shell, length, degree)
                    largest = max(largest, len(shell))
                    total += len(shell)
                    trials += 1
                assert total == len(rows)*card <= (2*size-1)*largest
                nontrivial += card == 2
    assert nontrivial > 0
    return trials, nontrivial


def check_norm_cutoff():
    # A centered quartic example for the boundary k=8=2D.
    points = [(5, 0), (-4, -3), (-5, 0), (-4, 3),
              (-4, 3), (-5, 0), (-4, -3), (5, 0)]
    assert len(set(points)) == 4
    assert {x*x+y*y for x, y in points} == {25}
    digits = [(5+x, 5-x, 5+y, 5-y) for x, y in points]
    assert min(min(row) for row in digits) == 0
    assert {sum(t*t for t in row) for row in digits} == {150}
    degrees = []
    for col in zip(*digits):
        degree = 0
        while len(set(col)) > 1:
            col = [b-a for a, b in zip(col, col[1:])]
            degree += 1
        degrees.append(degree)
    assert max(degrees) == 4
    return degrees


def main():
    states, failures = check_automata()
    lifts, unions = check_lifts()
    print(f"Compared {states} mask/radix/length combinations; reconstructed {failures} failures.")
    print(f"Checked {lifts} translated polynomial-free layers, including {unions} two-level choices.")
    print(f"Eight integer vectors have norm squared 150 and coordinate degrees {check_norm_cutoff()}.")


if __name__ == "__main__":
    main()
