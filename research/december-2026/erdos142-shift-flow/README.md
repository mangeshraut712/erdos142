# CA finite checks

Run python3 check.py and python3 example.py and compare with the respective logs. Run python3 audit.py to verify the BZ handoff, installed snapshots and new tags. Installation expects the three saved inputs.

For k from 3 to 5, row lengths k through 12, and heights 1 and 3, check.py takes all maximum sets having at least one legal individual shift by four times the height. It computes minimum cuts by subset enumeration, tests existence of that many disjoint paths by enumerating simple paths and checks the active progression defects. For lengths at most ten with at most five ordinary and five mixed constraints it also enumerates the projections and witnesses and compares the one-height uncapped version of (377) against direct switch optimization. Counts are cumulative. These finite examples do not assume a good modulus or test the asymptotic density estimate.

The separate example search uses exact capped resource covers with no preliminary deletions and checks local costs for the first strict switch. The imported finite tests run first.
