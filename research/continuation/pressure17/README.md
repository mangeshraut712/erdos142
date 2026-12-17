# Private checkpoint, 17 December 2026

**Decision. Withhold a solution claim.** The user requires private approval before any external action. No manuscript submission, push, claim or outreach took place. The public problem statement is at [Erdős Problems](https://www.erdosproblems.com/142).

The checkout is on codex/sparse-counts-142 at 61362eb1fac09d59f0da5765848fceede614be73. This directory is ignored. The earlier all-moduli checkpoint is unchanged and independent.

## What to review

* [Working note](note.pdf) and [source](note.tex) give a uniform estimate for the logarithm of the number of subsets with at most m progressions, and a sharp equivalence for the stronger divergence conjecture. No priority claim has been assessed.
* [Finite Lean proofs](Layers.lean) establish the layer witness inequality, weighted recursion and iteration over arbitrary finite hypergraphs with edges of size at least two. The rest is on paper. Run `sh verify.sh` here for source hashes, fresh compilation, axiom check, leanchecker replay and exact regression tests. Use `tectonic -C note.tex` separately with the populated local TeX cache.
* [Exact tests](test.py) enumerate all subsets at N from 1 through 14 for k from 3 through 5. They compare progressions by step and by combinations, charge layers, check the score maximum and evaluate four rational weights. The tests include empty sets, empty edge families and weights at zero and one.
* [Dependencies](../../../output/erdos142_sparse_counts/small_sets.tex) are the degree dilation and weighted container estimates in the existing paper. The earlier [bridge](../BRIDGE_LEDGER.md) explains what the one-scale test would imply.

## Critical review

One internal reviewer checked the layer argument and the counting inputs, then caught a reversed penalty comparison in an initial sampling proposal. With h=k-1, the earlier p=(As)^(-1/h) gives Ap^k=p/s, which can exceed c/s. The saved proof takes p=(2As)^(-1/h), giving p/(2s) at most c/s. A separate fresh internal reviewer checked the written proof including the correction, the two limiting parameters, the direction of Jensen and the ceiling in the degree scale. Neither review was external peer review.

## Remaining gap

For t=ceil(log2(2N))^(4(k-1)), an upper bound P(t/log 2) at most (log 2 + o(1)) r at every sufficiently large N would imply the fixed-coefficient profile. The upper estimate in the note has a larger-degree host size in place of r. Replacing this by r using the divergence conjecture assumes more than the desired result. A useful next test is to control the contributions from these hosts directly, including their internal edges. No such estimate is established. The soft maximum at the end of the note is excluded as an independent evaluation because its highest exponent is exactly r.
