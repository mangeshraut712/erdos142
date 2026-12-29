# Two partitions and the rank at one length

[Section BP](../erdos142-offline/ERDOS_142.md#bp-testing-all-smaller-strides-at-one-rank) uses two partitions for each tested stride. [BP.md](BP.md) is the inserted text. The selection and analytic inequalities are written proofs. The prime number theorem is used for the asymptotic scale in (306) and (308).

Run from this directory.

    python3 check.py | diff - checks.log
    python3 audit.py
    shasum -a 256 -c SHA256SUMS

[check.py](check.py) enumerates both partitions for all lengths 3 through 35, all row counts and all strides from two through the row count. It checks ordinary progressions for k from 3 through 7 where applicable. A single partition can miss a step of one at N=7, q=3, j=2 when the first three sites form an ordinary row. The other partition catches it.

The second test enumerates all sets through length 14 for k from 3 through 5. It keeps every tied optimizer with positive edge count at prices 2, 3, 5 and 8. For every q and j it compares both bounds (303) with independently optimized shorter scores at four rational price choices, counting coincident choices. The test includes prices below one and prices above v. See [counts](checks.log). No limiting conclusion follows from these samples.

The before and after copies preserve the document history. The preceding joint-rows audit was run before this insertion. The present audit compares the new starting files against its saved final files.
