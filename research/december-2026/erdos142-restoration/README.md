# Restoring the old row

[Section BV](../erdos142-offline/ERDOS_142.md#bv-restoring-old-sites-along-directed-paths) records the derivation in [BV.md](BV.md).

    python3 check.py | diff - checks.log
    python3 audit.py
    shasum -a 256 -c SHA256SUMS

[check.py](check.py) enumerates triples and four-term progressions on even parent lengths with k through 6 sites per row. It takes maximum even and odd rows A and B, and a free even row C of deficit one or two for which C together with B is free. It limits the number of sites in A outside C to four and progressions in the whole union to seven. The finite formulas apply here with d equal to the parent rank minus the size of C together with B. They do not require C and B to arise from a specific priced optimizer.

For every projection and matching saturating W, the checker compares path deletion with direct optimization subject to the projected constraints. After optimizing projections it compares with exhaustive free-set search with the common and odd sites held fixed. For every depth through the number of matched vertices it checks (346) and tries every physical deletion of size strictly below the lower bound in (349). The [counts](checks.log) include 305 matched projections for which testing just the roots misses an obstruction. Finite tests give no asymptotic bound on the number of witnesses.
