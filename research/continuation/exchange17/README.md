# Private research checkpoint

Base 0aaefba696861328e05de3fd2b72c8e7bc3ba30d. Internal written arguments and finite regression tests for k=3. No independent referee or Lean check. No publication or novelty claim.

Read proof.md for the linear criterion, the common trisection obstruction, the simultaneous exchanges and the missing uniformity step. Earlier inputs are ../rank17/proof.md and ../joint17/note.tex. The isolated-length deduction assumes the row asymptotics recorded there.

Run `sh verify.sh` here with Python 3.10+ and shasum. check.py enumerates all nonempty induced matchings for n=3 through 18 by subsets and all exterior choices. It compares deletion assignments with direct progression enumeration, checks the flexibility criterion and the full-pool gain against exhaustive rank. The output columns are length, rank, family count, exterior test count and counts keyed by (flexible, perfect pairing, insertable). It checks the pairing classification on two-label matchings at n=43 and direct shell and common-point examples. paid.py builds two greedy lists per matching when possible at n=3 through 18 and checks every independent sublist and the degree estimate. The lists can coincide. Output keys give list size and edge count. search.py is exploratory and excluded from the replay.

Next obstruction to attack is whether near-tight rank can coexist with many surviving links on most exterior sites after coordinated deletions. Sparse common-point examples do not have near-tight rank. Neither fixed-Q uniformity nor the exclusion of isolated lengths is established.
