# Private checkpoint, 17 December 2026

Repository 61362eb1fac09d59f0da5765848fceede614be73, codex/sparse-counts-142. The directory is ignored. No private source or result has been shared externally.

## Decision

The [six-page proof](note.pdf) excludes part of the repeated-step case. It does not exclude all of it. For the original branch take rho=(1+delta/2)/(1+delta) for small fixed positive delta. The family hypothesis is the weighted average of ambient residue ranks at most rho times the score maximum. It holds in particular if this average is at most (1+delta/2)r and the score is at least (1+delta)r. The family weight normalized by H log N cannot exceed the improved cutoff asymptotically. At k=3 and rho=0.9 the upper cutoff drops from 7/9 to 329/450. This is a restriction on a conditional branch. It gives no existence assertion about the family.

Below the cutoff, the forced repetition exponent increases. Minimizing the excess above a fixed step multiplicity among smallest score maximizers excludes tied exchanges which lose a repeated step and create only steps below the threshold. A finite counterexample rules out the stronger requirement that the replacement already be frequent. At prime weight at least half of H log N, the small-rank branch forces an induced matching plus isolates in an optimizer on a shorter interval for denominator two.

For every fixed sufficiently large L the bound on page 6 holds uniformly in n up to N/(L H log N). It reduces a block rounding loss. It still compares two unknown densities. The missing estimate must preclude the exceptional drop or find another way to control the score there. No bound here justifies interchanging the two limits or declaring a solution.

## Replay and review

Run `sh verify.sh` in this directory for source hashes, Lean 4.34.1 compilation and replay, and both exact test suites. Run `tectonic -C note.tex` with the local cache for the PDF. [Verification log](verification.log) and [formal source](Ramp.lean) record the actual scope.

* Seven Lean lemmas cover the local linear combination, prime weight subtraction, balance identity, strict cutoff comparison, finite weighted transfer, integer block endpoint, and threshold multiplicity exchange. They take explicit hypotheses. The priority distribution, prime number theorem applications, asymptotic arguments, and full interval assertion are not formalized here.
* [Exchange search](search.py) exhausts all masks at lengths 2 through 15, k=3 through 5, synthetic denominators 2 through 5 and thresholds 2 and 3. Counters include repeated optimizers across parameter choices. The scalar loop checks rational instances of algebraic inequalities only.
* [Residue tests](residues.py) rely on the earlier exact profile table through 26. They compare weighted scores by integer products, and separately test disjoint windows and ceiling endpoints. The finite synthetic parameters do not simulate the large-length asymptotics.
* Two internal reviewers examined the deductions independently. A full read caught a missing explicit k=3 in the example, now corrected, and reproduced the optimum independently. No external review or novelty assessment was performed.

## Next mathematical obligation

In the surviving branch, determine whether the abundant repeated-step sites can all avoid tied replacements. The current score constraints allow strict losses for every single-site exchange. Even ruling out the denominator-two matching case would leave smaller prime weights and the separate density-drop case. The full target remains C_H/r tending to one for each fixed k along all lengths.
