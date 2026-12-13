"""Exhaust ordered inputs with unordered arithmetic-progression images."""
from fractions import Fraction

if not __debug__:
    raise SystemExit("Assertions must be enabled. Run without -O.")



def completions(x, y):
    return set() if x == y else {2*x-y, 2*y-x, (x+y)/2}


def main():
    sequences = {(Fraction(0), Fraction(1))}
    counts = [len(sequences)]
    for n in range(2, 9):
        next_sequences = set()
        for values in sequences:
            extensions = set.intersection(*(
                completions(values[n-2*d], values[n-d])
                for d in range(1, n//2+1)
            ))
            next_sequences.update(values+(u,) for u in extensions)
        sequences = next_sequences
        counts.append(len(sequences))
    assert counts == [1, 3, 9, 19, 43, 15, 3, 1]
    assert sequences == {tuple(range(9))}
    print("Counts for lengths 2 through 9", counts)
    print("Only normalized image", tuple(range(9)))


if __name__ == "__main__":
    main()
