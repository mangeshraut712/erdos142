# Shorter rank tests from a disjoint source

[Section BT](../erdos142-offline/ERDOS_142.md#bt-transferring-a-matching-to-many-first-halving-tests) gives the analytic argument in [BT.md](BT.md). The length changes and the new price interval are part of the statement.

    python3 check.py | diff - checks.log
    python3 audit.py
    shasum -a 256 -c SHA256SUMS

[check.py](check.py) enumerates intervals through length 14 for k from 3 through 6. It tests every subset of at least the free rank with a nonempty collection of pairwise disjoint ordinary edges. Exact arithmetic checks consecutive-slot crossing payments at five prices, and the stronger actual-divisor variant of (331) for each stride. The deficit and sparsity tests use all winning cardinalities at four parameters below one half. [Results](checks.log) concern finite inequalities only. The cumulative loss and limiting alternatives are written proofs.

The preceding price-transition audit passed before insertion. The before and after copies record this update.
