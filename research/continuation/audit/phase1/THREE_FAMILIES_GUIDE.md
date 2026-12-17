# An arithmetic test with two movable index sets

The input has midpoint integer origins varying affinely in k and offsets to the endpoints varying affinely in j for each k. Width variation is quadratic. The required hypotheses on the three densities are averages under the joint law of k and j. The midpoint index is useful even if the mean of a smoothed row is exceptionally high, since the upper excess on that side can then be converted to another family over k. The other two outputs carry the j law conditional on a fixed k.

## Checks

The covariance tests have separate uses. For a fixed k the full block supplies one intercept and all slopes for the opposing endpoint translates. On taking a signed linear combination the Gaussian projection rule includes coefficient one on the intercept. Scaling a single lattice Gaussian by two in isolation would cause a coset problem. In the paired sums we keep the coefficient one before applying any positive or negative double coefficients. The second covariance test supplies the common lattice tuple for the direct row alternative. In the inverse branch the positive curvature in the j variances is used in AFFINE_CENTERS.tex.

The direct alternatives use the upper excess averaged over the complete experiments, with no hypothesis on any individual translate bound. A positive excess on a row transfers through an independent splitting of its remaining Gaussian by convexity of the positive part. In the other two direct cases a single good draw of the label and the affine coefficients suffices. When all excesses are small, the discarded row and column masses on the midpoint edge event are estimated before fixing any of the affine coefficients.

The two-lattice rescaling is as stated. The sites for the inverse use the homomorphism twice π_τ. Only the freely chosen integer offsets use the undoubled projection, so no parity requirement on the offsets occurs. The cost of discarding labels can now be as large as L+1 for a fixed surviving choice of the affine coefficients, still within the numerical trigger margin. The proof also works for noninjective projection if the stated atom bound holds.

## Scope and verification

The proposition gives one compatible analytic step. The hypotheses do not follow from the bare lower bound on the probability of the previous good index event. For example, conditioning a grid on a Euclidean sphere can preclude all nonconstant index progressions. A further argument controlling such events is needed.

Run PYTHONDONTWRITEBYTECODE=1 python3 three_families_check.py. This checks the ordinary covariance arithmetic by 81 exact positive step matrices and 486 variance triples. Nonzero correlations occur in the test cases. The integer tests check 15,625 arithmetic identities, 190 score margins and 288 weighted pruning calculations. The local preview trdoc.tex compiled to 51 pages without warnings and I inspected the four affected pages. These checks supplement the written argument.
