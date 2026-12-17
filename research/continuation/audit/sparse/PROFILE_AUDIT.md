# Independent audit of the three relaxation steps

Private, 14 December 2026, 09:22 UTC. Checked snapshots by SHA-256.

- QUADRATIC_TEST.tex d2e12ef46f2703ff89fc42e0b9eef0d73e994c10a62f454ec8c46b73151fa6c5
- UNWEIGHTED_PROFILE.tex 50bc16300492f43ff2437439d1d00e2aeca14be9b6e5851c913dbce94da3a428
- SAMPLE_OPTIMIZER.tex e5b201e29ed56f8d58e451a53b329e479211857fa612c400ccd9567f8dad9f5c

All three arguments check out as written under their cited inputs. This is a mathematical reading and adversarial review. It does not independently certify all Lean files.

## Quadratic budget

The upper compactness bound holds even without coordinate caps. From nonnegative cost one gets sum z² ≤ s, then s² ≤ |V|s. For a capped feasible z with q=s−sum z² and s>0 set u=q/s. Thus 0≤u≤1, and for t≥1 the exact rescaled quantity q(tz)=tq(1−λ+λu) whenever t=1+λu. The manuscript chooses λ=3/4, for which t≤7/4 and G≥4·2^h suffices, including u=0. The second budget permits entries above one. Independent rounding and deleting at most one site per surviving edge give α≥s−P≥s−q. Combining U≥s+3q/4 with α≥s−q gives the factor 7/3 as claimed.

A sharper comparison is available without changing any definition. For G≥2^h, G>1 and h≥1 take λ=1−1/G. Convexity in u gives
\[
 (1+\lambda u)^h\le 1+((2-1/G)^h-1)u\le1+(G-1)u
 =G(1-\lambda+\lambda u).
\]
Thus the dilated vector is feasible and the factor 7/3 becomes 2+1/(G−1). The same pointwise q bound is q≤G(U−s)/(G−1). The earlier Lean proof only covers the stated weaker version unless extended separately.

The degree lower comparison uses degree sum k e≤floor(k ε G)m and the factor (1−ε)^{k−1}≤1. The upper comparison permits entries above one, since 1≥2z−z² for every real z. The strict deletion threshold floor(2^kG)+1 always exceeds 2^kG. The alteration calculation gives E remaining ≥s including the zero-cost case. Dilation is only needed for the contraposed ratio when G tends to infinity. In the converse direction to divergence the constant weight λ>1/(1+η) gives a strict gap for one sufficiently large fixed integer a, so the subsequence does not interfere with the universal quantifier.

## Unweighted extraction

The affine preliminary selection acts sitewise as a function of a common independent family of affine maps. At distinct sites the arrays of images are independent, since each map yields two independent uniform values. The forbidden set D depends only on k and δ. Intermediate-site decisions therefore remain independent in pairs, including pairs involving a low site. Truncation at 1 before preselection for z>1 preserves the high-site convention and 1≥f(z). The independent low thinning works since (1+t)e^{-t} ≤ δ exp(−C√t) eventually, with T chosen after ε and before A. The intermediate upper marginal follows from z≥e^{-T}, A≥e^T. For zero or one low site the respective ratios to ∏z are ≤e^{kT} and ≤A e^{hT}, both bounded by A² after a fixed enlargement. Edges with at least two low and one intermediate site vanish. For exactly two low sites all remaining weights are at least e^{-ε}, giving A²e^{(k−2)ε}. Three or more low sites use the preliminary joint bound times the independent thinning factors. The highest two ratios are at most A, all others at most 1+t₃. The residual factor e^{k ε−t₃/4}(1+t₃)^{k−2} is ≤1 for large T. None of these estimates requires distinct weights or a dependence bound involving three arbitrary sites.

The cropping observation uses E[e(B) | size event] ≤ E[e(B)]/Pr(size event) by nonnegativity. Its floor condition ensures an n-subset actually exists. The k-th-power version gives e/(rG)≤(K+o(1))(r/S)^{k−1}, uniformly even when S/r→∞. In the zero-penalty case the size is only (1−ν)S, but choosing η with 1+η<(1−ν)(1+ξ) restores enough margin, and shrinking with the linear ratio costs only a bounded factor. No concentration of the edge count is required.

The penalty bound and tail are valid with real j=S/g, since the bin estimates use d₀=S/j=g and no integer tuple count. For A≥2 the discarded f terms occur for t>A−1. Summing (2+t) times the bin masses gives S exp(−A+O_k(√A)), uniformly in the stated regime. Negative f(z) for z>e only weakens the mean lower bound. Passing to a fixed σ>0 before choosing A and η is necessary and is done in the stated order. W−σ=o(1) then costs o(s) at fixed s>0, so the mean exceeds (1+η)S by a fixed multiple of S and Chebyshev applies. The estimate after squaring has coefficient (1+θ)^4/(1−2θ), approaching one. It is legitimate to choose θ before the large compensating constant C. When σ>1 the same constant may absorb the universal upper bound on σ. The profile contradicts the resulting strict upper bound for one fixed η. If the original liminf is over a larger sequence, one subsequence suffices for this upper bound.

For the polynomial version the q ratio lies in [0,1]. At positive limit σ, choosing η strictly between σ/(1+ξ)^{k−1} and σ gives the required contradiction at one fixed η. This strict choice also works at σ=1. The zero case again uses a slightly smaller size.

For the large-K random-block example, every normalized O(1) edge set has o(n) vertices in the C blocks. Otherwise deleting vertices whose degree exceeds a sufficiently large fixed multiple of g^h leaves a positive fraction, contradicting the block bound. For subsets of both A and B₀ of size at least n/g^{1/4} the mean crossing count is Ω_k(n g^{2h−k/4}) by the exact product of their sizes and the binomial coefficient on A. The exponent exceeds h for k≥3, a slightly stronger inequality than positivity. A union bound over 2^{3n} pairs therefore shows simultaneous crossing counts ω(n g^h). At each fixed η>0, the B₀ part of a bounded-cost set is at least η n/2 eventually and hence the A part is below n/g^{1/4}. The internal estimate on any B₀ subset of size at least n/2 gives c_k K n g^h with c_k independent of η and K. Choosing K after the entire bounded lower profile is prescribed works. At η=1 the size may exceed 2n and the upper bound by B₀ alone is not claimed. This separation concerns abstract hypergraphs only.

## Sample optimizer

The rescaling uses R(aw)≤a²R(w), valid for 0≤a≤1 and k≥2. A positive maximum exists even on an isolated site. If R(z)<s(z), or another vector of the same mass has lower R, a small dilation contradicts maximality. Thus moving mass between coordinates gives the necessary derivative equations on the positive support and b_x≥λ at a zero. Euler summation gives λ=2+(k−2)P/(Gs), in [2,k]. No concavity or sufficiency assumption is used.

The cover changes the cap from g^h to (g L^6)^h, and the saturation fraction to 1/L. The preliminary fallback tests depend only on the explicit parameters and k. Both pass for all sufficiently large g, since (g L^6)^{-1}=o(1/L) and L^{16}/g=o(1). The maximum degree estimate M_G≤kS/(k−1) follows from ε=1/k. Degree dilation with ratio L^{6h} gives M_D≤S L^{o(1)}. The tree cost then has log bounded by O_k(S L^{-4+o(1)}/g), including the work of replaying inconsistent records up to polynomial factors. When K=1 this bound imposes no lower restriction on |V|. Integer sites of arbitrary bit length can be sorted and checked for progression edges by rational arithmetic polynomial in input size for fixed k.

For the optimizer in the full set, the sampling probabilities z_x/(gL) are legal for large g since z_x≤k/2. Harris for decreasing events and log(1−x)≥−2x for x≤1/2 give log Pr(free)≥−2 S/(g L^k). If each leaf misses at least m of this mass, union bounding the probability of selecting only sites in one leaf gives K exp(−m/(gL)). Hence minimum missed mass is ≤gL log K+2S/L^{k−1}, at most S L^{-2+o(1)} because k≥3. Losing all exception weights costs O_k(M_D/L). Restriction to the remaining piece cannot raise R, and the score is at least s²/S. Thus the selected leaf is eventually nonempty without any premise on growth of V.

On the good piece each link of x meets at most h binom(k,2) others, because a pair of progression sites fixes at most binom(k,2) edges. The scaled estimator has exact expectation b_x, and the covariance bound follows by summing over ordered intersecting pairs including the diagonal. For b_x≤2k, square-root variance is O_k(L^{-8h}) because ρg=L^{16}. For b_x>2k the true coordinate vanishes and positivity of the estimate of z forces a lower-tail event for the link count, with probability O_k(L^{-16h}). One grid point for λ suffices simultaneously. Markov with factor four on size and total absolute error leaves positive probability of a sample in the deterministic list. Both coordinates are bounded by k/2, so telescoping R gives absolute error O_k(|B| L^{-2h}) by D/G=L^{6h} and Δ(B)<D. The bound |B|≤S L^{o(1)} suffices, even if the maximizing mass on this leaf differs from S. The selected rational scale correction does not enlarge the relative error beyond O_k(L^{-1+o(1)}).

The ceiling in the list size costs at most a polynomial factor. As ρ→0 the remaining log size is O(ρ |B| log(2/ρ))=O_k(S L^{18}/g). Even when g is given in binary, the λ-grid size L^{8h} and all exponents in rational arithmetic have polynomial bit complexity at fixed k. For [N], S≤M_{floor(2^k G)}≤r exp(O_k(√log g)), so for g=b^4 the polynomial factor is absorbed in the claimed bound by the elementary lower bound on r. The simple fallback is feasible because a singleton has no k-edge. All asymptotic statements allow the bounded-g exceptions.

