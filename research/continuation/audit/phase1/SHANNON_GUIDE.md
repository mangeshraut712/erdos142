# Shannon entropy and total variation

The local theorem SHANNON.tex can follow POWER_FLATTENING.tex and SPARSE_MIXING.tex. It uses the projection inequality, separated digit product, iterated sphere bound and sparse thinning from those sections. The total-variation consequence uses their single-character gap. No conclusion from their higher moment recurrences is used. The proofs apply to nonidentical summands. The character gap hypothesis is needed only for total variation.

## Main inequality

For d(q)=log N−H(q), a single admissible law p has d(p*q)+d(p*reflect(q)) ≤ d(q)+C J. This uses expansion of every subset of the support with the allowed power loss in its probability. The comparison at x,y is a weighted geometric mean of the two predictive probabilities evaluated at x+z and y−z. Summing over z, Jensen puts the upper bound at x+y under a convolution of probabilities. The level sets therefore have controlled sumsets. Integrating the resulting tail bounds the average of the logarithm exactly by the entropy expression.

To handle different signs the proof includes the elementary entropy triangle derivation by conditional entropy. It uses only independence and that a pair of shifted variables determines their difference. Combining the two formulas bounds a summed deficit by two one-slot entropy gains plus C J. For arbitrary heterogeneous slots, take two uniformly random disjoint j-subsets and one extra slot. Their expected one-slot gains both equal d_j−d_{j+1}. The endpoint 2j=m is not used. The retained 2j+1 recurrence iterates through integer sequences counted explicitly.

The entropy triangle inequality is standard. For background on this terminology see [Tao, Sumset and inverse sumset theorems for Shannon entropy](https://arxiv.org/abs/0906.4387). The proof needed here is included in full. No priority claim is made for any of the resulting estimates.

## Scope

The entropy deficit can be negative on the integers and even on a cyclic group larger than N. Clipping is applied only after subtracting the constant threshold C J. If the later clipped term is positive, the preceding two terms are above the same threshold by monotonicity. Thus clipping is legitimate even when some deficits are negative.

Total variation follows by omitting a small probability tail from the law of a first block, using its entropy bound to cap the retained masses. A further block with the uniform character gap mixes the retained subprobability by Parseval. Complete blocks amplify the resulting fixed total variation bound geometrically, with no dependence on N in the amplification. This controls aggregate probability errors only. It does not imply small relative error at every point.

## Verification

The script shannon_check.py compares all logarithmic inequalities through integer powers of exact rationals. It tested 3,186 support subsets, 1,395 Jensen pairs, 192 level sets, 54 averaged deficits, 81 entropy triangles, 712 counts of iterated choices in 179 envelopes and 81 total variation products.

Use sh lean_check.sh ShannonGrowth.lean to replay the six checked statements. They cover the weighted log-sum inequality, arithmetic symmetrization, combination with the entropy triangle, clipping, and a finite telescoping inequality. The three usual axioms are reported for every declaration. No full formalization of the combinatorial projection inputs or of the entire entropy theorem is claimed. The three-page preview using shdoc.tex built without warnings and all pages were inspected.
