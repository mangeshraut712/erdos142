# Matrix variant of the column comparison

MATRIX_COLUMNS.tex follows CARRY_COLUMNS.tex. It only references the earlier PH labels and thus can also follow TREES.tex by itself. The preview includes the row and tree sections. Integer coefficients may be large. No inversion modulo the ambient cyclic order occurs.

The comparison costs O(log(2+h)/log(2+log(2+h))) columns to select one prescribed proper descendant at height h. The last subsection proves the matching order for any scheme representing every such descendant in the span of columns of bounded marginal density under one law. This lower bound leaves the Shannon rate itself open to improvement.

Reproduce the checks in this directory under umask 077.

```
mkdir -p tmp
tectonic --untrusted --only-cached --keep-logs -o tmp matrixdoc.tex
sh lean_check.sh MatrixColumns.lean
PYTHONDONTWRITEBYTECODE=1 python3 matrix_check.py
```

The Lean file verifies the geometric inverse of a nilpotent shift and the two-block inverse computation over a general ring. It also checks the signed averaging, coordinate duplication, scalar Bernoulli completion and final sum of contrasts. The standard axioms used are subsets of propext, Classical.choice and Quot.sound. The Python tests use exact arithmetic on all matrix sizes n=2,4,8,16,32,64 and admissible leaf tests from n=4 upward, and random binary contrasts through height 11. These targeted checks do not constitute a complete formalization of the entropy result.
