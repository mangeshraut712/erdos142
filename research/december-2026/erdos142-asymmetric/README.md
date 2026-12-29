# Replacing one parity row

[Section BU](../erdos142-offline/ERDOS_142.md#bu-replacing-one-row-and-keeping-the-other-flexible) gives the proof recorded in [BU.md](BU.md). The argument is a one-height alternative to the combined cover target.

    python3 check.py | diff - checks.log
    python3 audit.py
    shasum -a 256 -c SHA256SUMS

[check.py](check.py) compares (340) and (341) against direct free-set optimization with a fixed odd row for even parent lengths. It uses k from 3 through 6, child lengths k through 9 (through 7 for k=6), the first and last maxima in mask order, and heights 1, 3 and 5. The flexible row has at least one edge, all edges disjoint, with deficit at most one. The direct enumeration keeps the fixed row intact after clipping. The split identity is checked for both parity and consecutive slots at parent lengths through 15 within the same child-length range, for disjoint nonempty edge families with at least rank many sites.

For (343) the second test uses child lengths k through 7 and k from 3 through 5, both parent parities, parent sources of at least rank size having disjoint edges including an odd-row edge, every even-row maximum adding at least one site, and all choices of omissions in the odd row. It pays the smallest odd site of each crossing, chooses the two smallest new targets per eligible edge, and uses exact rational probabilities. [Results](checks.log) are finite comparisons. The proof of the conditional asymptotic margin uses BS separately.

The preceding audit was run before insertion. The before and after copies preserve the live document transition.
