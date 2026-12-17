# Private all-moduli audit

15 December 2026. The claim survived my internal audit. I found no unresolved mathematical step in the argument as written here. The full theorem has not received independent external review or end-to-end formal verification. No publication or priority judgment follows.

* [Proof](PROOF.md) gives the precise quantifiers, checks the original height-band transfer, and gives a separate finite-score proof with multiplicity classes.
* [Volume review](VOLUME.md) follows the construction through dimension induction. It evaluates the final witness at the internal rate 0.562123001. A certificate generator or its convergence is unnecessary once the final inequalities hold.
* [Lean source](TypeTransfer.lean) and [Lean output](transfer2.log) concern the finite product theorem, conditional on both score inequalities. The previous local Lean work covers 27 branch lemmas and a certificate of 918 affine implications. The proof identifying the geometric branches, the continuous volume estimates, Haar averaging and the limits remain written arguments.
* [Grid search](grids.py) and [exact results](grids.json) cover 19 translated grids or sections for moduli 3, 4, 5, 6, 8, 12, 16, 20, 24 and 32. In each row, d is the ambient block dimension and vary is the number of coordinates actually varied. The remaining coordinates are fixed. The anchor choices include a signed seven-lift point, a separate positive Q+ case, and translated and offset cases. There were 8,763 accepted points summed across runs. Of 658,113 unordered distinct endpoint pairs admitting at least one center, 5,529 pairs had identical doubles. These figures are sums over runs and do not count distinct triples.
* [Profile and envelope checks](inputs.py), [results](inputs.log), [rate calculation](endpoint.py) and [margins](endpoint.json) accompany the [full replay log](complete.log). The direct endpoint check deliberately reuses a separate evaluator from the earlier audit. The new checks are independent of several production routines, but reuse common mathematical definitions, public-domain arithmetic operations and the stored candidate witness.

## How the grid attack works

Classify the accepted residue vectors by their doubles. Every pair within a class forms a repeated-endpoint constraint in both directions. Their scores must agree. For every pair of distinct vectors x,z, compute x+z directly modulo m. If this is an occupied double class, every point of that class is a center. Record the two endpoint classes against the center class. Remove all classes with no such pair of still-present endpoint classes. At removal assign rank equal to the current number of classes, so earlier removals have higher rank. If the process stalls, a maximum-score point of the remaining set contradicts strictness. If it terminates, for every proper pair some endpoint class strictly outranks the center. Three raised to the rank therefore gives a strict defect. This test handles all midpoint choices at once and checks feasibility on the given finite section without using the recursive score proof.

As a positive control the complete four-cycle stalls. Removing one point allows a score. Section 1 of the proof gives a different modulo-four counterexample invalidating omission of the weak inequality on repeated endpoints. The accepted grid points themselves may contain progressions. Only the selected product classes are claimed to be progression-free.

## Reproduction

In this directory run the following with the existing offline project dependencies.

    shasum -a 256 -c manifest.sha256
    sh verify.sh --full

The first command fingerprints the principal source, witness, scripts and outputs. The second creates fresh local temporary directories, replays the original geometry and independent checks, then compares the new output. Running without --full only repeats the latest checks. The Lean launcher uses the existing macOS ARM Lean 4.34.1 toolchain and local mathlib path. The full replay also uses the project's Python environment, Z3, NumPy and Clang. No tool installation, remote publication or contact is needed.

The final replay is the one identified in complete.log. Earlier scratch files from a path-resolution failure, Lean drafting and test development are superseded. The original manuscript and archived comparison were left intact.
