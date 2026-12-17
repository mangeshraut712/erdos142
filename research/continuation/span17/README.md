# Private checkpoint span17

Base 61362eb1fac09d59f0da5765848fceede614be73. No publication or external review. This extends the conditional prime-weight cutoff case from joint17. The requested strict gap remains open.

Read note.pdf or note.tex. The finite bound (4) shows how a gap for induced matchings restricted by span and divisibility would transfer to a longer length with explicit rank errors. The density and multiplicity statements use all of the joint17 saturation hypotheses, which need not follow from a general failure of the score conjecture. Nothing forces a specific rate for the shrinking span threshold. No conclusion is drawn from finite examples about asymptotic strictness.

Two internal reviewers checked the reduction and site-wise argument. The second-block argument now explicitly checks its score hypothesis. The repeated-step corollary uses joint17 page 4 with Markov. The exact tests and the Lean replay are separate. Run sh verify.sh here. Compile the private note using tectonic -C note.tex with the cached local resources.

Lean covers four arithmetic lemmas conditional on their stated inequalities. It does not encode the hypergraph combinatorics, asymptotic arguments, prime estimates or limiting score gap. The tests enumerate disjoint induced edge unions through 26 for k=3,4,5, using the earlier interval_profile.json for ranks and minimum edge counts. Ranks through 13 are recomputed directly. The tests check partitions on all degree-at-most-one sets through 13 and test (4) separately on the archived profiles using cell length rounded up as the span limit. Finite counts include overlapping checks. No priority claim.
