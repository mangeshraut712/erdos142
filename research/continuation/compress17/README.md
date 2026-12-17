# Private checkpoint compress17

Base 61362eb1fac09d59f0da5765848fceede614be73. Local checks only. No external distribution, literature priority claim or solution claim.

See note.pdf and note.tex. The unconditional three-term theorem on pages 1 and 2 concerns a pair of steps d,2d and short spans. The theorem holds for arbitrary d, including ones divisible by any prescribed modulus. Page 3 requires all the isolated cutoff assumptions from joint17, using the uniform occupation and trimming statements from span17. It excludes concentration into a single such pair per class and prime. Page 4 refutes the common-shift rule for unrestricted steps and supplies no asymptotic example at near-extremal size. The general short divisible case remains open.

Run sh verify.sh. It checks hashes, regenerates the Lean source for comparison, builds it, checks axiom reports, replays it, then runs test.py. Lean handles twelve arithmetic cancellation cases at lambda=8/7 after the discrepancy and parity reductions. The single-step 5/4 case, reductions themselves, counting, limiting estimates and arbitrary-factor obstruction are written proofs. Independent internal reviewers checked compression, the factor-three range argument, the cutoff deduction and the counterexample construction. No external peer review.

The exact Python search uses all nonempty induced matchings in [24] with steps in one pair, using 5/4 for single-step sets and 8/7 otherwise. With lambda=a/b it tests r=b*sigma at integer left endpoints because the output formula uses floor and changes only at integers. A period in r is a times the least common multiple of the steps, up to common translation. The second test checks explicit bad examples for both factors with steps 1 and 9, using a separate motif from page 4. Neither uses an extremal-number oracle.

Build with tectonic -C note.tex then sh diagnostics/preview.sh. Preceding checkpoints are unchanged. The last line of the prior span17 source is a truncated prose fragment. No inference here uses that fragment.
