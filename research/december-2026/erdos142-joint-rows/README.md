# Joint length and price selection

[BO](../erdos142-offline/ERDOS_142.md#bo-a-joint-selection-and-a-test-for-sparse-rows) combines the price envelope with a length tilt. Its proof is analytic. The rank gap enters the free cover comparison, while the edge shares belong to a different set at a different price.

Run in this directory with Python 3.

    python3 check.py | diff - checks.log
    python3 audit.py
    shasum -a 256 -c SHA256SUMS

[check.py](check.py) enumerates subsets of intervals through length 14 for k from 3 to 5. At prices 2, 3, 5 and 8 it tests every tied optimizer with positive edge count. Consecutive and residue partitions through five parts check the rational baseline, repricing and zero-edge limit. A separate floating-point sweep tests the analytic inequality for G with lambda 0.1 and five values of J. See [counts](checks.log). These examples test identities and inequalities separately. They do not assert that a finite optimizer is a selected contact or that A1 fails.

The before and after directories record the three live documents at this step. The previous review's audit compared its snapshot to the then-current files. This step checks the continuation against that saved snapshot.
