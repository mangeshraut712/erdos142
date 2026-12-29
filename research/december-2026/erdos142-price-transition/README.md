# Optimizer transition near price one

[Section BS](../erdos142-offline/ERDOS_142.md#bs-a-transition-near-price-one-at-the-first-halving) uses a modified selection with a fixed price in the objective. [BS.md](BS.md) records the inserted section. The near-equality conclusions are conditional.

    python3 check.py | diff - checks.log
    python3 audit.py
    shasum -a 256 -c SHA256SUMS

[check.py](check.py) enumerates all sets through length 16 for k from 3 through 6. It minimizes edge count at each cardinality and tests the price parameters 0 through 7 divided by 16, adding G/P when strictly between 0 and 1/2. At each price every maximizing mask is checked for disjointness and both crossing bounds. The identity and the two shorter-price inequalities are checked per winning cardinality using rational arithmetic. [Results](checks.log) cover ten cases with critical parameter strictly inside the allowed range. These are finite tests, not checks of the asymptotic hypotheses.

The prior omission audit passed before insertion. The new audit compares the starting documents with the preceding saved version and checks the final documents and equation numbers.
