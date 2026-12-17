# Private interval checkpoint

17 December 2026. Branch codex/sparse-counts-142, revision 61362eb1fac09d59f0da5765848fceede614be73. This directory is ignored. No publication, prize claim or external review has been initiated.

## Decision

The all-length bound is unresolved. No actual counterexample at fixed excess was found. The [seven-page note](note.pdf) works directly with the score of [the preceding trials](../product17/note.pdf). The equivalent target is C_H / r → 1. Scores at all points in the unit cube are bounded above by C_H. A score maximizer need not itself arise from any trial.

## What survived review

* Pages 1 and 2 give a finite bound from prime residue ranks, with a degree correction via random priorities. The key constants are optimized for the stated linear minorant of the survival probability. Optimality for the interval problem is unknown.
* Page 3 gives a dichotomy conditional on a fixed excess. Either the shorter rank average is too large for the specified prime family, or a maximizing witness must have a matching of progressions with many prime divisors of their steps at sites of low internal degree. Counting the allowed steps forces many disjoint occurrences of one step.
* Pages 4 through 6 show why a direct exposure estimate alone stalls. An induced subset of the integers forces the sharp order and leading factor for the stated affine covering problem. Its size comparison with r loses a factor exp(O(sqrt(log log N))). No positive excess over r follows.
* Page 7 rejects a minimum-rank shortcut and proves a necessary modular test for trial lists. Even reconstructing all the sites of the example can coexist with a negative full score. This is why the sharp covering example is not a refutation of the desired upper bound.

## Evidence

Two internal reviewers checked the construction, rounding, degree counts and steps. One checked the priority constant and the other read the six-page argument before the appended counterexample checks. The narrowed-tag example was proposed in that review. These are internal assessments only. No literature priority claim is made.

Run `sh verify.sh` here to check source hashes, rebuild [Charges.lean](Charges.lean), inspect its four axiom reports, replay in leanchecker and run [the finite tests](test.py) and [shortcut search](challenge.py). The last search checks witnesses in the earlier interval data and relies on those archived minima for the larger lengths. The independent small enumeration recomputes r_3(8). The tests of small denominators are diagnostic. No asymptotic inference follows from their agreement. Use `tectonic -C note.tex` for an offline build with the populated cache.

Lean verifies the finite aggregation of exposure, the weighted sieve, its low-degree consequence from the stated inequalities, and integer no-carry cancellation. It does not verify the full priority proof, probability estimates, arithmetic construction, rank asymptotics or #142. The earlier reconstruction also remains a paper argument with separate finite Lean lemmas.

## Remaining work

The weighted mean of shorter ranks must be controlled to relative error o(1) through every large length for the direct upper estimate at rho=1 to close. An alternative is to use the repeated-step restriction when the mean is small on a lighter family, and find a separate argument for large mean. Repeated disjoint steps alone are possible. A proof would have to use additional facts such as score maximality and the low degree of the relevant residue edges. The exterior test handles missing classes only and has not controlled the low positive link counts of general trial lists.
