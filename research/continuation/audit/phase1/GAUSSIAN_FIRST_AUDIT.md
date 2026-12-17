# Preliminary transfer audit

At 11:58 UTC I checked the initial 295-line version of GAUSSIAN_TRANSFER.tex saved
as gaussian_1158.tex, SHA-256
`da9ff30ffc217abb4fb72d63b6b6810f3dc5a2572557e01f6c8cb089f1bd6218`.

* Lines 29–64 are compatible with ODD.tex at ζ=η and TWO_SHIFTS.tex at θ₋=θ_f and θ₊=θ. Indeed u≤2L and M=u+ℓ^500 give H_*≤O(L^1.25+L log L) for sufficiently large L, and K=6·10^6 Hu log w≤L^13 for H=O(L²). The latter value exceeds the minimum needed by the posterior theorem. The mean error ≤65ηb_* is inside 100ηb_*. The radius bound R≤L^(−1900) implies the original stricter condition R≤θ_f² w^(−12), since w≤L^1.5. The two experiments may have different histories but share one optimizer.
* Lines 103–178 have sufficient room in the Fourier exponents. With λ≥L^100 and s=L^(−150) the first-shell exponent already has order L^50, which dominates the logarithm of the packing count. The conditional Gaussian regression description follows exactly by Bayes in a product of a discrete variable and a continuous center.
* Lines 183–228 give the correct weighted counting-measure transfer. On the central ball the log ratio errors from the center change are O(L^24·L^(−100)), and variance normalization costs O(L^15·L^(−200)). Gaussian tails dominate even e^(2u)/b. For the Fourier estimate on the translated dual, the first required radius L^130 with variance at least L^(−200)/2 gives exponent of order L^60. The same packing argument applies to translated points.
* Lines 230–271 give both required lists. In particular the signed list first preserves a coefficient of one for every reconstructed large Fourier mode. Extracting the bounded-integer sublist second yields relations independent in the auxiliary coordinates. The absolute coefficient sums fit inside exp(L^20) because the first list is shortened already at 200(K+1). The second test has constant coefficient one since all nonzero multi-indices with coefficients ≤m are excluded from the low-frequency ball.
* Lines 273–295 use the correct shear determinant and dual. The relation length is at most L^130+L^100 m sqrt(h), at most L^140. Marginalizing a scalar Gaussian on the enlarged lattice reduces to auxiliary periodization at mesh L^(−100) uniformly in all old inputs.

This does not yet review the subsequent dimension removal, heat estimates or iteration.
