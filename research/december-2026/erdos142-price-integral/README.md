# Selection across the price interval

[Section BQ](../erdos142-offline/ERDOS_142.md#bq-one-length-for-the-original-cap-and-the-whole-price-interval) uses logarithmic score growth to weight optimizer restrictions at one length. The [inserted proof](BQ.md) separates the original price cap, the selected price and the free cover.

Run from this directory.

    python3 check.py | diff - checks.log
    python3 audit.py
    shasum -a 256 -c SHA256SUMS

[check.py](check.py) enumerates all subsets for k from 3 through 5 and lengths k through 14. It computes the exact count minimum at each cardinality and finds all price switches between 1 and 16 by rational intersections. At every breakpoint, endpoint and segment midpoint it tests all tied optimizers against the pre-logarithm inequalities of (312) and (315), including edges that both cross the center and have odd step. It verifies each affine branch at both endpoints. Only the logarithmic telescoping check uses floating point. See the [output](checks.log). These finite examples do not test a limiting rank law.

The prior two-partition audit passed before insertion. The saved before and after directories preserve the document transition.
