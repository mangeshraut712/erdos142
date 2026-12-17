# Affine integer centers on an index set

The analytic lemma AFFINE_CENTERS.tex follows LATENT_LABELS.tex. It converts a large set under the mixed physical Gaussian into a single affine family of integer centers, with a chosen quadratic dependence of the new scalar width on the index. The level may be selected again with loss at most .003 in logarithm. The retained index set has the same probability lower bound in terms of its new level.

## Technical checks

* The joint Gaussian for all the slopes lies on a direct power of the lifted lattice Λ′ prior to taking any primitive cuts. Under the integral triangular map that fixes each slope and replaces the intercept by the integer combination with coefficients (1,i), its conditional Gaussian covariance is bounded below by L^(−65). The product dimension is at most L^18. In particular the original theta proof has ample room at dual minimum L^100. Ignoring the intercept in this change of variables could introduce extra congruence restrictions.
* The width of the auxiliary summand H can be as small as L^(−602). Its Gaussian normalization uses Γ, with dual minimum L^5000. All variables using Λ′ at this step have broad scalar or broad anisotropic covariance. At a fixed sum, the precision of H uses the restriction of the broad precision to E. The product of covolume factors thus leaves exactly det Λ′ in the sum law.
* The test for the joint covariance is the positivity and upper bound of two index matrices only. Orthogonal diagonalization in the Euclidean lift space gives the continuum of matrix parameters between zero and t_*. This allows nonzero correlations between the intercept and the slopes. The positive curvature example transfers quadratic width in every direction of Γ.
* When splitting a smoothing, threshold probabilities need not be monotone. We instead test the first moment above a slightly smaller threshold. The first-moment upper weights at geometrically spaced levels combine with the exponent −2g of the lower probability to give a summable series. This keeps the original dependence on d_* and no logarithm is lost.
* The index event is preserved in probability only. It might have no useful arithmetic structure. An arithmetic iteration would require additional control.

## Reproduction

Run PYTHONDONTWRITEBYTECODE=1 python3 affine_centers_check.py in this directory. The exact checks use noncoordinate subspaces, including dimensions one and full, and tiny rational transverse eigenvalues. They compare 54 projected covariances, 54 positive blocks and 216 Gaussian square completions, including their determinant factors. A dyadic version of the height choice checks 480 laws and 3,600 individual tuple selections. The script uses the rational matrix helpers in gaussian_check.py, the probability helpers in predictive_check.py and the log enclosure in threshold_check.py.

Use sh lean_check.sh AffineCenters.lean with the available Lean cache. Five finite statements have only the three usual axioms. The full lattice claims and existence of the common inverse are written mathematical arguments. The 48-page local preview using afdoc.tex compiled without warnings. The three affected pages were examined.
