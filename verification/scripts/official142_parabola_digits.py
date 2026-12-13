"""Check polynomial factorization, the exceptional shapes, and integer alphabets."""
from fractions import Fraction
from itertools import product
import json
from math import comb, gcd


def multiply(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i+j] += a*b
    return out


def evaluate(coefficients, x):
    total = 0
    for coefficient in reversed(coefficients):
        total = total*x + coefficient
    return total


def exceptional_shape(degree):
    vanish = [1]
    for j in range(2*degree):
        vanish = multiply(vanish, [-j, 1])
    shape = [Fraction(0)]*degree + [Fraction(1)]
    for j in reversed(range(1, degree)):
        gap = vanish[degree+j] - multiply(shape, shape)[degree+j]
        shape[j] = gap/2
    assert multiply(shape, shape)[degree+1:] == vanish[degree+1:]
    return shape


def modular_factorization(degree, prime):
    shape = exceptional_shape(degree)
    reduced = [int(v.numerator * pow(v.denominator, -1, prime) % prime)
               for v in shape]
    low_degree = degree//2
    accepted = 0
    tested = 0
    # Subtracting a constant and dividing by the leading coefficient
    # preserve the condition that both P and P squared have degree <= D
    # on the slots. Enumerate one representative of every nonconstant orbit.
    for exact_degree in range(1, degree+1):
        for middle in product(range(prime), repeat=exact_degree-1):
            polynomial = [0, *middle, 1]
            squares = [evaluate(polynomial, j)**2 % prime for j in range(2*degree)]
            for _ in range(degree+1):
                squares = [(y-x) % prime for x, y in zip(squares, squares[1:])]
            admissible = not any(squares)
            predicted = exact_degree <= low_degree or polynomial == reduced
            assert admissible == predicted
            tested += 1
            accepted += admissible
    return tested, accepted


def only_constant_tuples(alphabet, degree, slots):
    available = set(alphabet)
    weights = [(-1)**(degree-j) * comb(degree+1, j) for j in range(degree+1)]
    for prefix in product(alphabet, repeat=degree+1):
        if len(set(prefix)) == 1:
            continue
        window = list(prefix)
        for _ in range(degree+1, slots):
            next_value = sum(w*x for w, x in zip(weights, window))
            if next_value not in available:
                break
            window = window[1:] + [next_value]
        else:
            return False
    return True


def sample_alphabet(degree, prime):
    shape = exceptional_shape(degree)
    values = [evaluate(shape, j) for j in range(2*degree)]
    u, v, w = sorted(set(values))[:3]
    ratio = (w-v)/(v-u)
    a, b = ratio.numerator, ratio.denominator
    assert gcd(a, b) == 1 and a*u + b*w == (a+b)*v
    width = prime//(1+max(a+b, 2**(degree//2)))
    chosen = []
    start = width//2
    for x in range(start, min(start+200, width)):
        trial = chosen + [x]
        if any(a*y + b*z == (a+b)*m for y in trial for z in trial for m in trial
               if y != z):
            continue
        if only_constant_tuples(trial, degree//2, 2*degree):
            chosen = trial
        if len(chosen) == 5:
            break
    assert len(chosen) == 5
    assert all(x*x >= prime for x in chosen)
    radix = 2**degree * prime + 1
    alphabet = [x + radix*(x*x % prime) for x in chosen]
    assert only_constant_tuples(alphabet, degree, 2*degree)
    # Exercise the next no-carry lift independently with two symbols.
    long_radix = 2**degree * radix * prime + 1
    pairs = [x + long_radix*y for x in alphabet[:2] for y in alphabet[:2]]
    assert only_constant_tuples(pairs, degree, 2*degree)
    return len(chosen)


def slot_partitions(slots, word=(0,)):
    if len(word) == slots:
        yield word
        return
    for label in range(max(word)+2):
        yield from slot_partitions(slots, word+(label,))


def partition_rank(word, degree):
    columns = max(word)+1
    order = degree+1
    weights = [(-1)**(order-j)*comb(order,j) for j in range(order+1)]
    matrix = []
    for start in range(len(word)-order):
        row = [0]*columns
        for label, coefficient in zip(word[start:start+order+1], weights):
            row[label] += coefficient
        matrix.append(row)
    pivots = 0
    for col in range(columns):
        pivot = next((i for i in range(pivots, len(matrix)) if matrix[i][col]), None)
        if pivot is None:
            continue
        matrix[pivots], matrix[pivot] = matrix[pivot], matrix[pivots]
        base = matrix[pivots]
        for i in range(pivots+1, len(matrix)):
            if matrix[i][col]:
                matrix[i] = [base[col]*a - matrix[i][col]*b for a,b in zip(matrix[i], base)]
        pivots += 1
    return pivots


def random_bound_exponent(slots, degree):
    return min(Fraction(max(1, (s*(slots-degree)-1)//slots), s-1)
               for s in range(3,slots+1))


def check_partition_ranks(slots, degree):
    binary_free = only_constant_tuples([0,1], degree, slots)
    beta = random_bound_exponent(slots, degree)
    count = 0
    for word in slot_partitions(slots):
        s = max(word)+1
        rank = partition_rank(word, degree)
        assert rank < s and (rank+1)*slots >= s*(slots-degree)
        if binary_free and s >= 2:
            assert rank >= 1
            if s == 2:
                assert rank == 1
            else:
                assert rank >= beta*(s-1)
        count += 1
    return count


def check_alternating_digits():
    checks = 0
    for degree in range(1, 8):
        for slots in range(degree + 2, 2*degree + 5):
            for modulus in (5, 17, 31, 97, 2**degree, 7*2**degree):
                height = Fraction(modulus, 2**degree)
                corrections = []
                for order in range(1,degree + 1):
                    coefficient = height * (-2)**(order-1)
                    corrections.append(round(coefficient) - coefficient)
                word = [height*(i % 2) + sum(c*comb(i,h) for h,c in enumerate(corrections,1))
                        for i in range(slots)]
                assert all(x.denominator == 1 for x in word)
                width = max(word)-min(word)
                assert width <= height + sum(comb(slots-1,h) for h in range(1,degree+1))
                if modulus % (2**degree) == 0:
                    assert width == height
                delta = word
                for _ in range(degree+1):
                    delta = [b-a for a,b in zip(delta,delta[1:])]
                assert all(x == (-1)**(degree+i)*modulus for i,x in enumerate(delta))
                checks += 1
    return checks


def main():
    shapes = {}
    for degree in range(2, 33):
        shape = exceptional_shape(degree)
        distinct = len({evaluate(shape, j) for j in range(2*degree)})
        assert (distinct == 2) if degree == 2 else (distinct >= 3)
        shapes[degree] = distinct
    modular = {}
    for degree, prime in [(3, 7), (3, 11), (4, 11), (4, 13), (5, 11)]:
        tested, accepted = modular_factorization(degree, prime)
        modular[f"D{degree}_p{prime}"] = {"tested": tested, "accepted": accepted}
    alphabets = {degree: sample_alphabet(degree, 2147483647) for degree in (3, 4, 5)}
    partitions = {}
    for degree, slots in [(3, 5), (3, 6), (4, 7), (4, 8)]:
        partitions[f"D{degree}_k{slots}"] = check_partition_ranks(slots, degree)
    for degree in range(2, 65):
        for slots in range(5*degree//3+1, 2*degree+1):
            assert random_bound_exponent(slots, degree) == Fraction(1,3)
    print(json.dumps({"distinct_shape_values": shapes, "modular_factorizations": modular,
                      "integer_alphabet_sizes": alphabets, "slot_partitions": partitions,
                      "alternating_digit_intervals": check_alternating_digits()},
                     sort_keys=True))


if __name__ == "__main__":
    main()
